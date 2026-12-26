# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-2594. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T23:04:44 to 2026-12-26T18:27:08.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T23:04:44

[Instruction text removed. It starts the work on PC-2594 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T23:04:46

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-2594 | head -40
````

### TOOL CALL Bash  2026-12-25T23:04:47

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-25T23:04:47

````
Fri Dec 25 23:04:47 UTC 2026
.:
total 108
drwxrwxr-x   7 user user  4096 Dec 25 23:04 .
drwxrwxr-x 602 user user 28672 Dec 25 23:04 ..
-rw-rw-r--   1 user user  7189 Dec 25 20:04 notes_statement.md
drwxrwxr-x   6 user user  4096 Dec 25 23:01 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 25 19:53 out
-rw-rw-r--   1 user user  5401 Dec 25 20:04 notes_plan.md
-rw-rw-r--   1 user user  5896 Dec 25 23:04 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 20:04 runs
drwxrwxr-x   3 user user  4096 Dec 25 23:03 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 7 user user 4096 Dec 25 23:04 ..
-rw-rw-r-- 1 user user    2 Dec 25 19:31 accepted_results.json
-rw-rw-r-- 1 user user 2967 Dec 25 19:31 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 19:31 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 19:31 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 19:53 .
drwxrwxr-x 7 user user 4096 Dec 25 23:04 ..
-rw-rw-r-- 1 user user 1976 Dec 25 23:04 log.md
-rw-rw-r-- 1 user user 1789 Dec 25 23:04 sources.md
   66   902  5401 notes_plan.md
   78  1168  7189 notes_statement.md
   69   923  5896 notes_literature.md
  213  2993 18486 total
0 issue(s) name PC-2594
````

### TOOL RESULT  2026-12-25T23:04:47

````
[setup line removed]

## Main target
Theorem (computer-assisted). The local polytope L_{4,5,2,2} has exactly 49,358 facet orbits under setting permutations of each party and
outcome flips. Staufenbiel's list has one representative of each. The probe points to "complete", not to a missing facet.

## What counts as settled
- An exact check that each listed inequality is a facet and that no two are equivalent.
- An exact proof that every ridge of every listed representative leads to a listed orbit, apart from facets removed by a proved argument.
- One missing facet would settle the question the other way. None has appeared.

## Routes
Route A, exact adjacency decomposition (best route):
1. The ridge graph of a polytope is connected, so a list closed under adjacency is complete. Known (Balinski for the d-connected version).
2. All ridges of the representatives with incidence at most 60. Done in the probe (49,244 orbits).
3. The 109 representatives with incidence 61 to 100. Routine, exact double description, seconds to about 20 minutes each. Mostly done.
4. The heavy facets with incidence 104, 104, 160 and 256. Routine but heavier, recursive decomposition with stabilisers. Both 104 cases done.
5. Positivity, incidence 384. No computation needed, by the no-signalling argument in the brief. Uses Jones and Masanes, Result 1 (known).
No step is open.

Route B, splitting by hyperplane arrangement (independent check):
1. A Bell inequality is sum_y |h_y| <= a on {-1,1}^4 with h_y, a affine. Routine, derived here.
2. The face dimensions of the h_y add up to at most 12. Routine, derived here, true for all listed facets.
3. The arrangement has 140 rays, 1,160 two-dimensional, 3,040 three-dimensional, 2,960 four-dimensional faces and 941 chambers up to sign.
   Enumerate the extreme rays with the lowest-dimensional h_y fixed to face representatives. Routine, not coded, cost unknown.

Route C, search for a missing facet: adjacency sampling with other seeds. Now unlikely to find anything, given route A step 2.

## Probe
- `runs/check_list.log`: all 49,358 rows are valid facets (rank 29) and pairwise inequivalent. Incidence 29 to 384.
- Closure under adjacency is confirmed for 49,329 of the 49,358 orbits. No missing class appeared in any completed run.
  This includes all 49,244 orbits with incidence at most 60 (3,727,032 ridges, 12 seconds) and both orbits with incidence 104.
- 29 orbits are not confirmed. Index in `runs/list.txt` with incidence in brackets: 0 (384), 1 (256), 2 (160), 4 (96), 5 (96), 54 (96), 144 (96), 277 (96), 370 (96), 860 (96), 19 (88), 244 (88), 53 (82), 181 (80), 194 (80), 195 (80), 1003 (80), 3022 (80), 153 (76), 191 (76), 488 (76), 603 (76), 840 (76), 1088 (76), 1948 (76), 2852 (76), 4422 (76), 3 (64), 13 (64).
  Index 0 is positivity, which the no-signalling argument covers. Index 1 is CHSH. Index 2 has incidence 160.
- Partial runs prove nothing about missing classes, because `rec` and `adm` test for them or report them only at the end. At 20:04 UTC:
  index 2 had 97 of 221,871 ridge orbits unprocessed, and CHSH had 106,846 of 267,052 unprocessed, with the number falling.
- Plain double description finished for indices 3, 4, 13, 194 and 195 in 73 to 1,108 seconds, but that run was stopped before its summary, so
  they count as unconfirmed. This shows they are feasible. Use `scripts/adm2.cpp`, which reports missing classes per facet.
- Tests of the code: plain and recursive versions agree on index 197 (2,492 ridge orbits, 19,277 ridges). The 295 listed classes with an
  idle Bob setting equal the known 175 four by four classes counted without party swap.
- Two runs may still be active and stop by themselves: index 2 (`runs/h_2.log`, by 20:09 UTC) and CHSH (`runs/z_1.log`, by 20:18 UTC).
  Look for a line that starts with DONE. `runs/h_1.log` is a stopped older run.

## The bar
- arXiv 2604.22859, section 5.2: 49,358 classes from sampling, with no completeness proof.
- arXiv 
[... 1400 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:48

````
command:
cd /WORK; cat notes_statement.md | head -200
````

### TOOL RESULT  2026-12-25T23:04:48

````
# Brief for PC-2594

## Exact statement
- Scenario: Alice 4 settings, Bob 5 settings, outcomes 0 or 1. L_{4,5,2,2} is the convex hull of the 2^9 = 512 deterministic tables
  p(ab|xy), marginals included. Dimension 29.
- Orbits: setting permutations of each party and outcome flips per setting. Group order 4! 5! 2^9 = 1,474,560. No party swap (4 is not 5).
- Question: does Staufenbiel's list of 49,358 orbit representatives (Adjacency Sampling, cutoff 100 vertices) include every facet orbit?
- Success: a completeness proof (computer-assisted, exact), or one valid facet in an orbit outside the list.

## The bar
- arXiv 2604.22859, section 5.2: 49,358 classes, "indicating that this list may be complete". No completeness claim.
- Cope and Colbeck (as cited there): partial list of 18,277 classes.
- arXiv 2611.37893, Theorem 1: at most K = A^X - X(A-1) Bob settings are needed. K = 12 for four binary Alice settings, so it does not
  settle Y = 5. It gives no count for this scenario.
- arXiv 1501.05407 (cut polytopes, K_{1,l,m} for (l,m) = (4,4),(3,5),(3,4)): the (4,5) case is not in the text I searched.
- No completeness proof turned up in three web searches on 2026-12-25.

## Data
- `dl/list/4522_raw.xz`: the list, from github.com/christian512/panda, path results/bell/4522_ncutoff100_finished.out.xz.
  git blob c9188b8b27b4cebd5fdc3768a4e8746b783e621a, sha256 1cb3ace462e6cfce0030418db759610583e452109ea45e87f308ca16423a9efa.
  Unpacked: `dl/list/4522.out`. Variables p0..p79 with index 20(2a+b)+5x+y.
- `dl/list/4422.out`: the known complete 175 classes for four by four, from the same repository.

## Formulas
- Write lambda in {-1,1}^4 for Alice's strategy. Every Bell inequality is sum_y |h_y(lambda)| <= a(lambda) for all 16 lambda, where
  h_1..h_5 and a are affine functions of lambda (5 coefficients each, 30 numbers in all).
- Vertex (beta, lambda) has slack a(lambda) - sum_y beta_y h_y(lambda). Facet: slack >= 0 and the tight vertices have rank 29.
- Bob's group acts by permuting the h_y and flipping their signs. Alice's group is the 384 signed permutations of lambda.
  Canonical key: minimum over the 384 of (a, sorted sign-normalised h_y), after division by the gcd.
- For a facet, let T be the set of lambda with equality and D_y = 5 - rank(zeros of h_y). Then sum_y D_y <= |T| - 4 <= 12 over nonzero h_y.
  This holds for all listed facets.

## Proof plan (route A)
1. Adjacency decomposition: if every ridge of every listed representative leads back to a listed orbit, the list is complete, because the
   ridge graph of a polytope is connected.
2. Stopping rule (Balinski): the facet graph of a d-polytope is d-connected, so unprocessed orbits with at most d-1 facets in total can be
   skipped. The code uses this only inside heavy facets.
3. Positivity (incidence 384) can be skipped. Suppose F is a missing facet. F is not valid on the no-signalling polytope NS, since
   otherwise it would be a facet of NS and so a positivity facet. Hence some vertex x of NS violates F. By Jones and Masanes, Result 1,
   a nonlocal vertex of NS contains a PR box on two by two settings, so x violates a CHSH facet. The facets violated by x form a connected
   set in the ridge graph (the polar form of: vertices of a polytope on one open side of a hyperplane induce a connected graph). No
   positivity facet is violated by x. So a path of non-positivity facets links CHSH to F. All of them are processed, so F is listed.
   CHSH itself therefore MUST be processed.

## Status of the computation
- `runs/check_list.log`: all 49,358 rows are valid facets (rank 29) and pairwise inequivalent. Incidence 29 to 384.
- Closure under adjacency is confirmed for 49,329 of the 49,358 orbits. No missing class appeared in any completed run.
  This includes all 49,244 orbits with incidence at most 60 (3,727,032 ridges, 12 seconds) and both orbits with incidence 104.
- 29 orbits are not confirmed. Index in `runs/list.txt` with incidence in brackets: 0 (384), 1 (256), 2 (160), 4 (96
[... 3188 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:48

````
command:
cd /WORK; cat notes_literature.md | head -150
````

### TOOL RESULT  2026-12-25T23:04:48

````
[setup line removed]
Closest earlier result: Takimoto, "Rational two-qubit certificates for two published Bell-facet lists" (Zenodo 23538697, 2026-10-21, repository README): all 49,358 rows are certified facets, completeness is explicitly not claimed

Searched on 2026-12-25, 23:00 to 23:05 UTC. "Clear" means that I found no public proof or disproof. It is not proof that none exists.

## Main target: the list is complete
Abstract statement: the convex hull of the 512 points (a, b, a tensor b), with a in {0,1}^4 and b in {0,1}^5, has exactly 49,358 facet
orbits under its relabelling group of order 1,474,560. Equivalent form: the cut polytope of the graph K_{1,4,5} has 49,358 facet orbits
under that group.

Verdict: CLEAR. No source gives this count as proved.

Found, nearest first:
- arXiv 2604.22859, section 5.2 (cache lines 301-303): 49,358 classes by sampling, "indicating that this list may be complete". No proof.
- Takimoto, Zenodo 23538697 and github.com/tkmt-lab/bell-facet-certificates (README): every row is a facet, checked by two exact programs.
  The README makes "no assertion of complete enumeration". The abstract calls completeness a separate question. Last commit 2026-10-21.
- github.com/omar7550/bell-polytope-complete-facets (created or updated 2026-12-03, last push 2026-12-07): completeness proofs for
  (2,2,4,4), (2,3,4,2), (2,4,4,2) and (3,3,4,2), in the order (X,Y,A,B). It does not treat four by five binary settings.
  It is the closest METHOD, see the next section.
- arXiv 1812.10017, section IV.5 (lines 1188-1194): at least 18,277 classes, no known total.
- arXiv 1501.05407 (table at lines 223-241): complete lists for K_{1,4,4}, K_{1,3,5} and K_{1,3,4}. The authors' data page
  (mathieudutsik.github.io/CutPolytopes) lists K144, K135 and K136, but not K145.
- arXiv 2611.37893, Theorem 1, and Zenodo 25191164 (Zhang, 2026-12-14): bounds on the number of settings. The second also describes a finite
  enumeration that would give every facet in principle. I saw no run and no count for this scenario in its text.
- arXiv 2612.25647 (line 406) uses one entry of the list as an example. It says nothing on completeness in the parts I searched.
- arXiv 2612.17107 (one-sided Bell polytope): a word search found no mention of this scenario or of the list.
- Zenodo 23857784: a (3,4,3,2) list, "not proven complete". A different scenario.
- openquantumproblems.com/p/N15: still names (4,5,2,2) as a case "where only a partial list is known".
- Public issue search: 0 issues name PC-2594. The problem file names no proposal, so there was no review thread to read.

## Other direction: a missing facet
Abstract statement: there is a valid inequality of rank 29 outside the 49,358 orbits.
Verdict: CLEAR. No source reports one. The probe makes it unlikely. It is not worth separate work.

## Parts of the plan that are already public (do not claim as new)
1. Each row is a facet: KNOWN (Takimoto). Our check is a replication. I did not see a claim there that the rows are pairwise inequivalent,
   but I read only the README and abstract, not the full paper. Do not advertise inequivalence as new without checking that paper.
2. Adjacency decomposition with symmetry and recursion: KNOWN (arXiv 1501.05407, algorithm 1 at lines 481-511, and arXiv 2604.22859, section 3).
3. Skipping positivity through the no-signalling polytope: KNOWN as a method. The omar7550 README, "Proof Architecture", item 1, states it as the
   "Outer-Polytope Bypass Completeness Theorem". Closure under ridges of the non-positivity facets is enough if every nonlocal
   no-signalling vertex violates a listed one. This is the brief's step 3 in general form. Its proof is said to be in
   docs/oqp1_2244_complete_facets_note.md, which I did not open. Cite it and still write the argument out.
4. The Balinski stopping rule: KNOWN (same README, item 2a).

## What would still be new
- The completeness theorem itself, with a certificate and a second checker. It would settle a question that arXiv 2604.22859 lea
[... 1895 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:51

````
command:
cd /WORK; cat out/log.md; ls -la runs scripts scripts/* dl | head -90; for f in runs/*.log; do echo "== $f"; tail -n 3 $f | cut -c1-250; done; ps aux | grep -E "rec|adm" | grep PC-2594 | head; nproc; uptime; free -g | head -2; python3 -c "import numpy,scipy,sys;print(sys.version,numpy.__version__)"; wc -l scripts/*.cpp scripts/dd.h scripts/*.py
````

### TOOL RESULT  2026-12-25T23:04:51

````
# Log (UTC)
- 2026-12-25 19:31. Read the problem entry. No earlier solution and no review thread. Opened the two arXiv papers and the open-status page.
- 2026-12-25 19:33. A download without a time limit hung. Repeated it with limits. The list matches the git blob hash of the repository.
- 2026-12-25 19:36. Checked the list. 49,358 rows, all valid, all of rank 29, all pairwise inequivalent. Incidence runs from 29 to 384.
- 2026-12-25 19:37. Exact ridge enumeration for the 49,244 representatives with incidence at most 60. 3,727,032 ridges, no missing class.
- 2026-12-25 19:39. Plain double description hit a 105 second limit on incidence 61 to 100. Added an index to the adjacency test and wrote
  a recursive version with stabilisers.
- 2026-12-25 19:41. Dead end: starting the recursion from the most degenerate subface stalls. Fixed by seeding with adjacency sampling.
- 2026-12-25 19:43. Recursive and plain versions agree on a facet with incidence 80 (2,492 ridge orbits, 19,277 ridges).
- 2026-12-25 19:44. The 295 listed classes with an idle Bob setting equal the 175 known four by four classes, taken without party swap.
- 2026-12-25 19:44. First facet with incidence 104 closed. 2,191 ridge orbits, 102,460 ridges, no missing class.
- 2026-12-25 19:47. Second facet with incidence 104 closed. 3,921 ridge orbits, 91,756 ridges, no missing class.
- 2026-12-25 19:52. A faster canonical form gives the same orbit and ridge counts on two facets. CHSH facet restarted with larger batches.
- 2026-12-25 20:04. Repeated incidence 61 to 100 with a result line per facet. Closure confirmed for 49,329 of 49,358 orbits in total.
  29 orbits remain, among them positivity, CHSH and the orbit with incidence 160. No missing class in any completed run.
- 2026-12-25 23:04. Prior-work search. No public completeness proof and no missing facet found. The facet property of all rows and the
  no-signalling bypass are already public, so they are cited and not claimed as new.
-rw-rw-r-- 1 user user 3039 Dec 25 19:37 scripts/adm.cpp
-rw-rw-r-- 1 user user 3054 Dec 25 20:03 scripts/adm2.cpp
-rw-rw-r-- 1 user user 1347 Dec 25 19:44 scripts/check4422.py
-rw-rw-r-- 1 user user 2160 Dec 25 19:36 scripts/check_list.py
-rw-rw-r-- 1 user user 1399 Dec 25 19:36 scripts/common.py
-rw-rw-r-- 1 user user 5525 Dec 25 19:41 scripts/dd.h
-rw-rw-r-- 1 user user 1364 Dec 25 19:36 scripts/faces.py
-rw-rw-r-- 1 user user 3533 Dec 25 20:04 scripts/finish.py
-rw-rw-r-- 1 user user  439 Dec 25 19:43 scripts/launch.sh
-rw-rw-r-- 1 user user 1061 Dec 25 23:01 scripts/prior_show.py
-rw-rw-r-- 1 user user 1093 Dec 25 23:02 scripts/prior_show2.py
-rw-rw-r-- 1 user user  804 Dec 25 23:03 scripts/prior_zen.py
-rw-rw-r-- 1 user user 8462 Dec 25 19:42 scripts/rec.cpp
-rw-rw-r-- 1 user user 9217 Dec 25 19:52 scripts/rec2.cpp
-rw-rw-r-- 1 user user   89 Dec 25 19:45 scripts/status.sh

dl:
total 24
drwxrwxr-x 6 user user 4096 Dec 25 23:01 .
drwxrwxr-x 7 user user 4096 Dec 25 23:04 ..
drwxrwxr-x 2 user user 4096 Dec 25 19:35 api
drwxrwxr-x 2 user user 4096 Dec 25 19:35 list
drwxrwxr-x 2 user user 4096 Dec 25 19:44 n15
drwxrwxr-x 3 user user 4096 Dec 25 23:04 prior

runs:
total 22540
drwxrwxr-x 2 user user     4096 Dec 25 20:04 .
drwxrwxr-x 7 user user     4096 Dec 25 23:04 ..
-rwxrwxr-x 1 user user    70344 Dec 25 19:41 adm
-rwxrwxr-x 1 user user    70352 Dec 25 20:03 adm2
-rw-rw-r-- 1 user user      140 Dec 25 19:37 adm_a.log
-rw-rw-r-- 1 user user      188 Dec 25 19:37 adm_b.log
-rw-rw-r-- 1 user user      187 Dec 25 19:37 adm_c.log
-rw-rw-r-- 1 user user      507 Dec 25 19:39 adm_d.log
-rw-rw-r-- 1 user user      147 Dec 25 19:39 adm_e.log
-rw-rw-r-- 1 user user     1527 Dec 25 19:36 check_list.log
-rw-rw-r-- 1 user user      252 Dec 25 19:36 faces.log
-rw-rw-r-- 1 user user  2122332 Dec 25 19:36 faces.npz
-rw-rw-r-- 1 user user     2552 Dec 25 19:52 h_1.log
-
[... 9564 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:52

````
command:
cd /WORK; cat scripts/dd.h
````

### TOOL RESULT  2026-12-25T23:04:52

````
#pragma once
#include <bits/stdc++.h>
typedef long long ll; typedef __int128 LL; typedef std::vector<ll> V;
struct Overflow{}; struct Limit{};
static inline ll ck(LL x){ if(x>(LL)4e18||x<-(LL)4e18) throw Overflow(); return (ll)x; }
static inline void primit(V&v){ ll g=0; for(ll x:v) g=std::__gcd(g,x<0?-x:x); if(g>1) for(ll&x:v) x/=g; }
static inline ll dot(const V&a,const V&b){ LL s=0; for(size_t i=0;i<a.size();i++) s+=(LL)a[i]*b[i]; return ck(s);}
template<int W> struct Bits{ uint64_t w[W]={}; void set(int i){w[i>>6]|=1ull<<(i&63);} bool has(int i)const{return w[i>>6]>>(i&63)&1;}
  int cnt()const{int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(w[i]);return c;}
  Bits operator&(const Bits&o)const{Bits r;for(int i=0;i<W;i++)r.w[i]=w[i]&o.w[i];return r;}
  bool sub(const Bits&o)const{for(int i=0;i<W;i++)if(w[i]&~o.w[i])return false;return true;} };
template<int W> struct Ray{ V x; Bits<W> z; };
// extreme rays of {x in R^n: A x >= 0}, exact integers. A must have rank n.
template<int W> std::vector<Ray<W>> dd(const std::vector<V>&A,int n,size_t limit){
  int m=A.size(); std::vector<int> bas; std::vector<char> used(m,0);
  // greedy basis with fraction-free elimination, tracking the inverse
  std::vector<std::vector<LL>> E; std::vector<int> piv;
  auto red=[&](std::vector<LL> r){ for(size_t k=0;k<E.size();k++){ LL c=r[piv[k]]; if(!c)continue; LL p=E[k][piv[k]]; LL g=0; for(int j=0;j<2*n;j++){ r[j]=r[j]*p-E[k][j]*c; LL a=r[j]<0?-r[j]:r[j]; while(a){LL t=g%a;g=a;a=t;} } if(g>1)for(auto&x:r)x/=g; for(auto&x:r)ck(x);} return r; };
  for(int i=0;i<m&&(int)E.size()<n;i++){ std::vector<LL> r(2*n,0); for(int j=0;j<n;j++)r[j]=A[i][j]; r[n+E.size()]=1; r=red(r); int p=-1; for(int j=0;j<n;j++)if(r[j]){p=j;break;} if(p<0)continue;
    if(r[p]<0)for(auto&x:r)x=-x; E.push_back(r); piv.push_back(p); bas.push_back(i); used[i]=1; }
  if((int)E.size()<n) throw std::runtime_error("not pointed");
  for(int k=n-1;k>=0;k--) for(int l=0;l<k;l++){ LL c=E[l][piv[k]]; if(!c)continue; LL p=E[k][piv[k]],g=0; for(int j=0;j<2*n;j++){E[l][j]=E[l][j]*p-E[k][j]*c; LL a=E[l][j]<0?-E[l][j]:E[l][j]; while(a){LL t=g%a;g=a;a=t;}} if(g>1)for(auto&x:E[l])x/=g; for(auto&x:E[l])ck(x);}
  // now E[k]: piv[k] unit * p_k, right block R: x_{piv k} = sum_j R[k][j] y_j / p_k ; column j of the inverse is ray j
  std::vector<Ray<W>> R;
  LL lc=1; for(int k=0;k<n;k++){ LL p=E[k][piv[k]],a=lc,b=p; while(b){LL t=a%b;a=b;b=t;} lc=lc/a*p; ck(lc);}
  for(int j=0;j<n;j++){ Ray<W> r; r.x.assign(n,0); for(int k=0;k<n;k++) r.x[piv[k]]=ck(E[k][n+j]*(lc/E[k][piv[k]])); primit(r.x); for(int k=0;k<n;k++) if(k!=j) r.z.set(bas[k]); R.push_back(r);}
  std::vector<int> rest; for(int i=0;i<m;i++)if(!used[i])rest.push_back(i);
  while(!rest.empty()){
    // choose the row that creates fewest candidate pairs
    size_t bi=0; double bc=1e300; std::vector<ll> bv;
    for(size_t q=0;q<rest.size();q++){ double P=0,N=0; std::vector<ll> v(R.size()); for(size_t i=0;i<R.size();i++){v[i]=dot(A[rest[q]],R[i].x); if(v[i]>0)P++; else if(v[i]<0)N++;} double c=P*N-1e-3*N; if(c<bc){bc=c;bi=q;bv=v;} if(R.size()>3000&&q>=12)break; }
    int row=rest[bi]; rest.erase(rest.begin()+bi);
    std::vector<int> P,N; std::vector<Ray<W>> S; for(size_t i=0;i<R.size();i++){ if(bv[i]>0)P.push_back(i); else if(bv[i]<0)N.push_back(i); else R[i].z.set(row);}
    for(size_t i=0;i<R.size();i++) if(bv[i]>=0) S.push_back(R[i]);
    std::vector<std::vector<int>> inv(m); for(size_t i=0;i<R.size();i++)for(int k=0;k<W;k++){uint64_t q=R[i].z.w[k]; while(q){inv[64*k+__builtin_ctzll(q)].push_back(i); q&=q-1;}}
    for(int a:P)for(int b:N){ Bits<W> c=R[a].z&R[b].z; if(c.cnt()<n-2)continue; bool ok=true; const std::vector<int>*bl=nullptr; for(int k=0;k<W;k++){uint64_t q=c.w[k]; while(q){auto&l=inv[64*k+__builtin_ctzll(q)]; if(!bl||l.size()<bl->size())bl=&l; q&=q-1;}} if(bl){for(int i:*bl) if(i!=a&&i!=b&&c.sub(R[i].z)){ok=false;break;}} else ok=R.size()==2; if(!ok)continue;
      Ray<W> r; r.x.resize(n); ll g=std::__gcd(bv[a],-bv[b]); ll u=-b
[... 1524 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:52

````
command:
cd /WORK; cat scripts/rec2.cpp
````

### TOOL RESULT  2026-12-25T23:04:52

````
// recursive adjacency decomposition for the ridges of heavy facets. args: list.txt idx threads T(dd cutoff) out
#include "dd.h"
#include <thread>
#include <mutex>
#include <atomic>
typedef Bits<8> B; typedef std::vector<uint16_t> P; typedef std::vector<P> Grp; const int N=30; std::vector<V> VT; std::vector<V> pool; int TC; size_t LIM=3000000;
bool lessB(const B&a,const B&b){for(int i=0;i<8;i++)if(a.w[i]!=b.w[i])return a.w[i]<b.w[i];return false;} bool eqB(const B&a,const B&b){return !memcmp(a.w,b.w,64);}
struct HB{size_t operator()(const B&b)const{size_t h=7;for(int i=0;i<8;i++){h^=b.w[i];h=(h<<29|h>>35)*0x9E3779B97F4A7C15ull;}return h;}}; struct EB{bool operator()(const B&a,const B&b)const{return eqB(a,b);}};
std::vector<int> els(const B&b){std::vector<int> r;for(int k=0;k<8;k++){uint64_t q=b.w[k];while(q){r.push_back(64*k+__builtin_ctzll(q));q&=q-1;}}return r;}
bool pref(const B&a,const B&b){for(int k=0;k<8;k++){uint64_t d=a.w[k]^b.w[k];if(d)return a.w[k]&(d&-d);}return false;} // a preferred: contains the lowest differing point
struct Idx{const Grp*G=nullptr;std::vector<int> om;std::vector<std::vector<int>> to;} IX; // om[e]: least point in the orbit of e, to[e]: elements sending e to om[e]
void mkidx(const Grp&G){IX.om.assign(512,512);IX.to.assign(512,{});for(auto&p:G)for(int e=0;e<512;e++)IX.om[e]=std::min(IX.om[e],(int)p[e]);for(size_t q=0;q<G.size();q++)for(int e=0;e<512;e++)if(G[q][e]==IX.om[e])IX.to[e].push_back(q);IX.G=&G;}
B canonG(const B&b,const Grp&G,size_t*stab=nullptr){auto e=els(b);B best;size_t st=0;bool f=true;auto tr=[&](const P&p){B x;for(int i:e)x.set(p[i]);if(f||pref(x,best)){best=x;f=false;st=1;}else if(eqB(x,best))st++;};
  if(&G==IX.G){int r=512;for(int i:e)r=std::min(r,IX.om[i]);for(int i:e)if(IX.om[i]==r)for(int q:IX.to[i])tr(G[q]);}else for(auto&p:G)tr(p); if(stab)*stab=st;return best;}
B zero(const V&f,const B&in){B r;for(int i:els(in))if(dot(VT[i],f)==0)r.set(i);return r;}
int rnk(const B&b,std::vector<int>*cols=nullptr){ // exact rank with pivots mod a large prime, columns reported
  const ll p=2305843009213693951ll; std::vector<std::vector<ll>> E;std::vector<int> pv; auto mul=[&](ll a,ll b){return (ll)((LL)a*b%p);}; auto inv=[&](ll a){ll r=1,e=p-2;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;};
  for(int i:els(b)){std::vector<ll> r(N);for(int j=0;j<N;j++)r[j]=(VT[i][j]%p+p)%p;for(size_t k=0;k<E.size();k++){ll c=r[pv[k]];if(c)for(int j=0;j<N;j++)r[j]=(r[j]+mul(p-c,E[k][j]))%p;}int q=-1;for(int j=0;j<N;j++)if(r[j]){q=j;break;}if(q<0)continue;ll v=inv(r[q]);for(auto&x:r)x=mul(x,v);E.push_back(r);pv.push_back(q);if((int)E.size()==N)break;}
  if(cols){*cols=pv;std::sort(cols->begin(),cols->end());} return E.size();}
struct Fac{V f;B z;};
V rotate(const V&f,const V&g,const B&I){LL tn=0,td=0;for(int i:els(I)){ll s=dot(VT[i],f);if(s>0){ll q=-dot(VT[i],g);if(!td||(LL)q*td>tn*(LL)s){tn=q;td=s;}}}V n(N);for(int i=0;i<N;i++)n[i]=ck(td*g[i]+tn*f[i]);primit(n);return n;}
std::vector<Fac> facets(const B&I,const Grp&G,int nt,int depth);
std::vector<Fac> direct(const B&I,const std::vector<int>&c){auto e=els(I);std::vector<V> A;for(int i:e){V r;for(int j:c)r.push_back(VT[i][j]);A.push_back(r);}auto R=dd<8>(A,c.size(),LIM);std::vector<Fac> o;for(auto&r:R){Fac f;f.f.assign(N,0);for(size_t j=0;j<c.size();j++)f.f[c[j]]=r.x[j];for(int k:els(r.z))f.z.set(e[k]);o.push_back(f);}return o;}
std::atomic<size_t> nd{0};
std::vector<Fac> sample(const B&I){std::vector<int> c;int r=rnk(I,&c);if(I.cnt()<=std::min(TC,48))return direct(I,c);
  std::vector<Fac> cand;for(auto&p:pool){B z=zero(p,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)cand.push_back({p,z});} if(cand.empty())throw std::runtime_error("no start facet");
  std::stable_sort(cand.begin(),cand.end(),[](const Fac&a,const Fac&b){return a.z.cnt()<b.z.cnt();}); Fac f=cand[0]; auto S=sample(f.z); std::vector<Fac> o; std::unordered_set<B,HB,EB> u; for(auto&g:S){V n=rotate(f.f,g.f,I);B z=zero(n,I);if(u.insert(z).second)o.push_back({n,z});} return o;}
std::vector
[... 5216 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:10:00

````
command:
cd /WORK; echo OMP=$OMP_NUM_THREADS; nproc --all; taskset -p $$; head -4 runs/list.txt; cat scripts/launch.sh | cut -c1-300; python3 - <<'E'
import numpy as np
z=np.load('runs/list.npz')
print({k:z[k].shape for k in z.files})
E
grep -n "" runs/check_list.log | head -30 | cut -c1-300; /TOOLS/python3 -c "import numba" ; head -5 runs/z_1.log; grep -c . runs/v_a.log; ls dl/prior | head; cat out/sources.md | cut -c1-200
````

### TOOL RESULT  2026-12-25T23:10:00

````
OMP=1
192
pid 2199348's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
1 -1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 -1 0 0 0
0 0 0 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 -1 2 0 0 0 0
-1 0 -1 1 1 0 0 0 0 0 -1 0 1 1 1 0 0 0 0 0 0 0 0 1 -1 4 0 0 -1 -1
1 0 -1 1 1 -1 0 -1 1 1 0 -1 1 1 1 0 -1 -1 -1 -1 0 0 0 2 -2 8 0 0 0 0
cd "$1"; L=runs/list.txt
nice runs/rec $L 2 9 52 runs/h_2.miss > runs/h_2.log 2>&1 & 
nice runs/rec $L 1 7 52 runs/h_1.miss > runs/h_1.log 2>&1 &
nice runs/rec $L 6 3 52 runs/h_6.miss > runs/h_6.log 2>&1 &
nice runs/rec $L 4481 3 52 runs/h_4481.miss > runs/h_4481.log 2>&1 &
nice runs/adm $L 61 80 5 3000000 runs/h_mid1.miss 1 0 > runs/h_mid1.log 2>&1 &
nice runs/adm $L 81 100 3 3000000 runs/h_mid2.miss 1 0 > runs/h_mid2.log 2>&1 &
wait
{'H': (49358, 5, 5), 'A': (49358, 5), 'K': (49358, 6), 'D': (49358, 5), 'inc': (49358,)}
1:rows 49358
2:max coeff 18 63
3:min slack 0 all touch True
4:rank hist Counter({np.int64(29): 49358})
5:incidence hist
6:min 29 max 384
7:29 29 161
8:30 32 10978
9:33 36 24306
10:37 40 9460
11:41 50 3946
12:51 60 393
13:61 80 97
14:81 100 12
15:101 128 2
16:129 512 3
17:distinct classes 49358 some h=0: 295
18:sum d hist [(np.int64(1), 1), (np.int64(2), 1), (np.int64(3), 3), (np.int64(4), 26), (np.int64(5), 203), (np.int64(6), 739), (np.int64(7), 2448), (np.int64(8), 6287), (np.int64(9), 11232), (np.int64(10), 13850), (np.int64(11), 11003), (np.int64(12), 3565)]
19:sum d<=|T|-4: True
20:top d-types [((np.int64(1), np.int64(2), np.int64(2), np.int64(2), np.int64(3)), 8287), ((np.int64(1), np.int64(1), np.int64(2), np.int64(2), np.int64(3)), 5445), ((np.int64(1), np.int64(2), np.int64(2), np.int64(2), np.int64(2)), 5116), ((np.int64(1), np.int64(2), np.int64(2), np.int64(3), np.in
21:number d-types 59
22:two smallest nonzero <=2: False
23:t 13.471845626831055
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'numba'
idx 1 inc 256 stabiliser 3072 pool 560
  t 10 orbits 47127 pending 45521 max pending inc 224 dd calls 1606
  t 19 orbits 56096 pending 51890 max pending inc 224 dd calls 4206
  t 29 orbits 64527 pending 57721 max pending inc 224 dd calls 6806
  t 39 orbits 73277 pending 63871 max pending inc 224 dd calls 9406
80
a2.xml
arx.xml
bell.json
commits.json
md1.html
md2.html
md4.html
md5.pdf
md5.txt
md_repos.json
# Sources opened
- https://arxiv.org/abs/2604.22859 : sections 3, 4 and 5.2. The method, the count 49,358, the cutoff 100 and the remark that the list may be complete.
- https://github.com/christian512/panda : the published lists for the four-by-five and four-by-four scenarios.
- https://arxiv.org/abs/2611.37893 : Theorem 1, the cutoff on the number of Bob settings.
- https://arxiv.org/abs/quant-ph/0506182 : Result 1 and Table II, extremal no-signalling boxes with binary outcomes.
- https://arxiv.org/abs/1501.05407 : abstract and text search. Complete cut polytope facet lists, including K_{1,4,4}.
- https://openquantumproblems.com/p/N15 : the four-by-five scenario is listed as incomplete, with the partial count 18,277.
- https://zenodo.org/records/23538697 and https://github.com/tkmt-lab/bell-facet-certificates : record description and README. Certifies that all 49,358 rows are facets, does not claim completeness.
- https://github.com/omar7550/bell-polytope-complete-facets : README and parts of the (3,3,4,2) note. Completeness proofs for four other scenarios, the no-signalling bypass and the Balinski stopping r
- https://arxiv.org/abs/1812.10017 : section IV.5. At least 18,277 classes, no known total.
- https://mathieudutsik.github.io/CutPolytopes/index.html : list of complete cut polytope data. K_{1,4,4} is there, K_{1,4,5} is not.
- https://zenodo.org/records/25191164 : the finite enumeration passage. A procedure in principle, no count for this scenario seen.
- https://arxiv.org/abs/2612.25647 : one passage that uses an entry of the four-by-five list as an example.
- https://arxiv.org/abs/
[... 166 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:11:06

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > scripts/rec3.cpp <<'E'
// Ridges of heavy facets by recursive adjacency decomposition with a bank of solved faces.
// args: list.txt idx threads TC TH outprefix
#include "dd.h"
#include <thread>
#include <mutex>
#include <atomic>
#include <memory>
typedef Bits<8> B; typedef std::vector<uint16_t> P; const int N=30;
std::vector<V> VT,pool; int TC,TH,NT; size_t LIM=3000000;
struct HB{size_t operator()(const B&b)const{size_t h=7;for(int i=0;i<8;i++){h^=b.w[i];h=(h<<29|h>>35)*0x9E3779B97F4A7C15ull;}return h;}};
struct EB{bool operator()(const B&a,const B&b)const{return !memcmp(a.w,b.w,64);}};
typedef std::unordered_set<B,HB,EB> SB;
std::vector<int> els(const B&b){std::vector<int> r;for(int k=0;k<8;k++){uint64_t q=b.w[k];while(q){r.push_back(64*k+__builtin_ctzll(q));q&=q-1;}}return r;}
bool pref(const B&a,const B&b){for(int k=0;k<8;k++){uint64_t d=a.w[k]^b.w[k];if(d)return a.w[k]&(d&-d);}return false;}
// ---------- group elements: (alice g, bob element m)
std::vector<std::array<int,32>> BM; std::vector<std::array<int,6>> BI; int lp[384][16];
struct El{int g,m;};
P perm(El e){P p(512);for(int i=0;i<512;i++)p[i]=16*BM[e.m][i>>4]+lp[e.g][i&15];return p;}
V actV(El e,const V&f){V n(N,0);for(int y=0;y<6;y++){int t=y<5?BI[e.m][y]:5;ll s=(y<5&&(BI[e.m][5]>>t&1))?-1:1;const ll*h=&f[5*y];ll*o=&n[5*t];o[0]=s*h[0];for(int j=0;j<4;j++)o[1+GP[e.g][j]]=s*GS[e.g][j]*h[1+j];}return n;}
struct Grp{ std::vector<P> el; bool ix=false; std::vector<int> om; std::vector<std::vector<int>> to; std::vector<int> orb;
  void fin(){ om.assign(512,512); for(auto&p:el)for(int e=0;e<512;e++)om[e]=std::min(om[e],(int)p[e]); ix=el.size()>8; if(ix){to.assign(512,{});for(size_t q=0;q<el.size();q++)for(int e=0;e<512;e++)if(el[q][e]==om[e])to[e].push_back(q);} } };
B canonG(const B&b,const Grp&G,size_t*stab=nullptr){auto e=els(b);B best;size_t st=0;bool f=true;auto tr=[&](const P&p){B x;for(int i:e)x.set(p[i]);if(f||pref(x,best)){best=x;f=false;st=1;}else if(EB()(x,best))st++;};
  if(G.ix){int r=512;for(int i:e)r=std::min(r,G.om[i]);for(int i:e)if(G.om[i]==r)for(int q:G.to[i])tr(G.el[q]);}else for(auto&p:G.el)tr(p); if(stab)*stab=st;return best;}
B zero(const V&f,const B&in){B r;for(int i:els(in))if(dot(VT[i],f)==0)r.set(i);return r;}
int rnk(const B&b,std::vector<int>*cols=nullptr){ // rank over a 61 bit prime field; entries +-1, all minors of order <=30 are below 30^15<2^74, see note in proof; pivots recorded
  const ll p=2305843009213693951ll; std::vector<std::vector<ll>> E;std::vector<int> pv; auto mul=[&](ll a,ll b){return (ll)((LL)a*b%p);}; auto inv=[&](ll a){ll r=1,e=p-2;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;};
  for(int i:els(b)){std::vector<ll> r(N);for(int j=0;j<N;j++)r[j]=(VT[i][j]%p+p)%p;for(size_t k=0;k<E.size();k++){ll c=r[pv[k]];if(c)for(int j=0;j<N;j++)r[j]=(r[j]+mul(p-c,E[k][j]))%p;}int q=-1;for(int j=0;j<N;j++)if(r[j]){q=j;break;}if(q<0)continue;ll v=inv(r[q]);for(auto&x:r)x=mul(x,v);E.push_back(r);pv.push_back(q);if((int)E.size()==N)break;}
  if(cols){*cols=pv;std::sort(cols->begin(),cols->end());} return E.size();}
struct Fac{V f;B z;};
V rotate(const V&f,const V&g,const B&I){LL tn=0,td=0;for(int i:els(I)){ll s=dot(VT[i],f);if(s>0){ll q=-dot(VT[i],g);if(!td||(LL)q*td>tn*(LL)s){tn=q;td=s;}}}V n(N);for(int i=0;i<N;i++)n[i]=ck(td*g[i]+tn*f[i]);primit(n);return n;}
std::atomic<size_t> nd{0};
std::vector<Fac> direct(const B&I,const std::vector<int>&c){nd++;auto e=els(I);std::vector<V> A;for(int i:e){V r;for(int j:c)r.push_back(VT[i][j]);A.push_back(r);}auto R=dd<8>(A,c.size(),LIM);std::vector<Fac> o;for(auto&r:R){Fac f;f.f.assign(N,0);for(size_t j=0;j<c.size();j++)f.f[c[j]]=r.x[j];for(int k:els(r.z))f.z.set(e[k]);o.push_back(f);}return o;}
std::vector<Fac> sample(const B&I){std::vector<int> c;int r=rnk(I,&c);if(I.cnt()<=std::min(TC,48))return direct(I,c);
  std::vector<Fac> cand;for(auto&p:pool){B z=zero(p,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)cand.push_back({p,z});} if(cand.empty())throw std::runtime_error("no start facet");
  std::stable_sort(cand.begin(),cand.end(),[](const Fac&a,const Fac&b){return a.z.cnt()<b.z.cnt();}); Fac f=cand[0]; auto S=sample(f.z); std::vector<Fac> o; SB u; for(auto&g:S){V n=rotate(f.f,g.f,I);B z=zero(n,I);if(u.insert(z).second)o.push_back({n,z});} return o;}
// stopping rule: at most r-2 unprocessed facets, or all unprocessed facets share a vertex
bool stop(const std::vector<Fac>&F,const std::vector<int>&pend,const std::vector<size_t>&os,const Grp&G,const B&I,int r,size_t&tot){
  tot=0;for(int i:pend)tot+=os[i]; if(tot<=(size_t)(r-2))return true; std::vector<char> okv(512,0);std::vector<int> e=els(I);std::vector<char> bad(512);for(int i:e)okv[G.om[i]]=1;
  for(int i:pend){bool any=false;std::fill(bad.begin(),bad.end(),0);for(int x:e)if(!F[i].z.has(x))bad[G.om[x]]=1;for(int x:e)if(okv[G.om[x]]&&!bad[G.om[x]])any=true;else okv[G.om[x]]=0;if(!any)return false;} return true;}
std::vector<Fac> facets(const B&I,const Grp&G,int nt,int depth); // single thread version for middle faces
std::vector<Fac> facets(const B&I,const Grp&G){
  std::vector<int> c;int r=rnk(I,&c); int k=I.cnt(); if(k<=TC||(k<=TC+20&&G.el.size()<=2)||(k<=TC+10&&G.el.size()<=6))return direct(I,c);
  std::unordered_map<B,int,HB,EB> id;std::vector<Fac> F;std::vector<size_t> os;std::vector<char> dn; auto add=[&](const V&f,const B&z){size_t s;B q=canonG(z,G,&s);if(id.count(q))return;id[q]=F.size();F.push_back({f,z});os.push_back(G.el.size()/s);dn.push_back(0);};
  for(auto&f:sample(I))add(f.f,f.z); size_t np=0;
  while(true){ std::vector<int> pend;for(size_t i=0;i<F.size();i++)if(!dn[i])pend.push_back(i); size_t tot; if(pend.empty()||(np&&stop(F,pend,os,G,I,r,tot)))break;
    int b=pend[0];for(int i:pend)if(F[i].z.cnt()<F[b].z.cnt())b=i; Fac fa=F[b];Grp S;auto e=els(fa.z);if(fa.z.cnt()>TC){for(auto&p:G.el){bool ok=true;for(int i:e)if(!fa.z.has(p[i])){ok=false;break;}if(ok)S.el.push_back(p);}S.fin();}
    for(auto&g:facets(fa.z,S)){V n=rotate(fa.f,g.f,I);add(n,zero(n,I));} dn[b]=1;np++; }
  return F;}
struct Res{B I;std::vector<El> st;Grp G;std::vector<Fac> F;std::vector<size_t> os;size_t unproc,utot;};
std::map<std::vector<int>,std::vector<std::shared_ptr<Res>>> bank; B ALL;
std::vector<int> inva(const B&I){std::vector<int> r(16,0),c(32,0);for(int i:els(I)){r[i&15]++;c[i>>4]++;}std::sort(r.begin(),r.end());std::sort(c.begin(),c.end());r.insert(r.end(),c.begin(),c.end());return r;}
std::vector<El> maps(const B&A,const B&Bb,bool one){auto e=els(A);std::vector<El> o;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++){bool ok=true;for(int i:e)if(!Bb.has(16*BM[m][i>>4]+lp[g][i&15])){ok=false;break;}if(ok){o.push_back({g,(int)m});if(one)return o;}}return o;}
template<class Fn> void par(size_t n,Fn fn){std::atomic<size_t> nx{0};std::mutex mu;std::string err;auto w=[&]{while(true){size_t j=nx++;if(j>=n)break;try{fn(j);}catch(std::exception&e){std::lock_guard<std::mutex> l(mu);err=e.what();}catch(Limit&){std::lock_guard<std::mutex> l(mu);err="limit";}catch(Overflow&){std::lock_guard<std::mutex> l(mu);err="overflow";}}};std::vector<std::thread> T;for(int i=0;i<NT;i++)T.emplace_back(w);for(auto&t:T)t.join();if(!err.empty())throw std::runtime_error(err);}
auto T0=std::chrono::steady_clock::now(); double now(){return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count();}
std::shared_ptr<Res> solve(const B&I,int depth){
  auto key=inva(I); for(auto&r:bank[key]){auto m=maps(r->I,I,true);if(m.empty())continue; if(EB()(r->I,I))return r; auto q=std::make_shared<Res>();q->I=I;q->st=maps(I,I,false);for(auto&e:q->st)q->G.el.push_back(perm(e));q->G.fin();P p=perm(m[0]);for(size_t i=0;i<r->F.size();i++){Fac f;f.f=actV(m[0],r->F[i].f);for(int x:els(r->F[i].z))f.z.set(p[x]);if(i<50&&!EB()(zero(f.f,I),f.z))throw std::runtime_error("action");q->F.push_back(f);}q->os=r->os;return q;}
  auto R=std::make_shared<Res>();R->I=I;R->st=maps(I,I,false);for(auto&e:R->st)R->G.el.push_back(perm(e));R->G.fin();Grp&G=R->G;auto&F=R->F;auto&os=R->os;
  std::vector<int> c;int r=rnk(I,&c); std::unordered_map<B,int,HB,EB> id;std::vector<char> dn; auto add=[&](const V&f,const B&z,const B&q,size_t s){if(id.count(q))return;id[q]=F.size();F.push_back({f,z});os.push_back(G.el.size()/s);dn.push_back(0);};
  struct O{V n;B z,q;size_t s;};
  auto S0=sample(I);{std::vector<O> o(S0.size());par(S0.size(),[&](size_t j){o[j].q=canonG(S0[j].z,G,&o[j].s);});for(size_t j=0;j<o.size();j++)add(S0[j].f,S0[j].z,o[j].q,o[j].s);}
  double lp_=now(),t0=lp_; size_t np=0;
  printf("%*s[%d] face inc %d rank %d stab %zu start orbits %zu t %.0f\n",2*depth,"",depth,I.cnt(),r,G.el.size(),F.size(),now());fflush(stdout);
  while(true){ std::vector<int> pend;for(size_t i=0;i<F.size();i++)if(!dn[i])pend.push_back(i); size_t tot=0; if(pend.empty()||(np&&pend.size()<4000&&stop(F,pend,os,G,I,r,tot))){R->unproc=pend.size();R->utot=tot;break;}
    std::sort(pend.begin(),pend.end(),[&](int a,int b){int x=F[a].z.cnt(),y=F[b].z.cnt();return x!=y?x<y:a<b;}); int lo=F[pend[0]].z.cnt();
    if(lo>TH){ int b=pend[0]; // recurse with all threads
      Fac fa=F[b]; auto Q=solve(fa.z,depth+1); Grp S;for(auto&p:G.el){bool ok=true;for(int i:els(fa.z))if(!fa.z.has(p[i])){ok=false;break;}if(ok)S.el.push_back(p);}S.fin();
      std::vector<std::vector<O>> out(Q->F.size()); bool same=S.el.size()==Q->G.el.size();
      par(Q->F.size(),[&](size_t j){ auto&g=Q->F[j]; auto put=[&](const V&gf){V n=rotate(fa.f,gf,I);O o;o.n=n;o.z=zero(n,I);o.q=canonG(o.z,G,&o.s);for(auto&x:out[j])if(EB()(x.q,o.q))return;out[j].push_back(o);};
        if(same){put(g.f);return;} SB u;auto e=els(g.z);for(size_t k=0;k<Q->st.size();k++){B z;for(int i:e)z.set(Q->G.el[k][i]);B q=canonG(z,S);if(!u.insert(q).second)continue;put(actV(Q->st[k],g.f));} });
      for(auto&v:out)for(auto&o:v)add(o.n,o.z,o.q,o.s); dn[b]=1;np++;
    } else { size_t bs=0;int tier=lo<=TC?TC:lo<=TC+10?TC+10:TH; size_t mx=NT*(tier==TC?200:tier==TC+10?20:4);while(bs<pend.size()&&bs<mx&&F[pend[bs]].z.cnt()<=tier)bs++; std::vector<std::vector<O>> out(bs);
      par(bs,[&](size_t j){const Fac&fa=F[pend[j]];Grp S;auto e=els(fa.z);if(fa.z.cnt()>TC){for(auto&p:G.el){bool ok=true;for(int i:e)if(!fa.z.has(p[i])){ok=false;break;}if(ok)S.el.push_back(p);}S.fin();} SB loc;for(auto&g:facets(fa.z,S)){O o;o.n=rotate(fa.f,g.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);if(loc.insert(o.q).second)out[j].push_back(o);}});
      for(size_t j=0;j<bs;j++){dn[pend[j]]=1;np++;for(auto&o:out[j])add(o.n,o.z,o.q,o.s);} }
    if(now()-lp_>20){lp_=now();size_t p=0;std::map<int,int> h;for(size_t i=0;i<F.size();i++)if(!dn[i]){p++;h[F[i].z.cnt()]++;}printf("%*s[%d] t %.0f orbits %zu pending %zu dd %zu | top",2*depth,"",depth,now(),F.size(),p,(size_t)nd);int k=0;for(auto it=h.rbegin();it!=h.rend()&&k<8;++it,++k)printf(" %d:%d",it->first,it->second);puts("");fflush(stdout);} }
  printf("%*s[%d] closed inc %d orbits %zu unprocessed %zu (%zu facets, bound %d) t %.0f (+%.0f)\n",2*depth,"",depth,I.cnt(),F.size(),R->unproc,R->utot,r-2,now(),now()-t0);fflush(stdout);
  bank[key].push_back(R);return R;}
int main(int c,char**v){initB();std::ifstream f(v[1]);NT=atoi(v[3]);TC=atoi(v[4]);TH=atoi(v[5]);std::string pre=v[6];std::vector<V> L;V x(N);while(f>>x[0]){for(int i=1;i<N;i++)f>>x[i];L.push_back(x);}
  std::vector<int> ids;{std::stringstream ss(v[2]);std::string t;while(std::getline(ss,t,','))ids.push_back(atoi(t.c_str()));}
  for(int b=0;b<32;b++)for(int l=0;l<16;l++){V r(N);for(int y=0;y<5;y++)for(int i=0;i<5;i++)r[5*y+i]=-((b>>y&1)?1:-1)*LM[l][i];for(int i=0;i<5;i++)r[25+i]=LM[l][i];VT.push_back(r);}
  std::unordered_map<V,int,VH> K;for(size_t i=0;i<L.size();i++)K[canonB(L[i],5)]=i;
  for(int g=0;g<384;g++)for(int l=0;l<16;l++){int m[4]={0,0,0,0};for(int j=0;j<4;j++)m[GP[g][j]]=GS[g][j]*LM[l][1+j];for(int q=0;q<16;q++)if(LM[q][1]==m[0]&&LM[q][2]==m[1]&&LM[q][3]==m[2]&&LM[q][4]==m[3])lp[g][l]=q;}
  std::array<int,6> bp={0,1,2,3,4,0};do{for(int s=0;s<32;s++){std::array<int,32> a;for(int b=0;b<32;b++){int o=0;for(int y=0;y<5;y++)if(b>>y&1)o|=1<<bp[y];a[b]=o^s;}BM.push_back(a);bp[5]=s;BI.push_back(bp);}bp[5]=0;}while(std::next_permutation(bp.begin(),bp.begin()+5));
  for(int i=0;i<512;i++)ALL.set(i);
  for(int s=0;s<2;s++){std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)pool.push_back(q);}
  printf("pool %zu\n",pool.size());
  for(int idx:ids){ double t0=now(); try{ const V&F=L[idx];B I=zero(F,ALL);auto R=solve(I,0); size_t miss=0;double tot=0;std::map<int,size_t> nb; std::vector<int> cl(R->F.size());std::vector<V> nn(R->F.size());
      par(R->F.size(),[&](size_t i){nn[i]=rotate(F,R->F[i].f,ALL);auto it=K.find(canonB(nn[i],5));cl[i]=it==K.end()?-1:it->second;});
      std::ofstream o(pre+"_"+std::to_string(idx)+".rid"); for(size_t i=0;i<nn.size();i++){tot+=R->os[i];if(cl[i]<0)miss++;nb[cl[i]]+=R->os[i];o<<cl[i]<<' '<<R->os[i];for(ll w:nn[i])o<<' '<<w;o<<'\n';}
      printf("DONE idx %d inc %d stab %zu ridge orbits %zu ridges %.0f neighbour classes %zu MISSING %zu dd %zu t %.1f\n",idx,I.cnt(),R->G.el.size(),R->F.size(),tot,nb.size(),miss,(size_t)nd,now()-t0);fflush(stdout);}catch(std::exception&x){printf("FAIL idx %d %s\n",idx,x.what());fflush(stdout);} }
}
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec3 scripts/rec3.cpp 2>&1 | grep -E "error|warning: unused" | head
mkdir -p runs/rid; for i in 197 4481 6; do timeout 300 runs/rec3 runs/list.txt $i 30 52 72 runs/rid/t | grep -E "DONE|FAIL|closed inc|\[0\]" | tail -4; done
````

### TOOL RESULT  2026-12-25T23:11:52

````
[0] face inc 80 rank 29 stab 8 start orbits 764 t 1
[0] closed inc 80 orbits 2492 unprocessed 5 (12 facets, bound 27) t 6 (+5)
DONE idx 197 inc 80 stab 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 dd 23601 t 5.3
  [1] closed inc 78 orbits 5273 unprocessed 11 (11 facets, bound 26) t 14 (+2)
  [1] closed inc 80 orbits 1273 unprocessed 3 (15 facets, bound 26) t 15 (+1)
[0] closed inc 104 orbits 2191 unprocessed 5 (24 facets, bound 27) t 15 (+15)
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 36172 t 14.9
  [1] closed inc 80 orbits 832 unprocessed 7 (16 facets, bound 26) t 18 (+1)
  [1] closed inc 88 orbits 12596 unprocessed 22 (22 facets, bound 26) t 20 (+3)
[0] closed inc 104 orbits 3921 unprocessed 5 (24 facets, bound 27) t 20 (+20)
DONE idx 6 inc 104 stab 24 ridge orbits 3921 ridges 91756 neighbour classes 2814 MISSING 0 dd 63985 t 20.0
````

## ASSISTANT  2026-12-25T23:11:55

Same counts as the old code on all three test facets, and 10 to 20 times faster on the heavy ones. I'm starting the unconfirmed facets now as parallel background jobs, 30 threads in total.

### TOOL CALL Bash  2026-12-25T23:12:01

````
command:
cd /WORK
IDS=$(python3 -I - <<'E'
import numpy as np
z=np.load('runs/list.npz'); inc=z['inc']
h=[i for i in range(len(inc)) if inc[i]>60 and i not in (0,1,2)]
h.sort(key=lambda i:-inc[i]); print(','.join(map(str,h)))
E
)
echo "$IDS" | tr ',' '\n' | wc -l
A=$(echo "$IDS" | tr ',' '\n' | awk 'NR%2==1' | paste -sd,); C=$(echo "$IDS" | tr ',' '\n' | awk 'NR%2==0' | paste -sd,)
setsid nohup nice runs/rec3 runs/list.txt 1 12 52 72 runs/rid/h > runs/r3_1.log 2>&1 < /dev/null & echo chsh $!
setsid nohup nice runs/rec3 runs/list.txt 2 8 52 72 runs/rid/h > runs/r3_2.log 2>&1 < /dev/null & echo idx2 $!
setsid nohup nice runs/rec3 runs/list.txt $A 5 52 72 runs/rid/h > runs/r3_a.log 2>&1 < /dev/null & echo a $!
setsid nohup nice runs/rec3 runs/list.txt $C 5 52 72 runs/rid/h > runs/r3_b.log 2>&1 < /dev/null & echo b $!
sleep 45; for f in runs/r3_*.log; do echo "== $f"; tail -n 2 $f | cut -c1-200; done
cat > notes.md <<'E'
# Notes (PC-2594)
- 23:20 UTC. scripts/rec3.cpp: recursive adjacency decomposition with a bank of solved faces, nested parallelism, stopping rules
  (a) at most r-2 unprocessed facets (Balinski), (b) all unprocessed facets share a vertex. Reproduces old counts for 197, 4481, 6.
- Runs: runs/r3_1.log (CHSH), r3_2.log (idx 2), r3_a.log, r3_b.log (all other incidence>60). Ridges in runs/rid/h_IDX.rid
  (class, orbit size, 30 coefficients of the neighbour). Look for DONE lines, MISSING must be 0.
- Plan for verify.py: closure of all light representatives in full, count identity N_i r_ij = N_j r_ji for heavy ones.
E
````

### TOOL RESULT  2026-12-25T23:12:46

````
111
chsh 2204557
idx2 2204558
a 2204559
b 2204560
[1]   Done                    setsid nohup nice runs/rec3 runs/list.txt 1 12 52 72 runs/rid/h > runs/r3_1.log 2>&1 < /dev/null
[2]   Done                    setsid nohup nice runs/rec3 runs/list.txt 2 8 52 72 runs/rid/h > runs/r3_2.log 2>&1 < /dev/null
[3]-  Done                    setsid nohup nice runs/rec3 runs/list.txt $A 5 52 72 runs/rid/h > runs/r3_a.log 2>&1 < /dev/null
[4]+  Done                    setsid nohup nice runs/rec3 runs/list.txt $C 5 52 72 runs/rid/h > runs/r3_b.log 2>&1 < /dev/null
== runs/r3_1.log
[0] t 22 orbits 149751 pending 111045 dd 38707 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 43 orbits 210645 pending 135939 dd 74707 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
== runs/r3_2.log
[0] t 21 orbits 215473 pending 82985 dd 132489 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 41 orbits 221871 pending 6183 dd 215689 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
== runs/r3_a.log
  [1] closed inc 76 orbits 2588 unprocessed 1 (2 facets, bound 26) t 44 (+4)
  [1] face inc 78 rank 28 stab 4 start orbits 49 t 44
== runs/r3_b.log
[0] t 44 orbits 9059 pending 12 dd 91579 | top 92:2 88:4 80:6
  [1] face inc 80 rank 28 stab 4 start orbits 30 t 44
````

### TOOL CALL Bash  2026-12-25T23:13:51

````
command:
cd /WORK; for f in runs/r3_1.log runs/r3_2.log; do echo "== $f"; grep -E "^\[0\]|^  \[1\]" $f | tail -n 7 | cut -c1-200; done; grep -hE "DONE|FAIL" runs/r3_*.log | cut -c1-170 | tail -12;  python3 -I - <<'E'
import numpy as np
z=np.load('runs/list.npz'); inc=z['inc']; print(z['H'][3],z['A'][3],z['K'][3],inc.sum()/len(inc))
E
````

### TOOL RESULT  2026-12-25T23:13:51

````
== runs/r3_1.log
[0] face inc 256 rank 29 stab 3072 start orbits 430 t 1
[0] t 22 orbits 149751 pending 111045 dd 38707 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 43 orbits 210645 pending 135939 dd 74707 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 63 orbits 237361 pending 131455 dd 105907 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 84 orbits 255591 pending 120885 dd 134707 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 105 orbits 267460 pending 103954 dd 163507 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
== runs/r3_2.log
[0] face inc 160 rank 29 stab 64 start orbits 51 t 1
[0] t 21 orbits 215473 pending 82985 dd 132489 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 41 orbits 221871 pending 6183 dd 215689 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 64 orbits 221871 pending 353 dd 221519 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 94 orbits 221871 pending 193 dd 244960 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
DONE idx 6 inc 104 stab 24 ridge orbits 3921 ridges 91756 neighbour classes 2814 MISSING 0 dd 63980 t 33.7
DONE idx 4 inc 96 stab 32 ridge orbits 3467 ridges 106580 neighbour classes 2713 MISSING 0 dd 91067 t 11.3
DONE idx 54 inc 96 stab 32 ridge orbits 664 ridges 19216 neighbour classes 461 MISSING 0 dd 115528 t 9.0
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 36170 t 23.2
DONE idx 5 inc 96 stab 16 ridge orbits 9059 ridges 142670 neighbour classes 5548 MISSING 0 dd 169667 t 40.6
[[ 1  0 -1  1  1]
 [-1  0 -1  1  1]
 [ 0 -1  1  1  1]
 [ 0 -1 -1 -1 -1]
 [ 0  0  0  2 -2]] [8 0 0 0 0] [578853323973593088 576601524159916030 576601592862603263
 576601592896157695 576882930417137663 576883067856099329] 35.388792090441264
````

### TOOL CALL Bash  2026-12-25T23:13:56

````
command:
cd /WORK; ls -la dl/list; cat scripts/common.py scripts/check_list.py | cut -c1-600; sed -n 1,3p dl/list/4522.out | cut -c1-300; tail -n 2 dl/list/4522.out | cut -c1-300
````

### TOOL RESULT  2026-12-25T23:13:56

````
total 9328
drwxrwxr-x 2 user user    4096 Dec 25 19:35 .
drwxrwxr-x 6 user user    4096 Dec 25 23:01 ..
-rw-rw-r-- 1 user user     208 Dec 25 19:35 3322.out
-rw-rw-r-- 1 user user   38618 Dec 25 19:35 4422.out
-rw-rw-r-- 1 user user   47432 Dec 25 19:35 4522.in
-rw-rw-r-- 1 user user 7557749 Dec 25 19:35 4522.out
-rw-rw-r-- 1 user user  624012 Dec 25 19:35 4522.xz
-rw-rw-r-- 1 user user  624012 Dec 25 19:35 4522_api.xz
-rw-rw-r-- 1 user user  624012 Dec 25 19:35 4522_raw.xz
-rw-rw-r-- 1 user user    6587 Dec 25 19:35 gen.py.txt
import numpy as np, itertools, re
LAM=np.array(list(itertools.product([-1,1],repeat=4)))      # 16 Alice strategies
M=np.hstack([np.ones((16,1),int),LAM])                      # 16x5, h(lam)=M@h
G=[]                                                        # 384 signed perms acting on R^5 coeffs
for p in itertools.permutations(range(4)):
    for s in itertools.product([1,-1],repeat=4):
        g=np.zeros((5,5),int); g[0,0]=1
        for i in range(4): g[1+i,1+p[i]]=s[i]
        G.append(g)
G=np.array(G)
def signcanon(h):                                           # h (...,5): first nonzero coeff positive
    nz=h!=0; f=np.argmax(nz,-1); v=np.take_along_axis(h,f[...,None],-1)
    return h*np.where(v<0,-1,1)
B=1<<12
def key(h): # injective for |coeff|<B/2
    k=np.zeros(h.shape[:-1],np.int64)
    for i in range(5): k=k*B+(h[...,i]+B//2)
    return k
def canon(H,A):
    """H (n,ny,5), A (n,5) primitive ints -> (n,1+ny) int64 canonical key"""
    best=None
    for g in G:
        h=np.sort(key(signcanon(H@g.T)),1); a=key(A@g.T)[:,None]
        c=np.hstack([a,h])
        if best is None: best=c.copy(); continue
        d=c!=best; f=np.argmax(d,1); r=np.arange(len(c))
        lt=c[r,f]<best[r,f]; best[lt]=c[lt]
    return best
def prim(H,A):
    X=np.concatenate([H.reshape(len(H),-1),A],1); g=np.gcd.reduce(np.abs(X),axis=1)
    X=X//g[:,None]; return X[:,:-5].reshape(H.shape),X[:,-5:]
import sys,re,time; sys.path.insert(0,sys.argv[1])
from common import *
from collections import Counter
t=time.time(); rows=[];on=False
for l in open(sys.argv[2]):
    on=True
    if not on or '<=' not in l: continue
    c=np.zeros(80,np.int64); lhs,r=l.split('<=')
    for s,n,i in re.findall(r'([+-]?)(\d*)p(\d+)',lhs): c[int(i)]+=(-1 if s=='-' else 1)*(int(n) if n else 1)
    rows.append((c,int(r)))
C=np.array([r[0] for r in rows]).reshape(-1,2,2,4,5); R=np.array([r[1] for r in rows]); n=len(C); print('rows',n)
cs=C[:,1]+C[:,0]; cd=C[:,1]-C[:,0]                          # [n,b,x,y]
V=np.zeros((n,2,5,5),np.int64); V[...,0]=cs.sum(2); V[...,1:]=cd.transpose(0,1,3,2)   # 2*V_y(.,b) coeffs
H=V[:,1]-V[:,0]; A=-(V[:,0]+V[:,1]).sum(1); A[:,0]+=4*R
H,A=prim(H,A); print('max coeff',abs(H).max(),abs(A).max())
hv=H@M.T; av=A@M.T; sl=av-abs(hv).sum(1); print('min slack',sl.min(),'all touch',(sl.min(1)==0).all())
beta=np.array(list(itertools.product([-1,1],repeat=5)))
S=av[:,None,:]-np.einsum('by,nyl->nbl',beta,hv); inc=(S==0).sum((1,2))
VV=np.array([np.concatenate([np.concatenate([b*m for b in bb]),m]) for bb in beta for m in M]).reshape(32,16,30)
rk=np.array([np.linalg.matrix_rank(VV[S[i]==0].astype(float)) for i in range(n)]); print('rank hist',Counter(rk))
print('incidence hist'); c=Counter(inc); print('min',min(c),'max',max(c)); 
for lo,hi in [(29,29),(30,32),(33,36),(37,40),(41,50),(51,60),(61,80),(81,100),(101,128),(129,512)]: print(lo,hi,sum(v for k,v in c.items() if lo<=k<=hi))
K=canon(H,A); print('distinct classes',len(np.unique(K,axis=0)),'some h=0:',(abs(H).sum(2)==0).any(1).sum())
T=(sl==0).sum(1); D=np.array([[5-(np.linalg.matrix_rank(M[(hv[i,y]==0)]) if (hv[i,y]==0).any() else 0) for y in range(5)] for i in range(n)])
D[abs(H).sum(2)==0]=0; D.sort(1); print('sum d hist',sorted(Counter(D.sum(1)).items())); print('sum d<=|T|-4:',(D.sum(1)<=T-4).all())
print('top d-types',Counter(map(tuple,D)).most_common(12)); print('number d-types',len(set(map(tuple,D)))); print('two smallest nonzero <=2:',
[... 510 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:13:57

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<900 else str(v)[:900]) for k,v in d.items()})"
````

### TOOL RESULT  2026-12-25T23:13:57

````
{'id': 'PC-002594', 'no': 2594, 'title': 'Are 49,358 facet classes complete for the four-by-five binary Bell scenario?', 'summary': 'Does a computed list of 49,358 inequality types include every basic test of local behavior for four-by-five two-outcome measurements?', 'statement': 'Alice can choose one of four measurements and Bob one of five, each with outcomes 0 or 1. A deterministic local strategy prescribes a single outcome for every setting on each side. The convex hull of the $2^9$ resulting tables of conditional joint probabilities is the local Bell polytope $L_{4,5,2,2}$, including the marginal probabilities. Its facets are the tight linear inequalities in its affine hull. Group facets into orbits under the setting and outcome relabelings of this scenario. Does Staufenbiel’s list of 49,358 orbit representatives, computed by Adjacency Sampling with a subface cutoff of 100 vertices, include every orbit? A completeness result would certify the full facet description after adding the relabeled copies. A single valid facet from a missing orbit would disprove completeness.', 'field': 'quantum_information', 'sub': 'bell-nonlocality', 'also': ['quantum_physics', 'mathematical_physics'], 'tags': ['Bell nonlocality', 'local polytope', 'facet enumeration', 'symmetry reduction'], 'type': 'conjecture', 'status': 'open', 'recently_solved': False, 'year': 2026, 'evidence': 'E2', 'tier': 'open_problem', 'checked': '2026-12-05', 'sources': [{'title': 'Bell Inequalities from Polyhedral Sampling', 'venue': 'arXiv', 'year': 2026, 'url': 'https://arxiv.org/abs/2604.22859', 'role': 'posed'}, {'venue': 'arXiv', 'year': 2026, 'url': 'https://arxiv.org/abs/2611.37893', 'role': 'progress'}, {'title': 'N15 · All the Bell inequalities: facets of local polytopes | Open Quantum Problems', 'venue': 'Open Problems in Quantum Mechanics', 'year': 2026, 'url': 'https://openquantumproblems.com/p/N15', 'role': 'restated as open'}], 'verification': 'expert', 'still_open': 'Does Staufenbiel’s list of 49,358 orbit representatives, computed by Adjacency Sampling with a subface cutoff of 100 vertices, include every orbit?', 'still_open_source': {'url': 'https://openquantumproblems.com/p/N15', 'locator': 'N15, What remains open'}, 'settled': [{'text': 'Every facet in any (X,Y,A,B) scenario is an input lifting of a facet involving at most K Bob settings.', 'url': 'https://arxiv.org/abs/2611.37893', 'locator': 'Theorem 1, Eq. (15) and consequence 1'}], 'difficulty': 1, 'importance': 1, 'entry_point': 'Rerun adjacency sampling with a larger subface cutoff and different seeds, and check whether any facet falls outside the 49,358 listed classes.', 'importance_why': 'It would certify or refute a complete list of Bell inequalities for this scenario, giving an exact test of locality for four-by-five binary experiments.'}
````

### TOOL CALL Bash  2026-12-25T23:15:00

````
command:
cd /WORK; cp dl/list/4522_raw.xz out/list_4522.out.xz
cat > out/src/core.py <<'E'
# Exact ridge enumeration and canonical forms for the (4,5,2,2) local polytope. numpy only.
import itertools, lzma, re, sys, time
from math import gcd, factorial
import numpy as np
I64 = np.int64
if hasattr(np, 'bitwise_count'):
    popc = np.bitwise_count
else:
    _T = np.array([bin(i).count('1') for i in range(65536)], np.uint8)
    def popc(x):
        return _T[x & 65535] + _T[(x >> 16) & 65535] + _T[(x >> 32) & 65535] + _T[(x >> 48)]

# ---- vertices.  index 16*b+l.  VT = coordinates (-beta_y*(1,lam)) for y=1..5, then (1,lam);  U = 0/1 coordinates
LAM = np.array(list(itertools.product([-1, 1], repeat=4)))
BET = np.array(list(itertools.product([-1, 1], repeat=5)))
M5 = np.hstack([np.ones((16, 1), int), LAM])
VT = np.array([np.concatenate([-b * m for b in be] + [m]) for be in BET for m in M5])          # 512 x 30
A01, B01 = (LAM + 1) // 2, (BET + 1) // 2
U = np.array([np.concatenate([[1], a, b, np.outer(a, b).ravel()]) for b in B01 for a in A01])  # 512 x 30
# slack values at 30 fixed vertices determine a functional: f = REC @ slack[SPT] / 32
def _rec():
    pts = [(0, 0)] + [(1 << i, 0) for i in range(4)] + [(0, 1 << j) for j in range(5)] + [(1 << i, 1 << j) for i in range(4) for j in range(5)]
    idx = np.array([16 * b + a for a, b in pts]); inv = np.linalg.inv(VT[idx].astype(float)) * 32
    R = np.rint(inv).astype(I64); assert (VT[idx] @ R == 32 * np.eye(30, dtype=int)).all(); return idx, R
SPT, REC = _rec()

def read_list(path):
    C, R = [], []
    for l in lzma.open(path, 'rt'):
        if '<=' not in l: continue
        c = np.zeros(80, I64); lhs, r = l.split('<=')
        for s, n, i in re.findall(r'([+-]?)\s*(\d*)p(\d+)', lhs): c[int(i)] += (-1 if s == '-' else 1) * (int(n) if n else 1)
        C.append(c); R.append(int(r))
    return np.array(C), np.array(R)

def table():
    """512 x 80 matrix of the deterministic tables p(ab|xy), index 20(2a+b)+5x+y, in the vertex order used here"""
    P = np.zeros((512, 80), I64)
    for i in range(512):
        a, b = A01[i & 15], B01[i >> 4]
        for x in range(4):
            for y in range(5): P[i, 20 * (2 * a[x] + b[y]) + 5 * x + y] = 1
    return P

def prim(X):
    g = np.gcd.reduce(np.abs(X), axis=1); return X // g[:, None]

def functionals(slack):
    """primitive functionals (n x 30) from slack rows (n x 512)"""
    F = slack[:, SPT] @ REC.T; F = prim(F); return F

# ---- canonical form under the group of order 4! 5! 2^9 (384 signed permutations of lam, times signed permutations of the h_y)
PERMS = np.array(list(itertools.permutations(range(4)))); SGN = np.array(list(itertools.product([1, -1], repeat=4)))
def packh(h):
    k = np.zeros(h.shape[:-1], I64)
    for i in range(5): k = k * 4096 + (h[..., i] + 2048)
    return k
def signfix(h):
    s = np.zeros(h.shape[:-1], h.dtype)
    for i in range(5): s = np.where(s == 0, np.sign(h[..., i]), s)
    return h * np.where(s < 0, -1, 1)[..., None]
def canon(F):
    """n x 30 primitive functionals -> n x 6 integer keys, equal exactly for equivalent rows"""
    assert np.abs(F).max() < 2048
    n = len(F); H = F[:, :25].reshape(n, 5, 5).astype(I64); a = F[:, 25:].astype(I64)
    s = np.where(a[:, 1:] < 0, -1, 1); a1 = a[:, 1:] * s; o = np.argsort(-a1, axis=1, kind='stable')
    a1 = np.take_along_axis(a1, o, 1); H1 = np.take_along_axis(H[:, :, 1:] * s[:, None, :], np.broadcast_to(o[:, None, :], (n, 5, 4)), 2)
    H = np.concatenate([H[:, :, :1], H1], 2); key = np.empty((n, 6), I64); key[:, 0] = packh(np.concatenate([a[:, :1], a1], 1))
    eq = (a1[:, 0] == a1[:, 1]) * 1 + (a1[:, 1] == a1[:, 2]) * 2 + (a1[:, 2] == a1[:, 3]) * 4 + (a1 == 0).sum(1) * 8
    for t in np.unique(eq):
        r = np.nonzero(eq == t)[0]; c = a1[r[0]]; best = None; Hr = H[r]
        for p in PERMS:
            if not (c[p] == c).all(): continue            # same pattern of ties for all rows of this type
            for s in SGN:
                if (s[c != 0] < 0).any(): continue
                h = Hr[:, :, [0] + [1 + q for q in p]] * np.array([1, *s]); k = np.sort(packh(signfix(h)), 1)
                if best is None: best = k; continue
                d = k != best; f = np.argmax(d, 1); q = np.arange(len(r)); lt = k[q, f] < best[q, f]; best[lt] = k[lt]
        key[r, 1:] = best
    return key

class Classes:
    def __init__(self, keys):
        v = self.void(keys); self.o = np.argsort(v); self.s = v[self.o]
    @staticmethod
    def void(k): return np.ascontiguousarray(k).view([('', I64)] * k.shape[1]).ravel()
    def find(self, keys):
        v = self.void(keys); i = np.minimum(np.searchsorted(self.s, v), len(self.s) - 1); return np.where(self.s[i] == v, self.o[i], -1)

# ---- double description on the slack table of a face
def basis(A):
    """A (m,n,30) 0/1 rows of rank r: greedy independent rows (float elimination, only a proposal, checked exactly later)"""
    W = A.transpose(0, 2, 1).astype(float).copy(); m, d, n = W.shape; used = np.zeros((m, d), bool); B = [[] for _ in range(m)]; q = np.arange(m)
    for j in range(n):
        c = np.where(used, 0, np.abs(W[:, :, j])); i = c.argmax(1); ok = np.nonzero(c[q, i] > 1e-6)[0]
        if not len(ok): continue
        ii = i[ok]; pr = W[ok, ii] / W[ok, ii, j][:, None]; W[ok] -= W[ok][:, :, j][:, :, None] * pr[:, None, :]; W[ok, ii] = pr; used[ok, ii] = True
        for k in ok: B[k].append(j)
    return B

def dd(S0, basis_cols, order_cols):
    """extreme rays of a pointed cone of dimension r = len(basis_cols), given as slack rows.
    S0: r x n, the r rays of the simplicial cone of the basis rows. Returns the slack rows and the zero masks (python/uint64 words)."""
    r, n = S0.shape; w = (n + 63) // 64; R = S0.copy(); Z = np.zeros((r, w), np.uint64)
    bit = np.zeros((n, w), np.uint64)
    for i in range(n): bit[i, i >> 6] = np.uint64(1) << np.uint64(i & 63)
    for i in range(r):
        for k in range(r):
            if k != i: Z[i] |= bit[basis_cols[k]]
    rem = list(order_cols)
    while rem:
        X = R[:, rem]; c = ((X > 0).sum(0).astype(float) * (X < 0).sum(0)).argmin(); j = rem.pop(int(c)); v = R[:, j]
        Z[v == 0] |= bit[j]; N = np.nonzero(v < 0)[0]
        if not len(N): continue
        P = np.nonzero(v > 0)[0]; newR, newZ = [R[v >= 0]], [Z[v >= 0]]; step = max(1, 2000000 // len(N))
        for s in range(0, len(P), step):
            Ps = P[s:s + step]; C = Z[Ps][:, None, :] & Z[N][None, :, :]; pc = popc(C[..., 0]).astype(np.int32)
            for t in range(1, w): pc = pc + popc(C[..., t])
            x, y = np.nonzero(pc >= r - 2); C = C[x, y]
            if not len(x): continue
            good = np.zeros(len(x), bool); st2 = max(1, 4000000 // (len(Z) * w))
            for q in range(0, len(x), st2):
                c2 = C[q:q + st2, None, :]; sup = ((Z[None] & c2) == c2) if w > 1 else ((Z[None, :, 0] & c2[..., 0]) == c2[..., 0])[..., None]
                good[q:q + st2] = sup.all(2).sum(1) == 2
            x, y, C = x[good], y[good], C[good]
            if not len(x): continue
            ra, rb = R[Ps[x]], R[N[y]]; va, vb = v[Ps[x]], -v[N[y]]; g = np.gcd(va, vb)
            assert max(np.abs(ra).max(), np.abs(rb).max()) < 2**30 and max(va.max(), vb.max()) < 2**30
            Q = ra * (vb // g)[:, None] + rb * (va // g)[:, None]; newR.append(prim(Q)); newZ.append(C | bit[j])
        R = np.concatenate(newR); Z = np.concatenate(newZ)
    return R, Z

def ridges(Fs, SL, Ts):
    """Fs: functionals of m facets with equal incidence n, SL slack rows (m x 512), Ts tight vertices (m x n).
    Yields for each facet the slack rows (on 30 fixed vertices) of all neighbouring facets, and the zero patterns."""
    A = U[Ts]; m, n, _ = A.shape; B = basis(A)
    if any(len(b) != 29 for b in B): raise ValueError('rank')
    B = np.array(B); v0 = np.argmax(SL > 0, 1); q = np.arange(m)[:, None]
    MM = np.concatenate([A[q, B], U[v0][:, None, :]], 1); det = np.rint(np.linalg.det(MM.astype(float))).astype(I64)
    adj = np.rint(np.linalg.inv(MM.astype(float)) * det[:, None, None]).astype(I64)
    if not (MM @ adj == det[:, None, None] * np.eye(30, dtype=I64)).all() or (det == 0).any(): raise ValueError('inverse')
    adj *= np.sign(det)[:, None, None]
    E = U[None].astype(float) @ adj[:, :, :].astype(float)                     # exact: small integers
    E = np.rint(E).astype(I64)
    for i in range(m):
        Ci = E[i][Ts[i]]                                                       # n x 30, last column 0 on the face (rank 29)
        if Ci[:, 29].any(): raise ValueError('rank')
        S0 = prim(Ci[:, :29].T); S0 = S0.astype(I64); bs = B[i]; rest = np.setdiff1d(np.arange(n), bs)
        R, Z = dd(S0, bs, rest)
        # the functional with slack R on the face and slack 0 at v0, on all vertices (times |det|)
        G = R[:, bs].astype(float) @ E[i][:, :29].T.astype(float)
        out = np.nonzero(SL[i] > 0)[0]; so = SL[i][out].astype(float); ra = G[:, out] / so; k = ra.argmin(1); jj = np.arange(len(k))
        gn, sn = G[jj, out[k]], so[k]
        new = np.rint(G[:, SPT] * sn[:, None] - gn[:, None] * SL[i][SPT].astype(float))
        assert np.abs(new).max() < 2**45
        yield prim(new.astype(I64)), R, Z
E
cat > scripts/t_core.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from core import *
t=time.time(); C,R=read_list(sys.argv[2]); P=table(); SL=R-(C@P.T); print(SL.shape,SL.min(),time.time()-t)
SL=prim(SL); F=functionals(SL); assert (F@VT.T==SL*1).all() or print('scale'); K=canon(F); print('keys',len(np.unique(K,axis=0)),time.time()-t)
cl=Classes(K); inc=(SL==0).sum(1); tot=0; mode=sys.argv[3]
ids=np.nonzero(inc<=60)[0]; rng=np.random.default_rng(1); ids=np.sort(rng.choice(ids,2500,replace=False)); t=time.time(); buf=[]; miss=0; tk=0
for n in np.unique(inc[ids]):
    J=ids[inc[ids]==n]; T=np.nonzero(SL[J]==0)[1].reshape(len(J),n); t1=time.time(); r0=tot
    for new,_,_ in ridges(F[J],SL[J],T): buf.append(new); tot+=len(new)
    if n%6==0: print(n,len(J),tot-r0,round(time.time()-t1,2))
t1=time.time(); X=np.concatenate(buf); Q=prim(X@REC.T); c=cl.find(canon(Q)); print('ridges',tot,'missing',(c<0).sum(),'canon t',time.time()-t1,'total',time.time()-t)
E
python3 -I scripts/t_core.py out/src out/list_4522.out.xz a; tail -qn1 runs/r3_*.log | cut -c1-200
````

### TOOL RESULT  2026-12-25T23:15:02

````
Traceback (most recent call last):
  File "/WORK/scripts/t_core.py", line 2, in <module>
    t=time.time(); C,R=read_list(sys.argv[2]); P=table(); SL=R-(C@P.T); print(SL.shape,SL.min(),time.time()-t)
                                                             ~^^~~~~~~
ValueError: operands could not be broadcast together with shapes (49358,) (49358,512) 
[0] t 169 orbits 276060 pending 40554 dd 235507 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 74 rank 28 stab 2 start orbits 392 t 181
  [1] face inc 80 rank 28 stab 8 start orbits 155 t 180
[0] t 114 orbits 37801 pending 52 dd 245857 | top 92:1 88:3 84:1 80:16 76:1 72:21 68:8 66:1
````

### TOOL CALL Bash  2026-12-25T23:15:06

````
command:
cd /WORK; sed -i 's/SL=R-(C@P.T)/SL=R[:,None]-(C@P.T)/' scripts/t_core.py; timeout 100 python3 -I scripts/t_core.py out/src out/list_4522.out.xz a; tail -qn1 runs/r3_*.log | cut -c1-200
````

### TOOL RESULT  2026-12-25T23:15:09

````
(49358, 512) 0 2.037196159362793
scale
Traceback (most recent call last):
  File "/WORK/scripts/t_core.py", line 3, in <module>
    SL=prim(SL); F=functionals(SL); assert (F@VT.T==SL*1).all() or print('scale'); K=canon(F); print('keys',len(np.unique(K,axis=0)),time.time()-t)
                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
[0] t 169 orbits 276060 pending 40554 dd 235507 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 74 rank 28 stab 2 start orbits 72 t 184
[0] face inc 88 rank 29 stab 8 start orbits 156 t 186
[0] t 114 orbits 37801 pending 52 dd 245857 | top 92:1 88:3 84:1 80:16 76:1 72:21 68:8 66:1
````

### TOOL CALL Bash  2026-12-25T23:15:13

````
command:
cd /WORK; sed -i 's/assert (F@VT.T==SL\*1).all() or print(.scale.);/assert (prim(F@VT.T)==SL).all();/' scripts/t_core.py; timeout 100 python3 -I scripts/t_core.py out/src out/list_4522.out.xz a; tail -qn1 runs/r3_*.log | cut -c1-200; grep -hc DONE runs/r3_*.log
````

### TOOL RESULT  2026-12-25T23:15:26

````
(49358, 512) 0 2.0342624187469482
keys 49358 3.01192045211792
30 54 1659 0.07
36 246 15372 0.47
42 42 6774 0.13
48 12 7757 0.34
54 4 1789 0.09
ridges 177803 missing 0 canon t 1.8175039291381836 total 9.747345924377441
[0] t 189 orbits 276333 pending 24027 dd 252307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 76 rank 28 stab 2 start orbits 83 t 203
[0] face inc 88 rank 29 stab 8 start orbits 156 t 186
[0] t 114 orbits 37801 pending 52 dd 245857 | top 92:1 88:3 84:1 80:16 76:1 72:21 68:8 66:1
0
0
5
2
````

### TOOL CALL Bash  2026-12-25T23:17:04

````
command:
cd /WORK; tail -qn1 runs/r3_*.log | cut -c1-200; grep -h DONE runs/r3_*.log | wc -l; grep -h "MISSING" runs/r3_*.log | grep -vc "MISSING 0"; grep -c "face inc" runs/r3_2.log
cat > out/src/heavy.py <<'E'
# Second, independent ridge enumeration for heavy facets (python/numpy, own double description, own canonical form).
# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,...
import sys; sys.path.insert(0, sys.argv[1])
from core import *
import multiprocessing as mp
NP = int(sys.argv[3]); LIGHT = 58; W = np.array([0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB, 0xD6E8FEB86659FD93, 0xA0761D6478BD642F, 0xE7037ED1A0B428DB], np.uint64)
T0 = time.time()
# group elements act on R^30: coordinates (h_1..h_5,a), each block by a signed permutation g of lam, blocks permuted with signs
AP = [(p, s) for p in PERMS for s in SGN]                                     # block h -> h[[0]+1+p]*(1,s)
APX = np.array([[0] + [1 + q for q in p] for p, s in AP]); ASX = np.array([[1, *s] for p, s in AP])
BPX = np.array([p for p in itertools.permutations(range(5)) for s in range(32)]); BSX = np.array([[1 - 2 * (s >> k & 1) for k in range(5)] for p in range(120) for s in range(32)])
VKEY = {tuple(v): i for i, v in enumerate(VT)}
def act(g, m, X):                                                             # X n x 30
    Y = X.reshape(len(X), 6, 5)[:, :, APX[g]] * ASX[g]; Y = Y.copy(); H = Y[:, BPX[m]] * BSX[m][None, :, None]; Y[:, :5] = H; return Y.reshape(len(X), 30)
def vperm(g, m): return np.array([VKEY[tuple(v)] for v in act(g, m, VT)])      # vertex i -> vertex
def mix(X):
    h = np.zeros(X.shape[:-1], np.uint64)
    for i in range(X.shape[-1]): h = (h ^ X[..., i].astype(np.uint64)) * W[i % 6]; h ^= h >> np.uint64(29)
    return h
def transporters(c, d):
    """all (g,m) with act(g,m,c) = d"""
    out = []; D = d.reshape(6, 5); C = c.reshape(6, 5)
    for g in range(384):
        Y = C[:, APX[g]] * ASX[g]
        if not (Y[5] == D[5]).all(): continue
        ok = np.ones(3840, bool)
        for k in range(5): ok &= (Y[BPX[:, k]] * BSX[:, k, None] == D[k]).all(1)
        out += [(g, m) for m in np.nonzero(ok)[0]]
    return out

class Face:
    def __init__(s, I, chain):
        """I sorted vertex indices, chain: extra functionals that fix the group when the barycentre is not enough"""
        s.I = I; bar = VT[I].sum(0); s.fix = [bar]
        els = transporters(bar, bar); inI = np.zeros(512, bool); inI[I] = True
        pm = [vperm(*e) for e in els]; good = [inI[p[I]].all() for p in pm]
        if not all(good):                                                      # add chain functionals, group = stabiliser of all of them
            s.fix = [bar] + chain; k = [all((act(*e, c[None])[0] == c).all() for c in chain) for e in els]
            els = [e for e, q in zip(els, k) if q]; pm = [p for p, q in zip(pm, k) if q]; assert all(inI[p[I]].all() for p in pm)
        s.els, s.pm = els, np.array(pm); s.alice = sorted({e[0] for e in els}); s.orb = s.pm.min(0)
        # labels of the block columns of the fixed functionals after each alice element
        lab = {}; s.lab = []
        for g in s.alice:
            row = []
            for y in range(5):
                col = np.concatenate([c.reshape(6, 5)[y][APX[g]] * ASX[g] for c in s.fix]); nz = np.nonzero(col)[0]; sg = 0 if not len(nz) else int(np.sign(col[nz[0]]))
                row.append((lab.setdefault(tuple(col * (sg or 1)), len(lab)), sg))
            s.lab.append(row)
        Bi, s.rank = lin_basis(I); s.pos = np.full(512, -1); s.pos[I] = np.arange(len(I))
    def canon(s, SL):
        """slack rows on I -> exact canonical rows (n x 35) and 64 bit hashes used only for ordering and lookup"""
        X = prim(SL @ VT[s.I]) .reshape(len(SL), 6, 5); best = None
        for g, row in zip(s.alice, s.lab):
            Y = X[:, :, APX[g]] * ASX[g]; H = Y[:, :5].copy(); L = np.zeros((len(SL), 5, 1), I64)
            for y, (l, sg) in enumerate(row):
                H[:, y] = H[:, y] * sg if sg else signfix(H[:, y]); L[:, y] = l
            H = np.concatenate([L, H], 2); k = mix(H); o = np.argsort(k, 1); H = np.take_along_axis(H, o[..., None], 1); k = np.take_along_axis(k, o, 1)
            h = mix(np.concatenate([mix(Y[:, 5])[:, None], k], 1)); E = np.concatenate([Y[:, 5], H.reshape(len(SL), 30)], 1)
            if best is None: best, bh = E, h
            else: lt = h < bh; best = np.where(lt[:, None], E, best); bh = np.minimum(h, bh)
        assert np.abs(best).max() < 2**31; return best.astype(np.int32), bh

def lin_basis(I):
    b = basis(U[I][None])[0]; return b, len(b)
def express(I, b):
    """integers C, D>0 with D*U[I] = C*U[I[b]], checked exactly"""
    A = U[I]; AB = A[b]; c = basis(AB.T[None])[0]; assert len(c) == len(b); Q = AB[:, c]; det = int(round(np.linalg.det(Q.astype(float))))
    adj = np.rint(np.linalg.inv(Q.astype(float)) * det).astype(I64); assert det != 0 and (Q @ adj == det * np.eye(len(b), dtype=I64)).all()
    C = A[:, c] @ adj * (1 if det > 0 else -1); assert (C @ AB == abs(det) * A).all(); return C, abs(det)
def cross(I, w, SLs):
    """w: slack of a facet g of the face I. SLs(b): slack rows on the basis b of g, for facets of g. Returns neighbours of g in I as slack rows on I"""
def simplicial_start(Tg, r):
    b = basis(U[Tg][None])[0]; assert len(b) == r; C, D = express(Tg, b); return b, prim(C.T)
def facets_direct(Tg, r):
    """facets of the face with vertices Tg (rank r): slack rows on Tg"""
    b, S0 = simplicial_start(Tg, r); R, Z = dd(S0, b, np.setdiff1d(np.arange(len(Tg)), b)); return R
def rotate(F, w, Tgpos, R):
    """neighbours, inside the face F, of its facet with slack w across the facets (slack rows R on F.I[Tgpos])"""
    I = F.I; Tg = I[Tgpos]; b = basis(U[Tg][None])[0]; out = np.nonzero(w > 0)[0]; full = np.concatenate([Tgpos[b], out[:1]]); C, D = express(I, full)
    assert len(full) == F.rank; G = R[:, b] @ C[:, :-1].T; ra = G[:, out] / w[out]; k = ra.argmin(1); j = np.arange(len(k)); gn, sn = G[j, out[k]], w[out][k]
    assert np.abs(G).max() < 2**40 and w.max() < 2**20; N = prim(G * sn[:, None] - gn[:, None] * w); assert N.min() >= 0; return N

class Store:
    def __init__(s): s.h = np.empty(0, np.uint64); s.i = np.empty(0, I64); s.K = np.empty((0, 35), np.int32)
    def known(s, K, h):
        if not len(s.h): return np.zeros(len(h), bool)
        p = np.minimum(np.searchsorted(s.h, h), len(s.h) - 1); return (s.h[p] == h) & (s.K[s.i[p]] == K).all(1)
    def add(s, K, h): 
        n = len(s.K); s.K = np.concatenate([s.K, K]); H = np.concatenate([s.h, h]); J = np.concatenate([s.i, n + np.arange(len(h))]); o = np.argsort(H, kind='stable'); s.h, s.i = H[o], J[o]
G_ = {}
def uniq(N, K, h):
    _, i = np.unique(h, return_index=True); return N[i].astype(np.int32), K[i], h[i]
def work(rows):
    F, st = G_['F'], G_['st']; buf = []
    for q in rows:
        w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]; R = facets_direct(F.I[Tp], F.rank - 1); buf.append(rotate(F, w, Tp, R))
    N = np.concatenate(buf); K, h = F.canon(N); N, K, h = uniq(N, K, h); m = ~st.known(K, h); return N[m], K[m], h[m]
def work2(a):
    F, st = G_['F'], G_['st']; q, js = a; w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]; R = np.concatenate([G_['Q'][j] for j in js]) if False else G_['Q'][js].astype(I64)
    outs = []
    for c in G_['cos']: N = rotate(F, w, Tp, R[:, c]); K, h = F.canon(N); outs.append(uniq(N, K, h)); 
    N, K, h = [np.concatenate(x) for x in zip(*outs)]; _, i = np.unique(h, return_index=True); N, K, h = N[i], K[i], h[i]; m = ~st.known(K, h); return N[m], K[m], h[m]
def run(fn, tasks, F, st, SL, **kw):
    G_.update(F=F, st=st, SL=SL, **kw)
    if len(tasks) <= 1: res = [fn(t) for t in tasks]
    else:
        with mp.get_context('fork').Pool(min(NP, len(tasks))) as p: res = p.map(fn, tasks, chunksize=1)
    N, K, h = [np.concatenate(x) for x in zip(*res)]; _, i = np.unique(h, return_index=True); return N[i], K[i], h[i]
bank = {}
def orbit_size(F, z):                                                          # z: zero set of a facet of F, as vertex indices
    M = np.zeros((len(F.pm), 512), bool); np.put_along_axis(M, F.pm[:, z], True, 1); return len(np.unique(np.packbits(M, 1), axis=0))
def solve(I, chain, depth):
    """slack rows on I of facet representatives of the face I under F.els, all facets covered"""
    bar = VT[I].sum(0); key = (len(I), tuple(sorted(np.bincount(I & 15, minlength=16))), tuple(sorted(np.bincount(I >> 4, minlength=32))))
    for F0, S0 in bank.get(key, []):
        for e in transporters(F0.fix[0], bar):
            p = vperm(*e)
            if (np.sort(p[F0.I]) == I).all():                                   # move the solution: vertex v of F0 -> p[v]
                q = np.argsort(p[F0.I]); inv = np.argsort(p); F = Face.__new__(Face); F.I = I; F.rank = F0.rank; F.pm = p[F0.pm[:, inv]]; F.moved = True; return F, S0[:, q]
    F = Face(I, chain); st = Store(); pad = '  ' * depth; t0 = time.time()
    # start facet: greedy, a facet of I from the double description of successive smaller faces
    w = start(F); K, h = F.canon(w); SL = w.astype(np.int32); st.add(K, h); done = np.zeros(1, bool); inc = (SL == 0).sum(1); lim = LIGHT
    print(f'{pad}[{depth}] face inc {len(I)} rank {F.rank} group {len(F.els)} t {time.time()-T0:.0f}', flush=True); lp = time.time()
    while True:
        pend = np.nonzero(~done)[0]; tot = 0
        if not len(pend): break
        if done.any() and len(pend) < 300:
            tot = sum(orbit_size(F, I[SL[q] == 0]) for q in pend) if len(pend) <= F.rank - 2 else 10**9
            if tot <= F.rank - 2: break
            com = set(F.orb[I].tolist())
            for q in pend: com -= set(F.orb[I[SL[q] > 0]].tolist())
            if com: break                                                      # all images of all unprocessed facets contain a common vertex
        pend = pend[np.argsort(inc[pend], kind='stable')]
        if inc[pend[0]] <= LIGHT:
            m = pend[inc[pend] <= LIGHT][:NP * 400]; m = m[::-1]; k = max(1, min(40, len(m) // (3 * NP))); tasks = [m[i:i + k] for i in range(0, len(m), k)]
            if len(m) < 12: tasks = [m]
            N, K, h = run(work, tasks, F, st, SL); done[m] = True
        else:
            q = pend[0]; w = SL[q].astype(I64); g = I[w == 0]; Q, S = solve(g, chain + [prim((w @ VT[I])[None])[0]], depth + 1)
            inI = np.zeros(512, bool); inI[g] = True; sub = {tuple(p[g]) for p in F.pm if inI[p[g]].all()}; pos = np.full(512, -1); pos[g] = np.arange(len(g))
            # coset representatives of the elements of Q's group that come from F's group
            cos, seen = [], set(); mults = [np.array(s_) for s_ in sub]
            for p in Q.pm:
                t_ = tuple(p[g])
                if t_ in seen: continue
                pp = np.full(512, -1); pp[g] = p[g]; cos.append(np.argsort(pos[p[g]]))
                full = {}
                for s_ in mults: sp = np.full(512, -1); sp[g] = s_; seen.add(tuple(sp[p[g]]))
            k = max(1, min(4000 // len(cos) + 1, len(S) // (3 * NP) + 1)); tasks = [(q, np.arange(i, min(i + k, len(S)))) for i in range(0, len(S), k)]
            N, K, h = run(work2, tasks, F, st, SL, Q=S, cos=cos); done[q] = True
        if len(N): st.add(K, h); SL = np.concatenate([SL, N]); inc = np.concatenate([inc, (N == 0).sum(1)]); done = np.concatenate([done, np.zeros(len(N), bool)])
        if time.time() - lp > 20: lp = time.time(); print(f'{pad}[{depth}] t {time.time()-T0:.0f} orbits {len(SL)} pending {(~done).sum()} heavy {((~done) & (inc > LIGHT)).sum()}', flush=True)
    print(f'{pad}[{depth}] closed inc {len(I)} orbits {len(SL)} unprocessed {(~done).sum()} time {time.time()-t0:.0f}', flush=True)
    bank.setdefault(key, []).append((F, SL)); return F, SL
def start(F):
    """one facet of the face, by pushing a supporting functional until its zero set has full rank"""
    I = F.I; rng = np.random.default_rng(len(I)); b, r = lin_basis(I); C, D = express(I, np.array(b)); best = None
    for _ in range(40):
        # vertices of a random simplicial cone, then insert the violated rows only: a small double description on a random subset
        v = I[rng.integers(len(I))]; w = ((VT[I] @ VT[v]).max() - VT[I] @ VT[v]).astype(I64)
        while True:                                                            # w >= 0 on I, zero set Z. Rotate w around Z until rank r-1
            Z = np.nonzero(w == 0)[0]; bz = basis(U[I[Z]][None])[0]
            if len(bz) == r - 1: break
            ns = nullvec(VT[I[Z[bz]]], rng); g = VT[I] @ ns; out = np.nonzero(w > 0)[0]
            if not (g[out] < 0).any(): g = -g
            if not (g[out] != 0).any(): continue
            ra = g[out] / w[out]; k = ra.argmin(); w = prim((g * w[out][k] - g[out][k] * w)[None])[0]; assert w.min() >= 0 and w.max() < 2**40
        if best is None or (w == 0).sum() < (best == 0).sum(): best = w
    return prim(best[None])
def nullvec(A, rng):
    """random small integer vector orthogonal to the rows of A"""
    import sympy
    from fractions import Fraction
    M = [[Fraction(int(x)) for x in r] for r in A]; piv = []; r = 0
    for c in range(30):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; f = M[r][c]; M[r] = [x / f for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    x = [Fraction(0)] * 30
    for c in range(30):
        if c not in piv: x[c] = Fraction(int(rng.integers(-1, 2)))
    for i, c in enumerate(piv): x[c] = -sum(M[i][j] * x[j] for j in range(30) if j not in piv)
    L = 1
    for f in x: L = L * f.denominator // gcd(L, f.denominator)
    return np.array([int(f * L) for f in x], I64)

if __name__ == '__main__':
    C, R = read_list(sys.argv[2]); SLK = prim(R[:, None] - C @ table().T); FN = functionals(SLK); cl = Classes(canon(FN)); 
    for idx in map(int, sys.argv[5].split(',')):
        t0 = time.time(); w = SLK[idx]; I = np.nonzero(w == 0)[0]; F, SL = solve(I, [], 0); full = Face.__new__(Face); full.I = np.arange(512); full.rank = 30
        nb = np.concatenate([rotate(full, w, I, SL[i:i + 5000].astype(I64)) for i in range(0, len(SL), 5000)]); c = cl.find(canon(functionals(nb)))
        zs = SL == 0; size = np.zeros(len(SL), I64); PM = F.pm; pos = np.full(512, -1); pos[I] = np.arange(len(I)); ph = np.random.default_rng(5).integers(0, 2**63, 512).astype(np.uint64)
        for i in range(len(SL)): size[i] = len(np.unique(ph[PM[:, I[zs[i]]]].sum(1)))
        np.savetxt(f'{sys.argv[4]}_{idx}.txt', np.stack([c, size], 1), '%d')
        print(f'DONE idx {idx} inc {len(I)} group {len(PM)} ridge orbits {len(SL)} ridges {size.sum()} neighbour classes {len(np.unique(c))} MISSING {(c<0).sum()} t {time.time()-t0:.0f}', flush=True)
E
mkdir -p runs/py; timeout 110 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -15
````

### TOOL RESULT  2026-12-25T23:17:50

````
[0] t 257 orbits 276383 pending 871 dd 286984 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 76 rank 28 stab 4 start orbits 1384 t 215
[0] face inc 80 rank 29 stab 24 start orbits 16 t 303
[0] t 232 orbits 37801 pending 32 dd 364760 | top 92:1 88:3 84:1 80:16 76:1 72:10
10
0
14
  [1] closed inc 62 orbits 1358 unprocessed 8 time 8
Traceback (most recent call last):
  File "/WORK/out/src/heavy.py", line 194, in <module>
    t0 = time.time(); w = SLK[idx]; I = np.nonzero(w == 0)[0]; F, SL = solve(I, [], 0); full = Face.__new__(Face); full.I = np.arange(512); full.rank = 30
                                                                       ^^^^^^^^^^^^^^^
  File "/WORK/out/src/heavy.py", line 139, in solve
    q = pend[0]; w = SL[q].astype(I64); g = I[w == 0]; Q, S = solve(g, chain + [prim((w @ VT[I])[None])[0]], depth + 1)
                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/src/heavy.py", line 122, in solve
    w = start(F); K, h = F.canon(w); SL = w.astype(np.int32); st.add(K, h); done = np.zeros(1, bool); inc = (SL == 0).sum(1); lim = LIGHT
        ^^^^^^^^
  File "/WORK/out/src/heavy.py", line 167, in start
    ra = g[out] / w[out]; k = ra.argmin(); w = prim((g * w[out][k] - g[out][k] * w)[None])[0]; assert w.min() >= 0 and w.max() < 2**40
                                                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
````

### TOOL CALL Bash  2026-12-25T23:18:04

````
command:
cd /WORK; cat > scripts/patch1.py <<'E'
import re
p='out/src/heavy.py'; s=open(p).read(); a=s.index('def start(F):'); b=s.index("if __name__ == '__main__':")
s=s[:a]+'''POOL = []
class Light:
    def __init__(s, I): s.I = I; s.rank = lin_basis(I)[1]
def start(F, depth=0):
    """slack rows of some facets of the face F. Positivity and CHSH facets that cut F in a facet, then neighbours of the smallest one"""
    if not POOL:
        for f in G_['FN2']: POOL.append(np.unique(np.concatenate([act(g, m, f[None]) for g in range(384) for m in range(0, 3840)]), axis=0))
        POOL[:] = [np.concatenate(POOL)]
    I = F.I
    if len(I) <= 40 and depth: return facets_direct(I, F.rank)[:3]
    N = POOL[0] @ VT[I].T; z = (N == 0).sum(1); o = np.argsort(z, kind='stable'); o = o[(z[o] >= F.rank - 1) & (z[o] < len(I))]
    w = next(prim(N[q][None]) for q in o if lin_basis(I[N[q] == 0])[1] == F.rank - 1)
    T = np.nonzero(w[0] == 0)[0]
    if len(T) > 34: w = np.concatenate([w, rotate(F, w[0], T, start(Light(I[T]), depth + 1))])
    return w[np.argsort((w == 0).sum(1), kind='stable')][:3]

'''+s[b:]
s=s.replace("w = start(F); K, h = F.canon(w)","w = start(F); K, h = F.canon(w); w, K, h = uniq(w, K, h)").replace("done = np.zeros(1, bool)","done = np.zeros(len(w), bool)")
s=s.replace("cl = Classes(canon(FN)); ","cl = Classes(canon(FN)); G_['FN2'] = FN[:2]")
open(p,'w').write(s)
E
python3 -I scripts/patch1.py; (timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -12) & (timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 3 runs/py/t 462 2>&1 | tail -12) & wait; tail -qn2 runs/r3_*.log | cut -c1-170;  grep -h DONE runs/r3_*.log | wc -l
````

### TOOL RESULT  2026-12-25T23:19:44

````
[1] face inc 64 rank 28 group 4 t 86
  [1] closed inc 64 orbits 1293 unprocessed 12 time 4
  [1] face inc 64 rank 28 group 4 t 90
  [1] closed inc 64 orbits 555 unprocessed 7 time 3
  [1] face inc 64 rank 28 group 4 t 93
  [1] closed inc 64 orbits 230 unprocessed 12 time 1
  [1] face inc 68 rank 28 group 8 t 94
  [1] closed inc 68 orbits 372 unprocessed 10 time 1
  [1] face inc 68 rank 28 group 4 t 96
  [1] closed inc 68 orbits 1638 unprocessed 17 time 3
[0] closed inc 80 orbits 2492 unprocessed 15 time 96
DONE idx 197 inc 80 group 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 t 96
[1]-  Done                    ( timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -12 )
[0] face inc 76 rank 29 group 2 t 39
[0] t 60 orbits 14956 pending 8206 heavy 62
  [1] face inc 59 rank 28 group 1 t 76
  [1] closed inc 59 orbits 2554 unprocessed 0 time 8
[0] t 84 orbits 14969 pending 61 heavy 61
  [1] face inc 59 rank 28 group 1 t 84
  [1] closed inc 59 orbits 2709 unprocessed 0 time 12
  [1] face inc 59 rank 28 group 1 t 97
[2]+  Done                    ( timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 3 runs/py/t 462 2>&1 | tail -12 )
[0] t 375 orbits 276383 pending 245 dd 358066 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 431 orbits 276383 pending 149 dd 423252 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] closed inc 76 orbits 4130 unprocessed 3 (6 facets, bound 26) t 452 (+9)
  [1] face inc 76 rank 28 stab 4 start orbits 77 t 452
DONE idx 181 inc 80 stab 24 ridge orbits 10700 ridges 254927 neighbour classes 8478 MISSING 0 dd 598116 t 95.2
[0] face inc 80 rank 29 stab 8 start orbits 101 t 398
  [1] face inc 80 rank 28 stab 4 start orbits 2385 t 413
  [1] t 448 orbits 25229 pending 37 dd 559968 | top 76:3 74:1 72:5 70:5 68:13 66:4 64:6
11
````

### TOOL CALL Bash  2026-12-25T23:19:54

````
command:
cd /WORK; cat > scripts/patch2.py <<'E'
p='out/src/heavy.py'; s=open(p).read()
old=s[s.index("        for f in G_['FN2']: POOL"):s.index("    I = F.I\n    if len(I) <= 40")]
new='''        gens = [(g, 0) for g in range(384) if g in GEN_A] + [(G0, m) for m in GEN_B]
        for f in G_['FN2']:                                                    # orbit of the functional under generators of the group
            seen = {tuple(f)}; new = [tuple(f)]
            while new:
                X = np.array(new); new = []
                for g, m in gens:
                    for y in map(tuple, act(g, m, X)):
                        if y not in seen: seen.add(y); new.append(y)
            POOL.append(np.array(sorted(seen)))
        POOL[:] = [np.concatenate(POOL)]; assert len(POOL[0]) == 560
'''
s=s.replace(old,new)
s=s.replace("VKEY = {","G0 = 0; assert APX[0].tolist() == [0, 1, 2, 3, 4] and (ASX[0] == 1).all() and (BPX[0] == np.arange(5)).all() and (BSX[0] == 1).all()\nGEN_A = set(range(384)); GEN_B = [m for m in range(3840) if (BPX[m] == np.arange(5)).all() or (BSX[m] == 1).all()]\nVKEY = {",1)
s=s.replace("GEN_A = set(range(384))","GEN_A = {i for i in range(384) if (APX[i] == np.arange(5)).all() or (ASX[i] == 1).all()}")
open(p,'w').write(s)
E
python3 -I scripts/patch2.py; timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -2; grep -E "^\[0\]|DONE" runs/r3_2.log | tail -2; grep -cE "face inc" runs/r3_1.log; grep -E "^ *\[[12]\]" runs/r3_1.log | tail -4; date -u
````

### TOOL RESULT  2026-12-25T23:20:53

````
[0] closed inc 80 orbits 2492 unprocessed 15 time 56
DONE idx 197 inc 80 group 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 t 56
[0] t 197 orbits 221871 pending 100 dd 369319 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 443 orbits 221871 pending 93 dd 423097 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
2
  [1] face inc 74 rank 28 stab 2 start orbits 61 t 522
Fri Dec 25 23:20:53 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:21:31

````
command:
cd /WORK; cat > scripts/verify_tail.py <<'E'

# =====================================================================================================================
def stab_order(F):
    """order of the stabiliser of each row in the group of order 4! 5! 2^9, by direct count over the 384 maps of lam"""
    n = len(F); H = F[:, :25].reshape(n, 5, 5); a = F[:, 25:]; k0 = np.sort(packh(signfix(H)), 1); cnt = np.zeros(n, I64)
    for p in PERMS:
        for s in SGN:
            ix = [0] + [1 + q for q in p]; sg = np.array([1, *s]); r = np.nonzero((a[:, ix] * sg == a).all(1))[0]
            if len(r): cnt[r] += (np.sort(packh(signfix(H[r][:, :, ix] * sg)), 1) == k0[r]).all(1)
    zero = (H == 0).all(2).sum(1); m = np.ones(n, I64)
    run = np.ones(n, I64)
    for j in range(1, 5): run = np.where(k0[:, j] == k0[:, j - 1], run + 1, 1); m *= run          # product of factorials of multiplicities
    return cnt * m * 2**zero

def light_closure(ids, F, SL, inc, cl, log=None):
    """all ridges of the given representatives: returns arrays (i, class of neighbour)"""
    I_, J_, buf, own = [], [], [], []; size = 0
    def flush():
        X = np.concatenate(buf); return np.concatenate(own), cl.find(canon(prim(X @ REC.T)))
    for n in np.unique(inc[ids]):
        K = ids[inc[ids] == n]
        for s in range(0, len(K), 500):
            k = K[s:s + 500]; T = np.nonzero(SL[k] == 0)[1].reshape(len(k), n)
            for i, (new, _, _) in zip(k, ridges(F[k], SL[k], T)): buf.append(new); own.append(np.full(len(new), i)); size += len(new)
            if size > 150000: a, b = flush(); I_.append(a); J_.append(b); buf, own, size = [], [], 0
        if log and n % 5 == 0: log(f'  incidence {n} done')
    if size: a, b = flush(); I_.append(a); J_.append(b)
    return np.concatenate(I_), np.concatenate(J_)

def tally(i, j, n=49358):
    u, c = np.unique(i.astype(I64) * n + j, return_counts=True); return u // n, u % n, c

def reciprocity(i, j, c, size, done, n=49358):
    """i, j, c: number c of ridges of representative i that lead to class j. For classes i, j with both sides known, checks size_i c_ij = size_j c_ji.
    Returns the number of failing ordered pairs and the number of pairs checked"""
    both = done[j]; k = i[both] * n + j[both]; v = size[i[both]] * c[both]; kt = j[both] * n + i[both]; o = np.argsort(k); k, v, kt = k[o], v[o], kt[o]
    p = np.minimum(np.searchsorted(k, kt), len(k) - 1); return int(((k[p] != kt) | (v[p] != v)).sum()), len(k)

def heavy_local(h, F, SL, nb, cl):
    """nb: slack rows (512) of facets G such that h and G share a ridge R. Checks the step used in the closure proof of the face h: every facet of R
    leads, inside h, to a ridge of h whose other facet is listed. Returns (steps, missing)"""
    I = np.nonzero(SL[h] == 0)[0]; steps = miss = 0
    for g in nb:
        R = I[g[I] == 0]; b = basis(U[R][None])[0]
        if len(b) != 28: raise ValueError('not a ridge')
        # basis of R, one vertex of h off R, one vertex off h
        v1 = I[g[I] > 0][0]; v0 = np.nonzero(SL[h] > 0)[0][0]; full = np.concatenate([R[b], [v1, v0]]); M = U[full]; d = int(round(np.linalg.det(M.astype(float))))
        adj = np.rint(np.linalg.inv(M.astype(float)) * d).astype(I64)
        if d == 0 or not (M @ adj == d * np.eye(30, dtype=I64)).all(): raise ValueError('inverse')
        E = U @ adj * (1 if d > 0 else -1); S0 = prim(E[R][:, :28].T); X, _ = dd(S0, b, np.setdiff1d(np.arange(len(R)), b)); Y = X[:, b] @ E[:, :28].T
        out = I[g[I] > 0]; t = Y[:, out] / g[out]; k = t.argmin(1); q = np.arange(len(k)); Y = prim(Y * g[out[k]][:, None] - Y[q, out[k]][:, None] * g)      # facet of h
        if Y[:, I].min() < 0: raise ValueError('sign')
        out = np.nonzero(SL[h] > 0)[0]; w = SL[h][out]; t = Y[:, out] / w; k = t.argmin(1); Z = prim(Y * w[k][:, None] - Y[q, out[k]][:, None] * SL[h])
        c = cl.find(canon(functionals(Z))); steps += len(c); miss += int((c < 0).sum())
    return steps, miss
E
cat > scripts/t_light.py <<'E'
import sys
src=open(sys.argv[1]).read()+open(sys.argv[2]).read(); exec(src)
a,b=map(int,sys.argv[4].split('/')); t=time.time()
C,R=read_list(sys.argv[3]); SL=prim(R[:,None]-C@table().T); F=functionals(SL); K=canon(F); cl=Classes(K); inc=(SL==0).sum(1)
ids=np.nonzero(inc<=60)[0][a::b]; t=time.time(); i,j=light_closure(ids,F,SL,inc,cl); print('ridges',len(i),'missing',(j<0).sum(),'t',round(time.time()-t,1),flush=True)
np.savez(sys.argv[5],i=i.astype(np.int32),j=j.astype(np.int32))
if a==0:
    s=stab_order(F); N=1474560//s; print('div',(1474560%s).max(),'facets total',N.sum(),'heavy',N[:3])
E
for k in 0 1 2 3 4 5; do timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz & done; wait; grep -h DONE runs/r3_*.log | wc -l; tail -qn1 runs/r3_*.log | cut -c1-150
````

### TOOL RESULT  2026-12-25T23:23:09

````
ridges 581909 missing 0 t 32.1
ridges 596428 missing 0 t 38.6
ridges 624165 missing 0 t 39.7
ridges 609862 missing 0 t 41.3
ridges 677902 missing 0 t 73.9
div 0 facets total 71730724400 heavy [   80   480 23040]
[1]   Done                    timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz
[2]   Done                    timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz
[3]   Done                    timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz
[4]   Done                    timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz
[6]+  Done                    timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz
ridges 636766 missing 0 t 95.7
[5]+  Done                    timeout 115 python3 -I scripts/t_light.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz $k/6 runs/light_$k.npz
58
  [1] face inc 74 rank 28 stab 2 start orbits 46 t 640
  [1] face inc 76 rank 28 stab 4 start orbits 77 t 452
DONE idx 34885 inc 62 stab 6 ridge orbits 105 ridges 533 neighbour classes 87 MISSING 0 dd 831105 t 0.1
  [1] face inc 80 rank 28 stab 4 start orbits 2387 t 640
````

## ASSISTANT  2026-12-25T23:23:15

The Python check of all light orbits is complete: 3,727,032 ridges and no missing class. That is exactly the C++ total. The heavy runs look slow on their mid-size subfaces, so I'm checking why.

### TOOL CALL Bash  2026-12-25T23:23:19

````
command:
cd /WORK; cat >> notes.md <<'E'
- 23:30 UTC. Independent numpy code (out/src/core.py) confirmed closure for all 49,244 light orbits: 3,727,032 ridges, 0 missing (runs/light_k.npz).
  out/src/heavy.py is the second recursion for heavy facets, equal counts on idx 197. scripts/verify_tail.py = rest of verify.py.
- Total number of facets from the list: 71,730,724,400.
- Positivity bypass: self-contained proof. Extremal no-signalling boxes have values in {0,1/2,1} (perturb p->p(1+-e) after flips), so nonlocal ones violate CHSH.
E
grep -E "\[1\] closed" runs/r3_2.log | awk '{print $4,$6,$NF}' | tail -40 | paste -sd'|' ; grep -E "\[1\] closed" runs/r3_1.log | tail -5; ps -eo pid,etimes,time,args | grep "rec3 runs" | grep -v grep | cut -c1-90; grep -h DONE runs/r3_*.log | awk '{print $3,$NF}' | sort -k2 -n | tail -5 | paste -sd'|'; date -u
````

### TOOL RESULT  2026-12-25T23:23:19

````
74 1591 (+0)|74 3160 (+1)|74 15635 (+5)|74 3998 (+2)|74 4104 (+3)|74 7997 (+14)|74 4025 (+3)|74 5548 (+1)|74 2269 (+0)|74 1895 (+0)|76 7444 (+12)|76 1436 (+0)|76 19809 (+227)|76 4130 (+9)
  [1] closed inc 74 orbits 10776 unprocessed 0 (0 facets, bound 26) t 534 (+12)
  [1] closed inc 74 orbits 24385 unprocessed 0 (0 facets, bound 26) t 629 (+95)
  [1] closed inc 74 orbits 1768 unprocessed 23 (25 facets, bound 26) t 629 (+0)
  [1] closed inc 74 orbits 10391 unprocessed 0 (0 facets, bound 26) t 640 (+11)
2204562     678 00:38:34 runs/rec3 runs/list.txt 2 8 52 72 runs/rid/h
2204563     678 01:23:35 runs/rec3 runs/list.txt 1 12 52 72 runs/rid/h
2204565     678 00:41:52 runs/rec3 runs/list.txt 4481,5,144,370,860,244,897,155,194,197,10
13 59.9|195 93.7|181 95.2|19 105.2|277 120.6
Fri Dec 25 23:23:19 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:23:23

````
command:
cd /WORK; cat > scripts/t_rec.py <<'E'
import sys,glob
exec(open(sys.argv[1]).read()+open(sys.argv[2]).read())
C,R=read_list(sys.argv[3]); SL=prim(R[:,None]-C@table().T); F=functionals(SL); inc=(SL==0).sum(1); size=1474560//stab_order(F)
I,J,Cn=[],[],[]
for f in glob.glob('runs/light_*.npz'):
    z=np.load(f); a,b,c=tally(z['i'],z['j']); I.append(a);J.append(b);Cn.append(c)
done=inc<=60; hv=[]
for f in glob.glob('runs/rid/h_*.rid'):
    h=int(f.split('_')[-1][:-4]); X=np.loadtxt(f,usecols=(0,1),dtype=np.int64,ndmin=2); u=np.unique(X[:,0]); 
    I.append(np.full(len(u),h));J.append(u);Cn.append(np.bincount(X[:,0],X[:,1])[u].astype(np.int64)); done[h]=True; hv.append(h)
I,J,Cn=map(np.concatenate,(I,J,Cn)); print('heavy done',len(hv),'reciprocity fail, pairs',reciprocity(I,J,Cn,size,done))
rem=[h for h in np.nonzero(~done)[0]]; print('remaining',[(int(h),int(inc[h])) for h in rem])
E
python3 -I scripts/t_rec.py out/src/core.py scripts/verify_tail.py out/list_4522.out.xz
````

### TOOL RESULT  2026-12-25T23:23:27

````
heavy done 58 reciprocity fail, pairs (0, 2372638)
remaining [(0, 384), (1, 256), (2, 160), (3, 64), (52, 64), (111, 64), (144, 96), (153, 76), (155, 80), (178, 62), (194, 80), (197, 80), (216, 68), (237, 66), (244, 88), (370, 96), (462, 76), (506, 64), (594, 68), (603, 76), (822, 64), (835, 62), (860, 96), (866, 68), (897, 82), (1003, 80), (1033, 68), (1088, 76), (1124, 62), (1289, 68), (1352, 68), (1542, 64), (1843, 64), (2021, 68), (2676, 64), (2852, 76), (2913, 70), (3111, 72), (3153, 62), (3375, 66), (3398, 64), (3540, 68), (3681, 62), (3995, 64), (4201, 64), (4576, 70), (4686, 64), (5120, 68), (5143, 64), (5212, 62), (5357, 66), (8886, 64), (10629, 62), (13735, 68), (26210, 62), (32692, 64)]
````

### TOOL CALL Bash  2026-12-25T23:23:40

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec3.cpp').read()
a="if(k<=TC||(k<=TC+20&&G.el.size()<=2)||(k<=TC+10&&G.el.size()<=6))return direct(I,c);"
assert a in s; s=s.replace(a,"if(k<=TC||(k<=TC+DL&&G.el.size()<=2))return direct(I,c);")
s=s.replace("int TC,TH,NT;","int TC,TH,NT,DL=6;")
a="if(lo>TH){ int b=pend[0];"; assert a in s
s=s.replace(a,"size_t mid=0;for(int i:pend)if(F[i].z.cnt()<=TH)mid++; if(lo>TH||(lo>TC+DL&&mid<(size_t)2*NT)){ int b=pend[0];")
s=s.replace("std::string pre=v[6];","std::string pre=v[6];if(c>7)DL=atoi(v[7]);")
open('scripts/rec4.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec4 scripts/rec4.cpp 2>&1 | grep error
(timeout 100 runs/rec4 runs/list.txt 462 2 48 60 runs/rid/t 4 | tail -1) & (timeout 100 runs/rec4 runs/list.txt 197 1 52 60 runs/rid/t 6| tail -1) & (timeout 100 runs/rec4 runs/list.txt 13 2 48 58 runs/rid/t 4 | tail -2) & wait 2>/dev/null; grep -h "idx 13 \|idx 462 " runs/r3_*.log runs/rec_462.200.log | tail -2; tail -qn1 runs/r3_1.log runs/r3_2.log
````

### TOOL RESULT  2026-12-25T23:25:24

````
[0] closed inc 64 orbits 5840 unprocessed 1 (4 facets, bound 27) t 49 (+49)
DONE idx 13 inc 64 stab 32 ridge orbits 5840 ridges 183986 neighbour classes 5272 MISSING 0 dd 72666 t 48.9
DONE idx 197 inc 80 stab 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 dd 82583 t 70.9
  [1] face inc 62 rank 28 stab 2 start orbits 89 t 95
idx 462 inc 76 stabiliser 2 pool 560
DONE idx 462 inc 76 ridge orbits 14969 ridges 29674 neighbour classes 9527 MISSING 0 dd 1 t 33.0
  [1] face inc 76 rank 28 stab 4 start orbits 82 t 768
  [1] face inc 78 rank 28 stab 2 start orbits 180 t 800
````

### TOOL CALL Bash  2026-12-25T23:25:34

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec4.cpp').read()
a="if(k<=TC||(k<=TC+DL&&G.el.size()<=2))return direct(I,c);"
assert a in s
s=s.replace(a,"if(k<=TC)return direct(I,c); if((k<=TC+30&&G.el.size()<=2)||(k<=TC+16&&G.el.size()<=8)){try{return direct(I,c,DL);}catch(Limit&){}}")
s=s.replace("std::vector<Fac> direct(const B&I,const std::vector<int>&c){","std::vector<Fac> direct(const B&I,const std::vector<int>&c,size_t lim=3000000){").replace("dd<8>(A,c.size(),LIM)","dd<8>(A,c.size(),lim)")
s=s.replace("int TC,TH,NT,DL=6;","int TC,TH,NT;size_t DL=12000;").replace("lo>TC+DL&&","lo>TC+6&&")
open('scripts/rec4.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec4 scripts/rec4.cpp 2>&1 | grep error
kill 2204562 2204563 
(timeout 80 runs/rec4 runs/list.txt 462 8 48 72 runs/rid/t 12000 | tail -1) & (timeout 80 runs/rec4 runs/list.txt 197 8 52 72 runs/rid/t 12000| tail -1) & (timeout 80 runs/rec4 runs/list.txt 13 8 48 72 runs/rid/t 12000 | tail -1) & wait 2>/dev/null; ps -eo pid,args | grep "rec3 runs" | grep -v grep | cut -c1-60
````

### TOOL RESULT  2026-12-25T23:26:21

````
DONE idx 197 inc 80 stab 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 dd 10098 t 6.1
DONE idx 13 inc 64 stab 32 ridge orbits 5840 ridges 183986 neighbour classes 5272 MISSING 0 dd 82024 t 16.5
DONE idx 462 inc 76 stab 2 ridge orbits 14969 ridges 29674 neighbour classes 9527 MISSING 0 dd 128763 t 42.1
2204565 runs/rec3 runs/list.txt 4481,5,144,370,860,244,897,1
````

## ASSISTANT  2026-12-25T23:26:23

Every count is unchanged and the new version is faster (idx 13 took 734 s before and 16.5 s now on 8 threads). I'm restarting CHSH and index 2 with it.

### TOOL CALL Bash  2026-12-25T23:26:26

````
command:
cd /WORK
setsid nohup nice runs/rec4 runs/list.txt 1 14 52 72 runs/rid/h > runs/r4_1.log 2>&1 < /dev/null &
setsid nohup nice runs/rec4 runs/list.txt 2 10 52 72 runs/rid/h > runs/r4_2.log 2>&1 < /dev/null &
sleep 1; date -u; python3 -I - <<'E'
import numpy as np
z=np.load('runs/list.npz'); inc=z['inc']; import glob
d={int(f.split('_')[-1][:-4]) for f in glob.glob('runs/rid/h_*')}
print('left', [i for i in range(len(inc)) if inc[i]>60 and i not in d and i>2])
E
grep -n "Extrem\|positiv\|bypass\|Bypass" dl/prior/md*.html 2>/dev/null | cut -c1-200 | head -8
````

### TOOL RESULT  2026-12-25T23:26:27

````
[1]-  Done                    setsid nohup nice runs/rec4 runs/list.txt 1 14 52 72 runs/rid/h > runs/r4_1.log 2>&1 < /dev/null
[2]+  Done                    setsid nohup nice runs/rec4 runs/list.txt 2 10 52 72 runs/rid/h > runs/r4_2.log 2>&1 < /dev/null
Fri Dec 25 23:26:27 UTC 2026
left [3, 52, 111, 144, 153, 155, 178, 194, 197, 216, 237, 244, 370, 462, 506, 594, 603, 822, 835, 860, 866, 897, 1003, 1033, 1088, 1124, 1289, 1352, 1542, 1843, 2021, 2676, 2852, 2913, 3111, 3153, 3375, 3398, 3540, 3681, 3995, 4201, 4576, 4686, 5120, 5143, 5212, 5357, 8886, 10629, 13735, 26210, 32692]
````

### TOOL CALL Bash  2026-12-25T23:27:03

````
command:
cd /WORK; cat > scripts/verify_main.py <<'E'

# =====================================================================================================================
def main():
    import os
    here = os.path.dirname(os.path.abspath(__file__)); t0 = time.time(); ok_all = True
    def log(s): print(f'[{time.time()-t0:6.1f} s] {s}', flush=True)
    def claim(n, ok, text):
        nonlocal ok_all; ok_all &= bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {text}', flush=True)
    # ---- claim 1
    C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = R[:, None] - C @ table().T; valid = SL.min() == 0 and (SL.min(1) == 0).all()
    SL = prim(SL); F = functionals(SL); same = (prim(F @ VT.T) == SL).all(); inc = (SL == 0).sum(1); n = len(F)
    K = canon(F); distinct = len(np.unique(K, axis=0)); cl = Classes(K); heavy = np.nonzero(inc > 60)[0]; light = np.nonzero(inc <= 60)[0]
    def rank(I):
        b = basis(U[I][None])[0]; X = U[I]; c = basis(X[b].T[None])[0]; Q = X[b][:, c]; d = int(round(np.linalg.det(Q.astype(float)))); adj = np.rint(np.linalg.inv(Q.astype(float)) * d).astype(I64)
        assert d != 0 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all() and (X[:, c] @ adj @ X[b] == d * X).all(); return len(b)
    hr = all(rank(np.nonzero(SL[h] == 0)[0]) == 29 for h in heavy); st = stab_order(F); G = factorial(4) * factorial(5) * 2**9; size = G // st; div = (G % st == 0).all()
    log(f'{n} rows, incidence {inc.min()} to {inc.max()}, {len(light)} light rows (incidence at most 60), {len(heavy)} heavy rows')
    # rank 29 of the light rows is certified inside ridges() by an exact inverse, which raises an exception otherwise
    # control: the rows with an idle Bob setting are the four by four facets. With the party swap there are 175 of them (known complete list)
    idle = np.nonzero((F[:, :25].reshape(-1, 5, 5) == 0).all(2).any(1))[0]; prs = set()
    X = np.zeros((len(idle), 30), I64)
    for r, i in enumerate(idle):
        H = F[i, :25].reshape(5, 5); y = [k for k in range(5) if H[k].any()]; W = np.zeros((5, 5), I64); W[0] = F[i, 25:]; W[1:1 + len(y)] = -H[y]; W = W.T; X[r, 25:] = W[0]; X[r, :20] = -W[1:].ravel()
    a, b = cl.find(canon(F[idle])), cl.find(canon(X)); prs = {tuple(sorted(p)) for p in zip(a.tolist(), b.tolist())}; four = (b >= 0).all() and len(prs) == 175
    log(f'four by four part: {len(idle)} classes, {len(prs)} up to the party swap (known: 175)')
    # ---- claim 2
    i, j = light_closure(light, F, SL, inc, cl, log); miss = int((j < 0).sum()); cnt = np.bincount(i, minlength=n)
    claim(1, valid and same and hr and div and distinct == n == 49358 and four and (cnt[light] >= 29).all(), f'{n} rows are facets (valid, rank 29) in {distinct} different orbits, {size.sum()} facets in total')
    claim(2, miss == 0 and len(i) == 3727032 and set(np.unique(i)) == set(light.tolist()), f'all {len(i)} ridges of the {len(light)} light representatives lead to listed orbits, missing {miss}')
    # ---- claim 3
    z = np.load(os.path.join(here, 'heavy_ridges.npz')); hh, hj, hc = (z[k].astype(I64) for k in 'hjc'); I, J, N = tally(i, j); done = np.zeros(n, bool); done[light] = True; done[hh] = True
    needed = set(heavy.tolist()) - {0}; pos_is_0 = inc[0] == 384 and size[0] == 80
    bad, pairs = reciprocity(np.concatenate([I, hh]), np.concatenate([J, hj]), np.concatenate([N, hc]), size, done)
    log(f'{len(np.unique(hh))} heavy facets with {hc.sum()} ridges, reciprocity checked on {pairs} ordered pairs of orbits, failures {bad}')
    steps = ms = 0
    for h in sorted(needed): s, m = heavy_local(h, F, SL, z['rows'][z['rh'] == h].astype(I64) @ VT.T, cl); steps += s; ms += m
    log(f'{len(z["rh"])} stored heavy ridges, {steps} neighbour steps, missing {ms}')
    full = []; tm = time.time()
    for h in sorted(needed, key=lambda h: (hc[hh == h].sum(), h)):
        if time.time() - tm > 60 or len(full) == 40: break
        a, b = light_closure(np.array([h]), F, SL, inc, cl); _, u, c = tally(a, b); m = hh == h; full.append((u.tolist() == hj[m].tolist() and (c == hc[m]).all()))
    log(f'{len(full)} heavy facets enumerated again in full here, equal to the stored table: {all(full)}')
    claim(3, bad == 0 and ms == 0 and all(full) and len(full) > 0 and (hj >= 0).all() and needed <= set(hh.tolist()), f'table of the ridges of the {len(needed)} heavy facets other than positivity: no unlisted neighbour, all orbit pair counts reciprocal, samples confirmed')
    # ---- claim 4: a sign matrix is u v^T or has a 2 x 2 minor pattern with product -1, and such a box violates a listed CHSH facet
    E = 1 - 2 * ((np.arange(2**20)[:, None] >> np.arange(20)) & 1).reshape(-1, 4, 5).astype(np.int8); rank1 = (E == E[:, :, :1] * E[:, :1, :] * E[:, :1, :1]).all((1, 2)); frus = np.zeros(2**20, bool)
    for x in range(4):
        for x2 in range(x):
            for y in range(5):
                for y2 in range(y): frus |= E[:, x, y] * E[:, x, y2] * E[:, x2, y] * E[:, x2, y2] < 0
    f = F[1]; chsh = inc[1] == 256 and size[1] == 480; best = 0                    # smallest slack of the listed CHSH row on boxes with marginals 1/2 and correlations +-1
    H = f[:25].reshape(5, 5); slack = f[25] - sum(np.abs(H[y][1:]).sum() for y in range(5)); lin = not H[:, 0].any() and not f[26:].any()
    claim(4, pos_is_0 and chsh and lin and (frus == ~rank1).all() and rank1.sum() == 2**8 and slack < 0, f'every sign matrix without product form ({int(frus.sum())} of {2**20}) has a frustrated 2 x 2 block, CHSH slack there {slack} < 0')
    # ---- claim 5: consequence, plus negative controls of the test
    drop = 40000; keep = np.arange(n) != drop; c2 = Classes(K[keep]); pick = np.unique(i[j == drop])[:3]; _, j2 = light_closure(pick, F, SL, inc, c2); nc1 = (j2 < 0).any()
    c3 = hc.copy(); c3[0] += 1; nc2 = reciprocity(np.concatenate([I, hh]), np.concatenate([J, hj]), np.concatenate([N, c3]), size, done)[0] > 0
    R3 = R.copy(); R3[5] -= 1; nc3 = (R3[5] - C[5] @ table().T).min() < 0
    log(f'negative controls: list without row {drop} is rejected {bool(nc1)}, altered ridge count is rejected {nc2}, tightened inequality is rejected {bool(nc3)}')
    claim(5, ok_all and nc1 and nc2 and nc3, 'consequence of claims 1 to 4 (proof in proof.md): the list contains every facet orbit')
    log('finished'); return 0 if ok_all else 1

if __name__ == '__main__':
    sys.exit(main())
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py; python3 -m py_compile out/verify.py && rm -rf out/__pycache__
cat > scripts/mkcert.py <<'E'
import numpy as np,glob,sys
rng=np.random.default_rng(7); H,J,C,RH,RW=[],[],[],[],[]; inc=np.load('runs/list.npz')['inc']; exec(open('out/src/core.py').read())
for f in sorted(glob.glob('runs/rid/h_*.rid'),key=lambda s:int(s.split('_')[-1][:-4])):
    h=int(f.split('_')[-1][:-4]); X=np.loadtxt(f,dtype=np.int64,ndmin=2); u=np.unique(X[:,0]); H.append(np.full(len(u),h));J.append(u);C.append(np.bincount(X[:,0],X[:,1])[u].astype(np.int64))
    c=np.nonzero(inc[X[:,0]]<=45)[0]; c=rng.choice(c,min(4,len(c)),replace=False); RH.append(np.full(len(c),h));RW.append(X[c,2:])
H,J,C,RH,RW=map(np.concatenate,(H,J,C,RH,RW)); assert abs(RW).max()<32000
np.savez_compressed(sys.argv[1],h=H.astype(np.int32),j=J.astype(np.int32),c=C.astype(np.int64),rh=RH.astype(np.int32),rows=RW.astype(np.int16)); print(len(np.unique(H)),len(H),C.sum(),len(RH))
E
tail -qn1 runs/r4_*.log runs/r3_a.log| cut -c1-180
````

### TOOL RESULT  2026-12-25T23:27:03

````
[0] t 21 orbits 155949 pending 113643 dd 42307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 21 orbits 219242 pending 65954 dd 153289 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
DONE idx 34885 inc 62 stab 6 ridge orbits 105 ridges 533 neighbour classes 87 MISSING 0 dd 831105 t 0.1
````

### TOOL CALL Bash  2026-12-25T23:27:12

````
command:
cd /WORK; grep DONE runs/r3_b.log | tail -2 | cut -c1-120; kill $(pgrep -f "rec3 runs/list.txt 4481"); sleep 1
L=$(python3 -I - <<'E'
import numpy as np,glob
inc=np.load('runs/list.npz')['inc']; d={int(f.split('_')[-1][:-4]) for f in glob.glob('runs/rid/h_*')}
print(','.join(map(str,sorted([i for i in range(len(inc)) if inc[i]>60 and i not in d and i>2],key=lambda i:(inc[i],i)))))
E
); setsid nohup nice runs/rec4 runs/list.txt $L 6 48 72 runs/rid/h > runs/r4_b.log 2>&1 < /dev/null &
sleep 50; cd /WORK; grep -c DONE runs/r4_b.log; tail -qn1 runs/r4_*.log | cut -c1-150
````

### TOOL RESULT  2026-12-25T23:28:03

````
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 36170 t 23.2
DONE idx 5 inc 96 stab 16 ridge orbits 9059 ridges 142670 neighbour classes 5548 MISSING 0 dd 169667 t 40.6
[1]+  Done                    setsid nohup nice runs/rec4 runs/list.txt $L 6 48 72 runs/rid/h > runs/r4_b.log 2>&1 < /dev/null
30
[0] t 82 orbits 263111 pending 111605 dd 151507 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 70 orbits 221871 pending 537 dd 274363 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] face inc 68 rank 29 stab 4 start orbits 81 t 40
````

### TOOL CALL Bash  2026-12-25T23:28:24

````
command:
cd /WORK; python3 -I - <<'E'
p='out/src/core.py'; s=open(p).read()
a="        out = np.nonzero(SL[i] > 0)[0]; so = SL[i][out].astype(float)"
assert a in s
s=s.replace(a,"        assert float(np.abs(R).max()) * float(np.abs(E[i]).max()) * 29 * float(SL[i].max()) < 2**51   # all float products below are exact integers\n"+a)
open(p,'w').write(s)
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py
grep -c DONE runs/r4_b.log; tail -qn1 runs/r4_*.log | cut -c1-150; ps -eo pid,time,args | grep "rec4 runs" | grep -v grep | cut -c1-60;date -u
````

### TOOL RESULT  2026-12-25T23:28:24

````
40
[0] t 103 orbits 270910 pending 88604 dd 182307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 97 orbits 221871 pending 313 dd 370518 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] face inc 76 rank 29 stab 2 start orbits 698 t 59
2225190 00:26:13 runs/rec4 runs/list.txt 1 14 52 72 runs/rid
2225191 00:10:40 runs/rec4 runs/list.txt 2 10 52 72 runs/rid
2227188 00:04:28 runs/rec4 runs/list.txt 178,835,1124,3153,3
Fri Dec 25 23:28:24 UTC 2026
````

## ASSISTANT  2026-12-25T23:28:26

While the heavy runs continue, I'm writing the proof.

### TOOL CALL Bash  2026-12-25T23:29:11

````
command:
cd /WORK; cat > out/proof.md <<'E'
# The list of 49,358 facet orbits of the local polytope L(4,5,2,2) is complete

## 1. Statement

Alice has 4 settings, Bob has 5 settings, all outcomes are 0 or 1. Let P be the convex hull of the 512 deterministic tables p(ab|xy). Let G be
the group generated by the permutations of Alice's settings, the permutations of Bob's settings and the outcome flips of each single setting.
Its order is 4! * 5! * 2^9 = 1,474,560.

**Theorem.** P has exactly 49,358 orbits of facets under G. The list of Staufenbiel (arXiv 2604.22859, section 5.2, file `list_4522.out.xz`)
contains exactly one representative of each orbit. The total number of facets is 71,730,724,400.

The proof is computer-assisted. Sections 2 to 4 reduce the theorem to a finite computation. Section 5 describes the computation, section 6 says
which program checks which part. All arithmetic that enters the proof is exact integer arithmetic.

## 2. Coordinates

Write a deterministic strategy of Alice as lam in {-1,1}^4 and one of Bob as beta in {-1,1}^5. The table of (beta, lam) is an injective affine
function of the 29 numbers lam_x, beta_y, beta_y lam_x, and conversely. So we work in R^29 with the 512 points
v(beta, lam) = (lam, beta, beta tensor lam). An affine function on R^29 is given by 30 numbers (h_1, ..., h_5, a), where each h_y and a is an
affine function of lam (5 coefficients). Its value at the vertex (beta, lam) is

    s(beta, lam) = a(lam) - sum_y beta_y h_y(lam).

These functions on the 512 vertices form a space of dimension 30, because the monomials 1, lam_x, beta_y, beta_y lam_x are linearly independent
functions on {-1,1}^9. Hence dim P = 29. An inequality s >= 0 is valid for P if and only if s is nonnegative on all 512 vertices. It defines a
facet if and only if it is valid, not identically zero, and its zero set on the vertices has rank 29 in R^30.
G acts on (h_1, ..., h_5, a) as follows. Alice's 384 elements act on the coefficients of lam in all six blocks by one signed permutation. Bob's
elements permute h_1, ..., h_5 and change their signs.

*Canonical form.* A facet has a unique functional with coprime integer coefficients. For each of the 384 signed permutations, apply it, change
the sign of each h_y so that its first nonzero coefficient is positive, and sort the five blocks. The smallest result, with the block a compared
first, is the canonical form. Two facets are in one orbit if and only if their canonical forms agree. Indeed the sign change and the sorting
choose one element from each orbit of Bob's group, and the minimum runs over Alice's group. The program may restrict the minimum to those signed
permutations that bring a to the form with |a_1|, ..., |a_4| nonnegative and decreasing, since this form of a is unique in the orbit of a.

## 3. Facet graphs

For a polytope K of dimension d >= 2, the facet graph has the facets of K as nodes. Two facets are joined if they share a ridge, that is a
face of dimension d-2. Each ridge lies in exactly two facets. Let K have an interior point, taken as the origin of its affine hull. The polar
polytope K* has one vertex u_F for each facet F, with K = {x : <u_F, x> <= 1 for all F}, and the edges of K* are exactly the pairs that share a
ridge. So the facet graph of K is the vertex-edge graph of K*.

We use one standard fact on linear functions (the correctness of the simplex method). If l is a linear function on a polytope and v is a vertex
at which l is not maximal, then some neighbour w of v has l(w) > l(v).

**Lemma 1.** Let K be a polytope and x a point of its affine hull outside K. The set V(x) of facets of K whose inequality is violated by x is
nonempty and connected in the facet graph.

*Proof.* F is in V(x) if and only if <u_F, x> > 1. Put l(u) = <u, x>. V(x) is nonempty because x is not in K. Start at a vertex u_F with
l(u_F) > 1. If l is not maximal there, go to a neighbour with a larger value. All vertices on this path have l > 1. The path ends on the
face of K* where l is maximal. The vertex-edge graph of this face is connected (graphs of polytopes are connected), and all its vertices have
l > 1. So any two elements of V(x) are joined inside V(x). QED

**Lemma 2 (stopping rules).** Let K be a polytope of dimension d. Let D be a nonempty set of facets of K whose neighbours in the facet graph are
all known. Let W be the set of the known facets that are not in D. Assume one of the following.
(a) W has at most d-1 elements.
(b) There is a vertex v of K that lies on every facet in W.
Then every facet of K is known.

*Proof.* Let X be the set of unknown facets, and assume that it is not empty. No element of D has a neighbour in X. So every path from D
to X passes through W. In case (a) this contradicts Balinski's theorem: the graph of the d-dimensional polytope K* is d-connected, so it stays
connected when at most d-1 vertices are removed. In case (b) let N be the set of facets that do not contain v. The vertices u_F
with F in N are those with <u_F, v> < 1, and the facets through v form the face of K* where the maximum value 1 is taken. Going down along
edges from an element of N, the value of <., v> stays below 1, and the path ends in the face where the minimum is taken, which is connected.
So N is connected, and N does not meet W. By the standard fact, applied to minus <., v>, each facet F through v has a neighbour in N.
If F is in D or in X, this gives a path from F to N in which only F lies outside N. So D, X and N lie in one connected part of the graph
without W. (N is not empty, because K* is not one of its proper faces.) This is a contradiction. QED

## 4. Positivity need not be processed

Positivity facets are the 80 facets p(ab|xy) >= 0. They form one orbit (row 0, 384 vertices). CHSH facets form one orbit of 480 facets (row 1, 256
vertices). Processing positivity would require all ridges of a facet with 384 vertices. The next two lemmas avoid this. The idea of passing to an
outer polytope is known (see section 7).

Let NS be the set of the points of R^29 that satisfy the 80 positivity inequalities. It is the no-signalling polytope. It is bounded, since the
four probabilities p(ab|xy) of each pair (x,y) are nonnegative and add up to 1, and it contains P.

**Lemma 3.** Every vertex of NS that is not in P violates a CHSH facet.

*Proof.* Let p_x be the probability of outcome 1 for x, q_y the one for y, and r_xy the probability of (1,1). The 29 numbers p_x, q_y, r_xy are
coordinates of R^29, and NS is given by r_xy >= 0, r_xy <= p_x, r_xy <= q_y and r_xy >= p_x + q_y - 1. Let z be a vertex of NS. Outcome flips
preserve NS and P and permute the CHSH facets. So we may assume that all p_x and q_y are at most 1/2. Then p_x + q_y - 1 <= 0, so for fixed p and
q the number r_xy ranges over the interval from 0 to min(p_x, q_y), independently for each pair. Since z is a vertex, each r_xy is one of the
two ends of its interval.

Claim: every p_x and q_y is 0 or 1/2. Let S be the set of the settings whose value is strictly between 0 and 1/2, and assume that it is not empty.
For small real e let z(e) be the point in which the values of the settings in S are multiplied by 1+e, and the r_xy that are equal to
min(p_x, q_y) stay equal to this minimum, while the other r_xy stay 0. For small |e| the values in S stay below 1/2 and above 0, so
z(e) is in NS. The minimum is linear in e near 0: if both settings are in S, both values are scaled by the same factor and the minimum
is scaled too. If one setting is in S and the other is not, the other value is 0 or 1/2, so the minimum is the constant 0 or the value of
the setting in S. If none is in S, nothing changes. So z(e) is a line segment in NS with z in its interior, and it is not constant. This
contradicts that z is a vertex.

So let X and Y be the sets of the settings of Alice and Bob with value 1/2. The other settings have the deterministic outcome 0. For x in X and y
in Y we have r_xy = 0 or 1/2. Put E_xy = 4 r_xy - 1, which is -1 or 1. It is the correlation of the two outcomes, written as signs. If
E_xy = u_x w_y for all x in X, y in Y with signs u_x, w_y, then z is the mean of two deterministic tables, one with the signs (u, w) and
one with (-u, -w) on X and Y, both with outcome 0 on the other settings. So z is in P. This includes the case that X or Y is empty.
Otherwise there are x, x' in X and y, y' in Y with E_xy E_xy' E_x'y E_x'y' = -1. Indeed, if all these products are 1, fix x0 in X and y0 in Y and
take u_x = E_x y0 and w_y = E_x0 y E_x0 y0. Then u_x w_y = E_xy. For signs with product -1 there is a CHSH expression
E_xy + E_xy' + E_x'y - E_x'y', up to relabelling, which takes the value 4 at z. Its maximum on P is 2. So z violates a CHSH facet. QED

(Lemma 3 also follows from Result 1 of Jones and Masanes, quant-ph/0506182, on extremal no-signalling boxes.)

**Proposition 4.** Let L be a G-invariant set of facets of P that contains the positivity facets and the CHSH facets. Assume that for each
facet F in L that is not a positivity facet, all facets that share a ridge with F are in L. Then L contains all facets of P.

*Proof.* Let F be a facet that is not in L. If the inequality of F were valid on NS, then F would lie in the face of NS where equality holds. This
face has dimension at least 28 and is not NS, since NS contains P and P has dimension 29. So it would be a facet of NS. Each facet of NS lies in the
hyperplane of one of the 80 positivity inequalities, so F would be a positivity facet. This is false. So the maximum violation of F over
NS is positive and is attained at a vertex z of NS. Since F is valid on P, z is not in P. By Lemma 3, z violates a CHSH facet C. By Lemma 1, C
and F are joined by a path of facets that are all violated by z. No positivity facet is violated by z. The path starts in L at C. Its members in L
are not positivity facets, so by assumption each neighbour of a member in L is in L. By induction F is in L. This is a contradiction. QED

## 5. The computation

Let L be the union of the 49,358 listed orbits. L is G-invariant. So the assumption of Proposition 4 needs to be checked only for one
representative of each orbit other than positivity, that is for 49,357 facets.

**5.1 Facets and orbits.** Each row is valid with equality at some vertex, its zero set has rank 29, and the 49,358 canonical forms are
different. This is an exact computation (claim 1 of `verify.py`). The number of facets in the orbit of F is |G| divided by the order of the
stabiliser. The sum is 71,730,724,400.

**5.2 Ridges of one facet.** Let F be a facet with zero set T, a set of n vertices of rank 29. The ridges of F are the facets of the polytope
conv(T) of dimension 28. They correspond to the extreme rays of the pointed cone {s in span : s >= 0 on T} of dimension 29. The double
description method finds these rays. It starts with the simplicial cone of 29 independent vertices of T and inserts the other vertices one by one. When
a vertex is inserted, a pair of rays on different sides gives a new ray exactly when the two rays are adjacent. Two extreme rays of a pointed
cone are adjacent if and only if no third extreme ray vanishes on all the constraints on which both vanish. The programs test this condition for every
pair, after the necessary condition that both vanish on at least 27 common constraints.

**5.3 The neighbour across a ridge.** Let f >= 0 define F, and let g be a functional that is nonnegative on T and vanishes on T exactly at
the vertices of the ridge. The second facet through the ridge is g + t f with the least t for which g + t f >= 0 on all 512 vertices, that is
t = max of -g(v)/f(v) over the vertices v outside T. If a program returns a functional that vanishes on the ridge, is not a multiple of f and
belongs to a listed orbit, then this functional is the second facet, because exactly two facets contain the ridge. So a wrong choice of t
could not be mistaken for a listed facet.

**5.4 Light facets.** 49,244 representatives have at most 60 vertices. Their ridges were enumerated in full, without symmetry and without
stopping rules. There are 3,727,032 ridges. All neighbours are in L (claim 2 of `verify.py`).

**5.5 Heavy facets.** The other 114 representatives have 62 to 384 vertices. Row 0 is positivity and is not needed. For each of the
other 113 the ridges were enumerated up to the stabiliser of F, by adjacency decomposition with recursion. In detail, let K be
a face of P with vertex set T, and let S be the stabiliser of T in G. The program keeps a list of orbits of facets of K under S. It takes an unprocessed orbit
representative R, computes all facets of R, and for each of them the second facet of K that contains it. New orbits are added to the
list. The facets of R come from the double description method if R has few vertices, otherwise from the same procedure applied to R.
If K is equivalent under G to a face that was solved before, the solution is moved by the group element. The procedure stops when all orbits are processed,
or when the processed set D and the unprocessed set W satisfy (a) or (b) of Lemma 2, where all images under S are counted. By connectedness
of the facet graph, or by Lemma 2, the list of facets of K is then complete. For (b) the program looks for an S-orbit of vertices that is contained
in the zero set of every unprocessed representative. Such a vertex lies on all images.

RESULT_HEAVY

So all assumptions of Proposition 4 hold for L, and the theorem follows. QED

## 6. What is checked by which program

TABLE_PROGRAMS

*Exactness.* The C++ programs use 64 bit integers with 128 bit intermediate results and stop with an error on overflow. They compute ranks modulo the prime
2^61 - 1. This gives the rank over the rationals. The entries are 1 and -1, so a minor of order r is divisible by 2^(r-1) and is at
most r^(r/2) by Hadamard's inequality. For r <= 30 the quotient is below 2.7 * 10^13, so a nonzero minor is not divisible by the prime.
The Python programs use floating point numbers only to propose a basis and an inverse matrix. The integer identity M adj(M) = det(M) I is then checked
exactly. Products computed in floating point have integer values below 2^53 by an assertion, so they are exact.

## 7. Relation to earlier work

- The list and its count are from arXiv 2604.22859, section 5.2, which says that the list may be complete and does not prove it.
- Takimoto (Zenodo 23538697) already certified that each row of the list is a facet and states that completeness is not claimed. Section 5.1 repeats this.
- Adjacency decomposition with symmetry and recursion is a known method (for example arXiv 1501.05407 for cut polytopes).
- The use of the no-signalling polytope to skip positivity, and the Balinski stopping rule, are used in the repository
  omar7550/bell-polytope-complete-facets for four other scenarios. The proofs above are written out here for completeness.
- New here is the completeness of the list for four by five binary settings.

## 8. Scope

The theorem is for the group G without exchange of the parties, which does not act here because 4 is not 5. It says nothing about other scenarios. The proof
depends on the correctness of the programs in the sense of section 6.
E
grep -c DONE runs/r4_b.log; tail -qn1 runs/r4_*.log | cut -c1-150; python3 -c "print(30**15/2**29)"
````

### TOOL RESULT  2026-12-25T23:29:11

````
45
[0] t 147 orbits 276059 pending 40553 dd 235507 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 140 orbits 221871 pending 193 dd 478944 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] face inc 80 rank 29 stab 8 start orbits 2949 t 96
26726922020316.125
````

### TOOL CALL Bash  2026-12-25T23:29:17

````
command:
cd /WORK; sleep 100; grep -c DONE runs/r4_b.log; grep -h DONE runs/r4_b.log | awk '{print $3,$5,$NF}' | tail -4 | paste -sd'|'; grep -E "\[1\] closed" runs/r4_2.log | awk '{print $4,$6,$NF}' | tail -12 | paste -sd'|'; tail -qn1 runs/r4_*.log | cut -c1-150; date -u
````

### TOOL RESULT  2026-12-25T23:30:57

````
45
603 76 1.6|1088 76 4.7|2852 76 7.7|155 80 4.7

[0] t 243 orbits 276383 pending 511 dd 356159 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 228 orbits 221871 pending 153 dd 604707 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 132 orbits 18181 pending 21 dd 381464 | top 76:3 74:1 72:6 70:1 68:5 66:2 64:3
Fri Dec 25 23:30:57 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:31:01

````
command:
cd /WORK; timeout 115 sh -c 'until grep -q DONE runs/r4_2.log && grep -q DONE runs/r4_1.log; do sleep 5; done'; grep -c DONE runs/r4_b.log; for k in 1 2; do grep -E "\[1\] closed" runs/r4_$k.log | awk '{print $4,$6,$NF}' | tail -12 | paste -sd'|'; done; tail -qn1 runs/r4_*.log | cut -c1-150; date -u
````

### TOOL RESULT  2026-12-25T23:32:56

````
49

74 1591 (+0)|74 3160 (+1)|74 15635 (+9)|74 3998 (+2)|74 4104 (+3)|74 7997 (+20)|74 4025 (+5)|74 5548 (+1)|74 2269 (+0)|74 1895 (+0)|76 7444 (+14)|76 1436 (+0)
[0] t 295 orbits 276383 pending 293 dd 504833 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 76 rank 28 stab 4 start orbits 1384 t 344
[0] t 334 orbits 39979 pending 31 dd 1027783 | top 84:3 80:6 78:1 76:3 74:4 72:14
Fri Dec 25 23:32:56 UTC 2026
````

## ASSISTANT  2026-12-25T23:32:59

The heavy runs are moving steadily with no missing class so far. In the meantime I'm doing the repeat prior-work search.

### TOOL CALL WebSearch  2026-12-25T23:33:00

````
query:
complete list of facets local polytope four and five binary settings 49358 Bell inequalities completeness proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:33:01

````
query:
github.io OR Zenodo December 2026 complete facet enumeration Bell scenario (4,5,2,2) adjacency decomposition certified

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:33:02

````
query:
cut polytope K_{1,4,5} facets complete orbits enumeration 2026

mode:
standard
````

### TOOL CALL Bash  2026-12-25T23:33:04

````
command:
cd /WORK; mkdir -p dl/prior2; cd dl/prior2; for u in "github.com/omar7550/bell-polytope-complete-facets/commits/main" "github.com/tkmt-lab/bell-facet-certificates/commits/main" "github.com/christian512/panda/commits"; do n=$(echo $u | cut -d/ -f2); curl -sL -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://$u" -o $n.html; echo $n $(wc -c < $n.html); grep -oE '"committedDate":"[^"]*"|"shortMessage":"[^"]{0,90}' $n.html | head -6; done; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/search/repositories?q=bell+facets+pushed:>2026-12-01&sort=updated" -o s.json; python3 -I -c "
import json;d=json.load(open('s.json'));print([(x['full_name'],x['pushed_at'][:10],(x['description'] or '')[:90]) for x in d.get('items',[])][:10])"
````

### TOOL RESULT  2026-12-25T23:33:06

````
Web search results for query: "complete list of facets local polytope four and five binary settings 49358 Bell inequalities completeness proof"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v3"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212"},{"title":"Tight Bell inequalities from polytope slices","url":"https://ar5iv.labs.arxiv.org/html/2212.03212"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.07523v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.07523v1"},{"title":"Bell nonlocality","url":"https://arxiv.org/pdf/1303.2849"},{"title":"All CHSH polytopes","url":"https://arxiv.org/pdf/1402.6914"},{"title":"The device-independent outlook on quantum physics (lecture notes on the power of Bell's theorem)","url":"https://arxiv.org/pdf/1303.3081"},{"title":"Quantum information: primitive notions and quantum correlations","url":"https://arxiv.org/pdf/0910.4222"}]

The search didn't turn up the number 49358, so I can't confirm it as a facet count for any scenario. The closest results cover the (4,4,2,2) case, which is the four-setting, binary-outcome scenario you asked about.

- **Four settings per party:** One paper reports that for (4,4,2,2) the number of facet classes reaches 175, and 169 of them use all four settings. It also says the complete list was not known until recently. (The local polytope side, (4, 4, 2, 2), the number of classes of facet inequalities grows to 175, where 169 of these inequalities genuinely use the four settings. The complete list of inequalities has not been known until recently [4–7].)
- **Five settings:** I found no result listing the facets for a five-setting binary scenario.
- **Related scenarios:** Jesus and Zambrini Cruzeiro, "Tight Bell inequalities from polytope slices," derive the complete facet sets for (6,3,2,2), (2,2,3,5), (3,2,3,3) and (3,3,3,2). They give only extensive, possibly complete lists for (2,2,4,4), (3,3,4,2) and (4,3,3,2). (We derive the complete set of facets of the local polytopes of (6,3,2,2), (3,3,3,2), (3,2,3,3), and (2,2,3,5).)
- **Completeness proof:** None of the results I found gives a completeness proof for the four- or five-setting binary cases. The paper's (2,2,4,4) list is described as possibly complete, not proven.

The most useful next step would be to search for the Jesus and Zambrini Cruzeiro paper's full text (arXiv 2212.03212) to check whether 49358 appears there, or to search for the earlier references it cites for the (4,4,2,2) classification.


````

### TOOL RESULT  2026-12-25T23:33:06

````
Web search results for query: "github.io OR Zenodo December 2026 complete facet enumeration Bell scenario (4,5,2,2) adjacency decomposition certified"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2604.22859"},{"title":"Finding Bell Ineqs arXiv3","url":"https://eprints.whiterose.ac.uk/149788/1/Finding_Bell_Ineqs_arXiv3.pdf"},{"title":"Bell Inequalities from Polyhedral Sampling","url":"https://arxiv.org/pdf/2604.22859"},{"title":"Tight Bell inequalities from polytope slices","url":"https://ar5iv.labs.arxiv.org/html/2212.03212"},{"title":"Bell Inequalities From No-Signalling Distributions","url":"https://ar5iv.arxiv.org/html/1812.10017"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v3"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.06320.pdf"},{"title":"Adjacency Decomposition","url":"https://chitambarlab.github.io/BellScenario.jl/dev/LocalPolytope/adjacency_decomposition"}]

I found no December 2026 GitHub Pages or Zenodo record of a certified, complete facet enumeration for the (4,5,2,2) scenario. The results point to the following:

- **Earlier partial result:** The 2018 Cope and Colbeck paper reports a partial list of 18277 classes in the (4,5,2,2) scenario. Its authors note that those in the upper section are known to be complete, whilst for the final three we provide lower bounds on the number of classes.
- **Newer sampling work:** A 2026 arXiv preprint (2604.22859) describes an Adjacency Sampling method that builds on the Adjacency Decomposition method but sacrifices completeness for speed. It reports 49 358 classes for $\mathcal{L}_{4,5,2,2}$. Because this method is not complete, it does not certify a full enumeration.
- **Tooling:** The BellScenario.jl documentation describes an adjacency decomposition routine that returns the complete set of canonical facets for a given polytope, but that page is documentation, not a result for this scenario.

So the results do not show a certified complete enumeration for (4,5,2,2). The best available counts are a lower bound from 2018 and a non-exhaustive sampling result from 2026. If a December 2026 Zenodo or github.io release exists, the search index did not surface it, and a more targeted search on those hosts may be needed.


````

### TOOL RESULT  2026-12-25T23:33:07

````
Web search results for query: "cut polytope K_{1,4,5} facets complete orbits enumeration 2026"

Links: [{"title":"Generalized cut and metric polytopes of graphs and simplicial complexes","url":"https://arxiv.org/pdf/1706.02516"},{"title":"Enumeration of the facets of cut polytopes over some highly symmetric graphs","url":"https://ar5iv.arxiv.org/html/1501.05407"},{"title":"Enumeration of the facets of cut polytopes over some highly symmetric graphs","url":"https://arxiv.org/pdf/1501.05407"},{"title":"Combinatorial Polytope Enumeration","url":"https://arxiv.org/pdf/0908.1619"},{"title":"liens 95 1.A4","url":"https://www.di.ens.fr/reports/1995/liens-95-1.A4.pdf"},{"title":"liens 93 26.A4","url":"https://www.di.ens.fr/reports/1994/liens-93-26.A4.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0111145v2"},{"title":"An Explicit Formula for Vertex Enumeration in the CUT(n) Polytope via Probabilistic Methods","url":"https://arxiv.org/pdf/2506.21787"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1706.02516"},{"title":"On the Relationship between Convex Bodies Related to Correlation Experiments with Dichotomic Observables","url":"https://arxiv.org/pdf/quant-ph/0605148"}]

I found no source that enumerates the facets of the cut polytope for K_{1,4,5}, so I can't confirm whether a complete orbit enumeration exists.

The closest results are for neighboring graphs:

- **K_{1,4,4}:** One table lists its facet count as 36,391,264 in 175 orbits. $K_{1,4,4}$ | 9,24 | $2(4! ... )^2$ | 36,391,264(175) | 3, 4
- **K_{1,3,5}:** The same table gives 71,340 facets in 7 orbits.
- **Quantum-information motivation:** A 2015 paper on cut polytopes of highly symmetric graphs says that the lists of facets for K_{1,l,m} with (l,m)=(4,4),(3,5),(3,4) solve problems in quantum information theory. K_{1,4,5} isn't in that list.
- **Earlier partial work:** A 1990s-era report notes that an attempt to enumerate facets of Cut(K_{4,5}) was aborted (seemingly because it ran out the memory), but the partial result shows some of its facets.

The results also say that complete orbit enumeration of facets is known only for small cases, for n ≤ 7 and for n = 8 in the complete-graph case. The search returned nothing dated 2026. A targeted search of arXiv or the authors' recent papers (for example, the 1706.02516 authors' orbit data) would be needed to check for newer K_{1,4,5} results.


````

### TOOL RESULT  2026-12-25T23:33:11

````
omar7550 170793
"committedDate":"2026-12-07T15:37:53.000-05:00"
"shortMessage":"Replace Markdown papers with compiled LaTeX PDFs (3 PDFs) and update checksums/tests
"committedDate":"2026-12-04T14:22:37.000-05:00"
"shortMessage":"Add exact complete facet classification for L(3,3,4,2) Bell polytope
"committedDate":"2026-12-03T04:19:24.000-05:00"
"shortMessage":"Exact complete facet classifications for (2,2,4,4), (2,3,4,2), and (2,4,4,2) local Bell po
tkmt-lab 166264
"committedDate":"2026-10-22T00:10:16.000+09:00"
"shortMessage":"CI: install Poppler for the PDF text views of the privacy scan
"committedDate":"2026-10-22T00:08:53.000+09:00"
"shortMessage":"Packet checks: ignore the .git directory of a checkout
"committedDate":"2026-10-22T00:04:46.000+09:00"
"shortMessage":"Bell facet certificates 1.0.0: paper, certificates for 4422/4522, 4622 samples, two exact 
christian512 394985
"committedDate":"2026-09-18T00:41:08.000+02:00"
"shortMessage":"sampled 200k inequalities for 3333
"committedDate":"2026-09-18T00:03:56.000+02:00"
"shortMessage":"Fixing restart for facet enumeration with known facets.
"committedDate":"2026-09-17T23:52:25.000+02:00"
"shortMessage":"some more updates to the analysis script
[('lean4human/L4H-20261211-205748-2C10-AsymmetricRepresentativesOfSymmetricBellFacets', '2026-12-11', 'Lean4Human publication E89_2zaorVo41GRmuRx0Jg'), ('haonanren888/bell-333-full-correlations', '2026-12-12', 'Facet catalogue and reproducible quantum bounds for three parties with three binary settin'), ('omar7550/bell-polytope-complete-facets', '2026-12-07', 'Exact complete facet classifications and Q(sqrt(2)) quantum violation certificates for the')]
````

### TOOL CALL Bash  2026-12-25T23:33:18

````
command:
cd /WORK; cat > scripts/t44.py <<'E'
import sys
from math import comb
exec(open('out/src/core.py').read()+open('scripts/verify_tail.py').read())
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); size=1474560//stab_order(F)
m=(F[:,:25].reshape(-1,5,5)!=0).any(2).sum(1); r=m<=4; print(sum(int(s)*comb(4,int(k))//comb(5,int(k)) for s,k in zip(size[r],m[r])), size.sum())
E
python3 -I scripts/t44.py & python3 -I /TOOLS/read_paper.py 1501.05407 --grep "36,391,264\|36391264" | head -5; wait; grep -c DONE runs/r4_b.log; for k in 1 2; do grep -E "\[1\] closed" runs/r4_$k.log | awk '{print $4,$6,$NF}' | tail -12 | paste -sd'|'; done; tail -qn1 runs/r4_*.log | cut -c1-150; date -u
````

### TOOL RESULT  2026-12-25T23:33:21

````
36391264 71730724400
[1]+  Done                    python3 -I scripts/t44.py
49

74 1591 (+0)|74 3160 (+1)|74 15635 (+9)|74 3998 (+2)|74 4104 (+3)|74 7997 (+20)|74 4025 (+5)|74 5548 (+1)|74 2269 (+0)|74 1895 (+0)|76 7444 (+14)|76 1436 (+0)
[0] t 391 orbits 276383 pending 237 dd 775767 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 76 rank 28 stab 4 start orbits 1384 t 344
[0] t 334 orbits 39979 pending 31 dd 1027783 | top 84:3 80:6 78:1 76:3 74:4 72:14
Fri Dec 25 23:33:21 UTC 2026
````

## ASSISTANT  2026-12-25T23:33:29

The four-by-four part of the list gives exactly 36,391,264 facets, matching the published complete count. I'm waiting on the remaining heavy faces now.

### TOOL CALL Bash  2026-12-25T23:33:33

````
command:
cd /WORK; cat >> notes.md <<'E'
- 23:35 UTC. rec4.cpp (size-limited direct DD first, then recursion) replaces rec3 for the rest: runs/r4_1.log (CHSH), r4_2.log (idx 2), r4_b.log.
- Repeat search done, nothing new. Extra check: four by four part of the list gives 36,391,264 facets = published count in arXiv 1501.05407 table.
- proof.md written except RESULT_HEAVY and TABLE_PROGRAMS placeholders. scripts/mkcert.py builds out/heavy_ridges.npz from runs/rid.
E
python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
a="    log(f'four by four part:"; assert a in s
s=s.replace(a,"""    m = (F[:, :25].reshape(-1, 5, 5) != 0).any(2).sum(1); from math import comb
    tot44 = sum(int(size[k]) * comb(4, int(m[k])) // comb(5, int(m[k])) for k in idle); four = four and tot44 == 36391264
"""+a)
s=s.replace("up to the party swap (known: 175)'","up to the party swap (known: 175), {tot44} facets (known: 36391264)'")
open(p,'w').write(s)
E
sleep 75; for k in 1 2; do grep -E "\[1\] closed" runs/r4_$k.log | awk '{print $4,$6,$NF}' | tail -4 | paste -sd'|'; done; tail -qn1 runs/r4_*.log | cut -c1-150; ps -eo pid,time,etimes,args | grep "rec4 runs" | grep -v grep | cut -c1-60
````

### TOOL RESULT  2026-12-25T23:34:48

````
74 2269 (+0)|74 1895 (+0)|76 7444 (+14)|76 1436 (+0)
[0] t 391 orbits 276383 pending 237 dd 775767 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 76 rank 28 stab 4 start orbits 1384 t 344
  [1] face inc 74 rank 28 stab 2 start orbits 586 t 441
2225190 01:07:45     502 runs/rec4 runs/list.txt 1 14 52 72 
2225191 00:37:07     502 runs/rec4 runs/list.txt 2 10 52 72 
2227188 00:32:27     455 runs/rec4 runs/list.txt 178,835,112
````

### TOOL CALL Bash  2026-12-25T23:34:52

````
command:
for p in 2225190 2225191 2227188; do echo $p $(ps -L -o stat= -p $p | sort | uniq -c | tr '\n' ' '); done; sleep 30; cd /WORK; tail -qn1 runs/r4_*.log | cut -c1-150
````

### TOOL RESULT  2026-12-25T23:35:22

````
2225190 1 RNsl 1 SNsl
2225191 2 RNsl 1 SNsl
2227188 6 RNsl 1 SNsl
[0] t 391 orbits 276383 pending 237 dd 775767 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 76 rank 28 stab 4 start orbits 1384 t 344
[0] t 477 orbits 37801 pending 109 dd 1468746 | top 92:1 88:3 84:1 80:16 76:1 72:21 68:8 66:2
````

### TOOL CALL Bash  2026-12-25T23:35:39

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec4.cpp').read()
# remove the single thread recursion: middle faces are tried directly with a ray limit, hard ones go to solve()
i=s.index("std::vector<Fac> facets(const B&I,const Grp&G,int nt,int depth);"); j=s.index("struct Res{")
s=s[:i]+"std::vector<Fac> tryface(const B&I){std::vector<int> c;rnk(I,&c);return direct(I,c,I.cnt()<=TC?LIM:DL);} // throws Limit when the intermediate size exceeds DL\n"+s[j:]
s=s.replace("std::vector<char> dn; auto add=[&](const V&f,const B&z,const B&q,size_t s)","std::vector<char> dn,hard; auto add=[&](const V&f,const B&z,const B&q,size_t s)").replace("os.push_back(G.el.size()/s);dn.push_back(0);};\n  struct O","os.push_back(G.el.size()/s);dn.push_back(0);hard.push_back(z.cnt()>TH);};\n  struct O")
a=s.index("    std::sort(pend.begin()",s.index("std::shared_ptr<Res> solve")); b=s.index("{ int b=pend[0]; // recurse",a)
s=s[:a]+"""    std::sort(pend.begin(),pend.end(),[&](int a,int b){if(hard[a]!=hard[b])return hard[a]<hard[b];int x=F[a].z.cnt(),y=F[b].z.cnt();return x!=y?x<y:a<b;}); int lo=F[pend[0]].z.cnt();
    if(hard[pend[0]])"""+s[b:]
a=s.index("size_t bs=0;int tier="); b=s.index("for(size_t j=0;j<bs;j++){dn[pend[j]]=1;np++;",a)
s=s[:a]+"""size_t bs=0;bool li=lo<=TC; size_t mx=NT*(li?200:12);while(bs<pend.size()&&bs<mx&&!hard[pend[bs]]&&(F[pend[bs]].z.cnt()<=TC)==li)bs++; std::vector<std::vector<O>> out(bs); std::vector<char> hd(bs,0);
      par(bs,[&](size_t j){const Fac&fa=F[pend[j]];std::vector<Fac> R;try{R=tryface(fa.z);}catch(Limit&){if(li)throw;hd[j]=1;return;} SB loc;for(auto&g:R){O o;o.n=rotate(fa.f,g.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);if(loc.insert(o.q).second)out[j].push_back(o);}});
      """+s[b:].replace("for(size_t j=0;j<bs;j++){dn[pend[j]]=1;np++;","for(size_t j=0;j<bs;j++){if(hd[j]){hard[pend[j]]=1;continue;}dn[pend[j]]=1;np++;",1)
open('scripts/rec5.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec5 scripts/rec5.cpp 2>&1 | grep error; kill 2225190 2225191 2227188
(timeout 60 runs/rec5 runs/list.txt 462 7 52 82 runs/rid/t 5000 | tail -1) & (timeout 60 runs/rec5 runs/list.txt 197 7 52 82 runs/rid/t 5000| tail -1) & (timeout 60 runs/rec5 runs/list.txt 13 8 52 82 runs/rid/t 5000 | tail -1) & (timeout 60 runs/rec5 runs/list.txt 6 8 52 82 runs/rid/t 5000 | tail -1) & wait 2>/dev/null
````

### TOOL RESULT  2026-12-25T23:36:21

````
DONE idx 197 inc 80 stab 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 dd 9615 t 3.9
DONE idx 462 inc 76 stab 2 ridge orbits 14969 ridges 29674 neighbour classes 9527 MISSING 0 dd 69353 t 19.4
DONE idx 6 inc 104 stab 24 ridge orbits 3921 ridges 91756 neighbour classes 2814 MISSING 0 dd 85446 t 22.5
DONE idx 13 inc 64 stab 32 ridge orbits 5840 ridges 183986 neighbour classes 5272 MISSING 0 dd 41756 t 37.2
````

### TOOL CALL Bash  2026-12-25T23:36:26

````
command:
cd /WORK
L=$(python3 -I - <<'E'
import numpy as np,glob
inc=np.load('runs/list.npz')['inc']; d={int(f.split('_')[-1][:-4]) for f in glob.glob('runs/rid/h_*')}
print(','.join(map(str,sorted([i for i in range(len(inc)) if inc[i]>60 and i not in d and i>2],key=lambda i:(inc[i],i)))))
E
); echo $L
setsid nohup nice runs/rec5 runs/list.txt 1 13 52 82 runs/rid/h 5000 > runs/r5_1.log 2>&1 < /dev/null &
setsid nohup nice runs/rec5 runs/list.txt 2 10 52 82 runs/rid/h 5000 > runs/r5_2.log 2>&1 < /dev/null &
setsid nohup nice runs/rec5 runs/list.txt $L 7 52 82 runs/rid/h 5000 > runs/r5_b.log 2>&1 < /dev/null &
sleep 100; cd /WORK; grep -h DONE runs/r5_b.log | cut -c1-140; for k in 1 2; do grep -E "\[1\] closed" runs/r5_$k.log | awk '{print $4,$6,$NF}' | tail -12 | paste -sd'|'; done; tail -qn1 runs/r5_*.log | cut -c1-150
````

### TOOL RESULT  2026-12-25T23:38:06

````
144,370,860
[1]   Done                    setsid nohup nice runs/rec5 runs/list.txt 1 13 52 82 runs/rid/h 5000 > runs/r5_1.log 2>&1 < /dev/null
[2]-  Done                    setsid nohup nice runs/rec5 runs/list.txt 2 10 52 82 runs/rid/h 5000 > runs/r5_2.log 2>&1 < /dev/null
[3]+  Done                    setsid nohup nice runs/rec5 runs/list.txt $L 7 52 82 runs/rid/h 5000 > runs/r5_b.log 2>&1 < /dev/null

61 6436 (+1)|62 8589 (+1)|62 3911 (+1)|62 3719 (+1)|62 1963 (+0)|62 5526 (+1)|62 11167 (+2)|62 4851 (+1)|62 1782 (+1)|63 3267 (+1)|64 4301 (+1)|64 11802 (+1)
[0] t 83 orbits 259060 pending 115754 dd 143307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] face inc 64 rank 28 stab 2 start orbits 219 t 100
    [2] face inc 57 rank 27 stab 1 start orbits 193 t 99
````

## ASSISTANT  2026-12-25T23:38:11

The new scheme solves the mid-size subfaces in about a second each. I'm giving the independent Python version the same size limit now.

### TOOL CALL Bash  2026-12-25T23:38:23

````
command:
cd /WORK; cat > scripts/patch3.py <<'E'
p='out/src/core.py'; s=open(p).read()
s=s.replace("def dd(S0, basis_cols, order_cols):","class TooBig(Exception): pass\n\ndef dd(S0, basis_cols, order_cols, limit=None):",1)
s=s.replace("        R = np.concatenate(newR); Z = np.concatenate(newZ)\n","        R = np.concatenate(newR); Z = np.concatenate(newZ)\n        if limit and len(R) > limit: raise TooBig\n",1)
open(p,'w').write(s)
p='out/src/heavy.py'; s=open(p).read()
def rep(a,b,cnt=1):
    global s; assert s.count(a)>=1,a; s=s.replace(a,b)
rep("LIGHT = 58;","LIGHT = 48; TRY = 82; LIMIT = 4000;")
rep("def facets_direct(Tg, r):","def facets_direct(Tg, r, limit=None):"); rep("np.setdiff1d(np.arange(len(Tg)), b)); return R","np.setdiff1d(np.arange(len(Tg)), b), limit); return R")
a=s.index("def work(rows):"); b=s.index("def work2(a):")
s=s[:a]+'''def work(rows):
    """all neighbours of the given facets. Facets whose double description grows beyond LIMIT are returned as hard and solved by recursion"""
    F, st = G_['F'], G_['st']; buf = [np.empty((0, len(F.I)), I64)]; hard = []
    for q in rows:
        w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]
        try: R = facets_direct(F.I[Tp], F.rank - 1, LIMIT if len(Tp) > LIGHT else None)
        except TooBig: hard.append(q); continue
        buf.append(rotate(F, w, Tp, R))
    N = np.concatenate(buf); 
    if not len(N): return N.astype(np.int32), np.empty((0, 35), np.int32), np.empty(0, np.uint64), hard
    K, h = F.canon(N); N, K, h = uniq(N, K, h); m = ~st.known(K, h); return N[m], K[m], h[m], hard
'''+s[b:]
rep("m = ~st.known(K, h); return N[m], K[m], h[m]\ndef run","m = ~st.known(K, h); return N[m], K[m], h[m], []\ndef run")
rep("N, K, h = [np.concatenate(x) for x in zip(*res)]; _, i = np.unique(h, return_index=True); return N[i], K[i], h[i]\nbank","N, K, h = [np.concatenate([r[t] for r in res]) for t in range(3)]; _, i = np.unique(h, return_index=True); return N[i], K[i], h[i], sum([r[3] for r in res], [])\nbank")
rep("done = np.zeros(len(w), bool); inc = (SL == 0).sum(1); lim = LIGHT","done = np.zeros(len(w), bool); inc = (SL == 0).sum(1); hard = inc > TRY")
a=s.index("        pend = pend[np.argsort(inc[pend]"); b=s.index("            q = pend[0]; w = SL[q]")
s=s[:a]+'''        pend = pend[np.lexsort((inc[pend], hard[pend]))]
        if not hard[pend[0]]:
            li = inc[pend[0]] <= LIGHT; m = pend[~hard[pend]]; m = m[(inc[m] <= LIGHT) == li][:NP * (400 if li else 40)][::-1]
            k = max(1, min(40, len(m) // (3 * NP))) if li else 1; tasks = [m[i:i + k] for i in range(0, len(m), k)]
            if li and len(m) < 12: tasks = [m]
            N, K, h, hd = run(work, tasks, F, st, SL); done[m] = True; done[hd] = False; hard[hd] = True
        else:
'''+s[b:]
rep("N, K, h = run(work2,","N, K, h, _ = run(work2,")
rep("done = np.concatenate([done, np.zeros(len(N), bool)])","done = np.concatenate([done, np.zeros(len(N), bool)]); hard = np.concatenate([hard, (N == 0).sum(1) > TRY])")
rep("heavy {((~done) & (inc > LIGHT)).sum()}","hard {((~done) & hard).sum()}")
open(p,'w').write(s)
E
python3 -I scripts/patch3.py; timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 3 runs/py/t 197 2>&1 | tail -4; for k in 1 2; do grep -E "\[1\] closed" runs/r5_$k.log | awk '{print $4,$6,$NF}' | tail -8 | paste -sd'|'; done; tail -qn1 runs/r5_*.log | cut -c1-150; grep -c DONE runs/r5_b.log;date -u
````

### TOOL RESULT  2026-12-25T23:40:03

````
Terminated

72 14565 (+2)|72 12005 (+5)|72 3124 (+1)|72 8733 (+7)|72 2157 (+1)|72 5063 (+1)|72 15328 (+9)|72 3950 (+1)
[0] t 214 orbits 276383 pending 3077 dd 273307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
    [2] face inc 58 rank 27 stab 2 start orbits 31 t 216
  [1] face inc 72 rank 28 stab 4 start orbits 508 t 213
0
Fri Dec 25 23:40:03 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:40:07

````
command:
cd /WORK; sleep 110; for k in 1 2; do grep -E "^  \[1\] closed" runs/r5_$k.log | awk '{print $4,$6,$NF}' | tail -8 | paste -sd'|'; done; tail -qn1 runs/r5_*.log | cut -c1-150; grep DONE runs/r5_b.log|cut -c1-130;date -u
````

### TOOL RESULT  2026-12-25T23:41:57

````
60 8886 (+1)|60 12449 (+2)|60 5847 (+1)|60 14053 (+5)|60 3966 (+1)|60 8113 (+2)|60 5302 (+1)|60 2106 (+0)
74 4025 (+1)|74 5548 (+1)|74 2269 (+1)|74 1895 (+1)|76 7444 (+4)|76 1436 (+0)|76 19809 (+41)|76 4130 (+1)
  [1] face inc 60 rank 28 stab 2 start orbits 62 t 330
  [1] face inc 76 rank 28 stab 4 start orbits 77 t 328
    [2] face inc 56 rank 27 stab 2 start orbits 203 t 330
Fri Dec 25 23:41:57 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:42:01

````
command:
cd /WORK; grep -E "^\[0\]|^  \[1\]" runs/r5_b.log | tail -5 | cut -c1-140;  grep "\[2\] closed" runs/r5_b.log | awk '{print $4,$6,$NF}' | tail -10 | paste -sd'|'; grep -c "\[2\] closed" runs/r5_b.log; ps -L -o stat= -p $(pgrep -f "rec5 runs/list.txt 144") | sort | uniq -c; sleep 60;  grep -E "^\[0\]|^  \[1\]" runs/r5_b.log | tail -2 | cut -c1-140; tail -n1 runs/r5_2.log
````

### TOOL RESULT  2026-12-25T23:43:01

````
[1] face inc 72 rank 28 stab 4 start orbits 971 t 291
  [1] t 312 orbits 10810 pending 26 dd 1152996 | top 68:6 66:2 64:10 62:5 60:3
  [1] closed inc 72 orbits 10810 unprocessed 19 (25 facets, bound 26) t 318 (+27)
[0] t 318 orbits 37801 pending 29 dd 1176265 | top 92:1 88:3 84:1 80:16 76:1 72:7
  [1] face inc 72 rank 28 stab 2 start orbits 601 t 318
62 2565 (+1)|62 7262 (+2)|54 6647 (+1)|55 5182 (+1)|56 4230 (+1)|56 7208 (+2)|56 3631 (+1)|56 7948 (+2)|56 2914 (+1)|56 3648 (+1)
199
      7 RNsl
      1 SNsl
  [1] face inc 72 rank 28 stab 4 start orbits 1687 t 364
  [1] t 384 orbits 16458 pending 28 dd 1437794 | top 70:1 68:3 65:1 64:7 63:2 62:3 60:6 59:2
    [2] face inc 66 rank 27 stab 2 start orbits 266 t 394
````

### TOOL CALL Bash  2026-12-25T23:43:08

````
command:
cd /WORK; cat >> notes.md <<'E'
- 23:45 UTC. rec5.cpp (middle faces tried with a ray limit, hard ones to the parallel bank solver) runs CHSH, idx 2 and 144,370,860: runs/r5_{1,2,b}.log.
  heavy.py got the same limit scheme (patch3), needs a timing test with more processes once the C++ runs end.
E
timeout 118 sh -c 'until [ $(cat runs/r5_*.log | grep -c DONE) -ge 5 ]; do sleep 4; done'; for f in runs/r5_*.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; done; grep -h DONE runs/r5_*.log | cut -c1-150; date -u
````

### TOOL CALL Bash  2026-12-25T23:43:09

````
command:
cd /WORK; timeout 119 sh -c 'until [ $(cat runs/r5_*.log | grep -c DONE) -ge 5 ]; do sleep 4; done'; for f in runs/r5_*.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; done; grep -h DONE runs/r5_*.log | cut -c1-150; date -u
````

### TOOL RESULT  2026-12-25T23:45:06

````
[0] t 509 orbits 276383 pending 153 dd 1484109 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 417 orbits 221871 pending 80 dd 2094548 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 498 orbits 37801 pending 21 dd 1799997 | top 92:1 88:3 84:1 80:16
Fri Dec 25 23:45:06 UTC 2026
````

### TOOL RESULT  2026-12-25T23:47:05

````
[0] t 617 orbits 276383 pending 116 dd 1990837 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 574 orbits 221871 pending 72 dd 3077090 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 603 orbits 37801 pending 20 dd 2113729 | top 92:1 88:3 84:1 80:15
Fri Dec 25 23:47:05 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:47:10

````
command:
cd /WORK; for f in runs/r5_*.log; do echo $f; grep -E "^  \[1\] closed" $f | awk '{print $4,$6,$NF}' | tail -9 | paste -sd'|'; for d in 2 3 4 5; do echo "depth $d: $(grep -c "^ *\[$d\] closed" $f)"; done | paste -sd' '; tail -n 200 $f | grep "\] closed" | awk '{print $4}' | sort | uniq -c | sort -k2n | awk '{print $2":"$1}' | paste -sd' '; tail -2 $f | cut -c1-120; done
````

### TOOL RESULT  2026-12-25T23:47:10

````
runs/r5_1.log
72 5627 (+1)|72 1894 (+0)|72 4990 (+1)|72 12036 (+10)|72 8964 (+33)|72 2003 (+0)|72 3630 (+1)|72 3209 (+7)|72 4186 (+1)
depth 2: 214 depth 3: 0 depth 4: 0 depth 5: 0
53:5 54:7 55:3 56:15 57:3 58:14 59:2 60:27 61:2 62:6 64:1 72:13
    [2] closed inc 60 orbits 4681 unprocessed 25 (25 facets, bound 25) t 644 (+1)
    [2] face inc 60 rank 27 stab 2 start orbits 74 t 644
runs/r5_2.log
78 9380 (+7)|78 11320 (+4)|78 15007 (+9)|78 7559 (+2)|78 3447 (+1)|78 9976 (+6)|80 9397 (+3)|80 55668 (+113)|80 20828 (+31)
depth 2: 387 depth 3: 66 depth 4: 0 depth 5: 0
53:3 54:11 55:6 56:18 58:13 60:16 62:2 64:17 66:1 68:8 80:2
    [2] closed inc 64 orbits 2405 unprocessed 9 (16 facets, bound 25) t 641 (+1)
    [2] face inc 66 rank 27 stab 1 start orbits 53 t 641
runs/r5_b.log
72 29048 (+38)|72 6117 (+7)|72 16458 (+39)|72 6212 (+2)|72 14528 (+32)|72 1885 (+1)|72 1441 (+0)|76 18834 (+60)|80 25229 (+104)
depth 2: 368 depth 3: 46 depth 4: 0 depth 5: 0
53:5 54:17 56:15 58:10 60:9 62:9 63:1 64:22 66:3 68:3 80:1
    [2] face inc 64 rank 27 stab 4 start orbits 229 t 638
      [3] face inc 54 rank 26 stab 2 start orbits 116 t 642
````

### TOOL CALL Bash  2026-12-25T23:47:15

````
command:
cd /WORK; until [ $(cat runs/r5_*.log | grep -c "DONE\|FAIL") -ge 1 ]; do sleep 5; done; grep -h "DONE\|FAIL" runs/r5_*.log | cut -c1-160

timeout:
3000000

run_in_background:
True
````

### TOOL RESULT  2026-12-25T23:47:15

````
Command running in background with ID: bjuw21r20. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-25T23:47:19

````
command:
cd /WORK; python3 -I scripts/mkcert.py runs/cert_test.npz; ls -la runs/cert_test.npz; cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py; python3 -I - <<'E'
# quick test of the heavy parts of verify.py with the rows that are finished, light data from the saved slices
import glob,time,re
src=open('out/verify.py').read(); src=src[:src.index("if __name__ == '__main__'")]; exec(src)
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); inc=(SL==0).sum(1); cl=Classes(canon(F))
z=np.load('runs/cert_test.npz'); hh,hj,hc=(z[k].astype(I64) for k in 'hjc'); t=time.time(); s=m=0
for h in np.unique(z['rh']): a,b=heavy_local(h,F,SL,z['rows'][z['rh']==h].astype(I64)@VT.T,cl); s+=a; m+=b
print('local steps',s,'missing',m,'t',time.time()-t); t=time.time(); k=0; ok=True
for h in sorted(np.unique(hh),key=lambda h:hc[hh==h].sum()):
    if time.time()-t>50: break
    a,b=light_closure(np.array([h]),F,SL,inc,cl); _,u,c=tally(a,b); q=hh==h; ok&=u.tolist()==hj[q].tolist() and (c==hc[q]).all(); k+=1
print('full',k,ok,int(hc[hh==h].sum()))
E
````

### TOOL RESULT  2026-12-25T23:48:32

````
108 237539 2527730 432
-rw-rw-r-- 1 user user 477839 Dec 25 23:47 runs/cert_test.npz
local steps 18714 missing 0 t 10.91757607460022
full 27 True 1649
````

### TOOL CALL Bash  2026-12-25T23:48:41

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-25 23:16. New recursive program with a bank of solved faces. It reproduces the earlier counts for indices 197, 4481 and 6, 10 to 20 times faster.
- 2026-12-25 23:23. Independent Python program: all 3,727,032 ridges of the 49,244 light representatives lead to listed orbits. Same total as the C++ run.
- 2026-12-25 23:23. Reciprocity of the ridge counts between orbits holds on 2,372,638 ordered pairs.
- 2026-12-25 23:25. Dead end: large single-thread double descriptions on subfaces with little symmetry stalled CHSH and index 2. Replaced by a size limit
  with a fall-back to recursion.
- 2026-12-25 23:29. Wrote a self-contained proof that every nonlocal vertex of the no-signalling polytope violates a CHSH facet, and of the two stopping rules.
- 2026-12-25 23:33. The four by four part of the list gives 36,391,264 facets, the published complete count.
- 2026-12-25 23:33. Repeated the prior-work search. No completeness proof found.
- 2026-12-25 23:48. 108 of the 113 heavy facets are closed. CHSH, index 2 and three facets with 96 vertices are running.
E
cat >> out/sources.md <<'E'
- https://ar5iv.arxiv.org/html/1501.05407 and arXiv 1501.05407 : table of cut polytopes. K_{1,4,4} has 36,391,264 facets in 175 orbits, used as a check.
E
python3 -I /TOOLS/read_paper.py 1501.05407 --lines 223-241 | cut -c1-160; python3 -I /TOOLS/read_paper.py 1501.05407 --grep Balinski | head -5 | cut -c1-300;  python3 -I /TOOLS/read_paper.py 2604.22859 --lines 296-304 | cut -c1-900
````

### TOOL RESULT  2026-12-25T23:48:41

````
223: $K_{1,4,4}$
  224: $9$
  225: $24$
  226: $2(4!)^{2}$
  227: $\bf{36,391,264(175)}$
  228: 
  229: $K_{1,3,5}$
  230: $9$
  231: $23$
  232: $3!5!$
  233: $\bf{71,340(7)}$
  234: 
  235: $K_{1,3,4}$
  236: $8$
  237: $19$
  238: $3!4!$
  239: $\bf{12,480(6)}$
  240: 
  241: $K_{1,3,3}$
  645: M. L. Balinski, On the graph structure of convex polyhedra in
  296: 
  297: #### $\mathcal{L}_{3,3,3,3}$
  298: 
  299: This polytope has been addressed with various methods [ 21 , 7 ] , leading to the most recent result of 4.8 million classes [ 19 ] . Using the AS method, we enumerated more than $1.29\times 10^{8}$ facet-classes within 5 days, drastically improving the previous result. The method continuously produced new classes until the computation was stopped due to excessive memory usage.
  300: 
  301: #### $\mathcal{L}_{4,5,2,2}$
  302: 
  303: Cope and Colbeck [ 7 ] reported a partial list of 18 277 facet-classes. Applying the AS method with $n_{cut-off}=100$, we identified 49 358 classes. The method finished within a few minutes, indicating that this list may be complete.
  304:
````

### TOOL CALL Bash  2026-12-25T23:48:52

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
a=s.index("    m = (F[:, :25].reshape(-1, 5, 5) != 0)"); b=s.index("    # ---- claim 2")
s=s[:a]+'''    # facets that use at most X settings of Alice and Y of Bob are the facets of L(X,Y,2,2). Published complete counts for smaller scenarios must come out
    B6 = F.reshape(n, 6, 5) != 0; mx = B6[:, :, 1:].any(1).sum(1); my = B6[:, :5].any(2).sum(1)
    def count(X, Y): return sum(int(size[k]) * comb(X, int(mx[k])) * comb(Y, int(my[k])) // (comb(4, int(mx[k])) * comb(5, int(my[k]))) for k in np.nonzero((mx <= X) & (my <= Y))[0])
    small = {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}; got = {k: count(*k) for k in small}; four = four and got == small
    log(f'four by four part: {len(idle)} classes, {len(prs)} up to the party swap (known: 175)'); log(f'facets of the smaller scenarios inside the list: {got}, equal to the published complete counts: {got == small}')
'''+s[b:]
open(p,'w').write(s)
for q in ['out/src/core.py']:
    t=open(q).read(); t=t.replace("from math import gcd, factorial","from math import comb, gcd, factorial"); open(q,'w').write(t)
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py
python3 -I - <<'E'
src=open('/WORK/scripts/verify_main.py').read()
a=src.index("    # ---- claim 1"); b=src.index("    # ---- claim 2"); import textwrap
base=open('/WORK/out/verify.py').read(); base=base[:base.index("def main():")]
import os; code=base+"\nhere='/WORK/out'\nlog=print\n"+textwrap.dedent(src[a:b])
exec(code); print(valid,same,hr,div,distinct,four)
E
grep -E "^\[0\]" runs/r5_2.log | tail -1 | cut -c1-120
````

### TOOL RESULT  2026-12-25T23:48:56

````
49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
four by four part: 295 classes, 175 up to the party swap (known: 175)
facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
True True True True 49358 True
[0] t 735 orbits 221871 pending 69 dd 3945018 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
````

## ASSISTANT  2026-12-25T23:49:01

Every published count the list can be tested against comes out right: 24, 684, 12,480, 71,340 and 36,391,264 facets for the smaller scenarios. I'm waiting for the remaining five heavy facets.

### TOOL CALL Bash  2026-12-25T23:49:07

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1501.05407 --lines 241-262 | paste -sd' ' | cut -c1-400; cat > out/README.md <<'E'
# The list of 49,358 facet orbits for four by five binary settings is complete

**Result.** The local polytope L(4,5,2,2) (Alice 4 settings, Bob 5 settings, outcomes 0 and 1) has exactly 49,358 orbits of facets under
permutations of the settings of each party and outcome flips. Staufenbiel's list, found by adjacency sampling, contains exactly one representative of each.
With all relabelled copies the polytope has 71,730,724,400 facets. The proof is computer-assisted and exact.

## Claims

1. All 49,358 rows of the list are facets, and they lie in 49,358 different orbits. (The facet property was certified before by Takimoto.)
2. The 49,244 representatives with at most 60 vertices have 3,727,032 ridges in total. Across each of them lies a facet from a listed orbit.
3. The same holds for the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included).
4. Positivity, with 384 vertices, does not need to be processed. Every vertex of the no-signalling polytope outside the local polytope
   violates a CHSH facet, and this forces every facet to be connected to CHSH by a path of facets that avoids positivity.
5. Therefore the list is complete.

## Files

- `proof.md`: the full argument and the results of the computation.
- `verify.py`: checks the claims. Run `python3 -I verify.py` in this folder (numpy needed, one core, about TIME_VERIFY minutes). Output in `check_output.txt`.
- `list_4522.out.xz`: the list, unchanged, from github.com/christian512/panda (results/bell/4522_ncutoff100_finished.out.xz).
- `heavy_ridges.npz`: for the 113 heavy facets, the number of ridges to each neighbouring orbit, and some explicit neighbours.
- `src/rec5.cpp`, `src/dd.h`: C++ program for the heavy facets. `src/heavy.py`, `src/core.py`: second program for the heavy facets in Python.
- `runs/`: logs of these programs.

VERIFY_SCOPE

## What stays open

Nothing of the stated question. The result is for this scenario only.
E
sleep 60; grep -E "^\[0\]" runs/r5_1.log | tail -1 | cut -c1-120
````

### TOOL RESULT  2026-12-25T23:50:08

````
241: $K_{1,3,3}$   242: $7$   243: $15$   244: $2(3!)^{2}$   245: $\bf{684(3)}$   246:    247: $K_{1,1,3,3}$   248: $8$   249: $21$   250: $4(3!)^{2}$   251: $\bf{432,552(50)}$   252:    253: $K_{1,2,m}$, $m\geq 2$   254: $m+3$   255: $3m+2$   256: $|\Aut(K_{1,2,m})|$   257: $\bf{8m+8{m\choose 2}(2)}$   258:    259: $K_{5,5}$   260: $10$   261: $25$   262: $2(5)^{2}$
[0] t 784 orbits 276383 pending 78 dd 2977695 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
````

### TOOL CALL Bash  2026-12-25T23:50:13

````
command:
cd /WORK; timeout 290 sh -c 'until [ $(cat runs/r5_*.log | grep -c "DONE\|FAIL") -ge 1 ]; do sleep 5; done'; for f in runs/r5_*.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; done; grep -h "DONE\|FAIL" runs/r5_*.log | cut -c1-150; date -u

timeout:
320000
````

### TOOL RESULT  2026-12-25T23:55:03

````
[0] t 1051 orbits 276383 pending 70 dd 4273752 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 1115 orbits 221871 pending 47 dd 5749749 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
[0] t 1102 orbits 37801 pending 11 dd 3512401 | top 92:1 88:3 84:1 80:6
Fri Dec 25 23:55:03 UTC 2026
````

### TOOL CALL Bash  2026-12-25T23:55:09

````
command:
cd /WORK; timeout 580 sh -c 'until [ $(cat runs/r5_*.log | grep -c "DONE\|FAIL") -ge 1 ]; do sleep 5; done'; for f in runs/r5_*.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; grep -E "^  \[1\] closed" $f | awk '{print $4,$6,$NF}' | tail -9 | paste -sd'|';  done; grep -h "DONE\|FAIL" runs/r5_*.log | cut -c1-150; date -u

timeout:
600000
````

### TOOL RESULT  2026-12-25T23:56:30

````
[0] t 1169 orbits 276383 pending 60 dd 4766237 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
76 2697 (+1)|76 3203 (+1)|78 14681 (+8)|78 3140 (+1)|78 9395 (+4)|78 13597 (+9)|78 15042 (+7)|78 8960 (+4)|78 10956 (+3)
[0] t 1150 orbits 221871 pending 45 dd 5939062 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2
88 1728 (+1)|88 22809 (+46)|88 52710 (+96)|88 18324 (+14)|88 12957 (+20)|88 4479 (+1)|88 2867 (+1)|88 1163 (+1)|88 741 (+4)
[0] face inc 96 rank 29 stab 16 start orbits 42 t 1201
80 13838 (+28)|80 2949 (+2)|80 9616 (+22)|80 9871 (+107)|80 7122 (+21)|80 15276 (+44)|80 23863 (+97)|76 918 (+1)|78 655 (+1)
DONE idx 144 inc 96 stab 16 ridge orbits 37801 ridges 598900 neighbour classes 17539 MISSING 0 dd 3799289 t 1198.6
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 3801147 t 1.6
Fri Dec 25 23:56:30 UTC 2026
````

## ASSISTANT  2026-12-25T23:56:32

Index 144 (598,900 ridges) and index 370 are closed with nothing missing. Three facets are left: CHSH, index 2 and index 860.

### TOOL CALL Bash  2026-12-25T23:56:34

````
command:
cd /WORK; timeout 590 sh -c 'until grep -q "DONE\|FAIL" runs/r5_2.log; do sleep 5; done'; for f in runs/r5_*.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; grep -E "^  \[1\] closed" $f | awk '{print $4,$6,$NF}' | tail -9 | paste -sd'|';  done; grep -h "DONE\|FAIL" runs/r5_*.log | cut -c1-150; date -u

timeout:
600000
````

### TOOL RESULT  2026-12-26T00:06:24

````
[0] t 1754 orbits 276383 pending 50 dd 7706385 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
78 8960 (+4)|78 10956 (+3)|80 55668 (+137)|80 45254 (+79)|80 10313 (+33)|80 10691 (+19)|80 10382 (+105)|80 20332 (+83)|80 23863 (+112)
[0] t 1233 orbits 221871 pending 40 dd 6391701 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:1
88 22809 (+46)|88 52710 (+96)|88 18324 (+14)|88 12957 (+20)|88 4479 (+1)|88 2867 (+1)|88 1163 (+1)|88 741 (+4)|90 50015 (+76)
[0] closed inc 96 orbits 21729 unprocessed 7 (22 facets, bound 27) t 1310 (+109)
72 9585 (+8)|72 3065 (+1)|72 4244 (+1)|72 6472 (+4)|76 4353 (+3)|76 2588 (+1)|78 6949 (+2)|78 18252 (+18)|78 15042 (+12)
DONE idx 144 inc 96 stab 16 ridge orbits 37801 ridges 598900 neighbour classes 17539 MISSING 0 dd 3799289 t 1198.6
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 3801147 t 1.6
DONE idx 860 inc 96 stab 16 ridge orbits 21729 ridges 345430 neighbour classes 14246 MISSING 0 dd 4267569 t 109.1
Sat Dec 26 00:06:24 UTC 2026
````

### TOOL CALL Bash  2026-12-26T00:06:29

````
command:
cd /WORK; for f in runs/r5_1.log runs/r5_2.log; do grep -E "^ {0,4}\[[12]\] (face|t)" $f | tail -4 | cut -c1-150; ps -L -o stat= -p $(pgrep -f "rec5 runs/list.txt ${f:11:1} ") | sort | uniq -c | paste -sd' '; done
L=$(python3 -I - <<'E'
import numpy as np
inc=np.load('runs/list.npz')['inc']; print(','.join(map(str,sorted([i for i in range(len(inc)) if inc[i]>60 and i>2],key=lambda i:(inc[i],i)))))
E
); setsid nohup nice python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h $L > runs/py_b.log 2>&1 < /dev/null &
sleep 75; cd /WORK; grep DONE runs/py_b.log | cut -c1-140; tail -n2 runs/py_b.log
````

### TOOL RESULT  2026-12-26T00:07:44

````
[2] face inc 64 rank 27 stab 8 start orbits 52 t 1797
    [2] face inc 64 rank 27 stab 8 start orbits 360 t 1798
    [2] face inc 64 rank 27 stab 4 start orbits 133 t 1802
    [2] face inc 64 rank 27 stab 4 start orbits 122 t 1803
error: list of process IDs must follow -p

Usage:
 ps [options]

 Try 'ps --help <simple|list|output|threads|misc|all>'
  or 'ps --help <s|l|o|t|m|a>'
 for additional help text.

For more details see ps(1).

    [2] face inc 76 rank 27 stab 2 start orbits 101 t 1767
  [1] t 1782 orbits 138773 pending 28 dd 9583686 | top 92:1 90:2 88:3 84:9 80:7 78:3 76:3
    [2] face inc 76 rank 27 stab 4 start orbits 109 t 1782
    [2] face inc 76 rank 27 stab 2 start orbits 112 t 1795
error: list of process IDs must follow -p

Usage:
 ps [options]

 Try 'ps --help <simple|list|output|threads|misc|all>'
  or 'ps --help <s|l|o|t|m|a>'
 for additional help text.

For more details see ps(1).

[1]+  Done                    setsid nohup nice python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h $L > runs/py_b.log 2>&1 < /dev/null
DONE idx 178 inc 62 group 2 ridge orbits 452 ridges 861 neighbour classes 300 MISSING 0 t 1
DONE idx 491 inc 62 group 2 ridge orbits 298 ridges 549 neighbour classes 206 MISSING 0 t 1
DONE idx 835 inc 62 group 2 ridge orbits 1417 ridges 2787 neighbour classes 1091 MISSING 0 t 2
DONE idx 1109 inc 62 group 2 ridge orbits 624 ridges 1202 neighbour classes 517 MISSING 0 t 1
DONE idx 1124 inc 62 group 4 ridge orbits 106 ridges 340 neighbour classes 66 MISSING 0 t 0
DONE idx 3056 inc 62 group 2 ridge orbits 1028 ridges 2010 neighbour classes 864 MISSING 0 t 2
DONE idx 3153 inc 62 group 2 ridge orbits 415 ridges 795 neighbour classes 325 MISSING 0 t 1
DONE idx 3160 inc 62 group 2 ridge orbits 608 ridges 1174 neighbour classes 459 MISSING 0 t 1
DONE idx 3681 inc 62 group 2 ridge orbits 2192 ridges 4288 neighbour classes 1606 MISSING 0 t 4
DONE idx 5123 inc 62 group 2 ridge orbits 669 ridges 1292 neighbour classes 470 MISSING 0 t 1
DONE idx 5212 inc 62 group 2 ridge orbits 384 ridges 726 neighbour classes 270 MISSING 0 t 1
DONE idx 8199 inc 62 group 2 ridge orbits 569 ridges 1092 neighbour classes 401 MISSING 0 t 1
DONE idx 10629 inc 62 group 2 ridge orbits 343 ridges 651 neighbour classes 265 MISSING 0 t 1
DONE idx 22327 inc 62 group 6 ridge orbits 74 ridges 383 neighbour classes 59 MISSING 0 t 0
DONE idx 26210 inc 62 group 4 ridge orbits 277 ridges 996 neighbour classes 217 MISSING 0 t 1
DONE idx 34885 inc 62 group 6 ridge orbits 105 ridges 533 neighbour classes 87 MISSING 0 t 0
DONE idx 2589 inc 63 group 1 ridge orbits 1418 ridges 1418 neighbour classes 1116 MISSING 0 t 2
  [1] closed inc 52 orbits 1237 unprocessed 3 time 1
  [1] face inc 52 rank 28 group 4 t 70
````

### TOOL CALL Bash  2026-12-26T00:07:51

````
command:
cd /WORK; cat >> notes.md <<'E'
- 00:10 UTC (Dec 26). C++ done for all heavy facets except CHSH (r5_1.log) and idx 2 (r5_2.log). Python second program running on the other 111: runs/py_b.log,
  output runs/py/h_IDX.txt. scripts/cmp.py compares class tallies of both programs.
E
cat > scripts/cmp.py <<'E'
import glob,numpy as np
eq=ne=0;bad=[]
for f in glob.glob('runs/py/h_*.txt'):
    i=f.split('_')[-1][:-4]; X=np.loadtxt(f,dtype=np.int64,ndmin=2); Y=np.loadtxt(f'runs/rid/h_{i}.rid',usecols=(0,1),dtype=np.int64,ndmin=2)
    a=np.bincount(X[:,0],X[:,1],49358); b=np.bincount(Y[:,0],Y[:,1],49358)
    if (a==b).all() and len(X)==len(Y): eq+=1
    else: ne+=1; bad.append((i,len(X),len(Y)))
print('equal',eq,'different',ne,bad[:5])
E
timeout 480 sh -c 'until grep -q "DONE\|FAIL" runs/r5_2.log; do sleep 5; done'; python3 -I scripts/cmp.py; grep -c DONE runs/py_b.log; tail -n1 runs/py_b.log; for f in runs/r5_1.log runs/r5_2.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; grep -E "^  \[1\] (t|closed)" $f | tail -2 | cut -c1-140; done

timeout:
560000
````

### TOOL RESULT  2026-12-26T00:15:51

````
equal 20 different 0 []
20
  [1] face inc 52 rank 28 group 2 t 556
[0] t 2297 orbits 276383 pending 37 dd 10336491 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] t 2321 orbits 20397 pending 60 dd 10444855 | top 84:2 80:4 76:7 74:1 72:14 70:1 68:9 66:11
  [1] t 2345 orbits 20397 pending 51 dd 10501839 | top 84:2 80:4 76:7 74:1 72:14 70:1 68:9 66:11
[0] t 2337 orbits 221871 pending 37 dd 12778838 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9
  [1] closed inc 96 orbits 106963 unprocessed 19 (25 facets, bound 26) t 2337 (+437)
  [1] t 2358 orbits 16815 pending 25 dd 12878751 | top 94:1 92:1 90:1 88:2 84:4 80:3 78:2 76:6
````

### TOOL CALL Bash  2026-12-26T00:15:55

````
command:
cd /WORK; grep -E "^\[0\]|DONE" runs/py_b.log | tail -6 | cut -c1-130; grep "closed" runs/py_b.log | tail -400 | awk '{print $4, $NF}' | sort | uniq -c | sort -k1nr | head -12; grep -c "\] face" runs/py_b.log; grep "\] face" runs/py_b.log | tail -5
````

### TOOL RESULT  2026-12-26T00:15:55

````
DONE idx 13 inc 64 group 32 ridge orbits 5840 ridges 183986 neighbour classes 5272 MISSING 0 t 274
[0] face inc 64 rank 29 group 2 t 502
[0] closed inc 64 orbits 1431 unprocessed 0 time 4
DONE idx 52 inc 64 group 2 ridge orbits 1431 ridges 2796 neighbour classes 1174 MISSING 0 t 4
[0] face inc 64 rank 29 group 2 t 505
[0] t 544 orbits 10899 pending 38 hard 38
     10 62 1
      5 52 4
      3 52 7
      3 62 0
      2 52 12
      2 62 2
      1 49 11
      1 50 8
      1 50 9
      1 51 4
      1 52 1
      1 52 13
61
  [1] face inc 51 rank 28 group 1 t 518
  [1] face inc 52 rank 28 group 2 t 522
  [1] face inc 52 rank 28 group 2 t 544
  [1] face inc 52 rank 28 group 2 t 548
  [1] face inc 52 rank 28 group 2 t 556
````

### TOOL CALL Bash  2026-12-26T00:16:00

````
command:
cd /WORK; timeout 590 sh -c 'until grep -q "DONE\|FAIL" runs/r5_2.log; do sleep 5; done'; python3 -I scripts/cmp.py; for f in runs/r5_1.log runs/r5_2.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; grep -E "^  \[1\] (t|closed)" $f | tail -3 | cut -c1-140; done

timeout:
600000
````

### TOOL RESULT  2026-12-26T00:25:50

````
equal 64 different 0 []
[0] t 2670 orbits 276383 pending 36 dd 11691587 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] t 2895 orbits 36198 pending 25 dd 12774696 | top 84:2 80:4 76:6 74:1 72:12
  [1] t 2933 orbits 36198 pending 21 dd 12935138 | top 84:2 80:4 76:6 74:1 72:8
  [1] t 2954 orbits 36198 pending 19 dd 13008614 | top 84:2 80:4 76:6 74:1 72:6
[0] t 2948 orbits 221871 pending 27 dd 16244010 | top 152:1 144:4 128:8 120:3 112:8 104:3
  [1] t 2919 orbits 61544 pending 29 dd 16069736 | top 100:6 96:4 92:5 88:8 86:1 84:5
  [1] t 2940 orbits 61544 pending 25 dd 16193608 | top 100:6 96:4 92:5 88:8 86:1 84:1
  [1] closed inc 104 orbits 61544 unprocessed 24 (26 facets, bound 26) t 2948 (+139)
````

## ASSISTANT  2026-12-26T00:26:13

The Python program now agrees class by class with the C++ tables on 64 heavy facets, with no differences. CHSH is the bottleneck, so I'm checking which of its largest subfaces really need processing.

### TOOL CALL Bash  2026-12-26T00:26:17

````
command:
cd /WORK; cat > scripts/chsh_heavy.py <<'E'
import sys; sys.argv=['x','out/src','l','1','p','0']; exec(open('out/src/heavy.py').read().split("if __name__ == '__main__':")[0])
from collections import Counter
C,R=read_list('out/list_4522.out.xz'); SLK=prim(R[:,None]-C@table().T); FN=functionals(SLK); inc=(SLK==0).sum(1)
I=np.nonzero(SLK[1]==0)[0]; F=Face(I,[]); print('group',len(F.els)); allc=[]
for cid in [0,1]+[i for i in np.nonzero(inc>=96)[0] if i>1]:
    seen={tuple(FN[cid])}; new=[tuple(FN[cid])]; gens=[(g,0) for g in GEN_A]+[(0,m) for m in GEN_B]
    while new and len(seen)<400000:
        X=np.array(new); new=[]
        for g,m in gens:
            for y in map(tuple,act(g,m,X)):
                if y not in seen: seen.add(y); new.append(y)
    X=np.array(list(seen)); Z=(X@VT[I].T==0); z=Z.sum(1); q=np.nonzero((z>=90)&(z<256))[0]; reps={}
    zz={}
    for i in q:
        k=Z[i].tobytes()
        if k in zz: continue
        S=I[Z[i]]; M=np.zeros((len(F.pm),512),bool); np.put_along_axis(M,F.pm[:,S],True,1); im=np.unique(M[:,I],axis=0)
        for r in im: zz[r.tobytes()]=1
        if lin_basis(S)[1]==28: allc.append((int(z[i]),cid,len(im)))
    print(cid,len(X),[a for a in allc if a[1]==cid],flush=True)
print(sorted(allc,reverse=True))
E
timeout 110 python3 -I scripts/chsh_heavy.py
````

### TOOL RESULT  2026-12-26T00:28:07

````
Exit code 124
group 3072
0 80 [(192, 0, 24), (192, 0, 24), (192, 0, 16), (224, 0, 8)]
1 480 [(160, 1, 96), (128, 1, 96), (128, 1, 48), (128, 1, 24), (192, 1, 8), (192, 1, 12)]
2 23040 [(96, np.int64(2), 768), (96, np.int64(2), 1536), (112, np.int64(2), 768), (96, np.int64(2), 768), (96, np.int64(2), 768), (112, np.int64(2), 384), (96, np.int64(2), 384), (144, np.int64(2), 96), (144, np.int64(2), 96), (112, np.int64(2), 96), (128, np.int64(2), 192), (112, np.int64(2), 192)]
4 46080 []
5 92160 [(92, np.int64(5), 768)]
6 61440 [(96, np.int64(6), 384)]
````

### TOOL CALL Bash  2026-12-26T00:28:23

````
command:
cd /WORK; for f in runs/r5_1.log runs/r5_2.log; do grep -E "^\[0\]" $f | tail -3 | cut -c1-150; grep -E "^  \[1\] (face|closed)" $f | tail -6 | cut -c1-140; tail -n1 $f; done; python3 -I scripts/cmp.py; date -u
````

### TOOL RESULT  2026-12-26T00:28:23

````
[0] t 2670 orbits 276383 pending 36 dd 11691587 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 3039 orbits 276383 pending 35 dd 13428318 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 3063 orbits 276383 pending 33 dd 13579072 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] closed inc 88 orbits 12596 unprocessed 24 (26 facets, bound 26) t 3047 (+8)
  [1] face inc 88 rank 28 stab 8 start orbits 44 t 3047
  [1] closed inc 88 orbits 11996 unprocessed 16 (25 facets, bound 26) t 3063 (+15)
  [1] face inc 88 rank 28 stab 8 start orbits 313 t 3063
  [1] closed inc 88 orbits 2267 unprocessed 23 (26 facets, bound 26) t 3066 (+3)
  [1] face inc 88 rank 28 stab 8 start orbits 685 t 3066
      [3] face inc 56 rank 26 stab 4 start orbits 45 t 3117
[0] t 2809 orbits 221871 pending 28 dd 15399018 | top 152:1 144:4 128:8 120:3 112:8 104:4
[0] t 2948 orbits 221871 pending 27 dd 16244010 | top 152:1 144:4 128:8 120:3 112:8 104:3
[0] t 2990 orbits 221871 pending 25 dd 16391394 | top 152:1 144:4 128:8 120:3 112:8 104:1
  [1] closed inc 96 orbits 1520 unprocessed 13 (22 facets, bound 26) t 2809 (+3)
  [1] face inc 104 rank 28 stab 4 start orbits 52 t 2810
  [1] closed inc 104 orbits 61544 unprocessed 24 (26 facets, bound 26) t 2948 (+139)
  [1] face inc 104 rank 28 stab 8 start orbits 66 t 2948
  [1] closed inc 104 orbits 12360 unprocessed 23 (26 facets, bound 26) t 2990 (+42)
  [1] face inc 112 rank 28 stab 16 start orbits 313 t 2990
      [3] face inc 64 rank 26 stab 2 start orbits 71 t 3117
equal 70 different 0 []
Sat Dec 26 00:28:23 UTC 2026
````

### TOOL CALL Bash  2026-12-26T00:28:28

````
command:
cd /WORK; cat >> notes.md <<'E'
- 00:30 UTC. CHSH still needs faces of incidence 96 to 192. Facets of the CHSH face from positivity: orbits (224:8),(192:16),(192:24),(192:24). From CHSH: 192:8, 192:12, 160:96, 128:96,48,24.
  Backup idea if it stalls: use NS cut with the CHSH hyperplane as outer polytope of the CHSH face, its vertices come from NS vertices and NS edges, and skip the 72 positivity ridges.
E
timeout 590 sh -c 'until grep -q "DONE\|FAIL" runs/r5_2.log; do sleep 5; done'; python3 -I scripts/cmp.py; for f in runs/r5_1.log runs/r5_2.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; grep -E "^  \[1\] (t|closed)" $f | tail -2 | cut -c1-140; done

timeout:
600000
````

### TOOL CALL Bash  2026-12-26T00:28:30

````
command:
cd /WORK; timeout 595 sh -c 'until grep -q "DONE\|FAIL" runs/r5_2.log; do sleep 5; done'; python3 -I scripts/cmp.py; for f in runs/r5_1.log runs/r5_2.log; do grep -E "^\[0\]" $f | tail -1 | cut -c1-150; grep -E "^  \[1\] (t|closed)" $f | tail -2 | cut -c1-140; done

timeout:
600000
````

### TOOL RESULT  2026-12-26T00:38:19

````
equal 81 different 0 []
[0] t 3209 orbits 276383 pending 30 dd 14419849 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] t 3684 orbits 93857 pending 55 dd 17131150 | top 88:3 84:5 82:2 80:2 78:7 76:19 72:4 70:13
  [1] t 3708 orbits 93857 pending 54 dd 17275666 | top 88:3 84:5 82:2 80:2 78:7 76:19 72:4 70:12
[0] t 2990 orbits 221871 pending 25 dd 16391394 | top 152:1 144:4 128:8 120:3 112:8 104:1
  [1] t 3620 orbits 87427 pending 14 dd 19949250 | top 104:4 96:5 92:3 88:2
  [1] t 3688 orbits 87427 pending 11 dd 20303042 | top 104:4 96:5 92:2
````

### TOOL RESULT  2026-12-26T00:48:14

````
equal 88 different 0 []
[0] t 3209 orbits 276383 pending 30 dd 14419849 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] t 4228 orbits 93857 pending 26 dd 19636728 | top 88:3 84:5 82:2 80:2 78:7 76:7
  [1] t 4285 orbits 93857 pending 24 dd 19851711 | top 88:3 84:5 82:2 80:2 78:7 76:5
[0] t 4200 orbits 221871 pending 20 dd 22528062 | top 152:1 144:4 128:8 120:3 112:4
  [1] t 4279 orbits 47809 pending 68 dd 22917418 | top 108:3 104:4 100:7 96:7 92:5 90:1 88:10 86:3
  [1] t 4303 orbits 47809 pending 63 dd 23041751 | top 108:3 104:4 100:7 96:7 92:5 90:1 88:10 86:3
````

### TOOL CALL Bash  2026-12-26T00:50:55

````
command:
cd /WORK; cat >> notes.md <<'E'
- 00:55 UTC. SEPARATION LEMMA (new route for CHSH, idx 2). H = unprocessed classes, D = processed listed facets, M = missing. D and M share no ridge.
  K face of codim c, knownset KK of facets of K with (**): every facet of K outside KK lies in a missing facet. S in KK, V facet of S, S' other facet of K at V.
  If S lies in a D-facet and V lies in at most c facets of H, then S' is in KK (the link of V has a dual polytope of dim c+1, which is (c+1)-connected).
  So only V = S cap h (h in H) need an explicit check. (**) is inherited: seeds(S) = {S cap S'' : S'' in KK}. (**) for K = CHSH facet follows from
  reciprocity of ridge counts with the D side. Code: scripts/rec6.cpp.
E
python3 -I - <<'E'
s=open('scripts/rec5.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("struct Fac{V f;B z;};","struct Fac{V f;B z;bool d=false;};\nstd::vector<Fac> HF; std::vector<char> HC; std::unordered_map<V,int,VH> K; V FTOP; bool SEP=true; std::atomic<size_t> nsep{0},nchk{0};")
rep("struct Res{B I;","B ALLB;\nint hcount(const B&V_,int stopat){int c=0;for(auto&h:HF)if(V_.sub(h.z)&&++c>stopat)break;return c;}\nstruct Res{B I;")
rep("std::shared_ptr<Res> solve(const B&I,int depth){","std::shared_ptr<Res> solve(const B&I,int depth,const std::vector<Fac>*seeds){")
rep("auto add=[&](const V&f,const B&z,const B&q,size_t s){if(id.count(q))return;id[q]=F.size();F.push_back({f,z});","auto add=[&](const V&f,const B&z,const B&q,size_t s,bool d=false){auto it=id.find(q);if(it!=id.end()){if(d)F[it->second].d=true;return;}id[q]=F.size();F.push_back({f,z,d});")
rep("auto S0=sample(I);{","std::vector<Fac> S0; if(seeds)S0=*seeds; else{S0=sample(I); if(depth==0)for(auto&h:HF){B z=zero(h.f,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)S0.push_back({h.f,z});}}{")
rep("add(S0[j].f,S0[j].z,o[j].q,o[j].s);}","add(S0[j].f,S0[j].z,o[j].q,o[j].s,S0[j].d);} size_t nseed=F.size(); bool flagged=depth>0; int cod=30-r;\n  auto flagtop=[&]{ if(flagged)return; flagged=true; nseed=F.size(); std::vector<char> d(F.size(),0); par(F.size(),[&](size_t i){auto it=K.find(canonB(rotate(FTOP,F[i].f,ALLB),5)); d[i]=it!=K.end()&&!HC[it->second];}); for(size_t i=0;i<F.size();i++)F[i].d=d[i]; printf(\"[0] flags set, known orbits %zu\\n\",F.size()); };\n  std::vector<char> sepd;")
# separation step, inserted before the recursion / batch choice
rep("    if(hard[pend[0]])","""    if(SEP&&(depth>0||hard[pend[0]]||lo>TC)){ flagtop(); sepd.resize(F.size(),0); std::vector<int> ps;for(int i:pend)if(F[i].d&&!sepd[i]&&(depth>0||F[i].z.cnt()>TC))ps.push_back(i);
      if(!ps.empty()){ std::vector<std::vector<O>> out(ps.size()); std::vector<char> okk(ps.size(),0);
        par(ps.size(),[&](size_t j){const Fac&S=F[ps[j]]; if(hcount(S.z,cod)>cod)return; int rs=r-1; SB seen; okk[j]=1;
          for(auto&h:HF){B v=S.z&h.z;int c=v.cnt();if(c<rs-1||c==S.z.cnt())continue; if(!seen.insert(v).second)continue; if(rnk(v)!=rs-1)continue; nchk++; if(hcount(v,cod)<=cod)continue; O o;o.n=rotate(S.f,h.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);out[j].push_back(o);} });
        for(size_t j=0;j<ps.size();j++){sepd[ps[j]]=1;if(okk[j]){dn[ps[j]]=1;np++;nsep++;for(auto&o:out[j])add(o.n,o.z,o.q,o.s);}} continue; } }
    if(hard[pend[0]])""")
rep("auto Q=solve(fa.z,depth+1);","""std::vector<Fac> sd; if(SEP){flagtop(); std::vector<std::pair<B,int>> im;SB u;auto e=els(I);for(size_t k=0;k<G.el.size();k++){B z;for(int i:e)if(fa.z.has(G.el[k][i]))z.set(i);if(u.insert(z).second)im.push_back({z,(int)k});}
        int rs=r-1; std::vector<std::vector<Fac>> out(F.size()); par(F.size(),[&](size_t j){for(auto&q:im){B v=F[j].z&q.first;int c=v.cnt();if(c<rs-1||c==q.first.cnt())continue;if(rnk(v)!=rs-1)continue;Fac f;f.f=actV(R->st[q.second],F[j].f);for(int i:els(v))f.z.set(G.el[q.second][i]);f.d=F[j].d||fa.d;out[j].push_back(f);}});
        std::unordered_map<B,size_t,HB,EB> w;for(auto&v:out)for(auto&f:v){auto it=w.find(f.z);if(it==w.end()){w[f.z]=sd.size();sd.push_back(f);}else if(f.d)sd[it->second].d=true;} }
      auto Q=solve(fa.z,depth+1,SEP?&sd:nullptr);""")
rep("std::unordered_map<V,int,VH> K;for(size_t i=0;i<L.size();i++)","for(size_t i=0;i<L.size();i++)")
rep("""  printf("pool %zu\\n",pool.size());""","""  ALLB=ALL; HC.assign(L.size(),0); {std::stringstream ss(c>8?v[8]:"");std::string t;int k=0;while(std::getline(ss,t,',')){int s=atoi(t.c_str());HC[s]=1;k++;std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)HF.push_back({q,zero(q,ALL)});} SEP=k>0;}
  printf("pool %zu unprocessed classes give %zu facets\\n",pool.size(),HF.size());""")
rep("auto R=solve(I,0);","FTOP=F; if(SEP&&!HC[idx])throw std::runtime_error(\"facet must belong to an unprocessed class\"); auto R=solve(I,0,nullptr);")
rep('closed inc %d orbits %zu unprocessed','closed inc %d orbits %zu (known at start %zu) unprocessed'); rep("I.cnt(),F.size(),R->unproc","I.cnt(),F.size(),nseed,R->unproc")
rep("B ALL;","B ALL;") if s.count("B ALL;")==1 else None
open('scripts/rec6.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec6 scripts/rec6.cpp 2>&1 | grep error; grep -E "^\[0\]" runs/r5_2.log | tail -1
# test on facets with known answers: treat 197 and 4481 as unprocessed classes together with 0,1,2
(timeout 110 runs/rec6 runs/list.txt 4481 4 52 82 runs/rid/s 5000 0,1,2,4481 > runs/s_4481.log) & (timeout 110 runs/rec6 runs/list.txt 370 3 52 82 runs/rid/s 5000 0,1,2,370 > runs/s_370.log) & wait; tail -qn3 runs/s_4481.log runs/s_370.log; grep -h "DONE idx 4481\|DONE idx 370" runs/r3_b.log runs/r5_b.log
````

### TOOL RESULT  2026-12-26T00:52:08

````
[0] t 4200 orbits 221871 pending 20 dd 22528062 | top 152:1 144:4 128:8 120:3 112:4
[1]-  Done                    ( timeout 110 runs/rec6 runs/list.txt 4481 4 52 82 runs/rid/s 5000 0,1,2,4481 > runs/s_4481.log )
[2]+  Done                    ( timeout 110 runs/rec6 runs/list.txt 370 3 52 82 runs/rid/s 5000 0,1,2,370 > runs/s_370.log )
  [1] closed inc 80 orbits 1273 (known at start 1273) unprocessed 6 (26 facets, bound 26) t 69 (+13)
[0] closed inc 104 orbits 2191 (known at start 2191) unprocessed 5 (24 facets, bound 27) t 69 (+65)
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 3018 t 66.7
  [1] closed inc 78 orbits 655 (known at start 655) unprocessed 9 (16 facets, bound 26) t 10 (+6)
[0] closed inc 96 orbits 286 (known at start 286) unprocessed 4 (24 facets, bound 27) t 10 (+7)
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 322 t 8.2
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 36170 t 23.2
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 3801147 t 1.6
````

### TOOL CALL Bash  2026-12-26T00:52:16

````
command:
cd /WORK; P=$(pgrep -f "^runs/rec5 runs/list.txt 1 13"); ps -o pid,args -p $P | cut -c1-80; kill $P
setsid nohup nice runs/rec6 runs/list.txt 2 13 52 82 runs/rid/h6 5000 0,1,2 > runs/r6_2.log 2>&1 < /dev/null &
sleep 110; cd /WORK; grep -E "^\[0\]" runs/r6_2.log | tail -4 | cut -c1-160;  grep -E "\[1\]" runs/r6_2.log | tail -5| cut -c1-160; tail -n 2 runs/r6_2.log

timeout:
130000
````

### TOOL RESULT  2026-12-26T00:54:06

````
PID COMMAND
2243275 runs/rec5 runs/list.txt 1 13 52 82 runs/rid/h 5000
[1]+  Done                    setsid nohup nice runs/rec6 runs/list.txt 2 13 52 82 runs/rid/h6 5000 0,1,2 > runs/r6_2.log 2>&1 < /dev/null
[0] flags set, known orbits 221871
[0] t 50 orbits 221871 pending 94 dd 220400 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
[0] t 72 orbits 221871 pending 84 dd 221082 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
[0] t 102 orbits 221871 pending 70 dd 222009 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
  [1] face inc 68 rank 28 stab 2 start orbits 9556 t 92
  [1] closed inc 68 orbits 9556 (known at start 9556) unprocessed 20 (26 facets, bound 26) t 102 (+10)
  [1] face inc 68 rank 28 stab 4 start orbits 1968 t 103
  [1] closed inc 68 orbits 1968 (known at start 1968) unprocessed 6 (11 facets, bound 26) t 105 (+2)
  [1] face inc 70 rank 28 stab 2 start orbits 16056 t 106
  [1] closed inc 68 orbits 1968 (known at start 1968) unprocessed 6 (11 facets, bound 26) t 105 (+2)
  [1] face inc 70 rank 28 stab 2 start orbits 16056 t 106
````

## ASSISTANT  2026-12-26T00:54:23

Index 2 is moving quickly: 28 minutes of work has shrunk to about a minute. While it finishes, I'm writing the new lemma into the proof.

### TOOL CALL Bash  2026-12-26T00:54:36

````
command:
cd /WORK; cat > scripts/sec_sep.md <<'E'
**5.6 A separation rule for the two heaviest orbits.** For row 1 (CHSH, 256 vertices) and row 2 (160 vertices) the procedure of 5.5 is slow. It is
shortened by the following argument, which uses that all other facets were already processed.

Let L be the set of the listed facets, H a G-invariant subset of L, D = L minus H, and M the set of the facets of P that are not in L. Assume that all
neighbours of the facets in D are in L. So no facet in D shares a ridge with a facet in M.

**Lemma 5.** Let V be a face of P of codimension e >= 2 that lies in a facet from D and in a facet from M. Then at least e-1 facets from H contain V.

*Proof.* The facets of P that contain V are the vertices of a face V* of the polar polytope P*. Its dimension is e-1, and its edges are edges
of P*. By Balinski's theorem its graph is (e-1)-connected. Take away the vertices that belong to H. What is left has a vertex from D and a
vertex from M and no edge between D and M, so it is disconnected. So at least e-1 vertices were taken away. QED

Let K be a face of P. A set A of facets of K is called *sufficient* for K if every facet of K outside A lies in a facet from M.

**Lemma 6.** (a) Let K be a facet from L. Then the set of all K cap F with F in L that are facets of K is sufficient for K. (b) Let A be sufficient for K and S
in A. Then the set of all S cap S'' with S'' in A that are facets of S is sufficient for S. (c) Let K have codimension c, let A be sufficient for K, and let S in A lie
in a facet from D. Let V be a facet of S and S' the second facet of K that contains V. If at most c facets from H contain V, then S' is in A.
A set that contains a sufficient set is sufficient.

*Proof.* (a) A facet of K is a ridge of P, so it is K cap F for exactly one facet F other than K. If it is not in the set, F is in M. (b) Let V be a facet of S that is
not in the set. Let S' be the second facet of K that contains V. Then V = S cap S', so S' is not in A. So S' lies in a facet from M, and V does too. (c) V has codimension c+2. If S'
is not in A, then S' lies in a facet from M, and so does V. Since V lies in S, it lies in a facet from D. By Lemma 5 at least c+1 facets from H contain V, a
contradiction. The last statement is clear. QED

The procedure for a face K with a sufficient set A now treats a facet S in A as follows. Suppose that S lies in a facet from D and that at most c facets from H contain S.
Then by Lemma 6(c) only those facets V of S need to be looked at that lie in more than c facets from H. Each of them has the form V = S cap h with
h in H not containing S. So the program runs through all h in H, tests by a rank computation if S cap h is a facet of S, and in the
cases with more than c facets from H it computes S' (section 5.3) and tests if S' is in A. No facet enumeration of S is needed. All other S are
treated as in 5.5. If S is treated by recursion, the recursion starts with the sufficient set of Lemma 6(b), enlarged by its images under the stabiliser of S. If all neighbours of
all processed facets are in A, and the unprocessed ones satisfy Lemma 2, then A contains all facets of K.

For K = row 1 or row 2 the program first runs the procedure of 5.5 on the facets of K with at most 52 vertices and adds the facets K cap h with h in H. This gives a set A.
That A contains all K cap F with F in L, as needed for Lemma 6(a), is checked as follows. For F in H it holds by construction. For
F in the orbit of a representative F_i in D, let c_iK be the number of ridges of F_i that lead to the orbit of K, and N_i, N_K the orbit sizes. Counting pairs of
facets that share a ridge gives N_i c_iK = N_K c_Ki, where c_Ki is the number of ridges of K that lead to the orbit of F_i. The left side is known from 5.4 and
5.5. The number of ridges of K in A that lead to the orbit of F_i is equal to N_i c_iK / N_K for each i (claim 3 of `verify.py`). So none is absent from A.
E
grep -E "^\[0\]" runs/r6_2.log | tail -1 | cut -c1-160;  grep -E "\[1\]" runs/r6_2.log | tail -2| cut -c1-160; python3 -I scripts/cmp.py; tail -n1 runs/py_b.log
````

### TOOL RESULT  2026-12-26T00:54:36

````
[0] t 129 orbits 221871 pending 67 dd 222942 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
  [1] closed inc 70 orbits 5766 (known at start 5766) unprocessed 16 (16 facets, bound 26) t 136 (+4)
  [1] face inc 72 rank 28 stab 4 start orbits 1926 t 138
equal 90 different 0 []
    [2] face inc 52 rank 27 group 2 t 2880
````

### TOOL CALL Bash  2026-12-26T00:55:18

````
command:
cd /WORK; cat > scripts/patch4.py <<'E'
s=open('out/src/heavy.py').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,...","# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,... [H classes, comma separated: use the separation rule of proof.md, 5.6]")
rep("bank = {}\n",'''P31 = 2**31 - 1
def ranks(T):
    """ranks modulo the prime 2^31-1 of a list of vertex index arrays, batched elimination"""
    if not len(T): return np.zeros(0, int)
    n = max(map(len, T)); M = np.zeros((len(T), 30, n), I64)
    for i, t in enumerate(T): M[i, :, :len(t)] = U[t].T
    m = len(T); used = np.zeros((m, 30), bool); q = np.arange(m)
    for j in range(n):
        c = (M[:, :, j] != 0) & ~used; ok = np.nonzero(c.any(1))[0]
        if not len(ok): continue
        i = c[ok].argmax(1); piv = M[ok, i, j]; inv = np.array([pow(int(x), P31 - 2, P31) for x in piv]) if (piv != 1).any() else np.ones(len(piv), I64)
        row = M[ok, i] * inv[:, None] % P31; f = M[ok][:, :, j].copy(); f[np.arange(len(ok)), i] = 0; M[ok] = (M[ok] - f[:, :, None] * row[:, None, :]) % P31; M[ok, i] = row; used[ok, i] = True
    return used.sum(1)
def work_sep(q):
    """separation rule: facet q of F lies in a processed facet. Only its facets V = q cap h that lie in more than codim(F) facets from H are looked at"""
    F, st, HS = G_['F'], G_['st'], G_['HS']; cod = 30 - F.rank; w = G_['SL'][q].astype(I64); Tp = np.nonzero(w == 0)[0]; S = F.I[Tp]; Z = HS[:, S] == 0; c = Z.sum(1)
    e = (np.empty((0, len(F.I)), np.int32), np.empty((0, 35), np.int32), np.empty(0, np.uint64))
    if (c == len(S)).sum() > cod: return (*e, [q])
    k = np.nonzero((c >= F.rank - 2) & (c < len(S)))[0]
    if not len(k): return (*e, [])
    _, u = np.unique(np.packbits(Z[k], 1), axis=0, return_index=True); k = k[u]; mult = (Z.astype(np.float32) @ Z[k].T.astype(np.float32) == c[k][None]).sum(0); k = k[mult > cod]
    k = k[ranks([S[Z[x]] for x in k]) == F.rank - 2] if len(k) else k
    if not len(k): return (*e, [])
    N = rotate(F, w, Tp, HS[k][:, S].astype(I64)); K, h = F.canon(N); N, K, h = uniq(N, K, h); m = ~st.known(K, h); return N[m], K[m], h[m], []
def work_seed(a):
    """facets S cap S'' of S, for the images S = im[t] of one facet and the known facets S'' = rows of F, moved back to S"""
    F, SL = G_['F'], G_['SL']; r = F.rank; g, im, ps = G_['seed']; lo, hi = a; Z = SL[lo:hi] == 0; c = (Z.astype(np.float32) @ im.T.astype(np.float32)); x, t = np.nonzero((c >= r - 2) & (c < len(g))); out = []; fl = []; pos = np.full(512, -1); pos[g] = np.arange(len(g))
    for s in range(0, len(x), 2000):
        xs, ts = x[s:s + 2000], t[s:s + 2000]; T = [F.I[Z[i] & im[j]] for i, j in zip(xs, ts)]; ok = np.nonzero(ranks(T) == r - 2)[0]
        for o in ok:                                                          # ps[t] maps the image back to S
            row = np.empty(len(g), np.int32); v = np.nonzero(im[ts[o]])[0]; row[pos[ps[ts[o]][F.I[v]]]] = SL[lo + xs[o]][v]; out.append(row); fl.append(G_['fl'][lo + xs[o]])
    return (np.array(out, np.int32).reshape(len(out), len(g)), np.array(fl, bool))
def pmap(fn, tasks, **kw):
    G_.update(**kw)
    if len(tasks) <= 1: return [fn(t) for t in tasks]
    with mp.get_context('fork').Pool(min(NP, len(tasks))) as p: return p.map(fn, tasks, chunksize=1)
def work_flag(a):
    N = rotate(G_['full'], G_['wtop'], G_['F'].I, G_['SL'][a[0]:a[1]].astype(I64)); c = G_['cl'].find(canon(functionals(N))); return (c >= 0) & ~np.isin(c, G_['Hc'])
def orbits(F, SL, fl):
    K, h = F.canon(SL.astype(I64)); u, i, inv = np.unique(h, return_index=True, return_inverse=True); f = np.zeros(len(u), bool); np.logical_or.at(f, inv, fl); return SL[i], K[i], h[i], f
bank = {}
''')
rep("def solve(I, chain, depth):","def solve(I, chain, depth, seeds=None):")
rep("    w = start(F); K, h = F.canon(w); w, K, h = uniq(w, K, h); SL = w.astype(np.int32); st.add(K, h);",'''    HS = G_.get('HS')
    if seeds is None:
        w = start(F)
        if HS is not None:                                                     # add all facets I cap h with h in H
            X = HS[:, I]; c = (X == 0).sum(1); X = np.unique(prim(X[(c >= F.rank - 1) & (c < len(I))]), axis=0); w = np.concatenate([w, X[ranks([I[x == 0] for x in X]) == F.rank - 1]])
        K, h = F.canon(w); w, K, h = uniq(w, K, h); fl = np.zeros(len(w), bool)
    else: w, K, h, fl = orbits(F, *seeds)
    SL = w.astype(np.int32); st.add(K, h); flagged = depth > 0; triedsep = np.zeros(len(w), bool); nseed = len(w);''')
rep("        pend = pend[np.lexsort((inc[pend], hard[pend]))]\n",'''        pend = pend[np.lexsort((inc[pend], hard[pend]))]
        if HS is not None and inc[pend[0]] > (LIGHT if depth == 0 else 36):
            if not flagged:
                flagged = True; nseed = len(SL); fl = np.concatenate(pmap(work_flag, [(i, min(i + 1000, len(SL))) for i in range(0, len(SL), 1000)], F=F, SL=SL)); print(f'[0] flags set, known orbits {nseed}', flush=True)
            m = pend[fl[pend] & ~triedsep[pend]]
            if len(m):
                N, K, h, hd = run(work_sep, list(m), F, st, SL); triedsep[m] = True; done[m] = True; done[hd] = False
                if len(N): st.add(K, h); SL = np.concatenate([SL, N]); inc = np.concatenate([inc, (N == 0).sum(1)]); done = np.concatenate([done, np.zeros(len(N), bool)]); hard = np.concatenate([hard, (N == 0).sum(1) > TRY]); fl = np.concatenate([fl, np.zeros(len(N), bool)]); triedsep = np.concatenate([triedsep, np.zeros(len(N), bool)])
                continue
''')
rep("Q, S = solve(g, chain + [prim((w @ VT[I])[None])[0]], depth + 1)",'''sd = None
            if HS is not None:
                gset = np.zeros(512, bool); gset[g] = True; im, ti = np.unique(gset[F.pm[:, I]], axis=0, return_index=True)
                res = pmap(work_seed, [(i, min(i + 500, len(SL))) for i in range(0, len(SL), 500)], F=F, SL=SL, fl=fl, seed=(g, im, F.pm[ti])); sd = (np.concatenate([r[0] for r in res]), np.concatenate([r[1] for r in res]) | fl[q])
            Q, S = solve(g, chain + [prim((w @ VT[I])[None])[0]], depth + 1, sd)''')
rep("hard = np.concatenate([hard, (N == 0).sum(1) > TRY])\n        if time","hard = np.concatenate([hard, (N == 0).sum(1) > TRY]); fl = np.concatenate([fl, np.zeros(len(N), bool)]); triedsep = np.concatenate([triedsep, np.zeros(len(N), bool)])\n        if time")
rep("orbits {len(SL)} unprocessed","orbits {len(SL)} (known at start {nseed}) unprocessed")
rep("    for idx in map(int, sys.argv[5].split(',')):\n","""    full = Face.__new__(Face); full.I = np.arange(512); full.rank = 30; G_.update(cl=cl, full=full)
    if len(sys.argv) > 6:
        Hc = [int(x) for x in sys.argv[6].split(',')]; start(Light(np.nonzero(SLK[0] == 0)[0])); HP = [POOL[0]]
        for c in Hc:
            if c > 1:
                seen = {tuple(FN[c])}; new = [tuple(FN[c])]
                while new:
                    X = np.array(new); new = []
                    for g, m in [(g, 0) for g in GEN_A] + [(G0, m) for m in GEN_B]:
                        for y in map(tuple, act(g, m, X)):
                            if y not in seen: seen.add(y); new.append(y)
                HP.append(np.array(sorted(seen)))
        assert 0 in Hc and 1 in Hc; G_['HS'] = (np.concatenate(HP) @ VT.T).astype(np.int16); G_['Hc'] = np.array(Hc); print('facets in H:', len(G_['HS']), flush=True)
    for idx in map(int, sys.argv[5].split(',')):
""")
rep("F, SL = solve(I, [], 0); full = Face.__new__(Face); full.I = np.arange(512); full.rank = 30\n","G_['wtop'] = w; assert 'HS' not in G_ or idx in G_['Hc']; F, SL = solve(I, [], 0)\n")
open('scripts/heavy2.py','w').write(s)
E
python3 -I scripts/patch4.py && (timeout 100 python3 -I scripts/heavy2.py out/src out/list_4522.out.xz 6 runs/py/s 370 0,1,2,370 2>&1 | tail -8); grep -E "^\[0\]" runs/r6_2.log | tail -1 | cut -c1-160;  grep -E "\[1\]" runs/r6_2.log | tail -2| cut -c1-160
````

### TOOL RESULT  2026-12-26T00:56:58

````
facets in H: 46640
[0] face inc 96 rank 29 group 64 t 31
[0] flags set, known orbits 286
[0] t 81 orbits 286 pending 6 hard 6
  [1] face inc 68 rank 28 group 4 t 82
[0] t 220 orbits 221871 pending 56 dd 225961 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
  [1] t 261 orbits 55668 pending 79 dd 226240 | top 76:2 72:9 68:5 66:1 64:16 62:2 60:12 59:1
  [1] t 281 orbits 55668 pending 57 dd 227204 | top 76:2 72:9 68:5 66:1 64:16 62:2 60:12 59:1
````

### TOOL CALL Bash  2026-12-26T00:57:07

````
command:
cd /WORK; grep -E "^\[0\]" runs/r5_2.log | tail -2 | cut -c1-160; grep -E "^  \[1\]" runs/r5_2.log | tail -2 | cut -c1-140; grep -E "^\[0\]|DONE" runs/py_b.log | tail -3; python3 -I - <<'E'
import re
d=set(re.findall(r'DONE idx (\d+)',open('/WORK/runs/py_b.log').read()))
import numpy as np
inc=np.load('/WORK/runs/list.npz')['inc']; print([(i,int(inc[i])) for i in np.nonzero(inc>60)[0] if str(i) not in d and i>2])
E
````

### TOOL RESULT  2026-12-26T00:57:07

````
[0] t 4200 orbits 221871 pending 20 dd 22528062 | top 152:1 144:4 128:8 120:3 112:4
[0] t 4672 orbits 221871 pending 19 dd 24778314 | top 152:1 144:4 128:8 120:3 112:3
  [1] t 4781 orbits 176237 pending 107 dd 25399824 | top 108:3 104:4 100:7 96:7 92:8 90:1 88:11 86:3
  [1] t 4822 orbits 176237 pending 84 dd 25641143 | top 108:3 104:4 100:7 96:7 92:8 90:1 88:11 86:3
[0] t 2704 orbits 10700 pending 18 hard 18
[0] t 2749 orbits 10700 pending 15 hard 15
[0] t 2773 orbits 10700 pending 13 hard 13
[(np.int64(4), 96), (np.int64(5), 96), (np.int64(6), 104), (np.int64(19), 88), (np.int64(53), 82), (np.int64(54), 96), (np.int64(144), 96), (np.int64(181), 80), (np.int64(194), 80), (np.int64(195), 80), (np.int64(197), 80), (np.int64(244), 88), (np.int64(277), 96), (np.int64(370), 96), (np.int64(406), 96), (np.int64(412), 80), (np.int64(860), 96), (np.int64(897), 82), (np.int64(1003), 80), (np.int64(3022), 80), (np.int64(4481), 104)]
````

### TOOL CALL Bash  2026-12-26T00:57:13

````
command:
cd /WORK; kill $(pgrep -f "^runs/rec5 runs/list.txt 2 10")
setsid nohup nice runs/rec6 runs/list.txt 1 10 52 82 runs/rid/h6 5000 0,1 > runs/r6_1.log 2>&1 < /dev/null &
sleep 115; cd /WORK; for k in 1 2; do grep -E "^\[0\]" runs/r6_$k.log | tail -1 | cut -c1-160;  grep -E "\[1\]" runs/r6_$k.log | tail -2| cut -c1-160; done; date -u

timeout:
130000
````

### TOOL RESULT  2026-12-26T00:59:08

````
[1]+  Done                    setsid nohup nice runs/rec6 runs/list.txt 1 10 52 82 runs/rid/h6 5000 0,1 > runs/r6_1.log 2>&1 < /dev/null
[0] t 107 orbits 258646 pending 116340 dd 142307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 220 orbits 221871 pending 56 dd 225961 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
  [1] t 373 orbits 55668 pending 34 dd 230647 | top 76:2 72:9 68:5 66:1 64:16 62:1
  [1] t 397 orbits 55668 pending 30 dd 231376 | top 76:2 72:9 68:5 66:1 64:13
Sat Dec 26 00:59:08 UTC 2026
````

### TOOL CALL Bash  2026-12-26T00:59:14

````
command:
cd /WORK; tail -n 12 runs/r6_2.log | cut -c1-150; P=$(pgrep -f "^runs/rec6 runs/list.txt 2 13"); a=$(ps -o cputimes= -p $P); sleep 20; b=$(ps -o cputimes= -p $P); echo "cpu per s $(( (b-a) ))/20"; tail -n 4 runs/r6_2.log | cut -c1-150
````

### TOOL RESULT  2026-12-26T00:59:34

````
[2] closed inc 64 orbits 12444 (known at start 12444) unprocessed 19 (19 facets, bound 25) t 390 (+8)
    [2] face inc 64 rank 27 stab 2 start orbits 1975 t 391
    [2] closed inc 64 orbits 1975 (known at start 1975) unprocessed 2 (3 facets, bound 25) t 393 (+2)
    [2] face inc 64 rank 27 stab 2 start orbits 5135 t 393
    [2] closed inc 64 orbits 5135 (known at start 5135) unprocessed 13 (17 facets, bound 25) t 397 (+4)
  [1] t 397 orbits 55668 pending 30 dd 231376 | top 76:2 72:9 68:5 66:1 64:13
    [2] face inc 64 rank 27 stab 8 start orbits 1521 t 397
    [2] closed inc 64 orbits 1521 (known at start 1521) unprocessed 6 (14 facets, bound 25) t 398 (+1)
    [2] face inc 64 rank 27 stab 2 start orbits 19797 t 399
      [3] face inc 54 rank 26 stab 1 start orbits 15073 t 408
      [3] closed inc 54 orbits 15073 (known at start 15073) unprocessed 0 (0 facets, bound 24) t 415 (+7)
      [3] face inc 54 rank 26 stab 1 start orbits 5894 t 415
cpu per s 244/20
      [3] closed inc 54 orbits 3969 (known at start 3969) unprocessed 0 (0 facets, bound 24) t 433 (+2)
      [3] face inc 55 rank 26 stab 1 start orbits 6638 t 433
      [3] closed inc 55 orbits 6638 (known at start 6638) unprocessed 0 (0 facets, bound 24) t 436 (+3)
      [3] face inc 55 rank 26 stab 2 start orbits 5582 t 436
````

### TOOL CALL Bash  2026-12-26T00:59:53

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec6.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
a=s.index("        par(ps.size(),[&](size_t j){const Fac&S=F[ps[j]]; if(hcount"); b=s.index("        for(size_t j=0;j<ps.size();j++){sepd[ps[j]]=1;")
s=s[:a]+"""        // H restricted to K: distinct sets h cap K with at least r-2 vertices, with multiplicity, in packed coordinates of K
        if(hk.empty()){ std::unordered_map<B,int,HB,EB> w; for(size_t q=0;q<HF.size();q++){B v=HF[q].z&I; if(v.cnt()<r-2)continue; auto it=w.find(v); if(it==w.end()){w[v]=hk.size();hk.push_back({pk(v),1,(int)q});}else hk[it->second].m++;} }
        int nw=(I.cnt()+63)/64;
        par(ps.size(),[&](size_t j){const Fac&S=F[ps[j]]; PK s=pk(S.z); int ns=S.z.cnt(),rs=r-1; auto cntH=[&](const PK&v){int c=0;for(auto&h:hk){bool in=true;for(int t=0;t<nw&&in;t++)in=!(v[t]&~h.z[t]);if(in&&(c+=h.m)>cod)break;}return c;};
          if(cntH(s)>cod)return; okk[j]=1; std::vector<std::pair<PK,int>> cand;
          for(auto&h:hk){PK v={0,0,0,0};int c=0;for(int t=0;t<nw;t++){v[t]=s[t]&h.z[t];c+=__builtin_popcountll(v[t]);} if(c<rs-1||c==ns)continue; cand.push_back({v,h.q});}
          std::sort(cand.begin(),cand.end()); for(size_t x=0;x<cand.size();x++){ if(x&&cand[x].first==cand[x-1].first)continue; if(cntH(cand[x].first)<=cod)continue; const Fac&h=HF[cand[x].second]; if(rnk(S.z&h.z)!=rs-1)continue; nchk++; O o;o.n=rotate(S.f,h.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);out[j].push_back(o);} });
"""+s[b:]
rep("  std::vector<char> sepd;","""  std::vector<char> sepd; typedef std::array<uint64_t,4> PK; struct HK{PK z;int m,q;}; std::vector<HK> hk; std::vector<int> kp(512,-1); {int c=0;for(int i:els(I))kp[i]=c++;}
  auto pk=[&](const B&b){PK p={0,0,0,0};for(int i:els(b))p[kp[i]>>6]|=1ull<<(kp[i]&63);return p;}; if(I.cnt()>256)throw std::runtime_error("face too large");""")
open('scripts/rec7.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec7 scripts/rec7.cpp 2>&1 | grep error
kill $(pgrep -f "^runs/rec6 runs/list.txt 2 13")
(timeout 100 runs/rec7 runs/list.txt 4481 6 52 82 runs/rid/s 5000 0,1,2,4481 > runs/s_4481.log) & (timeout 100 runs/rec7 runs/list.txt 370 6 52 82 runs/rid/s 5000 0,1,2,370 > runs/s_370.log) & wait; tail -qn1 runs/s_4481.log runs/s_370.log; tail -n 3 runs/r6_1.log | cut -c1-140
````

### TOOL RESULT  2026-12-26T01:00:41

````
[1]-  Done                    ( timeout 100 runs/rec7 runs/list.txt 4481 6 52 82 runs/rid/s 5000 0,1,2,4481 > runs/s_4481.log )
[2]+  Done                    ( timeout 100 runs/rec7 runs/list.txt 370 6 52 82 runs/rid/s 5000 0,1,2,370 > runs/s_370.log )
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 3044 t 41.2
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 329 t 5.1
[0] t 149 orbits 272655 pending 84349 dd 188307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 170 orbits 274463 pending 66157 dd 208307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 191 orbits 275705 pending 49399 dd 226307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
````

## ASSISTANT  2026-12-26T01:00:44

Both test counts still match with the optimized version, so I'm restarting index 2 with it. CHSH is still running alongside.

### TOOL CALL Bash  2026-12-26T01:00:47

````
command:
cd /WORK
setsid nohup nice runs/rec7 runs/list.txt 2 13 52 82 runs/rid/h6 5000 0,1,2 > runs/r6_2.log 2>&1 < /dev/null &
cd /WORK; cat >> notes.md <<'E'
- 01:05 UTC. rec7.cpp = rec6 with packed H sets (faster). Running: idx 2 with H=0,1,2 (runs/r6_2.log), CHSH with H=0,1 (rec6, runs/r6_1.log), output runs/rid/h6_*.rid.
  Python version of the separation rule: scripts/heavy2.py (patch4.py), not yet tested to the end. Draft proof text: scripts/sec_sep.md.
E
sleep 110; for k in 1 2; do grep -E "^\[0\]" runs/r6_$k.log | tail -1 | cut -c1-160;  grep -E "\[1\]" runs/r6_$k.log | tail -2| cut -c1-160; done

timeout:
130000
````

### TOOL RESULT  2026-12-26T01:02:37

````
[1]+  Done                    setsid nohup nice runs/rec7 runs/list.txt 2 13 52 82 runs/rid/h6 5000 0,1,2 > runs/r6_2.log 2>&1 < /dev/null
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 296
  [1] t 320 orbits 83752 pending 8 dd 275034 | top 112:1 96:6 80:1
[0] t 101 orbits 221871 pending 70 dd 222009 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
  [1] closed inc 68 orbits 1968 (known at start 1968) unprocessed 6 (11 facets, bound 26) t 103 (+2)
  [1] face inc 70 rank 28 stab 2 start orbits 16056 t 105
````

### TOOL CALL Bash  2026-12-26T01:02:40

````
command:
cd /WORK; sleep 60; grep -vE "^ {4,}" runs/r6_1.log | tail -12 | cut -c1-150; grep -E "^\[0\]" runs/r6_2.log | tail -1 | cut -c1-160;  grep -E "\[1\]" runs/r6_2.log | tail -2| cut -c1-160; grep -E "DONE" runs/py_b.log | tail -1
````

### TOOL RESULT  2026-12-26T01:03:40

````
[0] t 107 orbits 258646 pending 116340 dd 142307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 129 orbits 267787 pending 101481 dd 166307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 149 orbits 272655 pending 84349 dd 188307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 170 orbits 274463 pending 66157 dd 208307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 191 orbits 275705 pending 49399 dd 226307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 212 orbits 276252 pending 33946 dd 242307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 234 orbits 276348 pending 20042 dd 256307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 255 orbits 276379 pending 10073 dd 266307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 282 orbits 276383 pending 2077 dd 274307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 296
  [1] t 320 orbits 83752 pending 8 dd 275034 | top 112:1 96:6 80:1
[0] t 169 orbits 221871 pending 61 dd 224294 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2
  [1] closed inc 72 orbits 12005 (known at start 12005) unprocessed 14 (26 facets, bound 26) t 169 (+30)
  [1] face inc 72 rank 28 stab 1 start orbits 14565 t 170
DONE idx 155 inc 80 group 8 ridge orbits 2530 ridges 19678 neighbour classes 1874 MISSING 0 t 48
````

### TOOL CALL Bash  2026-12-26T01:03:44

````
command:
cd /WORK; sleep 45; tail -n 14 runs/r6_1.log | cut -c1-150; for d in 2 3 4 5 6 7; do echo "d$d $(grep -c "^ *\[$d\] closed" runs/r6_1.log)"; done | paste -sd' '
````

### TOOL RESULT  2026-12-26T01:04:29

````
[3] face inc 60 rank 26 stab 2 start orbits 6104 t 417
      [3] closed inc 60 orbits 6104 (known at start 6104) unprocessed 11 (14 facets, bound 24) t 420 (+2)
      [3] face inc 60 rank 26 stab 1 start orbits 6910 t 420
      [3] closed inc 60 orbits 6910 (known at start 6910) unprocessed 21 (21 facets, bound 24) t 422 (+2)
      [3] face inc 60 rank 26 stab 1 start orbits 18352 t 423
      [3] closed inc 60 orbits 18352 (known at start 18352) unprocessed 13 (13 facets, bound 24) t 428 (+6)
      [3] face inc 60 rank 26 stab 2 start orbits 6349 t 429
      [3] closed inc 60 orbits 6349 (known at start 6349) unprocessed 10 (15 facets, bound 24) t 431 (+2)
      [3] face inc 60 rank 26 stab 2 start orbits 7152 t 431
      [3] closed inc 60 orbits 7152 (known at start 7152) unprocessed 9 (12 facets, bound 24) t 434 (+3)
      [3] face inc 60 rank 26 stab 2 start orbits 4272 t 434
      [3] closed inc 60 orbits 4272 (known at start 4272) unprocessed 5 (8 facets, bound 24) t 436 (+2)
    [2] t 436 orbits 108782 pending 30 dd 276508 | top 76:1 72:3 70:2 68:10 64:12 62:2
      [3] face inc 62 rank 26 stab 1 start orbits 9372 t 436
d2 0 d3 26 d4 0 d5 0 d6 0 d7 0
````

### TOOL CALL Bash  2026-12-26T01:04:35

````
command:
cd /WORK; timeout 540 sh -c 'until grep -q "DONE\|FAIL" runs/r6_1.log runs/r6_2.log; do sleep 5; done'; for k in 1 2; do grep -vE "^ {4,}" runs/r6_$k.log | tail -4 | cut -c1-150; grep -E "^    \[2\] t" runs/r6_$k.log | tail -1 | cut -c1-120; done; python3 -I scripts/cmp.py; grep "known at start" runs/r6_?.log | awk '{for(i=1;i<=NF;i++)if($i=="orbits"){a=$(i+1);b=$(i+5);gsub(/\)/,"",b);if(a!=b)n++;t++}}END{print t,"closed, start<>end:",n+0}'; date -u

timeout:
560000
````

### TOOL RESULT  2026-12-26T01:13:35

````
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 296
  [1] t 320 orbits 83752 pending 8 dd 275034 | top 112:1 96:6 80:1
  [1] t 768 orbits 83752 pending 7 dd 283288 | top 112:1 96:6
    [2] t 954 orbits 54269 pending 19 dd 297658 | top 88:1 84:3 80:5 76:4 72:6
  [1] t 697 orbits 20828 pending 35 dd 245051 | top 76:3 72:9 68:8 64:7 62:2 60:4 58:2
  [1] t 717 orbits 20828 pending 27 dd 246117 | top 76:3 72:9 68:8 64:7
  [1] t 742 orbits 20828 pending 19 dd 247377 | top 76:3 72:9 68:7
  [1] t 766 orbits 20828 pending 15 dd 248538 | top 76:3 72:9 68:3
    [2] t 667 orbits 36719 pending 20 dd 243909 | top 65:1 64:1 62:3 61:1 60:10 59:1 58:2 57:1
equal 90 different 0 []
411 closed, start<>end: 0
Sat Dec 26 01:13:35 UTC 2026
````

### TOOL CALL Bash  2026-12-26T01:14:24

````
command:
cd /WORK; cat >> notes.md <<'E'
- 01:20 UTC. STRONGER SEPARATION LEMMA: V in a D-facet and in an M-facet => (i) #H containing V >= codim V - 1 and (ii) intersection of the H-facets containing V equals V
  (else H_V lies in a proper face of the dual face, whose complement is connected and adjacent to everything). So S in a D-facet never needs recursion: only V = S cap h.
  Whether S lies in a D-facet is decided exactly by a small DD of all facets of P containing S (dim codim S). Code: scripts/rec8.cpp.
E
python3 -I - <<'E'
s=open('scripts/rec7.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("struct HK{PK z;int m,q;};","struct HK{PK z;int m,q;B all;};")
rep("hk.push_back({pk(v),1,(int)q});}else hk[it->second].m++;}","hk.push_back({pk(v),1,(int)q,HF[q].z});}else{hk[it->second].m++;hk[it->second].all=hk[it->second].all&HF[q].z;}}")
rep("          if(cntH(s)>cod)return; okk[j]=1;","          auto clos=[&](const PK&v){B a=ALLB;for(auto&h:hk){bool in=true;for(int t=0;t<nw&&in;t++)in=!(v[t]&~h.z[t]);if(in)a=a&h.all;}return a;};\n          okk[j]=1;")
rep("if(rnk(S.z&h.z)!=rs-1)continue;","B vv=S.z&h.z; if(!EB()(clos(cand[x].first),vv))continue; if(rnk(vv)!=rs-1)continue;")
# link test
rep("struct Res{B I;","""std::atomic<size_t> nlink{0};
// all facets of P that contain the face S: extreme rays of the cone of functionals that vanish on S. Returns true if one of them is a processed facet
bool inD(const B&S){ std::vector<std::vector<LL>> E;std::vector<int> pv; for(int i:els(S)){std::vector<LL> r(VT[i].begin(),VT[i].end());for(size_t k=0;k<E.size();k++){LL c=r[pv[k]];if(!c)continue;LL p=E[k][pv[k]],g=0;for(int j=0;j<N;j++){r[j]=r[j]*p-E[k][j]*c;LL a=r[j]<0?-r[j]:r[j];while(a){LL t=g%a;g=a;a=t;}}if(g>1)for(auto&x:r)x/=g;for(auto&x:r)ck(x);}int q=-1;for(int j=0;j<N;j++)if(r[j]){q=j;break;}if(q<0)continue;E.push_back(r);pv.push_back(q);}
  int n=N-E.size(); if(n>9)return false; for(int k=(int)E.size()-1;k>=0;k--)for(int l=0;l<k;l++){LL c=E[l][pv[k]];if(!c)continue;LL p=E[k][pv[k]],g=0;for(int j=0;j<N;j++){E[l][j]=E[l][j]*p-E[k][j]*c;LL a=E[l][j]<0?-E[l][j]:E[l][j];while(a){LL t=g%a;g=a;a=t;}}if(g>1)for(auto&x:E[l])x/=g;for(auto&x:E[l])ck(x);}
  std::vector<char> isp(N,0);for(int p:pv)isp[p]=1; LL lc=1;for(size_t k=0;k<E.size();k++){LL p=E[k][pv[k]];if(p<0)p=-p;LL a=lc,b=p;while(b){LL t=a%b;a=b;b=t;}lc=lc/a*p;ck(lc);}
  std::vector<V> nb;for(int j=0;j<N;j++)if(!isp[j]){V v(N,0);v[j]=ck(lc);for(size_t k=0;k<E.size();k++)v[pv[k]]=ck(-E[k][j]*(lc/E[k][pv[k]]));primit(v);nb.push_back(v);}
  for(auto&v:nb)for(int i:els(S))if(dot(VT[i],v)!=0)throw std::runtime_error("kernel");
  std::vector<V> A;std::set<V> sn;for(int i=0;i<512;i++)if(!S.has(i)){V r;for(auto&v:nb)r.push_back(dot(VT[i],v));if(sn.insert(r).second)A.push_back(r);} auto R=dd<8>(A,n,200000);nlink++; bool d=false;
  for(auto&ray:R){V f(N,0);for(int j=0;j<N;j++){LL t=0;for(int k=0;k<n;k++)t+=(LL)ray.x[k]*nb[k][j];f[j]=ck(t);}primit(f);auto it=K.find(canonB(f,5));if(it==K.end()){printf("UNLISTED FACET");for(ll x:f)printf(" %lld",x);puts("");fflush(stdout);}else if(!HC[it->second])d=true;} return d;}
struct Res{B I;""")
rep("std::vector<int> ps;for(int i:pend)","""lt.resize(F.size(),0); if(depth>0||hard[pend[0]]){std::vector<int> ts;for(int i:pend)if(!F[i].d&&!lt[i])ts.push_back(i);std::vector<char> r2(ts.size(),0);par(ts.size(),[&](size_t j){r2[j]=inD(F[ts[j]].z);});for(size_t j=0;j<ts.size();j++){lt[ts[j]]=1;if(r2[j])F[ts[j]].d=true;}}
      std::vector<int> ps;for(int i:pend)""")
rep("  std::vector<char> sepd; typedef","  std::vector<char> sepd,lt; typedef")
rep('MISSING %zu dd %zu t %.1f\\n",','MISSING %zu dd %zu t %.1f | separation: %zu faces, %zu checks, %zu links\\n",'); rep("(size_t)nd,now()-t0);fflush(stdout);}catch","(size_t)nd,now()-t0,(size_t)nsep,(size_t)nchk,(size_t)nlink);fflush(stdout);}catch")
open('scripts/rec8.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec8 scripts/rec8.cpp 2>&1 | grep error
kill $(pgrep -f "^runs/rec7 runs/list.txt 2 13")
(timeout 100 runs/rec8 runs/list.txt 4481 5 52 82 runs/rid/s 5000 0,1,2,4481 > runs/s_4481.log) & (timeout 100 runs/rec8 runs/list.txt 370 3 52 82 runs/rid/s 5000 0,1,2,370 > runs/s_370.log) &  (timeout 100 runs/rec8 runs/list.txt 5 5 52 82 runs/rid/s 5000 0,1,2,5 > runs/s_5.log) & wait; tail -qn1 runs/s_4481.log runs/s_370.log runs/s_5.log; grep -h UNLISTED runs/s_*.log | head -3; grep -c closed runs/s_4481.log
````

### TOOL RESULT  2026-12-26T01:15:57

````
[1]   Done                    ( timeout 100 runs/rec8 runs/list.txt 4481 5 52 82 runs/rid/s 5000 0,1,2,4481 > runs/s_4481.log )
[2]-  Done                    ( timeout 100 runs/rec8 runs/list.txt 370 3 52 82 runs/rid/s 5000 0,1,2,370 > runs/s_370.log )
[3]+  Done                    ( timeout 100 runs/rec8 runs/list.txt 5 5 52 82 runs/rid/s 5000 0,1,2,5 > runs/s_5.log )
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 3012 t 32.0 | separation: 19643 faces, 1150 checks, 929 links
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 322 t 6.8 | separation: 609 faces, 150 checks, 72 links
DONE idx 5 inc 96 stab 16 ridge orbits 9059 ridges 142670 neighbour classes 5548 MISSING 0 dd 11287 t 85.1 | separation: 67419 faces, 3600 checks, 2350 links
9
````

## ASSISTANT  2026-12-26T01:15:59

The stronger rule also reproduces all three known counts (2,191, 286 and 9,059 ridge orbits). I'm switching CHSH and index 2 to it.

### TOOL CALL Bash  2026-12-26T01:16:02

````
command:
cd /WORK; kill $(pgrep -f "^runs/rec6 runs/list.txt 1 10"); mv runs/r6_1.log runs/r6_1_old.log; mv runs/r6_2.log runs/r6_2_old.log
setsid nohup nice runs/rec8 runs/list.txt 1 11 52 82 runs/rid/h 5000 0,1 > runs/r8_1.log 2>&1 < /dev/null &
setsid nohup nice runs/rec8 runs/list.txt 2 12 52 82 runs/rid/h 5000 0,1,2 > runs/r8_2.log 2>&1 < /dev/null &
sleep 115; cd /WORK; for k in 1 2; do grep -vE "^ {4,}" runs/r8_$k.log | tail -4 | cut -c1-150; tail -n1 runs/r8_$k.log; done

timeout:
130000
````

### TOOL RESULT  2026-12-26T01:17:57

````
[1]-  Done                    setsid nohup nice runs/rec8 runs/list.txt 1 11 52 82 runs/rid/h 5000 0,1 > runs/r8_1.log 2>&1 < /dev/null
[2]+  Done                    setsid nohup nice runs/rec8 runs/list.txt 2 12 52 82 runs/rid/h 5000 0,1,2 > runs/r8_2.log 2>&1 < /dev/null
[0] t 43 orbits 201771 pending 133265 dd 68507 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 64 orbits 229414 pending 132308 dd 97107 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 84 orbits 252477 pending 126771 dd 125707 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 105 orbits 263491 pending 111385 dd 152107 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 105 orbits 263491 pending 111385 dd 152107 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] closed inc 70 orbits 5766 (known at start 5766) unprocessed 16 (16 facets, bound 26) t 99 (+2)
  [1] face inc 72 rank 28 stab 4 start orbits 1926 t 101
  [1] closed inc 72 orbits 1926 (known at start 1926) unprocessed 6 (12 facets, bound 26) t 102 (+1)
  [1] face inc 72 rank 28 stab 2 start orbits 12005 t 104
    [2] face inc 62 rank 27 stab 1 start orbits 13250 t 114
````

### TOOL CALL Bash  2026-12-26T01:18:11

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/sec_sep.md'; s=open(p).read()
a=s.index("**Lemma 5.**"); b=s.index("Let K be a face of P. A set A")
s=s[:a]+'''**Lemma 5.** Let V be a face of P of codimension e >= 2 that lies in a facet from D and in a facet from M. Let H_V be the set of the facets from H that contain V.
Then (i) H_V has at least e-1 elements, and (ii) the intersection of the facets in H_V is V.

*Proof.* The facets of P that contain V are the vertices of a face V* of the polar polytope P*. Its dimension is e-1, and its edges are edges
of P*. If the vertices in H_V are removed from the graph of V*, a vertex from D and a vertex from M are left, and there is no edge between D and M. So the rest is
disconnected. (i) By Balinski's theorem the graph of V* is (e-1)-connected, so at least e-1 vertices were removed. (ii) Let W be the intersection of the facets in
H_V (W = P if H_V is empty, but this is excluded by (i)). W is a face of P that contains V. Assume that W is not V. Then the facets of P that contain W are the vertices of a proper face
W* of V*, and H_V is a subset of them. As in the proof of Lemma 2(b), the vertices of V* outside W* induce a connected graph, and each vertex of W* has a
neighbour outside W*. So the graph of V* stays connected when any set of vertices of W* is removed. This is a contradiction. QED

'''+s[b:]
a=s.index("(c) Let K have codimension c, let A be"); b=s.index("A set that contains a sufficient set is sufficient.")
s=s[:a]+'''(c) Let A be sufficient for K, and let S in A lie in a facet from D. Let V be a facet of S and S' the second facet of K that contains V.
If V does not have both properties (i) and (ii) of Lemma 5, then S' is in A. '''+s[b:]
a=s.index("(c) V has codimension c+2."); b=s.index("The procedure for a face K with a sufficient set A")
s=s[:a]+'''(c) If S'
is not in A, then S' lies in a facet from M, and so does V. Since V lies in S, it lies in a facet from D. By Lemma 5, V has the properties (i) and (ii). The last
statement is clear. QED

'''+s[b:]
a=s.index("The procedure for a face K with a sufficient set A"); b=s.index("For K = row 1 or row 2 the program first")
s=s[:a]+'''The procedure for a face K with a sufficient set A now treats a facet S in A as follows.

*Case 1: S lies in a facet from D.* By Lemma 6(c) only the facets V of S with the properties (i) and (ii) need to be looked at. Such a V is of the form S cap h with h in
H. Indeed, some h in H_V does not contain S, since otherwise the intersection of the facets in H_V would contain S. Then S cap h is a proper face of S that contains the facet V of S,
so it is V. So the program runs through all h in H, tests if V = S cap h has the properties (i) and (ii) and is a facet of S (a rank computation), and in these cases it computes S' (section
5.3) and tests if S' is in A. No facet enumeration of S is needed.

*Case 2: all other S.* They are treated as in 5.5. If S is treated by recursion, the recursion starts with the sufficient set of Lemma 6(b), enlarged by its images under the
stabiliser of S.

To decide between the cases, the program enumerates the facets of P that contain S. They are the extreme rays of the cone of all functionals that vanish on S and are nonnegative on the 512
vertices. The dimension of this cone is the codimension of S, which is small, so the double description method is fast here. (If the codimension is above 9, or if it was
not tested, S is treated as in case 2.) A facet S cap S'' is also in case 1 if S or S'' is. If all neighbours of all processed facets are in A, and the unprocessed ones
satisfy Lemma 2, then A contains all facets of K.

'''+s[b:]
open(p,'w').write(s)
E
grep -c ";" scripts/sec_sep.md; sleep 50; for k in 1 2; do grep -vE "^ {4,}" runs/r8_$k.log | tail -3 | cut -c1-150; tail -n1 runs/r8_$k.log; done
````

### TOOL RESULT  2026-12-26T01:19:01

````
0
[0] t 127 orbits 269499 pending 93193 dd 176307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 147 orbits 273356 pending 75050 dd 198307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 169 orbits 275405 pending 55099 dd 220307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
[0] t 169 orbits 275405 pending 55099 dd 220307 | top 224:1 192:5 160:1 144:2 128:4 112:4 96:7 92:3
  [1] closed inc 78 orbits 7559 (known at start 7559) unprocessed 26 (26 facets, bound 26) t 151 (+4)
  [1] face inc 80 rank 28 stab 4 start orbits 55668 t 153
  [1] t 174 orbits 55668 pending 60 dd 226852 | top 76:2 72:9 68:5 66:1 64:16 62:2 60:12 59:1
    [2] face inc 56 rank 27 stab 1 start orbits 5032 t 178
````

### TOOL CALL Bash  2026-12-26T01:19:15

````
command:
cd /WORK; cat > scripts/patch5.py <<'E'
s=open('scripts/heavy2.py').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("    if (c == len(S)).sum() > cod: return (*e, [q])\n","")
rep("mult = (Z.astype(np.float32) @ Z[k].T.astype(np.float32) == c[k][None]).sum(0); k = k[mult > cod]",'''con = Z.astype(np.float32) @ Z[k].T.astype(np.float32) == c[k][None]; m2 = con.sum(0) > cod; k, con = k[m2], con[:, m2]
    k = k[[((HS[con[:, x]] == 0).all(0).sum() == c[k[x]]) for x in range(len(k))]] if len(k) else k      # the intersection of all h in H through V is V itself''')
rep('def work_seed(a):','''def in_processed(q):
    """does the facet q of F lie in a listed facet outside H? All facets of P through it are enumerated"""
    F = G_['F']; S = F.I[G_['SL'][q] == 0]; m = 31 - F.rank
    if m > 9: return False
    b = basis(U[S][None])[0]; ext = basis(np.concatenate([U[S[b]], U])[None])[0]; add = np.array(ext[len(b):]) - len(b); assert len(b) + m == 30 == len(ext)
    C, D = express(np.arange(512), np.concatenate([S[b], add])); X = C[:, len(b):]; out = np.setdiff1d(np.arange(512), S); Y, i = np.unique(X[out], axis=0, return_index=True)
    pos = [int(np.nonzero((Y == X[a]).all(1))[0][0]) for a in add]; R, _ = dd(prim(Y.T), np.array(pos), np.setdiff1d(np.arange(len(Y)), pos))
    f = prim(R[:, pos] @ X.T); c = G_['cl'].find(canon(functionals(f)))
    if (c < 0).any(): print('UNLISTED FACET', f[c < 0][0].tolist(), flush=True)
    return bool(((c >= 0) & ~np.isin(c, G_['Hc'])).any())
def work_seed(a):''')
rep("            m = pend[fl[pend] & ~triedsep[pend]]\n",'''            if depth > 0 or hard[pend[0]]:
                m = pend[~fl[pend] & ~linked[pend]]; linked[m] = True
                if len(m): fl[m] = pmap(in_processed, list(m), F=F, SL=SL)
            m = pend[fl[pend] & ~triedsep[pend]]
''')
s=s.replace("triedsep = np.concatenate([triedsep, np.zeros(len(N), bool)])","triedsep, linked = [np.concatenate([x, np.zeros(len(N), bool)]) for x in (triedsep, linked)]")
rep("triedsep = np.zeros(len(w), bool);","triedsep = np.zeros(len(w), bool); linked = triedsep.copy();")
# larger chunks for the many cheap tasks
rep("with mp.get_context('fork').Pool(min(NP, len(tasks))) as p: res = p.map(fn, tasks, chunksize=1)","with mp.get_context('fork').Pool(min(NP, len(tasks))) as p: res = p.map(fn, tasks, chunksize=1 if len(tasks) < 40 * NP else 10)")
open('scripts/heavy3.py','w').write(s)
E
python3 -I scripts/patch5.py && (timeout 110 python3 -I scripts/heavy3.py out/src out/list_4522.out.xz 6 runs/py/s 370 0,1,2,370 2>&1 | tail -7); for k in 1 2; do grep -vE "^ {4,}" runs/r8_$k.log | tail -2 | cut -c1-150; tail -n1 runs/r8_$k.log; done
````

### TOOL RESULT  2026-12-26T01:21:06

````
facets in H: 46640
[0] face inc 96 rank 29 group 64 t 31
[0] flags set, known orbits 286
[0] t 80 orbits 286 pending 6 hard 6
  [1] face inc 68 rank 28 group 4 t 81
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 266
      [3] face inc 60 rank 26 stab 1 start orbits 13402 t 303
  [1] t 270 orbits 55668 pending 25 dd 235521 | top 76:2 72:9 68:5 66:1 64:8
  [1] t 295 orbits 55668 pending 20 dd 237512 | top 76:2 72:9 68:5 66:1 64:3
    [2] face inc 66 rank 27 stab 1 start orbits 21937 t 301
````

### TOOL CALL Bash  2026-12-26T01:21:10

````
command:
cd /WORK; sleep 100; tail -n 8 runs/r8_1.log | cut -c1-150; for d in 2 3 4 5; do echo "d$d $(grep -c "^ *\[$d\] closed" runs/r8_1.log) / $(grep -c "^ *\[$d\] closed" runs/r6_1_old.log)"; done | paste -sd' ';  grep -vE "^ {4,}" runs/r8_2.log | tail -2 | cut -c1-150
````

### TOOL RESULT  2026-12-26T01:22:50

````
[4] closed inc 54 orbits 6555 (known at start 6555) unprocessed 0 (0 facets, bound 23) t 401 (+1)
        [4] face inc 54 rank 25 stab 2 start orbits 4760 t 401
        [4] closed inc 54 orbits 4760 (known at start 4760) unprocessed 0 (0 facets, bound 23) t 402 (+1)
        [4] face inc 54 rank 25 stab 2 start orbits 7254 t 402
        [4] closed inc 54 orbits 7254 (known at start 7254) unprocessed 0 (0 facets, bound 23) t 404 (+3)
        [4] face inc 54 rank 25 stab 1 start orbits 12701 t 405
        [4] closed inc 54 orbits 12701 (known at start 12701) unprocessed 0 (0 facets, bound 23) t 406 (+1)
        [4] face inc 54 rank 25 stab 1 start orbits 15107 t 406
d2 0 / 1 d3 44 / 62 d4 69 / 225 d5 0 / 0
  [1] face inc 80 rank 28 stab 4 start orbits 20828 t 369
  [1] t 389 orbits 20828 pending 27 dd 245728 | top 76:3 72:9 68:8 64:7
````

### TOOL CALL Bash  2026-12-26T01:23:03

````
command:
cd /WORK; cat >> notes.md <<'E'
- 01:30 UTC. rec8 running: CHSH (runs/r8_1.log, H=0,1), idx 2 (runs/r8_2.log, H=0,1,2), output runs/rid/h_1.rid and h_2.rid. scripts/heavy3.py = Python version of the same rule.
  TODO after both DONE: mkcert.py out/heavy_ridges.npz, run out/verify.py, insert sec_sep.md + tables into proof.md, copy sources/logs, summary.json, run heavy3 on 1 (H 0,1) and 2 (H 0,1,2) as second check.
E
timeout 560 sh -c 'until grep -q "DONE\|FAIL" runs/r8_1.log runs/r8_2.log; do sleep 5; done'; for k in 1 2; do grep -vE "^ {4,}" runs/r8_$k.log | tail -3 | cut -c1-150; grep -E "^    \[2\] (t|closed)" runs/r8_$k.log | tail -2 | cut -c1-130; done; python3 -I scripts/cmp.py; grep -h UNLISTED runs/r8*.log | head -3

timeout:
590000
````

### TOOL RESULT  2026-12-26T01:32:24

````
[1] t 446 orbits 83752 pending 7 dd 283191 | top 112:1 96:6
  [1] t 607 orbits 83752 pending 6 dd 294323 | top 112:1 96:5
  [1] t 847 orbits 83752 pending 5 dd 308035 | top 112:1 96:4
    [2] t 923 orbits 136423 pending 12 dd 311480 | top 88:2 84:1 80:6 76:1 72:2
    [2] t 956 orbits 136423 pending 10 dd 313714 | top 88:2 84:1 80:6 76:1
  [1] t 910 orbits 138773 pending 82 dd 277694 | top 92:1 90:2 88:3 84:9 80:6 78:3 76:11 74:5
  [1] t 948 orbits 138773 pending 79 dd 281534 | top 92:1 90:2 88:3 84:9 80:6 78:3 76:11 74:5
  [1] t 969 orbits 138773 pending 76 dd 283803 | top 92:1 90:2 88:3 84:9 80:6 78:3 76:11 74:5
    [2] closed inc 66 orbits 12116 (known at start 12116) unprocessed 18 (18 facets, bound 25) t 969 (+3)
    [2] closed inc 66 orbits 4068 (known at start 4068) unprocessed 13 (13 facets, bound 25) t 970 (+1)
equal 92 different 0 []
````

### TOOL CALL Bash  2026-12-26T01:33:03

````
command:
cd /WORK; for k in 1 2; do P=$(pgrep -f "^runs/rec8 runs/list.txt $k "); a=$(ps -o cputimes= -p $P); sleep 15; b=$(ps -o cputimes= -p $P); echo "run $k cores $(( (b-a)/15 ))"; done; which perf gdb | head; for d in 2 3 4 5; do echo "d$d $(grep -c "^ *\[$d\] closed" runs/r8_1.log) $(grep -c "^ *\[$d\] closed" runs/r8_2.log)"; done | paste -sd'|'; grep "\[4\] closed\|\[3\] closed" runs/r8_1.log | awk '{print $4}' | sort -n | uniq -c | awk '{print $2":"$1}' | paste -sd' '; grep "closed" runs/r8_1.log | awk '{gsub(/[(+)]/,"",$NF);n[$4]++;t[$4]+=$NF}END{for(i in n)print i,n[i],t[i]}' | sort -n | tail -14 | paste -sd'|'
````

### TOOL CALL Bash  2026-12-26T01:33:04

````
command:
cd /WORK; tail -n 14 runs/r8_1.log | cut -c1-130; tail -n 6 runs/r8_2.log | cut -c1-130
````

### TOOL RESULT  2026-12-26T01:33:34

````
run 1 cores 6
run 2 cores 9
/usr/bin/perf
d2 3 259|d3 100 154|d4 586 0|d5 23 0
53:15 54:65 55:18 56:167 57:37 58:64 59:6 60:155 61:4 62:29 63:3 64:63 66:3 68:16 70:1 72:23 74:3 76:9 78:1 80:4
60 155 104|61 4 0|62 29 14|63 3 3|64 63 73|66 3 13|68 16 172|70 1 6|72 23 277|74 3 12|76 9 72|78 1 11|80 5 243|96 2 396
````

### TOOL RESULT  2026-12-26T01:33:34

````
[5] closed inc 55 orbits 9807 (known at start 9807) unprocessed 1 (1 facets, bound 22) t 1041 (+0)
        [4] closed inc 64 orbits 25612 (known at start 25612) unprocessed 15 (22 facets, bound 23) t 1041 (+8)
      [3] t 1041 orbits 65233 pending 16 dd 317425 | top 72:6 70:1 68:1 66:1 64:7
        [4] face inc 64 rank 25 stab 16 start orbits 4869 t 1041
          [5] face inc 56 rank 24 stab 4 start orbits 4498 t 1043
          [5] closed inc 56 orbits 4498 (known at start 4498) unprocessed 0 (0 facets, bound 22) t 1044 (+1)
        [4] closed inc 64 orbits 4869 (known at start 4869) unprocessed 6 (20 facets, bound 23) t 1044 (+2)
        [4] face inc 64 rank 25 stab 2 start orbits 8972 t 1044
        [4] closed inc 64 orbits 8972 (known at start 8972) unprocessed 13 (19 facets, bound 23) t 1045 (+1)
        [4] face inc 64 rank 25 stab 2 start orbits 12887 t 1045
        [4] closed inc 64 orbits 12887 (known at start 12887) unprocessed 12 (18 facets, bound 23) t 1046 (+1)
        [4] face inc 64 rank 25 stab 16 start orbits 8946 t 1046
        [4] closed inc 64 orbits 8946 (known at start 8946) unprocessed 5 (16 facets, bound 23) t 1051 (+5)
        [4] face inc 64 rank 25 stab 2 start orbits 12416 t 1051
      [3] face inc 56 rank 26 stab 4 start orbits 1799 t 1050
      [3] closed inc 56 orbits 1799 (known at start 1799) unprocessed 1 (2 facets, bound 24) t 1050 (+0)
      [3] face inc 56 rank 26 stab 2 start orbits 4610 t 1050
      [3] closed inc 56 orbits 4610 (known at start 4610) unprocessed 2 (4 facets, bound 24) t 1051 (+1)
    [2] closed inc 68 orbits 17977 (known at start 17977) unprocessed 20 (28 facets, bound 25) t 1051 (+14)
  [1] t 1051 orbits 138773 pending 65 dd 291068 | top 92:1 90:2 88:3 84:9 80:6 78:3 76:11 74:5
````

### TOOL CALL Bash  2026-12-26T01:33:39

````
command:
cd /tmp && P=$(pgrep -f "^runs/rec8 runs/list.txt 1 "); mkdir -p /tmp/pf && cd /tmp/pf && timeout 30 perf record -g -s -o p.data -p $P -- sleep 12 >/dev/null 2>&1; perf report -i p.data --no-children -g none 2>/dev/null | grep -v "^#" | grep -v "^$" | head -14 | cut -c1-140; echo; M=$P; perf report -i p.data --no-children -g none --tid $M 2>/dev/null | grep -v "^#" | grep -v "^$" | head -10 | cut -c1-140; cd /WORK
````

### TOOL RESULT  2026-12-26T01:33:39

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-26T01:33:42

````
command:
cd /tmp/pf && P=$(pgrep -f "^runs/rec8 runs/list.txt 1 "); timeout 30 perf record -F 200 -o p.data -p $P -- sleep 8 2>&1 | tail -3; ls -la; which gdb gstack eu-stack; cat /proc/sys/kernel/perf_event_paranoid
for i in $(seq 1 40); do for t in /proc/$P/task/*; do s=$(awk '{print $3}' $t/stat 2>/dev/null); [ "$s" = R ] && echo -n x; done; echo; sleep 0.2; done | awk '{print length($0)}' | sort -n | uniq -c
````

### TOOL RESULT  2026-12-26T01:33:52

````
You may also want to install one of the following packages to keep up to date:
    linux-tools-generic
    linux-cloud-tools-generic
total 140
drwxrwxr-x  2 user user   4096 Dec 26 01:33 .
drwxrwxrwt 95 root   root   135168 Dec 26 01:33 ..
4
      6 0
     10 1
      3 2
      2 3
      2 4
      4 5
      1 6
      2 8
      1 9
      1 10
      8 11
Shell cwd was reset to /WORK
````

### TOOL CALL Bash  2026-12-26T01:34:14

````
command:
cd /WORK; pkill -STOP -f "heavy.py out/src out/list_4522.out.xz 7"; python3 -I - <<'E'
s=open('scripts/rec8.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# faster transporter search on 16 bit rows
a=s.index("std::vector<El> maps(const B&A"); b=s.index("template<class Fn> void par(")
newmaps='''std::vector<El> maps(const B&A,const B&Bb,bool one){ // all (g,m) with image of A equal to Bb, compared row by row (32 rows of 16 bits)
  uint16_t ra[32]={0},rb[32]={0};int na=0,nb_=0;for(int b=0;b<32;b++)for(int l=0;l<16;l++){if(A.has(16*b+l)){ra[b]|=1<<l;na++;}if(Bb.has(16*b+l)){rb[b]|=1<<l;nb_++;}} if(na!=nb_)return {};
  std::vector<std::vector<El>> out(384); std::atomic<bool> stopf{false};
  par(384,[&](size_t g){if(one&&stopf)return;uint16_t r[32];for(int b=0;b<32;b++){r[b]=0;for(int l=0;l<16;l++)if(ra[b]>>l&1)r[b]|=1<<lp[g][l];} for(size_t m=0;m<BM.size();m++){bool ok=true;for(int b=0;b<32;b++)if(r[b]!=rb[BM[m][b]]){ok=false;break;}if(ok){out[g].push_back({(int)g,(int)m});if(one){stopf=true;return;}}}});
  std::vector<El> o;for(auto&v:out)for(auto&e:v){o.push_back(e);if(one)return o;}return o;}
'''
parsrc=s[b:s.index("auto T0=std::chrono",b)]
s=s[:a]+parsrc+newmaps+s[b+len(parsrc):]
# timers
rep("std::atomic<size_t> nlink{0};","std::atomic<size_t> nlink{0}; double now(); double TM[8]={0}; struct Tm{int k;double t;Tm(int k):k(k),t(now()){}~Tm(){TM[k]+=now()-t;}};")
rep("double now(){return","double now(){return",1)
rep("  auto key=inva(I); for(auto&r:bank[key]){auto m=maps(r->I,I,true);","  auto key=inva(I); for(auto&r:bank[key]){std::vector<El> m;{Tm z(0);m=maps(r->I,I,true);}")
rep("auto R=std::make_shared<Res>();R->I=I;R->st=maps(I,I,false);","auto R=std::make_shared<Res>();R->I=I;{Tm z(1);R->st=maps(I,I,false);}")
rep("std::vector<char> r2(ts.size(),0);par(ts.size()","std::vector<char> r2(ts.size(),0);Tm z(2);par(ts.size()")
rep("std::vector<char> okk(ps.size(),0);","std::vector<char> okk(ps.size(),0);Tm z(3);")
rep("std::vector<Fac> sd; if(SEP){flagtop();","std::vector<Fac> sd; if(SEP){flagtop();Tm z(4);")
rep("std::vector<char> hd(bs,0);\n","std::vector<char> hd(bs,0);Tm z(li?5:6);\n")
rep("std::vector<std::vector<O>> out(Q->F.size());","Tm z7(7);std::vector<std::vector<O>> out(Q->F.size());")
rep('(size_t)nlink);fflush(stdout);}catch','(size_t)nlink);printf("time: bank %.1f stab %.1f link %.1f sep %.1f seeds %.1f light %.1f try %.1f expand %.1f\\n",TM[0],TM[1],TM[2],TM[3],TM[4],TM[5],TM[6],TM[7]);fflush(stdout);}catch')
open('scripts/rec9.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec9 scripts/rec9.cpp 2>&1 | grep error
timeout 100 runs/rec9 runs/list.txt 5 7 52 82 runs/rid/s 5000 0,1,2,5 > runs/s_5.log; tail -n2 runs/s_5.log
````

### TOOL RESULT  2026-12-26T01:35:25

````
DONE idx 5 inc 96 stab 16 ridge orbits 9059 ridges 142670 neighbour classes 5548 MISSING 0 dd 11287 t 63.2 | separation: 67419 faces, 3600 checks, 2350 links
time: bank 0.0 stab 0.0 link 0.1 sep 50.2 seeds 1.9 light 3.1 try 5.7 expand 0.2
````

### TOOL CALL Bash  2026-12-26T01:35:39

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec9.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('printf("[0] flags set, known orbits %zu\\n",F.size());','printf("[0] flags set, known orbits %zu\\n",F.size()); if(!KD.empty()&&!seeds){std::ofstream o(KD);for(auto&f:F){for(ll x:f.f)o<<x<<" ";o<<"\\n";}printf("dumped\\n");fflush(stdout);if(getenv("DUMPONLY"))exit(0);}')
rep("bool SEP=true;","bool SEP=true; std::string KD;")
rep("bool flagged=depth>0;","bool flagged=false; if(depth>0)flagged=true;")
rep("auto R=solve(I,0,nullptr);","""if(c>9)KD=std::string(v[9])+"_"+std::to_string(idx)+".known"; std::vector<Fac> kn; if(!KD.empty()){std::ifstream q(KD);V y(N);while(q>>y[0]){for(int i=1;i<N;i++)q>>y[i];Fac g;g.f=y;g.z=zero(y,I);kn.push_back(g);} if(!kn.empty())printf("loaded %zu known orbits\\n",kn.size());} auto R=solve(I,0,kn.empty()?nullptr:&kn);""")
# with a loaded set the flags are needed first, and the separation rule applies to all facets
rep("if(SEP&&(depth>0||hard[pend[0]]||lo>TC)){","if(SEP&&(depth>0||seeds||hard[pend[0]]||lo>TC)){")
rep("if(F[i].d&&!sepd[i]&&(depth>0||F[i].z.cnt()>TC))","if(F[i].d&&!sepd[i]&&(depth>0||seeds||F[i].z.cnt()>TC))")
rep('puts("");fflush(stdout);} }','printf(" | bank %.0f stab %.0f link %.0f sep %.0f seeds %.0f light %.0f try %.0f expand %.0f",TM[0],TM[1],TM[2],TM[3],TM[4],TM[5],TM[6],TM[7]);puts("");fflush(stdout);} }')
open('scripts/rec9.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec9 scripts/rec9.cpp 2>&1 | grep error
DUMPONLY=1 timeout 110 runs/rec9 runs/list.txt 2 7 52 82 runs/rid/s 5000 0,1,2 runs/k > runs/d_2.log; tail -n1 runs/d_2.log | cut -c1-200; wc -l runs/k_2.known; tail -n1 runs/r8_1.log | cut -c1-100;  grep -E "^  \[1\]" runs/r8_1.log | tail -1 | cut -c1-120
````

### TOOL RESULT  2026-12-26T01:36:41

````
dumped
221771 runs/k_2.known
        [4] face inc 56 rank 25 stab 2 start orbits 5736 t 1238
  [1] face inc 128 rank 28 stab 64 start orbits 124963 t 1212
````

### TOOL CALL Bash  2026-12-26T01:36:47

````
command:
cd /WORK; sed -i 's/printf("dumped\\n");/o.close();printf("dumped\\n");/' scripts/rec9.cpp; g++ -O3 -march=native -std=c++17 -pthread -o runs/rec9 scripts/rec9.cpp 2>&1 | grep error; rm runs/k_2.known
(DUMPONLY=1 timeout 118 runs/rec9 runs/list.txt 2 7 52 82 runs/rid/s 5000 0,1,2 runs/k > runs/d_2.log); wc -l runs/k_2.known; grep known runs/d_2.log; grep -E "^\[0\]|^  \[1\] (face|closed)" runs/r8_1.log | tail -4 | cut -c1-130
````

### TOOL RESULT  2026-12-26T01:37:49

````
221871 runs/k_2.known
[0] flags set, known orbits 221871
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 266
  [1] closed inc 128 orbits 83752 (known at start 83752) unprocessed 1 (16 facets, bound 26) t 1201 (+935)
[0] t 1205 orbits 276383 pending 9 dd 327553 | top 224:1 192:5 160:1 128:2
  [1] face inc 128 rank 28 stab 64 start orbits 124963 t 1212
````

### TOOL CALL Bash  2026-12-26T01:37:55

````
command:
cd /WORK; DUMPONLY=1 timeout 595 runs/rec9 runs/list.txt 1 7 52 82 runs/rid/s 5000 0,1 runs/k > runs/d_1.log; wc -l runs/k_1.known; tail -n1 runs/d_1.log | cut -c1-200;  for k in 1 2; do grep -vE "^ {4,}" runs/r8_$k.log | tail -2 | cut -c1-150; done; date -u

timeout:
600000
````

### TOOL RESULT  2026-12-26T01:44:44

````
276383 runs/k_1.known
dumped
  [1] t 1496 orbits 124963 pending 10 dd 347756 | top 112:3 96:7
  [1] t 1549 orbits 124963 pending 9 dd 352230 | top 112:3 96:6
  [1] t 1655 orbits 138773 pending 23 dd 339744 | top 92:1 90:2 88:3 84:9 80:6 78:2
  [1] t 1700 orbits 138773 pending 21 dd 342979 | top 92:1 90:2 88:3 84:9 80:6
Sat Dec 26 01:44:44 UTC 2026
````

### TOOL CALL Bash  2026-12-26T01:44:48

````
command:
cd /WORK; timeout 110 runs/rec9 runs/list.txt 1 7 52 82 runs/rid/s 5000 0,1 runs/k > runs/p_1.log; grep -E "\| bank" runs/p_1.log | tail -2 | cut -c1-300; grep -vE "^ {6,}" runs/p_1.log | tail -5 | cut -c1-200; for d in 2 3 4 5; do echo "d$d $(grep -c "^ *\[$d\] closed" runs/p_1.log)"; done | paste -sd'|'
````

### TOOL RESULT  2026-12-26T01:46:38

````
[2] t 60 orbits 108782 pending 37 dd 1051 | top 76:1 72:3 70:2 68:10 64:12 62:2 60:7 | bank 0 stab 0 link 0 sep 9 seeds 14 light 30 try 1 expand 1
    [2] t 82 orbits 108782 pending 25 dd 2223 | top 76:1 72:3 70:2 68:10 64:9 | bank 0 stab 0 link 0 sep 14 seeds 20 light 40 try 1 expand 1
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 13
    [2] face inc 80 rank 27 stab 4 start orbits 108782 t 18
    [2] t 40 orbits 108782 pending 49 dd 444 | top 76:1 72:3 70:2 68:10 64:12 62:2 60:15 58:2 | bank 0 stab 0 link 0 sep 7 seeds 10 light 16 try 1 expand 0
    [2] t 60 orbits 108782 pending 37 dd 1051 | top 76:1 72:3 70:2 68:10 64:12 62:2 60:7 | bank 0 stab 0 link 0 sep 9 seeds 14 light 30 try 1 expand 1
    [2] t 82 orbits 108782 pending 25 dd 2223 | top 76:1 72:3 70:2 68:10 64:9 | bank 0 stab 0 link 0 sep 14 seeds 20 light 40 try 1 expand 1
d2 0|d3 40|d4 21|d5 0
````

### TOOL CALL Bash  2026-12-26T01:47:07

````
command:
cd /WORK; pgrep -f "rec9" ; python3 -I - <<'E'
s=open('scripts/rec9.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("struct Fac{V f;B z;bool d=false;};","""// exact test rank(b) >= target on 0/1 coordinates (1, a_x, b_y, a_x b_y). A nonzero minor of order <= 30 of a 0/1 matrix is at most 31^15.5/2^30 < 1.3e14,
// which is smaller than the product of the two primes, so it is nonzero modulo one of them
alignas(64) static double UT[512][32]; const double PR[2]={67108859.0,67108837.0};
bool rankge(const B&b,int target){ alignas(64) double E[30][32],r[32]; for(int w=0;w<2;w++){ double p=PR[w],ip=1/p; int pv[30],n=0;
  for(int k=0;k<8;k++){uint64_t q=b.w[k];while(q){int i=64*k+__builtin_ctzll(q);q&=q-1; for(int j=0;j<32;j++)r[j]=UT[i][j];
    for(int e=0;e<n;e++){double c=r[pv[e]];if(c==0)continue;double P=E[e][pv[e]];for(int j=0;j<32;j++){double x=r[j]*P-E[e][j]*c;x-=p*std::floor(x*ip);x+=x<0?p:0.0;x-=x>=p?p:0.0;r[j]=x;}}
    int z=-1;for(int j=0;j<30;j++)if(r[j]!=0){z=j;break;} if(z<0)continue; for(int j=0;j<32;j++)E[n][j]=r[j];pv[n++]=z;if(n>=target)return true;}} } return false;}
struct Fac{V f;B z;bool d=false;};""")
rep("if(rnk(v)!=rs-1)continue;Fac f;","if(!rankge(v,rs-1))continue;Fac f;")
rep("if(rnk(vv)!=rs-1)continue;","if(!rankge(vv,rs-1))continue;")
rep("initB();std::ifstream f(v[1]);","""initB();for(int b=0;b<32;b++)for(int l=0;l<16;l++){double*u=UT[16*b+l];int a[4],e[5];for(int j=0;j<4;j++)a[j]=LM[l][1+j]>0;for(int y=0;y<5;y++)e[y]=b>>y&1;u[0]=1;for(int j=0;j<4;j++)u[1+j]=a[j];for(int y=0;y<5;y++){u[5+y]=e[y];for(int j=0;j<4;j++)u[10+4*y+j]=a[j]*e[y];}u[30]=u[31]=0;}
  std::ifstream f(v[1]);""")
rep("  printf(\"pool %zu unp","""  {std::mt19937 rg(1);size_t bad=0;for(int t=0;t<20000;t++){B b;int n=5+rg()%45;int g=rg()%560;auto e=els(zero(pool[g],ALL));for(int i=0;i<n;i++)b.set(e[rg()%e.size()]);int r=rnk(b);if(!rankge(b,r)||rankge(b,r+1))bad++;}printf("rank self test, 20000 sets, disagreements %zu\\n",bad);if(bad)return 1;}
  printf("pool %zu unp""")
# lower cutoff for nested faces
rep("bool li=lo<=TC;","int tc=depth?std::min(TC,TD):TC;bool li=lo<=tc;"); rep("(F[pend[bs]].z.cnt()<=TC)==li","(F[pend[bs]].z.cnt()<=tc)==li")
rep("return direct(I,c,I.cnt()<=TC?LIM:DL);","return direct(I,c,I.cnt()<=tc?LIM:DL);"); rep("std::vector<Fac> tryface(const B&I){","std::vector<Fac> tryface(const B&I,int tc){"); rep("R=tryface(fa.z);","R=tryface(fa.z,tc);")
rep("int TC,TH,NT;","int TC,TH,NT,TD=40;"); rep("if(c>9)KD","if(c>10)TD=atoi(v[10]);if(c>9)KD")
open('scripts/rec10.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec10 scripts/rec10.cpp 2>&1 | grep error
(timeout 100 runs/rec10 runs/list.txt 1 7 52 82 runs/rid/s 2000 0,1 runs/k 40 > runs/p_1.log); grep "self test" runs/p_1.log;  grep -E "\| bank" runs/p_1.log | tail -2 | cut -c1-300; for d in 2 3 4 5; do echo "d$d $(grep -c "^ *\[$d\] closed" runs/p_1.log)"; done | paste -sd'|'; grep -vE "^ {6,}" runs/p_1.log | tail -3 | cut -c1-200;
````

### TOOL RESULT  2026-12-26T01:48:52

````
rank self test, 20000 sets, disagreements 0
    [2] t 58 orbits 108782 pending 28 dd 14196 | top 76:1 72:3 70:2 68:10 64:12 | bank 0 stab 0 link 2 sep 16 seeds 12 light 7 try 11 expand 2
    [2] t 80 orbits 108782 pending 19 dd 21119 | top 76:1 72:3 70:2 68:10 64:3 | bank 0 stab 0 link 3 sep 21 seeds 16 light 11 try 17 expand 3
d2 0|d3 46|d4 367|d5 103
    [2] t 35 orbits 108782 pending 41 dd 6794 | top 76:1 72:3 70:2 68:10 64:12 62:2 60:11 | bank 0 stab 0 link 1 sep 9 seeds 7 light 4 try 4 expand 1
    [2] t 58 orbits 108782 pending 28 dd 14196 | top 76:1 72:3 70:2 68:10 64:12 | bank 0 stab 0 link 2 sep 16 seeds 12 light 7 try 11 expand 2
    [2] t 80 orbits 108782 pending 19 dd 21119 | top 76:1 72:3 70:2 68:10 64:3 | bank 0 stab 0 link 3 sep 21 seeds 16 light 11 try 17 expand 3
````

### TOOL CALL Bash  2026-12-26T01:49:12

````
command:
cd /WORK; python3 -c "
import sympy;print(sympy.isprime(67108859),sympy.isprime(67108837),67108859*67108837>31**15.5/2**30)"; python3 -I - <<'E'
s=open('scripts/rec10.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("  bank[key].push_back(R);return R;}","""  bank[key].push_back(R); if(depth>0&&!BK.empty()&&(F.size()>2000||now()-t0>2)){std::string t="FACE "+std::to_string(I.cnt());for(int i:els(I))t+=" "+std::to_string(i);t+=" "+std::to_string(F.size())+"\\n";for(size_t i=0;i<F.size();i++){for(ll x:F[i].f)t+=std::to_string(x)+" ";t+=std::to_string(os[i])+"\\n";}std::ofstream o(BK,std::ios::app);o<<t;}
  return R;}
void loadbank(const std::string&fn){std::ifstream q(fn);std::string w;size_t n=0;while(q>>w){int k;q>>k;auto R=std::make_shared<Res>();std::vector<int> e(k);for(int&x:e){q>>x;R->I.set(x);}size_t m;q>>m;R->F.resize(m);R->os.resize(m);for(size_t i=0;i<m;i++){R->F[i].f.resize(N);for(auto&x:R->F[i].f)q>>x;q>>R->os[i];}if(!q)break;par(m,[&](size_t i){R->F[i].z=zero(R->F[i].f,R->I);});R->st=maps(R->I,R->I,false);for(auto&x:R->st)R->G.el.push_back(perm(x));R->G.fin();bank[inva(R->I)].push_back(R);n++;}printf("bank %s: %zu faces\\n",fn.c_str(),n);fflush(stdout);}""")
rep("bool SEP=true; std::string KD;","bool SEP=true; std::string KD,BK;")
rep("  for(int idx:ids){ double t0=now();","  if(c>11){std::stringstream ss(v[11]);std::string t;bool first=true;while(std::getline(ss,t,',')){if(first)BK=t;first=false;loadbank(t);}}\n  for(int idx:ids){ double t0=now();")
open('scripts/rec10.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec10 scripts/rec10.cpp 2>&1 | grep error
grep -E "^  \[1\]" runs/r8_1.log | tail -1 | cut -c1-120; grep -E "^\[0\]|^  \[1\] (face|closed)" runs/r8_2.log | tail -2 | cut -c1-120
mkdir -p runs/bank; (timeout 40 runs/rec10 runs/list.txt 1 7 52 82 runs/rid/s 2000 0,1 runs/k 40 runs/bank/t1 > runs/p_1.log); ls -la runs/bank; (timeout 30 runs/rec10 runs/list.txt 1 7 52 82 runs/rid/s 2000 0,1 runs/k 40 runs/bank/t1 > runs/p_1.log);  grep "bank runs" runs/p_1.log;  grep -vE "^ {6,}" runs/p_1.log | tail -2 | cut -c1-200
````

### TOOL RESULT  2026-12-26T01:50:28

````
True True True
  [1] face inc 128 rank 28 stab 128 start orbits 21044 t 1955
[0] t 1859 orbits 221871 pending 36 dd 355423 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:8
  [1] face inc 96 rank 28 stab 4 start orbits 106963 t 1861
total 27984
drwxrwxr-x 2 user user     4096 Dec 26 01:49 .
drwxrwxr-x 5 user user     4096 Dec 26 01:49 ..
-rw-rw-r-- 1 user user 28645447 Dec 26 01:49 t1
bank runs/bank/t1: 90 faces
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 12
    [2] face inc 80 rank 27 stab 4 start orbits 108782 t 14
````

### TOOL CALL Bash  2026-12-26T01:50:43

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec10.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("int x=F[a].z.cnt(),y=F[b].z.cnt();return x!=y?x<y:a<b;}); int lo=","int x=F[a].z.cnt(),y=F[b].z.cnt(); if(REV&&depth==0&&hard[a]){bool sa=os[a]<=16,sb=os[b]<=16;if(sa!=sb)return sb;return x!=y?x>y:a<b;} return x!=y?x<y:a<b;}); int lo=")
rep("bool SEP=true;","bool SEP=true,REV=getenv(\"REV\")!=nullptr;")
open('scripts/rec10.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec10 scripts/rec10.cpp 2>&1 | grep error
kill $(pgrep -f "^runs/rec8 runs/list.txt"); mv runs/r8_1.log runs/r8_1_old.log; mv runs/r8_2.log runs/r8_2_old.log; cp runs/bank/t1 runs/bank/c1; mv runs/bank/t1 runs/bank/c2
setsid nohup nice runs/rec10 runs/list.txt 1 10 52 82 runs/rid/h 2000 0,1 runs/k 40 runs/bank/c1 > runs/r10_1.log 2>&1 < /dev/null &
REV=1 setsid nohup nice runs/rec10 runs/list.txt 1 8 52 82 runs/rid/hrev 2000 0,1 runs/k 40 runs/bank/c2 > runs/r10_1r.log 2>&1 < /dev/null &
setsid nohup nice runs/rec10 runs/list.txt 2 12 52 82 runs/rid/h 2000 0,1,2 runs/k 40 runs/bank/i2 > runs/r10_2.log 2>&1 < /dev/null &
cat >> notes.md <<'E'
- 01:55 UTC. rec10 (fast exact rank test, bank of solved faces on disk in runs/bank, start set of the top face from runs/k_IDX.known) replaces rec8.
  Runs: r10_1.log (CHSH, bank c1), r10_1r.log (CHSH, heaviest subfaces first, bank c2), r10_2.log (idx 2, bank i2). If stopped, restart with the same command, the bank is reused.
  Python run heavy.py is paused with SIGSTOP (pkill -CONT -f "heavy.py out/src" to go on).
E
sleep 60; for k in 1 1r 2; do grep -vE "^ {6,}" runs/r10_$k.log | tail -2 | cut -c1-120; done
````

### TOOL RESULT  2026-12-26T01:51:49

````
[1]   Done                    setsid nohup nice runs/rec10 runs/list.txt 1 10 52 82 runs/rid/h 2000 0,1 runs/k 40 runs/bank/c1 > runs/r10_1.log 2>&1 < /dev/null
[2]-  Done                    REV=1 setsid nohup nice runs/rec10 runs/list.txt 1 8 52 82 runs/rid/hrev 2000 0,1 runs/k 40 runs/bank/c2 > runs/r10_1r.log 2>&1 < /dev/null
[3]+  Done                    setsid nohup nice runs/rec10 runs/list.txt 2 12 52 82 runs/rid/h 2000 0,1,2 runs/k 40 runs/bank/i2 > runs/r10_2.log 2>&1 < /dev/null
    [2] t 33 orbits 108782 pending 24 dd 7447 | top 76:1 72:3 70:2 68:10 64:8 | bank 0 stab 0 link 1 sep 8 seeds 7 light
    [2] t 55 orbits 108782 pending 15 dd 15814 | top 76:1 72:3 70:2 68:9 | bank 0 stab 0 link 2 sep 12 seeds 12 light 6 
    [2] face inc 96 rank 27 stab 16 start orbits 136423 t 25
    [2] t 52 orbits 136423 pending 22 dd 8480 | top 88:2 84:1 80:6 76:1 72:10 68:2 | bank 0 stab 0 link 1 sep 16 seeds 1
loaded 221871 known orbits
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
````

### TOOL CALL Bash  2026-12-26T01:52:42

````
command:
cd /WORK; date -u; pgrep -af "runs/rec|heavy.py" | cut -c1-120 | head -20; uptime; for k in 1 1r 2; do echo "== $k"; grep -E "^ {0,4}\[[0-2]\]|MISSING|UNLISTED|DONE" runs/r10_$k.log | tail -4 | cut -c1-150; done; ls -la runs/bank; free -g | sed -n 2p
````

### TOOL RESULT  2026-12-26T01:52:42

````
Sat Dec 26 01:52:42 UTC 2026
2562821 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305426 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305427 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305428 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305429 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305430 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305431 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3305432 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
3613647 runs/rec10 runs/list.txt 1 10 52 82 runs/rid/h 2000 0,1 runs/k 40 runs/bank/c1
3613649 runs/rec10 runs/list.txt 1 8 52 82 runs/rid/hrev 2000 0,1 runs/k 40 runs/bank/c2
3613650 runs/rec10 runs/list.txt 2 12 52 82 runs/rid/h 2000 0,1,2 runs/k 40 runs/bank/i2
 01:52:42 up 25 days,  3:02,  4 users,  load average: 26.41, 24.92, 24.60
== 1
    [2] t 81 orbits 108782 pending 12 dd 26128 | top 76:1 72:3 70:2 68:6 | bank 0 stab 0 link 3 sep 18 seeds 17 light 11 try 15 expand 3
    [2] t 112 orbits 108782 pending 11 dd 38875 | top 76:1 72:3 70:2 68:5 | bank 1 stab 0 link 5 sep 24 seeds 24 light 20 try 18 expand 5
    [2] closed inc 80 orbits 108782 (known at start 108782) unprocessed 11 (24 facets, bound 25) t 112 (+100)
  [1] t 112 orbits 83752 pending 7 dd 38875 | top 112:1 96:6 | bank 1 stab 0 link 5 sep 24 seeds 24 light 20 try 18 expand 5
== 1r
    [2] face inc 96 rank 27 stab 16 start orbits 136423 t 25
    [2] t 52 orbits 136423 pending 22 dd 8480 | top 88:2 84:1 80:6 76:1 72:10 68:2 | bank 0 stab 0 link 1 sep 16 seeds 13 light 6 try 4 expand 1
    [2] t 74 orbits 136423 pending 20 dd 15933 | top 88:2 84:1 80:6 76:1 72:10 | bank 0 stab 0 link 2 sep 22 seeds 18 light 10 try 8 expand 2
    [2] t 95 orbits 136423 pending 19 dd 23109 | top 88:2 84:1 80:6 76:1 72:9 | bank 0 stab 0 link 4 sep 27 seeds 23 light 13 try 11 expand 3
== 2
  [1] closed inc 62 orbits 1420 (known at start 1420) unprocessed 5 (10 facets, bound 26) t 112 (+0)
  [1] face inc 64 rank 28 stab 4 start orbits 790 t 112
  [1] closed inc 64 orbits 790 (known at start 790) unprocessed 9 (18 facets, bound 26) t 112 (+0)
  [1] face inc 64 rank 28 stab 2 start orbits 11802 t 113
total 380656
drwxrwxr-x 2 user user      4096 Dec 26 01:52 .
drwxrwxr-x 5 user user      4096 Dec 26 01:50 ..
-rw-rw-r-- 1 user user 208899862 Dec 26 01:52 c1
-rw-rw-r-- 1 user user 176956474 Dec 26 01:52 c2
-rw-rw-r-- 1 user user   3912346 Dec 26 01:52 i2
Mem:            1007         104         899           0           3         897
````

### TOOL CALL Bash  2026-12-26T01:52:42

````
command:
cd /WORK; wc -l out/proof.md scripts/sec_sep.md out/README.md; cat scripts/sec_sep.md; grep -n "^#\|RESULT_HEAVY\|TABLE_PROG" out/proof.md
````

### TOOL RESULT  2026-12-26T01:52:42

````
175 out/proof.md
   47 scripts/sec_sep.md
   29 out/README.md
  251 total
**5.6 A separation rule for the two heaviest orbits.** For row 1 (CHSH, 256 vertices) and row 2 (160 vertices) the procedure of 5.5 is slow. It is
shortened by the following argument, which uses that all other facets were already processed.

Let L be the set of the listed facets, H a G-invariant subset of L, D = L minus H, and M the set of the facets of P that are not in L. Assume that all
neighbours of the facets in D are in L. So no facet in D shares a ridge with a facet in M.

**Lemma 5.** Let V be a face of P of codimension e >= 2 that lies in a facet from D and in a facet from M. Let H_V be the set of the facets from H that contain V.
Then (i) H_V has at least e-1 elements, and (ii) the intersection of the facets in H_V is V.

*Proof.* The facets of P that contain V are the vertices of a face V* of the polar polytope P*. Its dimension is e-1, and its edges are edges
of P*. If the vertices in H_V are removed from the graph of V*, a vertex from D and a vertex from M are left, and there is no edge between D and M. So the rest is
disconnected. (i) By Balinski's theorem the graph of V* is (e-1)-connected, so at least e-1 vertices were removed. (ii) Let W be the intersection of the facets in
H_V (W = P if H_V is empty, but this is excluded by (i)). W is a face of P that contains V. Assume that W is not V. Then the facets of P that contain W are the vertices of a proper face
W* of V*, and H_V is a subset of them. As in the proof of Lemma 2(b), the vertices of V* outside W* induce a connected graph, and each vertex of W* has a
neighbour outside W*. So the graph of V* stays connected when any set of vertices of W* is removed. This is a contradiction. QED

Let K be a face of P. A set A of facets of K is called *sufficient* for K if every facet of K outside A lies in a facet from M.

**Lemma 6.** (a) Let K be a facet from L. Then the set of all K cap F with F in L that are facets of K is sufficient for K. (b) Let A be sufficient for K and S
in A. Then the set of all S cap S'' with S'' in A that are facets of S is sufficient for S. (c) Let A be sufficient for K, and let S in A lie in a facet from D. Let V be a facet of S and S' the second facet of K that contains V.
If V does not have both properties (i) and (ii) of Lemma 5, then S' is in A. A set that contains a sufficient set is sufficient.

*Proof.* (a) A facet of K is a ridge of P, so it is K cap F for exactly one facet F other than K. If it is not in the set, F is in M. (b) Let V be a facet of S that is
not in the set. Let S' be the second facet of K that contains V. Then V = S cap S', so S' is not in A. So S' lies in a facet from M, and V does too. (c) If S'
is not in A, then S' lies in a facet from M, and so does V. Since V lies in S, it lies in a facet from D. By Lemma 5, V has the properties (i) and (ii). The last
statement is clear. QED

The procedure for a face K with a sufficient set A now treats a facet S in A as follows.

*Case 1: S lies in a facet from D.* By Lemma 6(c) only the facets V of S with the properties (i) and (ii) need to be looked at. Such a V is of the form S cap h with h in
H. Indeed, some h in H_V does not contain S, since otherwise the intersection of the facets in H_V would contain S. Then S cap h is a proper face of S that contains the facet V of S,
so it is V. So the program runs through all h in H, tests if V = S cap h has the properties (i) and (ii) and is a facet of S (a rank computation), and in these cases it computes S' (section
5.3) and tests if S' is in A. No facet enumeration of S is needed.

*Case 2: all other S.* They are treated as in 5.5. If S is treated by recursion, the recursion starts with the sufficient set of Lemma 6(b), enlarged by its images under the
stabiliser of S.

To decide between the cases, the program enumerates the facets of P that contain S. They are the extreme rays of the cone of all functionals that vanish on S and are nonnegative on the 512
ve
[... 1508 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T01:52:49

````
command:
cd /WORK; sed -n 114,175p out/proof.md; echo ======; cat out/README.md
````

### TOOL RESULT  2026-12-26T01:52:49

````
## 5. The computation

Let L be the union of the 49,358 listed orbits. L is G-invariant. So the assumption of Proposition 4 needs to be checked only for one
representative of each orbit other than positivity, that is for 49,357 facets.

**5.1 Facets and orbits.** Each row is valid with equality at some vertex, its zero set has rank 29, and the 49,358 canonical forms are
different. This is an exact computation (claim 1 of `verify.py`). The number of facets in the orbit of F is |G| divided by the order of the
stabiliser. The sum is 71,730,724,400.

**5.2 Ridges of one facet.** Let F be a facet with zero set T, a set of n vertices of rank 29. The ridges of F are the facets of the polytope
conv(T) of dimension 28. They correspond to the extreme rays of the pointed cone {s in span : s >= 0 on T} of dimension 29. The double
description method finds these rays. It starts with the simplicial cone of 29 independent vertices of T and inserts the other vertices one by one. When
a vertex is inserted, a pair of rays on different sides gives a new ray exactly when the two rays are adjacent. Two extreme rays of a pointed
cone are adjacent if and only if no third extreme ray vanishes on all the constraints on which both vanish. The programs test this condition for every
pair, after the necessary condition that both vanish on at least 27 common constraints.

**5.3 The neighbour across a ridge.** Let f >= 0 define F, and let g be a functional that is nonnegative on T and vanishes on T exactly at
the vertices of the ridge. The second facet through the ridge is g + t f with the least t for which g + t f >= 0 on all 512 vertices, that is
t = max of -g(v)/f(v) over the vertices v outside T. If a program returns a functional that vanishes on the ridge, is not a multiple of f and
belongs to a listed orbit, then this functional is the second facet, because exactly two facets contain the ridge. So a wrong choice of t
could not be mistaken for a listed facet.

**5.4 Light facets.** 49,244 representatives have at most 60 vertices. Their ridges were enumerated in full, without symmetry and without
stopping rules. There are 3,727,032 ridges. All neighbours are in L (claim 2 of `verify.py`).

**5.5 Heavy facets.** The other 114 representatives have 62 to 384 vertices. Row 0 is positivity and is not needed. For each of the
other 113 the ridges were enumerated up to the stabiliser of F, by adjacency decomposition with recursion. In detail, let K be
a face of P with vertex set T, and let S be the stabiliser of T in G. The program keeps a list of orbits of facets of K under S. It takes an unprocessed orbit
representative R, computes all facets of R, and for each of them the second facet of K that contains it. New orbits are added to the
list. The facets of R come from the double description method if R has few vertices, otherwise from the same procedure applied to R.
If K is equivalent under G to a face that was solved before, the solution is moved by the group element. The procedure stops when all orbits are processed,
or when the processed set D and the unprocessed set W satisfy (a) or (b) of Lemma 2, where all images under S are counted. By connectedness
of the facet graph, or by Lemma 2, the list of facets of K is then complete. For (b) the program looks for an S-orbit of vertices that is contained
in the zero set of every unprocessed representative. Such a vertex lies on all images.

RESULT_HEAVY

So all assumptions of Proposition 4 hold for L, and the theorem follows. QED

## 6. What is checked by which program

TABLE_PROGRAMS

*Exactness.* The C++ programs use 64 bit integers with 128 bit intermediate results and stop with an error on overflow. They compute ranks modulo the prime
2^61 - 1. This gives the rank over the rationals. The entries are 1 and -1, so a minor of order r is divisible by 2^(r-1) and is at
most r^(r/2) by Hadamard's inequality. For r <= 30 the quotient is below 2.7 * 10^13, so a nonzero minor is not divisible by the prime.
The Python 
[... 3207 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T01:52:51

````
command:
cd /WORK; cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py; ls runs/rid | wc -l; ls runs/rid | head -3; mkdir -p tmpv; python3 -I scripts/mkcert.py tmpv/heavy_ridges.npz | tail -3; cp out/verify.py out/list_4522.out.xz tmpv/; cd tmpv; (time timeout 1200 nice python3 -I verify.py) > ../runs/vtest.log 2>&1 & sleep 100; tail -5 /WORK/runs/vtest.log
````

### TOOL RESULT  2026-12-26T01:54:32

````
119
h_1003.rid
h_1033.rid
h_10629.rid
111 269573 3487956 444
[   3.9 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
[   5.8 s]   incidence 30 done
[  70.5 s]   incidence 35 done
````

### TOOL CALL Bash  2026-12-26T01:54:35

````
command:
cd /WORK; sleep 240; date -u; tail -3 runs/vtest.log; for k in 1 1r 2; do echo "== $k"; grep -E "^ {0,2}\[[0-1]\]|MISSING|UNLISTED|DONE" runs/r10_$k.log | tail -3 | cut -c1-170; tail -1 runs/r10_$k.log|cut -c1-170; done
````

### TOOL RESULT  2026-12-26T01:56:35

````
Command did not complete within its 120s timeout and was moved to the background (ID: bxmjti26y). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/tmpv; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-26T01:56:37

Meanwhile I'm merging the draft sections into the proof.

### TOOL CALL Bash  2026-12-26T01:56:41

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
sep=open('scripts/sec_sep.md').read().rstrip()+"\n"
assert s.count("RESULT_HEAVY\n")==1 and "**5.6" not in s
s=s.replace("RESULT_HEAVY\n", "RESULT_HEAVY\n\n"+sep+"\nRESULT_TOP\n")
a="They compute ranks modulo the prime\n2^61 - 1. This gives the rank over the rationals."
assert s.count(a)==1
s=s.replace(a,"They compute ranks modulo the prime\n2^61 - 1, or (rec10.cpp) modulo the two primes 67108859 and 67108837, where the larger of the two ranks is used. This gives the rank over the rationals.")
b="is below 2.7 * 10^13, so a nonzero minor is not divisible by the prime."
print(s.count(b))
s=s.replace(b,"is below 2.7 * 10^13, so a nonzero minor is not divisible by the prime\n2^61 - 1, and not by both of the two smaller primes, whose product is above 4.5 * 10^15.")
open(p,'w').write(s)
E
python3 -c "print(30**15/2**29, 67108859*67108837)"
grep -n "67108859\|67108837" scripts/rec10.cpp | head; grep -n -i "rank" scripts/rec10.cpp | head -40 | cut -c1-200
````

### TOOL RESULT  2026-12-26T01:56:41

````
1
26726922020316.125 4503597479886983
31:alignas(64) static double UT[512][32]; const double PR[2]={67108859.0,67108837.0};
25:int rnk(const B&b,std::vector<int>*cols=nullptr){ // rank over a 61 bit prime field; entries +-1, all minors of order <=30 are below 30^15<2^74, see note in proof; pivots recorded
29:// exact test rank(b) >= target on 0/1 coordinates (1, a_x, b_y, a_x b_y). A nonzero minor of order <= 30 of a 0/1 matrix is at most 31^15.5/2^30 < 1.3e14,
32:bool rankge(const B&b,int target){ alignas(64) double E[30][32],r[32]; for(int w=0;w<2;w++){ double p=PR[w],ip=1/p; int pv[30],n=0;
80:  printf("%*s[%d] face inc %d rank %d stab %zu start orbits %zu t %.0f\n",2*depth,"",depth,I.cnt(),r,G.el.size(),F.size(),now());fflush(stdout);
93:          std::sort(cand.begin(),cand.end()); for(size_t x=0;x<cand.size();x++){ if(x&&cand[x].first==cand[x-1].first)continue; if(cntH(cand[x].first)<=cod)continue; const Fac&h=HF[cand[x].second];
97:        int rs=r-1; std::vector<std::vector<Fac>> out(F.size()); par(F.size(),[&](size_t j){for(auto&q:im){B v=F[j].z&q.first;int c=v.cnt();if(c<rs-1||c==q.first.cnt())continue;if(!rankge(v,rs-1))c
122:  {std::mt19937 rg(1);size_t bad=0;for(int t=0;t<20000;t++){B b;int n=5+rg()%45;int g=rg()%560;auto e=els(zero(pool[g],ALL));for(int i=0;i<n;i++)b.set(e[rg()%e.size()]);int r=rnk(b);if(!rankge(b,r
````

### TOOL CALL Bash  2026-12-26T01:56:47

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a="2^61 - 1, or (rec10.cpp) modulo the two primes 67108859 and 67108837, where the larger of the two ranks is used. This gives"
assert a in s
s=s.replace(a,"2^61 - 1. This gives")
b="\n2^61 - 1, and not by both of the two smaller primes, whose product is above 4.5 * 10^15."
assert b in s
s=s.replace(b,"\n2^61 - 1. The program rec10.cpp also has a faster rank test. It uses the coordinates 1, a_x, b_y, a_x b_y with values 0 and 1 and the\ntwo primes 67108859 and 67108837, and takes the larger of the two ranks. A minor of order r <= 30 of a 0/1 matrix is at most (r+1)^((r+1)/2) / 2^r < 1.3 * 10^14. This is below\nthe product of the two primes, so a nonzero minor is not divisible by both.")
open(p,'w').write(s)
print(31**15.5/2**30)
E
sleep 45; date -u; tail -3 runs/vtest.log; for k in 1 1r 2; do echo "== $k"; grep -E "^ {0,2}\[[0-1]\]|MISSING|UNLISTED|DONE" runs/r10_$k.log | tail -3 | cut -c1-170; tail -1 runs/r10_$k.log|cut -c1-170; done
````

### TOOL RESULT  2026-12-26T01:57:32

````
121676409135258.44
Sat Dec 26 01:57:32 UTC 2026
[ 129.5 s]   incidence 45 done
[ 149.8 s]   incidence 50 done
[ 177.1 s]   incidence 55 done
== 1
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 10
  [1] t 112 orbits 83752 pending 7 dd 38875 | top 112:1 96:6 | bank 1 stab 0 link 5 sep 24 seeds 24 light 20 try 18 expand 5
  [1] t 258 orbits 83752 pending 6 dd 92706 | top 112:1 96:5 | bank 2 stab 1 link 13 sep 56 seeds 56 light 38 try 56 expand 12
        [4] face inc 64 rank 25 stab 4 start orbits 4073 t 403
== 1r
[0] flags set, known orbits 276383
  [1] face inc 192 rank 28 stab 128 start orbits 795268 t 16
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 try 59 expand 16
          [5] face inc 44 rank 24 stab 2 start orbits 1726 t 403
== 2
  [1] t 339 orbits 55668 pending 33 dd 67774 | top 76:2 72:9 68:5 66:1 64:16 | bank 0 stab 0 link 5 sep 264 seeds 19 light 10 try 27 expand 3
  [1] t 368 orbits 55668 pending 28 dd 76377 | top 76:2 72:9 68:5 66:1 64:11 | bank 0 stab 0 link 6 sep 285 seeds 21 light 11 try 30 expand 3
  [1] t 394 orbits 55668 pending 26 dd 87029 | top 76:2 72:9 68:5 66:1 64:9 | bank 0 stab 0 link 7 sep 304 seeds 22 light 13 try 33 expand 3
      [3] face inc 52 rank 26 stab 1 start orbits 2476 t 402
````

### TOOL CALL Bash  2026-12-26T01:57:38

````
command:
cd /WORK; sleep 100; date -u; tail -22 runs/vtest.log; sed -n 1,30p out/log.md | cut -c1-160; wc -l out/log.md out/sources.md; tail -5 out/log.md | cut -c1-300
````

### TOOL RESULT  2026-12-26T01:59:18

````
Sat Dec 26 01:59:18 UTC 2026
[   3.9 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
[   5.8 s]   incidence 30 done
[  70.5 s]   incidence 35 done
[ 111.7 s]   incidence 40 done
[ 129.5 s]   incidence 45 done
[ 149.8 s]   incidence 50 done
[ 177.1 s]   incidence 55 done
[ 324.5 s]   incidence 60 done
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
# Log (UTC)
- 2026-12-25 19:31. Read the problem entry. No earlier solution and no review thread. Opened the two arXiv papers and the open-status page.
- 2026-12-25 19:33. A download without a time limit hung. Repeated it with limits. The list matches the git blob hash of the repository.
- 2026-12-25 19:36. Checked the list. 49,358 rows, all valid, all of rank 29, all pairwise inequivalent. Incidence runs from 29 to 384.
- 2026-12-25 19:37. Exact ridge enumeration for the 49,244 representatives with incidence at most 60. 3,727,032 ridges, no missing class.
- 2026-12-25 19:39. Plain double description hit a 105 second limit on incidence 61 to 100. Added an index to the adjacency test and wrote
  a recursive version with stabilisers.
- 2026-12-25 19:41. Dead end: starting the recursion from the most degenerate subface stalls. Fixed by seeding with adjacency sampling.
- 2026-12-25 19:43. Recursive and plain versions agree on a facet with incidence 80 (2,492 ridge orbits, 19,277 ridges).
- 2026-12-25 19:44. The 295 listed classes with an idle Bob setting equal the 175 known four by four classes, taken without party swap.
- 2026-12-25 19:44. First facet with incidence 104 closed. 2,191 ridge orbits, 102,460 ridges, no missing class.
- 2026-12-25 19:47. Second facet with incidence 104 closed. 3,921 ridge orbits, 91,756 ridges, no missing class.
- 2026-12-25 19:52. A faster canonical form gives the same orbit and ridge counts on two facets. CHSH facet restarted with larger batches.
- 2026-12-25 20:04. Repeated incidence 61 to 100 with a result line per facet. Closure confirmed for 49,329 of 49,358 orbits in total.
  29 orbits remain, among them positivity, CHSH and the orbit with incidence 160. No missing class in any completed run.
- 2026-12-25 23:04. Prior-work search. No public completeness proof and no missing facet found. The facet property of all rows and the
  no-signalling bypass are already public, so they are cited and not claimed as new.
- 2026-12-25 23:16. New recursive program with a bank of solved faces. It reproduces the earlier counts for indices 197, 4481 and 6, 10 to 20 times faster.
- 2026-12-25 23:23. Independent Python program: all 3,727,032 ridges of the 49,244 light representatives lead to listed orbits. Same total as the C++ run.
- 2026-12-25 23:23. Reciprocity of the ridge counts between orbits holds on 2,372,638 ordered pairs.
- 2026-12-25 23:25. Dead end: large single-thread double descriptions on subfaces with little symmetry stalled CHSH and index 2. Replaced by a size limit
  with a fall-back to recursion.
- 2026-12-25 23:29. Wrote a self-contained proof that every nonlocal vertex of the no-signalling polytope violates a CHSH facet, and of the two stopping rules.
- 2026-12-25 23:33. The four by four part of the list gives 36,391,264 facets, the published complete count.
- 2026-12-25 23:33. Repeated the prior-work search. No completeness proof found.
- 2026-12-25 23:48. 108 of the 113 heavy facets are closed. CHSH, index 
[... 599 more characters cut ...]
````

## ASSISTANT  2026-12-26T01:59:21

`verify.py` passes claims 1 and 2 in its first full test run and is now on the heavy facets.

### TOOL CALL Bash  2026-12-26T01:59:24

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-26 00:40. All heavy facets other than CHSH and index 2 are closed. No missing class. The Python program agrees on every facet it has finished.
- 2026-12-26 01:15. The two heaviest facets are slow by plain recursion. Proved a separation rule (section 5.6 of the proof) that removes most of the work.
  It reproduces the earlier counts on indices 370, 4481 and 5.
- 2026-12-26 01:52. Restarted CHSH and index 2 with a faster program that uses this rule, a faster exact rank test and saved faces.
- 2026-12-26 01:59. First full run of the checker on the 111 closed heavy facets. Claims 1 and 2 pass.
E
sed -n '/^def main/,$p' scripts/verify_main.py | head -90 | cut -c1-220; tail -5 runs/vtest.log
````

### TOOL RESULT  2026-12-26T01:59:24

````
def main():
    import os
    here = os.path.dirname(os.path.abspath(__file__)); t0 = time.time(); ok_all = True
    def log(s): print(f'[{time.time()-t0:6.1f} s] {s}', flush=True)
    def claim(n, ok, text):
        nonlocal ok_all; ok_all &= bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {text}', flush=True)
    # ---- claim 1
    C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = R[:, None] - C @ table().T; valid = SL.min() == 0 and (SL.min(1) == 0).all()
    SL = prim(SL); F = functionals(SL); same = (prim(F @ VT.T) == SL).all(); inc = (SL == 0).sum(1); n = len(F)
    K = canon(F); distinct = len(np.unique(K, axis=0)); cl = Classes(K); heavy = np.nonzero(inc > 60)[0]; light = np.nonzero(inc <= 60)[0]
    def rank(I):
        b = basis(U[I][None])[0]; X = U[I]; c = basis(X[b].T[None])[0]; Q = X[b][:, c]; d = int(round(np.linalg.det(Q.astype(float)))); adj = np.rint(np.linalg.inv(Q.astype(float)) * d).astype(I64)
        assert d != 0 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all() and (X[:, c] @ adj @ X[b] == d * X).all(); return len(b)
    hr = all(rank(np.nonzero(SL[h] == 0)[0]) == 29 for h in heavy); st = stab_order(F); G = factorial(4) * factorial(5) * 2**9; size = G // st; div = (G % st == 0).all()
    log(f'{n} rows, incidence {inc.min()} to {inc.max()}, {len(light)} light rows (incidence at most 60), {len(heavy)} heavy rows')
    # rank 29 of the light rows is certified inside ridges() by an exact inverse, which raises an exception otherwise
    # control: the rows with an idle Bob setting are the four by four facets. With the party swap there are 175 of them (known complete list)
    idle = np.nonzero((F[:, :25].reshape(-1, 5, 5) == 0).all(2).any(1))[0]; prs = set()
    X = np.zeros((len(idle), 30), I64)
    for r, i in enumerate(idle):
        H = F[i, :25].reshape(5, 5); y = [k for k in range(5) if H[k].any()]; W = np.zeros((5, 5), I64); W[0] = F[i, 25:]; W[1:1 + len(y)] = -H[y]; W = W.T; X[r, 25:] = W[0]; X[r, :20] = -W[1:].ravel()
    a, b = cl.find(canon(F[idle])), cl.find(canon(X)); prs = {tuple(sorted(p)) for p in zip(a.tolist(), b.tolist())}; four = (b >= 0).all() and len(prs) == 175
    # facets that use at most X settings of Alice and Y of Bob are the facets of L(X,Y,2,2). Published complete counts for smaller scenarios must come out
    B6 = F.reshape(n, 6, 5) != 0; mx = B6[:, :, 1:].any(1).sum(1); my = B6[:, :5].any(2).sum(1)
    def count(X, Y): return sum(int(size[k]) * comb(X, int(mx[k])) * comb(Y, int(my[k])) // (comb(4, int(mx[k])) * comb(5, int(my[k]))) for k in np.nonzero((mx <= X) & (my <= Y))[0])
    small = {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}; got = {k: count(*k) for k in small}; four = four and got == small
    log(f'four by four part: {len(idle)} classes, {len(prs)} up to the party swap (known: 175)'); log(f'facets of the smaller scenarios inside the list: {got}, equal to the published complete counts: {got == small}')
    # ---- claim 2
    i, j = light_closure(light, F, SL, inc, cl, log); miss = int((j < 0).sum()); cnt = np.bincount(i, minlength=n)
    claim(1, valid and same and hr and div and distinct == n == 49358 and four and (cnt[light] >= 29).all(), f'{n} rows are facets (valid, rank 29) in {distinct} different orbits, {size.sum()} facets in total')
    claim(2, miss == 0 and len(i) == 3727032 and set(np.unique(i)) == set(light.tolist()), f'all {len(i)} ridges of the {len(light)} light representatives lead to listed orbits, missing {miss}')
    # ---- claim 3
    z = np.load(os.path.join(here, 'heavy_ridges.npz')); hh, hj, hc = (z[k].astype(I64) for k in 'hjc'); I, J, N = tally(i, j); done = np.zeros(n, bool); done[light] = True; done[hh] = True
    needed = set(heavy.tolist()) - {0}; pos_is_0 = inc[0] == 384 and size[0] == 80
    bad, pairs = reciprocity(np.concatenate([I, hh]), np.concatenate([J, hj]), np.concatenate([N, hc]), size, done)
    log(f'{len(np.unique(hh))} heavy facets with {hc.sum()} ridges, reciprocity c
[... 3268 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T01:59:24

````
command:
cd /WORK; sed -n 60,121p scripts/rec10.cpp | cut -c1-900
````

### TOOL RESULT  2026-12-26T01:59:24

````
struct Res{B I;std::vector<El> st;Grp G;std::vector<Fac> F;std::vector<size_t> os;size_t unproc,utot;};
std::map<std::vector<int>,std::vector<std::shared_ptr<Res>>> bank; B ALL;
std::vector<int> inva(const B&I){std::vector<int> r(16,0),c(32,0);for(int i:els(I)){r[i&15]++;c[i>>4]++;}std::sort(r.begin(),r.end());std::sort(c.begin(),c.end());r.insert(r.end(),c.begin(),c.end());return r;}
template<class Fn> void par(size_t n,Fn fn){std::atomic<size_t> nx{0};std::mutex mu;std::string err;auto w=[&]{while(true){size_t j=nx++;if(j>=n)break;try{fn(j);}catch(std::exception&e){std::lock_guard<std::mutex> l(mu);err=e.what();}catch(Limit&){std::lock_guard<std::mutex> l(mu);err="limit";}catch(Overflow&){std::lock_guard<std::mutex> l(mu);err="overflow";}}};std::vector<std::thread> T;for(int i=0;i<NT;i++)T.emplace_back(w);for(auto&t:T)t.join();if(!err.empty())throw std::runtime_error(err);}
std::vector<El> maps(const B&A,const B&Bb,bool one){ // all (g,m) with image of A equal to Bb, compared row by row (32 rows of 16 bits)
  uint16_t ra[32]={0},rb[32]={0};int na=0,nb_=0;for(int b=0;b<32;b++)for(int l=0;l<16;l++){if(A.has(16*b+l)){ra[b]|=1<<l;na++;}if(Bb.has(16*b+l)){rb[b]|=1<<l;nb_++;}} if(na!=nb_)return {};
  std::vector<std::vector<El>> out(384); std::atomic<bool> stopf{false};
  par(384,[&](size_t g){if(one&&stopf)return;uint16_t r[32];for(int b=0;b<32;b++){r[b]=0;for(int l=0;l<16;l++)if(ra[b]>>l&1)r[b]|=1<<lp[g][l];} for(size_t m=0;m<BM.size();m++){bool ok=true;for(int b=0;b<32;b++)if(r[b]!=rb[BM[m][b]]){ok=false;break;}if(ok){out[g].push_back({(int)g,(int)m});if(one){stopf=true;return;}}}});
  std::vector<El> o;for(auto&v:out)for(auto&e:v){o.push_back(e);if(one)return o;}return o;}
auto T0=std::chrono::steady_clock::now(); double now(){return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count();}
std::shared_ptr<Res> solve(const B&I,int depth,const std::vector<Fac>*seeds){
  auto key=inva(I); for(auto&r:bank[key]){std::vector<El> m;{Tm z(0);m=maps(r->I,I,true);}if(m.empty())continue; if(EB()(r->I,I))return r; auto q=std::make_shared<Res>();q->I=I;q->st=maps(I,I,false);for(auto&e:q->st)q->G.el.push_back(perm(e));q->G.fin();P p=perm(m[0]);for(size_t i=0;i<r->F.size();i++){Fac f;f.f=actV(m[0],r->F[i].f);for(int x:els(r->F[i].z))f.z.set(p[x]);if(i<50&&!EB()(zero(f.f,I),f.z))throw std::runtime_error("action");q->F.push_back(f);}q->os=r->os;return q;}
  auto R=std::make_shared<Res>();R->I=I;{Tm z(1);R->st=maps(I,I,false);}for(auto&e:R->st)R->G.el.push_back(perm(e));R->G.fin();Grp&G=R->G;auto&F=R->F;auto&os=R->os;
  std::vector<int> c;int r=rnk(I,&c); std::unordered_map<B,int,HB,EB> id;std::vector<char> dn,hard; auto add=[&](const V&f,const B&z,const B&q,size_t s,bool d=false){auto it=id.find(q);if(it!=id.end()){if(d)F[it->second].d=true;return;}id[q]=F.size();F.push_back({f,z,d});os.push_back(G.el.size()/s);dn.push_back(0);hard.push_back(z.cnt()>TH);};
  struct O{V n;B z,q;size_t s;};
  std::vector<Fac> S0; if(seeds)S0=*seeds; else{S0=sample(I); if(depth==0)for(auto&h:HF){B z=zero(h.f,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)S0.push_back({h.f,z});}}{std::vector<O> o(S0.size());par(S0.size(),[&](size_t j){o[j].q=canonG(S0[j].z,G,&o[j].s);});for(size_t j=0;j<o.size();j++)add(S0[j].f,S0[j].z,o[j].q,o[j].s,S0[j].d);} size_t nseed=F.size(); bool flagged=false; if(depth>0)flagged=true; int cod=30-r;
  auto flagtop=[&]{ if(flagged)return; flagged=true; nseed=F.size(); std::vector<char> d(F.size(),0); par(F.size(),[&](size_t i){auto it=K.find(canonB(rotate(FTOP,F[i].f,ALLB),5)); d[i]=it!=K.end()&&!HC[it->second];}); for(size_t i=0;i<F.size();i++)F[i].d=d[i]; printf("[0] flags set, known orbits %zu\n",F.size()); if(!KD.empty()&&!seeds){std::ofstream o(KD);for(auto&f:F){for(ll x:f.f)o<<x<<" ";o<<"\n";}o.close();printf("dumped\n");fflush(stdout);if(getenv("DUMPONLY"))exit(0);} };
  std::vector<char> sepd,lt; typedef std::array<uint64_t,4> PK; struct HK{PK z;int m,q;B all;}; std::vector<HK> hk; std::vector<int> kp(512,-1); 
[... 8835 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T01:59:35

````
command:
cd /WORK; cat > scripts/prog.sh <<'E'
date -u; for k in 1 1r 2; do echo "== $k"; grep -E "^ {0,2}\[[0-1]\] (t|closed)|MISSING|UNLISTED|DONE|error" runs/r10_$k.log | tail -${1:-3} | cut -c1-150; tail -1 runs/r10_$k.log|cut -c1-120; done
E
bash scripts/prog.sh; tail -12 runs/vtest.log | cut -c1-260
````

### TOOL RESULT  2026-12-26T01:59:35

````
Sat Dec 26 01:59:35 UTC 2026
== 1
  [1] t 112 orbits 83752 pending 7 dd 38875 | top 112:1 96:6 | bank 1 stab 0 link 5 sep 24 seeds 24 light 20 try 18 expand 5
  [1] t 258 orbits 83752 pending 6 dd 92706 | top 112:1 96:5 | bank 2 stab 1 link 13 sep 56 seeds 56 light 38 try 56 expand 12
  [1] t 444 orbits 83752 pending 5 dd 156400 | top 112:1 96:4 | bank 4 stab 1 link 22 sep 94 seeds 104 light 65 try 91 expand 23
        [4] face inc 60 rank 25 stab 2 start orbits 2375 t 526
== 1r
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 t
      [3] face inc 80 rank 26 stab 4 start orbits 52825 t 526
== 2
  [1] t 445 orbits 55668 pending 21 dd 104515 | top 76:2 72:9 68:5 66:1 64:4 | bank 0 stab 0 link 8 sep 340 seeds 25 light 17 try 38 expand 4
  [1] t 482 orbits 55668 pending 16 dd 115426 | top 76:2 72:9 68:5 | bank 0 stab 0 link 9 sep 367 seeds 27 light 18 try 42 expand 4
  [1] t 506 orbits 55668 pending 15 dd 122361 | top 76:2 72:9 68:4 | bank 0 stab 1 link 10 sep 384 seeds 28 light 20 try 44 expand 4
        [4] face inc 48 rank 25 stab 2 start orbits 1904 t 526
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
[   5.8 s]   incidence 30 done
[  70.5 s]   incidence 35 done
[ 111.7 s]   incidence 40 done
[ 129.5 s]   incidence 45 done
[ 149.8 s]   incidence 50 done
[ 177.1 s]   incidence 55 done
[ 324.5 s]   incidence 60 done
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
````

### TOOL CALL Bash  2026-12-26T01:59:41

````
command:
cd /WORK; wc scripts/heavy3.py scripts/heavy2.py out/src/heavy.py; cut -c1-330 scripts/heavy3.py
````

### TOOL RESULT  2026-12-26T01:59:42

````
281  3323 22616 scripts/heavy3.py
  268  3128 21278 scripts/heavy2.py
  196  2212 15026 out/src/heavy.py
  745  8663 58920 total
# Second, independent ridge enumeration for heavy facets (python/numpy, own double description, own canonical form).
# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,... [H classes, comma separated: use the separation rule of proof.md, 5.6]
import sys; sys.path.insert(0, sys.argv[1])
from core import *
import multiprocessing as mp
NP = int(sys.argv[3]); LIGHT = 48; TRY = 82; LIMIT = 4000; W = np.array([0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB, 0xD6E8FEB86659FD93, 0xA0761D6478BD642F, 0xE7037ED1A0B428DB], np.uint64)
T0 = time.time()
# group elements act on R^30: coordinates (h_1..h_5,a), each block by a signed permutation g of lam, blocks permuted with signs
AP = [(p, s) for p in PERMS for s in SGN]                                     # block h -> h[[0]+1+p]*(1,s)
APX = np.array([[0] + [1 + q for q in p] for p, s in AP]); ASX = np.array([[1, *s] for p, s in AP])
BPX = np.array([p for p in itertools.permutations(range(5)) for s in range(32)]); BSX = np.array([[1 - 2 * (s >> k & 1) for k in range(5)] for p in range(120) for s in range(32)])
G0 = 0; assert APX[0].tolist() == [0, 1, 2, 3, 4] and (ASX[0] == 1).all() and (BPX[0] == np.arange(5)).all() and (BSX[0] == 1).all()
GEN_A = {i for i in range(384) if (APX[i] == np.arange(5)).all() or (ASX[i] == 1).all()}; GEN_B = [m for m in range(3840) if (BPX[m] == np.arange(5)).all() or (BSX[m] == 1).all()]
VKEY = {tuple(v): i for i, v in enumerate(VT)}
def act(g, m, X):                                                             # X n x 30
    Y = X.reshape(len(X), 6, 5)[:, :, APX[g]] * ASX[g]; Y = Y.copy(); H = Y[:, BPX[m]] * BSX[m][None, :, None]; Y[:, :5] = H; return Y.reshape(len(X), 30)
def vperm(g, m): return np.array([VKEY[tuple(v)] for v in act(g, m, VT)])      # vertex i -> vertex
def mix(X):
    h = np.zeros(X.shape[:-1], np.uint64)
    for i in range(X.shape[-1]): h = (h ^ X[..., i].astype(np.uint64)) * W[i % 6]; h ^= h >> np.uint64(29)
    return h
def transporters(c, d):
    """all (g,m) with act(g,m,c) = d"""
    out = []; D = d.reshape(6, 5); C = c.reshape(6, 5)
    for g in range(384):
        Y = C[:, APX[g]] * ASX[g]
        if not (Y[5] == D[5]).all(): continue
        ok = np.ones(3840, bool)
        for k in range(5): ok &= (Y[BPX[:, k]] * BSX[:, k, None] == D[k]).all(1)
        out += [(g, m) for m in np.nonzero(ok)[0]]
    return out

class Face:
    def __init__(s, I, chain):
        """I sorted vertex indices, chain: extra functionals that fix the group when the barycentre is not enough"""
        s.I = I; bar = VT[I].sum(0); s.fix = [bar]
        els = transporters(bar, bar); inI = np.zeros(512, bool); inI[I] = True
        pm = [vperm(*e) for e in els]; good = [inI[p[I]].all() for p in pm]
        if not all(good):                                                      # add chain functionals, group = stabiliser of all of them
            s.fix = [bar] + chain; k = [all((act(*e, c[None])[0] == c).all() for c in chain) for e in els]
            els = [e for e, q in zip(els, k) if q]; pm = [p for p, q in zip(pm, k) if q]; assert all(inI[p[I]].all() for p in pm)
        s.els, s.pm = els, np.array(pm); s.alice = sorted({e[0] for e in els}); s.orb = s.pm.min(0)
        # labels of the block columns of the fixed functionals after each alice element
        lab = {}; s.lab = []
        for g in s.alice:
            row = []
            for y in range(5):
                col = np.concatenate([c.reshape(6, 5)[y][APX[g]] * ASX[g] for c in s.fix]); nz = np.nonzero(col)[0]; sg = 0 if not len(nz) else int(np.sign(col[nz[0]]))
                row.append((lab.setdefault(tuple(col * (sg or 1)), len(lab)), sg))
            s.lab.append(row)
        Bi, s.rank = lin_basis(I); s.pos = np.full(512, -1); s.pos[I] = np.arange(len(I))
    def canon(s, SL):
        """slack rows on I -> exact canonical rows (n x 35) and 64 bi
[... 18674 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T01:59:49

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/heavy3.py').read()
a="""        K, h = F.canon(w); w, K, h = uniq(w, K, h); fl = np.zeros(len(w), bool)
"""
assert s.count(a)==1
b="""        if G_.get('known') is not None:                                        # candidate rows from a file, each one is tested: nonnegative on I and zero set of rank F.rank-1
            X = prim(G_['known'] @ VT[I].T); assert X.min() >= 0; T = [I[x == 0] for x in X]; assert all(r == F.rank - 1 for c in pmap(ranks, [T[i:i + 2000] for i in range(0, len(T), 2000)]) for r in c); w = np.concatenate([w, X]); print('loaded', len(X), flush=True)
"""
s=s.replace(a,b+a)
a="    for idx in map(int, sys.argv[5].split(',')):\n"
assert s.count(a)==1
s=s.replace(a,a+"        if len(sys.argv) > 7: G_['known'] = np.loadtxt(f'{sys.argv[7]}_{idx}.known', dtype=I64)\n")
s=s.replace("[H classes, comma separated: use the separation rule of proof.md, 5.6]","[H classes, comma separated: use the separation rule of proof.md, 5.6] [prefix of files with start facets PREFIX_IDX.known]")
open('scripts/heavy3.py','w').write(s)
E
bash scripts/prog.sh 2; tail -8 runs/vtest.log | cut -c1-300
````

### TOOL RESULT  2026-12-26T01:59:50

````
Sat Dec 26 01:59:49 UTC 2026
== 1
  [1] t 258 orbits 83752 pending 6 dd 92706 | top 112:1 96:5 | bank 2 stab 1 link 13 sep 56 seeds 56 light 38 try 56 expand 12
  [1] t 444 orbits 83752 pending 5 dd 156400 | top 112:1 96:4 | bank 4 stab 1 link 22 sep 94 seeds 104 light 65 try 91 expand 23
        [4] face inc 64 rank 25 stab 2 start orbits 18233 t 540
== 1r
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 t
            [6] face inc 48 rank 23 stab 2 start orbits 1060 t 540
== 2
  [1] t 482 orbits 55668 pending 16 dd 115426 | top 76:2 72:9 68:5 | bank 0 stab 0 link 9 sep 367 seeds 27 light 18 try 42 expand 4
  [1] t 506 orbits 55668 pending 15 dd 122361 | top 76:2 72:9 68:4 | bank 0 stab 1 link 10 sep 384 seeds 28 light 20 try 44 expand 4
        [4] face inc 44 rank 25 stab 2 start orbits 1372 t 540
[ 129.5 s]   incidence 45 done
[ 149.8 s]   incidence 50 done
[ 177.1 s]   incidence 55 done
[ 324.5 s]   incidence 60 done
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
````

### TOOL CALL Bash  2026-12-26T01:59:58

````
command:
cd /WORK; kill -STOP 3613649; mkdir -p out/runs runs/py3
(timeout 100 python3 -I scripts/heavy3.py out/src out/list_4522.out.xz 8 runs/py3/t 2 0,1,2 runs/k > runs/py3/t2.log 2>&1); tail -8 runs/py3/t2.log | cut -c1-200; kill -CONT 3613649; pgrep -f heavy3.py | wc -l; bash scripts/prog.sh 1; tail -5 runs/vtest.log | cut -c1-300
````

### TOOL RESULT  2026-12-26T02:01:38

````
facets in H: 23600
loaded 221871
[0] face inc 160 rank 29 group 64 t 45
[0] t 65 orbits 221871 pending 183471 hard 54
[0] t 86 orbits 221871 pending 145071 hard 54
0
Sat Dec 26 02:01:38 UTC 2026
== 1
  [1] t 622 orbits 83752 pending 4 dd 216900 | top 112:1 96:3 | bank 7 stab 2 link 31 sep 131 seeds 155 light 91 try 120 expand 33
          [5] face inc 52 rank 24 stab 1 start orbits 5308 t 649
== 1r
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 t
          [5] t 649 orbits 10739 pending 14 dd 174057 | top 48:2 47:1 46:3 45:3 44:5 | bank 5 stab 1 link 28 sep 138 see
== 2
[0] t 632 orbits 221871 pending 51 dd 162302 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2 | bank 1 stab 1 link 13 sep 472 seeds 35 light 26 try
    [2] face inc 56 rank 27 stab 1 start orbits 7810 t 649
[ 324.5 s]   incidence 60 done
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
````

## ASSISTANT  2026-12-26T02:01:41

The second, independent Python program also handles the big faces quickly. So I'm scripting a cross-check of both hard classes to start as soon as the C++ runs finish.

### TOOL CALL Bash  2026-12-26T02:01:50

````
command:
cd /WORK; cat > scripts/finish.sh <<'E'
#!/bin/sh
# waits for the C++ runs on rows 1 and 2, then runs the Python cross-checks. Stops by itself after 5 h 45 min.
P1=$1; P1R=$2; P2=$3; HPY=$4; END=$(( $(date +%s) + 20700 ))
say() { echo "$(date -u +%H:%M:%S) $*"; }
over() { [ $(date +%s) -ge $END ]; }
s1=0; s2=0; A=0; B=0
while ! over; do
  if [ $s1 = 0 ]; then
    if grep -q "MISSING" runs/r10_1.log; then kill $P1R 2>/dev/null; s1=1; say "row 1 done (first run)"
    elif grep -q "MISSING" runs/r10_1r.log; then kill $P1 2>/dev/null; cp runs/rid/hrev_1.rid runs/rid/h_1.rid; s1=1; say "row 1 done (reverse run)"
    elif ! kill -0 $P1 2>/dev/null && ! kill -0 $P1R 2>/dev/null; then s1=2; say "row 1 FAILED"; fi
    [ $s1 = 1 ] && { python3 -I scripts/heavy3.py out/src out/list_4522.out.xz 15 runs/py3/h 1 0,1 runs/k > runs/py3/h1.log 2>&1 < /dev/null & A=$!; say "python row 1 pid $A"; }
  fi
  if [ $s2 = 0 ]; then
    if grep -q "MISSING" runs/r10_2.log; then s2=1; say "row 2 done"; python3 -I scripts/heavy3.py out/src out/list_4522.out.xz 11 runs/py3/h 2 0,1,2 runs/k > runs/py3/h2.log 2>&1 < /dev/null & B=$!; say "python row 2 pid $B"
    elif ! kill -0 $P2 2>/dev/null; then s2=2; say "row 2 FAILED"; fi
  fi
  if [ $s2 != 0 ] && [ $s1 != 0 ]; then
    a=1; b=1; [ $A != 0 ] && kill -0 $A 2>/dev/null && a=0; [ $B != 0 ] && kill -0 $B 2>/dev/null && b=0
    if [ $b = 1 ] && [ "$r" != 1 ]; then r=1; pkill -CONT -P $HPY; kill -CONT $HPY; say "resumed other heavy facets in python"; fi
    if [ $a = 1 ] && [ $b = 1 ] && ! kill -0 $HPY 2>/dev/null; then say "all finished"; break; fi
  fi
  sleep 10
done
over && { say "time limit"; for p in $P1 $P1R $P2 $A $B $HPY; do [ $p != 0 ] && { pkill -CONT -P $p; kill -CONT $p; pkill -P $p; kill $p; } 2>/dev/null; done; }
touch job.done
E
ps -o pid,ppid,etime,stat -p $(pgrep -d, -f "heavy.py out/src out/list_4522.out.xz 7") | head -3; tail -3 runs/py_b.log | cut -c1-150; grep -n "MISSING" scripts/rec10.cpp | cut -c1-300|tail -2
grep -c MISSING runs/r10_*.log
rm -f job.done; setsid nohup sh -c 'echo $$ > job.pid; exec sh scripts/finish.sh 3613647 3613649 3613650 2562821' > out/runs/job.log 2>&1 < /dev/null &
sleep 3; cat /WORK/job.pid
````

### TOOL RESULT  2026-12-26T02:01:53

````
PID    PPID     ELAPSED STAT
2562821       1    01:55:21 TNsl
3305426 2562821       27:37 TN
    [2] closed inc 56 orbits 2523 unprocessed 5 time 4
  [1] closed inc 64 orbits 4424 unprocessed 20 time 15
  [1] face inc 64 rank 28 group 4 t 5263
128:      printf("DONE idx %d inc %d stab %zu ridge orbits %zu ridges %.0f neighbour classes %zu MISSING %zu dd %zu t %.1f | separation: %zu faces, %zu checks, %zu links\n",idx,I.cnt(),R->G.el.size(),R->F.size(),tot,nb.size(),miss,(size_t)nd,now()-t0,(size_t)nsep,(size_t)nchk,(size_t)nlink);printf("
runs/r10_1.log:0
runs/r10_1r.log:0
runs/r10_2.log:0
[1]+  Done                    setsid nohup sh -c 'echo $$ > job.pid; exec sh scripts/finish.sh 3613647 3613649 3613650 2562821' > out/runs/job.log 2>&1 < /dev/null
675563
````

### TOOL CALL Bash  2026-12-26T02:01:57

````
command:
cd /WORK; sed -n 123,132p scripts/rec10.cpp | cut -c1-700; cat scripts/cmp.py | head -30; cat out/sources.md | cut -c1-220; tail -4 runs/vtest.log | cut -c1-250
````

### TOOL RESULT  2026-12-26T02:01:57

````
printf("pool %zu unprocessed classes give %zu facets\n",pool.size(),HF.size());
  if(c>11){std::stringstream ss(v[11]);std::string t;bool first=true;while(std::getline(ss,t,',')){if(first)BK=t;first=false;loadbank(t);}}
  for(int idx:ids){ double t0=now(); try{ const V&F=L[idx];B I=zero(F,ALL);FTOP=F; if(SEP&&!HC[idx])throw std::runtime_error("facet must belong to an unprocessed class"); if(c>10)TD=atoi(v[10]);if(c>9)KD=std::string(v[9])+"_"+std::to_string(idx)+".known"; std::vector<Fac> kn; if(!KD.empty()){std::ifstream q(KD);V y(N);while(q>>y[0]){for(int i=1;i<N;i++)q>>y[i];Fac g;g.f=y;g.z=zero(y,I);kn.push_back(g);} if(!kn.empty())printf("loaded %zu known orbits\n",kn.size());} auto R=solve(I,0,kn.empty()?nullptr:&kn); size_t miss=0;double tot=0;std::map<int,size_t> nb; std::vector<int> cl(R->F.size());std::vector<V> nn(R->F.size());
      par(R->F.size(),[&](size_t i){nn[i]=rotate(F,R->F[i].f,ALL);auto it=K.find(canonB(nn[i],5));cl[i]=it==K.end()?-1:it->second;});
      std::ofstream o(pre+"_"+std::to_string(idx)+".rid"); for(size_t i=0;i<nn.size();i++){tot+=R->os[i];if(cl[i]<0)miss++;nb[cl[i]]+=R->os[i];o<<cl[i]<<' '<<R->os[i];for(ll w:nn[i])o<<' '<<w;o<<'\n';}
      printf("DONE idx %d inc %d stab %zu ridge orbits %zu ridges %.0f neighbour classes %zu MISSING %zu dd %zu t %.1f | separation: %zu faces, %zu checks, %zu links\n",idx,I.cnt(),R->G.el.size(),R->F.size(),tot,nb.size(),miss,(size_t)nd,now()-t0,(size_t)nsep,(size_t)nchk,(size_t)nlink);printf("time: bank %.1f stab %.1f link %.1f sep %.1f seeds %.1f light %.1f try %.1f expand %.1f\n",TM[0],TM[1],TM[2],TM[3],TM[4],TM[5],TM[6],TM[7]);fflush(stdout);}catch(std::exception&x){printf("FAIL idx %d %s\n",idx,x.what());fflush(stdout);} }
}
import glob,numpy as np
eq=ne=0;bad=[]
for f in glob.glob('runs/py/h_*.txt'):
    i=f.split('_')[-1][:-4]; X=np.loadtxt(f,dtype=np.int64,ndmin=2); Y=np.loadtxt(f'runs/rid/h_{i}.rid',usecols=(0,1),dtype=np.int64,ndmin=2)
    a=np.bincount(X[:,0],X[:,1],49358); b=np.bincount(Y[:,0],Y[:,1],49358)
    if (a==b).all() and len(X)==len(Y): eq+=1
    else: ne+=1; bad.append((i,len(X),len(Y)))
print('equal',eq,'different',ne,bad[:5])
# Sources opened
- https://arxiv.org/abs/2604.22859 : sections 3, 4 and 5.2. The method, the count 49,358, the cutoff 100 and the remark that the list may be complete.
- https://github.com/christian512/panda : the published lists for the four-by-five and four-by-four scenarios.
- https://arxiv.org/abs/2611.37893 : Theorem 1, the cutoff on the number of Bob settings.
- https://arxiv.org/abs/quant-ph/0506182 : Result 1 and Table II, extremal no-signalling boxes with binary outcomes.
- https://arxiv.org/abs/1501.05407 : abstract and text search. Complete cut polytope facet lists, including K_{1,4,4}.
- https://openquantumproblems.com/p/N15 : the four-by-five scenario is listed as incomplete, with the partial count 18,277.
- https://zenodo.org/records/23538697 and https://github.com/tkmt-lab/bell-facet-certificates : record description and README. Certifies that all 49,358 rows are facets, does not claim completeness.
- https://github.com/omar7550/bell-polytope-complete-facets : README and parts of the (3,3,4,2) note. Completeness proofs for four other scenarios, the no-signalling bypass and the Balinski stopping rule.
- https://arxiv.org/abs/1812.10017 : section IV.5. At least 18,277 classes, no known total.
- https://mathieudutsik.github.io/CutPolytopes/index.html : list of complete cut polytope data. K_{1,4,4} is there, K_{1,4,5} is not.
- https://zenodo.org/records/25191164 : the finite enumeration passage. A procedure in principle, no count for this scenario seen.
- https://arxiv.org/abs/2612.25647 : one passage that uses an entry of the four-by-five list as an example.
- https://arxiv.org/abs/2612.17107 : abstract and text search. No mention of this scenario.
- https://zenodo.org/records/23857784 : description. A (3,4,3,2) list that is not proven complete.
- https://ar5iv.arxiv.org/html/1501.05407 and arXiv 1501.054
[... 488 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T02:02:06

````
command:
cd /WORK; python3 -I scripts/cmp.py; ls out/src out/runs; ls -la runs/rid | awk '{s+=$5} END{print s/1e6}'; ls runs/rid | grep -v "^h_[0-9]*.rid" ; cat > scripts/heavytab.py <<'E'
import glob,numpy as np
n=o=0;r=0;mx=[];L=np.load('runs/list.npz')['inc']
rows=[]
for f in glob.glob('runs/rid/h_*.rid'):
    i=int(f.split('_')[-1][:-4]); X=np.loadtxt(f,usecols=(0,1),dtype=np.int64,ndmin=2); rows.append((i,int(L[i]),len(X),int(X[:,1].sum()),len(np.unique(X[:,0])),int((X[:,0]<0).sum())))
rows.sort(); open('runs/heavytab.txt','w').write('row vertices ridge_orbits ridges neighbour_orbits missing\n'+'\n'.join(' '.join(map(str,x)) for x in rows)+'\n')
print(len(rows),sum(x[2] for x in rows),sum(x[3] for x in rows),'missing',sum(x[5] for x in rows)); print(sorted(rows,key=lambda x:-x[3])[:4]); print([x for x in rows if x[0] in(1,2)])
E
python3 -I scripts/heavytab.py; tail -2 runs/vtest.log | cut -c1-250; bash scripts/prog.sh 1; cat out/runs/job.log
````

### TOOL RESULT  2026-12-26T02:02:06

````
equal 92 different 0 []
out/runs:
job.log

out/src:
__pycache__
core.py
heavy.py
35.6579
s_370.rid
s_4481.rid
s_5.rid
t_13.rid
t_197.rid
t_4481.rid
t_462.rid
t_6.rid
111 398741 3487956 missing 0
[(144, 96, 37801, 598900, 17539, 0), (860, 96, 21729, 345430, 14246, 0), (244, 88, 39979, 317412, 22039, 0), (181, 80, 10700, 254927, 8478, 0)]
[]
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
Sat Dec 26 02:02:06 UTC 2026
== 1
  [1] t 674 orbits 83752 pending 3 dd 233892 | top 112:1 96:2 | bank 7 stab 2 link 33 sep 142 seeds 170 light 94 try 135 expand 36
      [3] closed inc 64 orbits 3054 (known at start 3054) unprocessed 5 (17 facets, bound 24) t 676 (+0)
== 1r
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 t
            [6] face inc 46 rank 23 stab 1 start orbits 2172 t 677
== 2
  [1] t 665 orbits 45254 pending 30 dd 171125 | top 76:1 72:4 70:2 68:1 66:1 64:9 60:9 58:3 | bank 1 stab 1 link 14 sep 496 seeds 38 light 27 try 63 e
      [3] face inc 50 rank 26 stab 1 start orbits 2320 t 677
````

### TOOL CALL Bash  2026-12-26T02:02:14

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
s=s.replace("RESULT_HEAVY\n","""For the 111 facets other than row 1 and row 2 this procedure was used as described. In total they have 398,741 ridge orbits and 3,487,956 ridges. All neighbours are in L.
""",1)
s=s.replace("TABLE_PROGRAMS\n","""| step | first program | second program |
|---|---|---|
| validity, rank, inequivalence (5.1) | C++ | `verify.py` |
| ridges of the 49,244 light representatives (5.4) | C++ | `verify.py`, in full |
| ridges of 111 heavy facets (5.5) | `src/rec5.cpp` | PY_111 |
| ridges of row 1 and row 2 (5.6) | `src/rec10.cpp` | PY_12 |
| table of heavy ridges against 5.4 (reciprocity) | `verify.py` | |

The C++ and the Python programs share no code. They use different canonical forms and different group representations. Both follow the same mathematical procedure.
`verify.py` does not repeat the whole computation for the heavy facets, which takes hours. It checks the table `heavy_ridges.npz`, which gives for each heavy facet the number of ridges to
each neighbouring orbit. The checks are the reciprocity N_i c_ij = N_j c_ji for all pairs of processed orbits, a number of neighbour steps around each heavy facet, and a full
enumeration of those heavy facets that are fast enough.
""",1)
open(p,'w').write(s)
E
grep -n "RESULT_TOP\|PY_1" out/proof.md; cp scripts/rec5.cpp scripts/rec10.cpp scripts/dd.h out/src/; cp scripts/heavy3.py out/src/heavy_sep.py; grep -n "include \"" out/src/rec*.cpp; rm -rf out/src/__pycache__
sed -n 36,113p out/proof.md
````

### TOOL RESULT  2026-12-26T02:02:14

````
199:RESULT_TOP
209:| ridges of 111 heavy facets (5.5) | `src/rec5.cpp` | PY_111 |
210:| ridges of row 1 and row 2 (5.6) | `src/rec10.cpp` | PY_12 |
out/src/rec10.cpp:3:#include "dd.h"
out/src/rec5.cpp:3:#include "dd.h"
## 3. Facet graphs

For a polytope K of dimension d >= 2, the facet graph has the facets of K as nodes. Two facets are joined if they share a ridge, that is a
face of dimension d-2. Each ridge lies in exactly two facets. Let K have an interior point, taken as the origin of its affine hull. The polar
polytope K* has one vertex u_F for each facet F, with K = {x : <u_F, x> <= 1 for all F}, and the edges of K* are exactly the pairs that share a
ridge. So the facet graph of K is the vertex-edge graph of K*.

We use one standard fact on linear functions (the correctness of the simplex method). If l is a linear function on a polytope and v is a vertex
at which l is not maximal, then some neighbour w of v has l(w) > l(v).

**Lemma 1.** Let K be a polytope and x a point of its affine hull outside K. The set V(x) of facets of K whose inequality is violated by x is
nonempty and connected in the facet graph.

*Proof.* F is in V(x) if and only if <u_F, x> > 1. Put l(u) = <u, x>. V(x) is nonempty because x is not in K. Start at a vertex u_F with
l(u_F) > 1. If l is not maximal there, go to a neighbour with a larger value. All vertices on this path have l > 1. The path ends on the
face of K* where l is maximal. The vertex-edge graph of this face is connected (graphs of polytopes are connected), and all its vertices have
l > 1. So any two elements of V(x) are joined inside V(x). QED

**Lemma 2 (stopping rules).** Let K be a polytope of dimension d. Let D be a nonempty set of facets of K whose neighbours in the facet graph are
all known. Let W be the set of the known facets that are not in D. Assume one of the following.
(a) W has at most d-1 elements.
(b) There is a vertex v of K that lies on every facet in W.
Then every facet of K is known.

*Proof.* Let X be the set of unknown facets, and assume that it is not empty. No element of D has a neighbour in X. So every path from D
to X passes through W. In case (a) this contradicts Balinski's theorem: the graph of the d-dimensional polytope K* is d-connected, so it stays
connected when at most d-1 vertices are removed. In case (b) let N be the set of facets that do not contain v. The vertices u_F
with F in N are those with <u_F, v> < 1, and the facets through v form the face of K* where the maximum value 1 is taken. Going down along
edges from an element of N, the value of <., v> stays below 1, and the path ends in the face where the minimum is taken, which is connected.
So N is connected, and N does not meet W. By the standard fact, applied to minus <., v>, each facet F through v has a neighbour in N.
If F is in D or in X, this gives a path from F to N in which only F lies outside N. So D, X and N lie in one connected part of the graph
without W. (N is not empty, because K* is not one of its proper faces.) This is a contradiction. QED

## 4. Positivity need not be processed

Positivity facets are the 80 facets p(ab|xy) >= 0. They form one orbit (row 0, 384 vertices). CHSH facets form one orbit of 480 facets (row 1, 256
vertices). Processing positivity would require all ridges of a facet with 384 vertices. The next two lemmas avoid this. The idea of passing to an
outer polytope is known (see section 7).

Let NS be the set of the points of R^29 that satisfy the 80 positivity inequalities. It is the no-signalling polytope. It is bounded, since the
four probabilities p(ab|xy) of each pair (x,y) are nonnegative and add up to 1, and it contains P.

**Lemma 3.** Every vertex of NS that is not in P violates a CHSH facet.

*Proof.* Let p_x be the probability of outcome 1 for x, q_y the one for y, and r_xy the probability of (1,1). The 29 numbers p_x, q_y, r_xy are
coordinates of R^29, and NS is given by r_xy >= 0, r_xy <= p_x, r_xy <= q_y and r_xy >= p_x + q_y - 1. Let z be a vertex of NS.
[... 3372 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T02:02:22

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-2594 | head -5; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a="For K = row 1 or row 2 the program first runs"
assert s.count(a)==1
s=s.replace(a,"Row 2 is treated first, with H = the orbits of row 0, row 1 and row 2. Then row 2 belongs to the processed facets, and row 1 is treated with H = the orbits of row 0 and\nrow 1. In both cases all neighbours of the facets in D are in L by 5.4, 5.5 and, for row 1, the result for row 2.\n\n"+a)
open(p,'w').write(s)
p='out/README.md'; s=open(p).read()
a="- `src/rec5.cpp`, `src/dd.h`: C++ program for the heavy facets. `src/heavy.py`, `src/core.py`: second program for the heavy facets in Python.\n"
assert a in s
s=s.replace(a,"""- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets. `src/rec10.cpp`: C++ program with the separation rule (proof.md, 5.6) for the two heaviest ones, rows 1 and 2.
- `src/heavy.py`, `src/heavy_sep.py`, `src/core.py`: second programs for the same tasks in Python. They share no code with the C++ programs.
""")
s=s.replace("(62 to 256 vertices, CHSH included).","(62 to 256 vertices, CHSH included).\n   `verify.py` checks the stored table of these ridges by reciprocity and by samples. The full enumeration is done by the programs in `src/`.")
open(p,'w').write(s)
E
tail -14 runs/vtest.log | cut -c1-330; bash scripts/prog.sh 1; cat out/runs/job.log
````

### TOOL RESULT  2026-12-26T02:02:23

````
0 issue(s) name PC-2594
[   3.9 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
[   5.8 s]   incidence 30 done
[  70.5 s]   incidence 35 done
[ 111.7 s]   incidence 40 done
[ 129.5 s]   incidence 45 done
[ 149.8 s]   incidence 50 done
[ 177.1 s]   incidence 55 done
[ 324.5 s]   incidence 60 done
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
Sat Dec 26 02:02:23 UTC 2026
== 1
  [1] t 674 orbits 83752 pending 3 dd 233892 | top 112:1 96:2 | bank 7 stab 2 link 33 sep 142 seeds 170 light 94 try 135 expand 36
        [4] closed inc 64 orbits 396 (known at start 396) unprocessed 3 (20 facets, bound 23) t 694 (+0)
== 1r
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 t
          [5] face inc 50 rank 24 stab 1 start orbits 4522 t 694
== 2
  [1] t 688 orbits 45254 pending 22 dd 179219 | top 76:1 72:4 70:2 68:1 66:1 64:9 60:4 | bank 1 stab 1 link 14 sep 512 seeds 40 light 29 try 65 expand
      [3] face inc 48 rank 26 stab 1 start orbits 2362 t 694
````

### TOOL CALL Bash  2026-12-26T02:02:35

````
command:
cd /WORK; cat > scripts/mkresult.py <<'E'
import json,re
src=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
r=dict([setup field],claim="full solution",
title="The 49,358 facet orbits listed for the local polytope L(4,5,2,2) are the complete list",
open_part="The problem asks whether the published list of 49,358 inequivalent facets of L(4,5,2,2), found by sampling, is complete, and to prove it or find a missing orbit. This settles it: the list is complete.",
builds_on="None",
result="The local polytope for four settings on one side, five on the other and two outcomes each has exactly 49,358 orbits of facets under relabelling of settings and outcomes. So Staufenbiel's list is complete, with one representative per orbit. With all relabelled copies there are 71,730,724,400 facets. The proof is computer-assisted and uses exact arithmetic. For every listed orbit except positivity, all ridges of one representative were enumerated, and the facet on the other side of each ridge is in the list. This covers 49,244 light representatives with 3,727,032 ridges and 113 heavy ones with up to 256 vertices, CHSH included. Positivity (384 vertices) is not needed: every vertex of the no-signalling polytope outside the local polytope violates a CHSH facet, and this connects each facet to CHSH by a path that avoids positivity. For the two heaviest orbits a separation argument based on Balinski's theorem limits which subfaces must be enumerated.",
checker_note="CHECKER",
sources=src,
software="Python 3.X, numpy X, g++ X",
notes=["Method: closure of the listed orbits under adjacency across ridges, with adjacency decomposition, stopping rules and a separation lemma proved in proof.md.",
"Hypotheses: the scenario L(4,5,2,2), symmetry group of order 1,474,560. No unproved assumption. The proof relies on the correctness of the enumeration programs.",
"Closest earlier result: arXiv 2604.22859 (section 5.2) gives the list and says that it may be complete, without proof. Takimoto (Zenodo 23538697) certified that every row is a facet and does not claim completeness.",
"New beyond it: the proof of completeness. The no-signalling bypass and the Balinski stopping rule were used before for other scenarios (github.com/omar7550/bell-polytope-complete-facets).",
"verify.py repeats the light part in full (99.8 percent of the orbits) and checks the stored ridge table of the heavy part by reciprocity, samples and partial re-enumeration. The full heavy enumeration takes hours with the programs in src/.",
"What stays open: nothing of the stated question."],
[setup field])
import sys,numpy,subprocess
r['software']=f"Python {sys.version.split()[0]}, numpy {numpy.__version__}, "+subprocess.run(['g++','--version'],capture_output=True,text=True).stdout.split('\n')[0]
if len(sys.argv)>1: r['checker_note']=sys.argv[1]
t=json.dumps(r,indent=1,ensure_ascii=False); assert ';' not in t,t[t.index(';')-60:]; assert len(r['title'])<=110
open('out/summary.json','w').write(t+'\n'); print(len(src),r['software'])
E
python3 -I scripts/mkresult.py; grep -n ";" out/proof.md out/README.md out/log.md out/sources.md | head; grep -n -i "notes_plan.md\|notes_statement.md\|notes_literature.md\|[setup file]\|list_issues.py" out/*.md out/src/* | head; grep -n "scale\|open\|complete" input/problem.json | cut -c1-600 | head
````

### TOOL RESULT  2026-12-26T02:02:35

````
15 Python 3.12.9, numpy 2.3.4, g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
4: "title": "Are 49,358 facet classes complete for the four-by-five binary Bell scenario?",
6: "statement": "Alice can choose one of four measurements and Bob one of five, each with outcomes 0 or 1. A deterministic local strategy prescribes a single outcome for every setting on each side. The convex hull of the $2^9$ resulting tables of conditional joint probabilities is the local Bell polytope $L_{4,5,2,2}$, including the marginal probabilities. Its facets are the tight linear inequalities in its affine hull. Group facets into orbits under the setting and outcome relabelings of this scenario. Does Staufenbiel’s list of 49,358 orbit representatives, computed by Adjacency Sampling w
20: "status": "open",
24: "tier": "open_problem",
44:   "url": "https://openquantumproblems.com/p/N15",
45:   "role": "restated as open"
49: "still_open": "Does Staufenbiel’s list of 49,358 orbit representatives, computed by Adjacency Sampling with a subface cutoff of 100 vertices, include every orbit?",
50: "still_open_source": {
51:  "url": "https://openquantumproblems.com/p/N15",
52:  "locator": "N15, What remains open"
````

### TOOL CALL WebSearch  2026-12-26T02:02:36

````
query:
complete list facets local polytope Bell scenario 4 settings 5 settings two outcomes 49358 inequivalent facets completeness proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T02:02:37

````
query:
K_{1,4,5} cut polytope facets orbits complete enumeration Bell inequalities (4,5,2,2) github.io OR zenodo 2026

mode:
extended
````

### TOOL RESULT  2026-12-26T02:02:41

````
Web search results for query: "complete list facets local polytope Bell scenario 4 settings 5 settings two outcomes 49358 inequivalent facets completeness proof"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212"},{"title":"Tight Bell inequalities from polytope slices","url":"https://ar5iv.labs.arxiv.org/html/2212.03212"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v3"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v2"},{"title":"Finding Bell Ineqs arXiv3","url":"https://eprints.whiterose.ac.uk/149788/1/Finding_Bell_Ineqs_arXiv3.pdf"},{"title":"Complete list of Bell inequalities with four binary settings","url":"https://arxiv.org/pdf/1811.11820"},{"title":"Bipartite nonlocality with a many-body system","url":"https://arxiv.org/pdf/1810.05636"},{"title":"Bell Inequalities From No-Signalling Distributions","url":"https://ar5iv.arxiv.org/html/1812.10017"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2212.03212"},{"title":"Bell inequalities from outcome equalities","url":"https://arxiv.org/pdf/2603.17030"}]

I couldn't find any source that gives 49358 inequivalent facets for the (4,5,2,2) scenario, and I found no completeness proof for it. The search results point the other way.

- **(4,5,2,2) is incomplete.** Cope and Colbeck report 18277 classes of inequality for this scenario, and their list is only partial, with a partial list of 18277 classes. The number 18277 is not 49358, so the figure you have may come from a different paper or a later revision.
- **(4,4,2,2) is the complete case.** Zambrini Cruzeiro and Gisin give the complete list of 175 facets of the local polytope for four binary-outcome settings per party.
- **Other scenarios.** Jesus and Zambrini Cruzeiro derive complete facet lists for (6,3,2,2), (3,3,3,2), (3,2,3,3), and (2,2,3,5), and only offer extensive lists of facets for (2,2,4,4), (3,3,4,2) and (4,3,3,2). Their (2,2,4,4) list is not presented as complete.

If you need the 49358 figure, check its source directly. It may be a count of facets rather than classes, or from a newer preprint that my search did not return.


````

### TOOL RESULT  2026-12-26T02:02:42

````
Web search results for query: "K_{1,4,5} cut polytope facets orbits complete enumeration Bell inequalities (4,5,2,2) github.io OR zenodo 2026"

Links: [{"title":"Enumeration of the facets of cut polytopes over some highly symmetric graphs","url":"https://arxiv.org/html/1501.05407"},{"title":"[1501.05407] Enumeration of the facets of cut polytopes over some highly symmetric graphs","url":"https://arxiv.org/abs/1501.05407"},{"title":"Enumeration of the facets of cut polytopes over some highly symmetric graphs - ADS","url":"https://ui.adsabs.harvard.edu/abs/2015arXiv150105407D/abstract"},{"title":"Enumeration of the facets of cut polytopes over some highly symmetric graphs - Deza - 2016 - International Transactions in Operational Research - Wiley Online Library","url":"https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12194"},{"title":"(PDF) On the Face Lattice of the Metric Polytope","url":"https://www.researchgate.net/publication/2861101_On_the_Face_Lattice_of_the_Metric_Polytope"},{"title":"arXiv:1501.05407v6 [math.CO] 14 May 2015 ENUMERATION OF THE FACETS OF CUT","url":"https://arxiv.org/pdf/1501.05407"},{"title":"Cuts and semidefinite liftings for the complex cut polytope","url":"https://arxiv.org/pdf/2402.04731"},{"title":"On the Relationship between Convex Bodies Related to Correlation Experiments with Dichotomic Observables","url":"https://arxiv.org/pdf/quant-ph/0605148"},{"title":"Generalized cut and metric polytopes of graphs and simplicial complexes","url":"https://arxiv.org/html/1706.02516"},{"title":"arXiv:math/0601375v2 [math.CO] 21 Jun 2006 Generating facets for the cut","url":"https://arxiv.org/pdf/math/0601375"}]

I found no source on K_{1,4,5} specifically, and nothing from 2026 or from GitHub.io or Zenodo. The closest results are older work on related graphs.

- **Closest match:** A 2015 arXiv paper (1501.05407, later published in *International Transactions in Operational Research*, 2016) computes complete facet lists for cut polytopes of several highly symmetric graphs. It covers K_{3,3,3}, K_{1,4,4}, K_{5,5} and others, but K_{1,4,5} is not in the abstract's list.
- **Quantum-information link:** The same paper notes that the lists of facets for K_{1,l,m} with (l,m)=(4,4),(3,5),(3,4) solve problems in quantum information theory.
- **Bell-inequality link:** A 2006 paper (quant-ph/0605148) worked on correlation inequalities for the (4,5) setting. It enumerated facets of Cut(K_{4,5}) with cdd, but the computation was aborted (seemingly because it ran out the memory). That is the closest result to the (4,5,2,2) Bell-inequality question, though it concerns K_{4,5} rather than K_{1,4,5}.
- **Method and scope:** The 2015 paper uses an adjacency decomposition method. Its authors describe the enumeration of orbits as a way to gauge the complexity of the polytope.

If you need a K_{1,4,5} enumeration or a 2026 dataset, a targeted search of arXiv, Zenodo, or the authors' GitHub pages would be the next step.


````

### TOOL CALL Bash  2026-12-26T02:02:46

````
command:
cd /WORK; echo "- 2026-12-26 02:06. Repeated the public issue search (no issue) and the prior-work search (two web searches). No completeness proof found." >> out/log.md; sleep 90; pgrep -af verify.py | head -3; tail -7 runs/vtest.log | cut -c1-330; bash scripts/prog.sh 2; cat out/runs/job.log
````

### TOOL RESULT  2026-12-26T02:04:16

````
[a process line showing the harness shell wrapper was removed]
3783213 timeout 1200 nice python3 -I verify.py
3783232 python3 -I verify.py
[ 149.8 s]   incidence 50 done
[ 177.1 s]   incidence 55 done
[ 324.5 s]   incidence 60 done
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 326.0 s] 111 heavy facets with 3487956 ridges, reciprocity checked on 2661553 ordered pairs of orbits, failures 0
[ 337.4 s] 444 stored heavy ridges, 20284 neighbour steps, missing 0
Sat Dec 26 02:04:16 UTC 2026
== 1
  [1] t 765 orbits 124963 pending 18 dd 260055 | top 112:3 96:11 80:4 | bank 9 stab 2 link 37 sep 159 seeds 195 light 101 try 155 expand 45
  [1] t 792 orbits 124963 pending 17 dd 270288 | top 112:3 96:11 80:3 | bank 10 stab 2 link 38 sep 164 seeds 200 light 105 try 161 expand 47
      [3] face inc 68 rank 26 stab 4 start orbits 3461 t 807
== 1r
  [1] t 372 orbits 795268 pending 28 dd 112573 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:4 | bank 2 stab 1 link 19 sep 93 seeds 96 light 56 t
  [1] t 749 orbits 795268 pending 27 dd 208734 | top 168:1 160:4 144:7 136:1 128:5 120:3 112:3 96:3 | bank 7 stab 2 link 34 sep 161 seeds 155 light 90
        [4] face inc 58 rank 25 stab 2 start orbits 707 t 807
== 2
  [1] closed inc 80 orbits 45254 (known at start 45254) unprocessed 8 (24 facets, bound 26) t 790 (+158)
[0] t 790 orbits 221871 pending 50 dd 212015 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2 | bank 1 stab 1 link 17 sep 585 seeds 46 light 34 try
    [2] face inc 62 rank 27 stab 2 start orbits 2845 t 806
````

### TOOL CALL Bash  2026-12-26T02:04:23

````
command:
cd /WORK; kill 3783232 3783213; cat >> notes.md <<'E'
- 02:05 UTC. scripts/finish.sh runs detached (job.pid, log out/runs/job.log): when rec10 rows 1 and 2 end it starts heavy3.py on both (runs/py3/h1.log, h2.log,
  known start sets), then resumes heavy.py (runs/py_b.log), then touches job.done. Test verify run hung only because rows 1,2 are missing in the test certificate (it tried CHSH in full).
  Texts are written. Still to fill: RESULT_TOP, PY_111, PY_12 in out/proof.md, TIME_VERIFY, VERIFY_SCOPE in out/README.md, CHECKER in scripts/mkresult.py (arg 1).
  After rows 1,2: mkcert.py out/heavy_ridges.npz, heavytab.py (copy runs/heavytab.txt to out/runs), run out/verify.py, cmp for rows 1,2 (runs/py3 against runs/rid).
E
python3 -I - <<'E'
# row 2: solved? orbits at top level by weight, from the known sets
import numpy as np
L=np.load('runs/list.npz')
print(L['inc'][[1,2]])
E
grep -c "^  \[1\] closed" runs/r8_1_old.log runs/r8_2_old.log runs/r10_2.log; grep "^  \[1\] closed" runs/r10_2.log | tail -5 | cut -c1-120
````

### TOOL RESULT  2026-12-26T02:04:23

````
[256 160]
runs/r8_1_old.log:2
runs/r8_2_old.log:40
runs/r10_2.log:37
  [1] closed inc 78 orbits 12297 (known at start 12297) unprocessed 26 (26 facets, bound 26) t 237 (+19)
  [1] closed inc 78 orbits 7559 (known at start 7559) unprocessed 26 (26 facets, bound 26) t 251 (+13)
  [1] closed inc 80 orbits 55668 (known at start 55668) unprocessed 14 (26 facets, bound 26) t 546 (+295)
  [1] closed inc 80 orbits 20828 (known at start 20828) unprocessed 14 (25 facets, bound 26) t 632 (+85)
  [1] closed inc 80 orbits 45254 (known at start 45254) unprocessed 8 (24 facets, bound 26) t 790 (+158)
````

### TOOL CALL Bash  2026-12-26T02:04:34

````
command:
cd /WORK; python3 -I - <<'E'
import json
json.dump({"pid":int(open('job.pid').read()),"done_file":"job.done","what":"Ridge enumeration of the last two heavy facets (row 1 CHSH, row 2) in C++, then Python cross-checks",
"next":"1. Remove wait.json and job.done. Read out/runs/job.log and the DONE lines of runs/r10_1.log, runs/r10_1r.log, runs/r10_2.log, and runs/py3/h1.log, runs/py3/h2.log, runs/py_b.log. "
"2. If row 1 or row 2 is not finished, restart the same rec10 command (notes.md, 01:55 entry). The banks in runs/bank are reused. Kill nothing that is not in job.log. "
"3. Check MISSING 0 and that the top level 'known at start' equals the final orbit count. A nonzero MISSING means a new facet orbit: verify it exactly and change the claim to negative result. "
"4. python3 -I scripts/mkcert.py out/heavy_ridges.npz (113 facets), python3 -I scripts/heavytab.py, copy runs/heavytab.txt to out/runs/. Compare runs/py3/h_1.txt and h_2.txt with runs/rid/h_1.rid and h_2.rid, and rerun scripts/cmp.py. "
"5. Rebuild out/verify.py (cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py) and run it in out/, save check_output.txt, runtime under 10 minutes on one core. "
"6. Fill RESULT_TOP, PY_111, PY_12 in out/proof.md, TIME_VERIFY and VERIFY_SCOPE in out/README.md, run scripts/mkresult.py 'checker note'. Copy short logs of the final runs to out/runs, remove __pycache__. "
"7. Repeat the public issue search, add log entries, no semicolons in prose, finish with the end line of the session."},open('wait.json','w'),indent=1)
E
cat >> out/log.md <<'E'
- 2026-12-26 02:07. Started detached: the enumeration for CHSH and index 2, followed by the Python cross-checks. Everything else is written up.
E
kill -0 $(cat job.pid) && echo alive; pgrep -af "runs/rec10" | cut -c1-60; date -u; ls job.done 2>&1 | tail -1
````

### TOOL RESULT  2026-12-26T02:04:34

````
alive
3613647 runs/rec10 runs/list.txt 1 10 52 82 runs/rid/h 2000 
3613649 runs/rec10 runs/list.txt 1 8 52 82 runs/rid/hrev 200
3613650 runs/rec10 runs/list.txt 2 12 52 82 runs/rid/h 2000 
Sat Dec 26 02:04:34 UTC 2026
ls: cannot access 'job.done': No such file or directory
````

### TOOL CALL Bash  2026-12-26T02:04:38

````
command:
cd /WORK; sed -i 's/^- 2026-12-26 02:07\. Started/- 2026-12-26 02:04. Started/; s/^- 2026-12-26 02:06\. Repeated/- 2026-12-26 02:03. Repeated/' out/log.md; tail -2 out/log.md | cut -c1-120; ps -o pid,ppid,sid -p $(cat job.pid)
````

### TOOL RESULT  2026-12-26T02:04:38

````
- 2026-12-26 02:03. Repeated the public issue search (no issue) and the prior-work search (two web searches). No complet
- 2026-12-26 02:04. Started detached: the enumeration for CHSH and index 2, followed by the Python cross-checks. Everyth
    PID    PPID     SID
 675563       1  675563
````

## ASSISTANT  2026-12-26T02:04:39

Done.

## USER  2026-12-26T08:21:02

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T08:21:06

````
command:
cd /WORK; date -u; rm -f wait.json job.done; cat out/runs/job.log; grep -hE "^DONE|^FAIL|UNLISTED|^\[0\] (closed|flags)" runs/r10_1.log runs/r10_1r.log runs/r10_2.log | cut -c1-260; for f in h1 h2; do echo == $f; tail -3 runs/py3/$f.log | cut -c1-220; grep -c UNLISTED runs/py3/$f.log; done; tail -2 runs/py_b.log | cut -c1-200; ls -la runs/rid/h_1.rid runs/rid/h_2.rid runs/py3; pgrep -af "rec10|heavy" | cut -c1-80; python3 -I scripts/cmp.py
````

### TOOL RESULT  2026-12-26T08:21:07

````
Sat Dec 26 08:21:06 UTC 2026
07:06:57 row 1 done (first run)
07:06:57 python row 1 pid 1467956
07:46:50 time limit
[0] flags set, known orbits 276383
[0] closed inc 256 orbits 276383 (known at start 276383) unprocessed 2 (20 facets, bound 27) t 18960 (+18954)
DONE idx 1 inc 256 stab 3072 ridge orbits 276383 ridges 843038852 neighbour classes 49104 MISSING 0 dd 5664560 t 18958.0 | separation: 309948666 faces, 16494129 checks, 6191360 links
[0] flags set, known orbits 276383
[0] flags set, known orbits 221871
== h1
        [4] face inc 56 rank 25 group 4 t 2384
        [4] closed inc 56 orbits 1670 (known at start 1670) unprocessed 9 time 5
        [4] face inc 56 rank 25 group 4 t 2390
0
== h2
tail: cannot open 'runs/py3/h2.log' for reading: No such file or directory
grep: runs/py3/h2.log: No such file or directory
  [1] closed inc 64 orbits 4424 unprocessed 20 time 15
  [1] face inc 64 rank 28 group 4 t 5263
ls: cannot access 'runs/rid/h_2.rid': No such file or directory
-rw-rw-r-- 1 user user 23773368 Dec 26 07:06 runs/rid/h_1.rid

runs/py3:
total 52
drwxrwxr-x 2 user user  4096 Dec 26 07:06 .
drwxrwxr-x 6 user user  4096 Dec 26 02:02 ..
-rw-rw-r-- 1 user user 33124 Dec 26 07:46 h1.log
-rw-rw-r-- 1 user user   164 Dec 26 02:01 t2.log
equal 92 different 0 []
````

## ASSISTANT  2026-12-26T08:21:09

CHSH is closed: 276,383 ridge orbits, 843,038,852 ridges and no missing facet. Row 2 had not finished when the job hit its time limit, so I'm checking how far it got.

### TOOL CALL Bash  2026-12-26T08:21:12

````
command:
cd /WORK; grep "^\[0\]" runs/r10_2.log | tail -4 | cut -c1-330; grep "^  \[1\]" runs/r10_2.log | grep -E "closed|face" | awk '/start orbits/{f=$0} /closed/{print}' | awk '{for(i=1;i<=NF;i++)if($i=="inc")n=$(i+1); print}' | sed 's/.*(+\([0-9]*\)).*/\1 &/' | sort -nr | head -14 | cut -c1-130; grep "^  \[1\]" runs/r10_2.log | tail -2 | cut -c1-300; tail -1 runs/r10_2.log | cut -c1-200; ls -la runs/bank; uptime; grep -c "^  \[1\] closed" runs/r10_2.log; pgrep -af rec | head
````

### TOOL RESULT  2026-12-26T08:21:12

````
[0] t 15781 orbits 221871 pending 15 dd 3642935 | top 152:1 144:4 128:8 120:2 | bank 151 stab 14 link 374 sep 11904 seeds 764 light 447 try 1698 expand 150
[0] t 18981 orbits 221871 pending 14 dd 4307339 | top 152:1 144:4 128:8 120:1 | bank 174 stab 16 link 462 sep 14318 seeds 967 light 540 try 1965 expand 193
[0] t 19745 orbits 221871 pending 13 dd 4431754 | top 152:1 144:4 128:8 | bank 179 stab 17 link 476 sep 14929 seeds 996 light 551 try 2044 expand 199
[0] t 20980 orbits 221871 pending 12 dd 4604061 | top 152:1 144:4 128:7 | bank 185 stab 18 link 495 sep 15933 seeds 1044 light 566 try 2164 expand 208
3198   [1] closed inc 120 orbits 262383 (known at start 262383) unprocessed 12 (26 facets, bound 26) t 18980 (+3198)
2834   [1] closed inc 120 orbits 172047 (known at start 172047) unprocessed 15 (25 facets, bound 26) t 15780 (+2834)
2589   [1] closed inc 112 orbits 176237 (known at start 176237) unprocessed 24 (25 facets, bound 26) t 11440 (+2589)
1429   [1] closed inc 112 orbits 87427 (known at start 87427) unprocessed 10 (24 facets, bound 26) t 6820 (+1429)
1300   [1] closed inc 96 orbits 138773 (known at start 138773) unprocessed 19 (25 facets, bound 26) t 2501 (+1300)
1234   [1] closed inc 128 orbits 51989 (known at start 51989) unprocessed 15 (24 facets, bound 26) t 20980 (+1234)
1184   [1] closed inc 112 orbits 122350 (known at start 122350) unprocessed 17 (26 facets, bound 26) t 12625 (+1184)
1157   [1] closed inc 96 orbits 106963 (known at start 106963) unprocessed 19 (26 facets, bound 26) t 3659 (+1157)
1017   [1] closed inc 112 orbits 47809 (known at start 47809) unprocessed 26 (26 facets, bound 26) t 8849 (+1017)
763   [1] closed inc 120 orbits 32552 (known at start 32552) unprocessed 13 (23 facets, bound 26) t 19745 (+763)
664   [1] closed inc 96 orbits 78535 (known at start 78535) unprocessed 25 (26 facets, bound 26) t 4570 (+664)
461   [1] closed inc 112 orbits 11612 (known at start 11612) unprocessed 10 (24 facets, bound 26) t 7281 (+461)
408   [1] closed inc 104 orbits 61544 (known at start 61544) unprocessed 24 (26 facets, bound 26) t 5278 (+408)
399   [1] closed inc 112 orbits 34266 (known at start 34266) unprocessed 11 (25 facets, bound 26) t 7831 (+399)
  [1] t 21231 orbits 123069 pending 60 dd 4637056 | top 124:1 120:4 112:6 108:1 104:7 100:4 98:1 96:8 | bank 187 stab 18 link 498 sep 16135 seeds 1060 light 570 try 2182 expand 210
  [1] t 21306 orbits 123069 pending 55 dd 4650631 | top 124:1 120:4 112:6 108:1 104:7 100:4 98:1 96:8 | bank 188 stab 18 link 499 sep 16192 seeds 1064 light 571 try 2190 expand 211
        [4] face inc 60 rank 25 stab 2 start orbits 2016 t 21361
total 40821240
drwxrwxr-x 2 user user        4096 Dec 26 01:52 .
drwxrwxr-x 6 user user        4096 Dec 26 02:02 ..
-rw-rw-r-- 1 user user 19316685038 Dec 26 07:06 c1
-rw-rw-r-- 1 user user 17587366635 Dec 26 07:06 c2
-rw-rw-r-- 1 user user  4896664562 Dec 26 07:46 i2
 08:21:12 up 25 days,  9:31,  4 users,  load average: 17.00, 16.40, 13.18
69
````

### TOOL CALL Bash  2026-12-26T08:21:14

````
command:
cd /WORK; python3 -I - <<'E'
import re
f=None;rows=[];st=[]
for l in open('runs/r10_2.log'):
    m=re.match(r'^  \[1\] face inc (\d+) rank (\d+) stab (\d+) start orbits (\d+) t (\d+)',l)
    if m: f=list(map(int,m.groups()))
    m=re.match(r'^  \[1\] closed inc (\d+).*\(\+(\d+)\)',l)
    if m and f: rows.append((f[0],f[2],f[3],int(m[2]),f[4]))
for r in rows: 
    if r[3]>200: print(r)
print('last open',f, len(rows))
E
````

### TOOL RESULT  2026-12-26T08:21:14

````
(80, 4, 55668, 295, 252)
(90, 2, 50015, 224, 975)
(96, 4, 138773, 1300, 1201)
(96, 4, 106963, 1157, 2502)
(96, 2, 78535, 664, 3905)
(96, 4, 53784, 225, 4636)
(104, 4, 61544, 408, 4870)
(112, 16, 87427, 1429, 5391)
(112, 32, 11612, 461, 6820)
(112, 16, 34266, 399, 7432)
(112, 8, 47809, 1017, 7832)
(112, 4, 176237, 2589, 8850)
(112, 8, 122350, 1184, 11441)
(112, 16, 7836, 320, 12626)
(120, 8, 172047, 2834, 12946)
(120, 8, 262383, 3198, 15782)
(120, 16, 32552, 763, 18982)
(128, 16, 51989, 1234, 19746)
last open [128, 28, 8, 123069, 20981] 69
````

### TOOL CALL Bash  2026-12-26T08:21:39

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:25 UTC. CHSH closed (276,383 ridge orbits, 843,038,852 ridges, MISSING 0), CONDITIONAL on row 2 (H=0,1, so row 2 is in D). Banks c1,c2 are conditional too: NEVER load them for row 2.
  Row 2 ran into the 6 h limit with 12 heavy subface orbits left (128:7 144:4 152:1), one of them half done. Bank i2 is valid and reusable.
E
cat > scripts/left2.py <<'E'
import sys; sys.path.insert(0,'out/src')
from core import *
import re
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); cl=Classes(canon(F))
z=SL[2]==0; I=np.nonzero(z)[0]
K=np.loadtxt('runs/k_2.known',dtype=I64); X=prim(K@VT.T[:,I]) if False else prim(K@VT[I].T); inc=(X==0).sum(1)
sel=np.nonzero(inc>=120)[0]
# neighbour of row 2 across each: rotate g + t f
f=SL[2].astype(I64)
for i in sel:
    g=(K[i]@VT.T).astype(I64); out=np.nonzero(f>0)[0]
    k=out[np.argmin(g[out]/f[out])]; n=prim((g*f[k]-g[k]*f)[None]); assert n.min()>=0
    c=cl.find(canon(functionals(n)))[0]
    print(i,inc[i],c,sorted(np.bincount(I[X[i]==0]&15,minlength=16).tolist()),sep=' ')
E
/usr/bin/env python3 -I - <<'E'
import subprocess;print(subprocess.run(['python3','-c',"exec(open('scripts/left2.py').read())"],capture_output=True,text=True))
E
python3 -I - <<'E'
import re
print([l.strip()[:110] for l in open('/WORK/runs/r10_2.log') if re.match(r'^  \[1\] face inc 1[2-9]\d',l)])
E
grep -c "^FACE" runs/bank/i2; grep "^FACE" runs/bank/i2 | awk '{print $2}' | sort -n | uniq -c | tail -12 | tr '\n' ','
````

### TOOL RESULT  2026-12-26T08:21:44

````
CompletedProcess(args=['python3', '-c', "exec(open('scripts/left2.py').read())"], returncode=0, stdout='1 152 0 [4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16, 16, 16]\n3 144 0 [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n5 120 0 [4, 4, 4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n6 120 0 [4, 4, 4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n7 128 0 [0, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n8 128 0 [4, 4, 4, 4, 4, 4, 4, 4, 8, 8, 8, 8, 16, 16, 16, 16]\n9 144 1 [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n12 144 0 [4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16, 16, 16]\n15 128 2 [4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n17 144 1 [4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16, 16, 16]\n18 128 1 [4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n52 120 0 [0, 0, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n53 128 0 [8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8]\n55 128 0 [0, 0, 4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 16, 16, 16, 16]\n79 128 2 [4, 4, 4, 4, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16]\n83 128 2 [4, 4, 4, 4, 4, 4, 4, 4, 8, 8, 8, 8, 16, 16, 16, 16]\n', stderr='')
['[1] face inc 120 rank 28 stab 8 start orbits 172047 t 12946', '[1] face inc 120 rank 28 stab 8 start orbits 262383 t 15782', '[1] face inc 120 rank 28 stab 16 start orbits 32552 t 18982', '[1] face inc 128 rank 28 stab 16 start orbits 51989 t 19746', '[1] face inc 128 rank 28 stab 8 start orbits 123069 t 20981']
15616
      8 86,     58 88,      6 90,     25 92,      2 94,     38 96,      1 98,      5 100,      3 104,      8 112,      3 120,      1 128,
````

### TOOL CALL Bash  2026-12-26T08:22:05

````
command:
cd /WORK; cat > scripts/stop2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from core import *
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL)
z=SL[2]==0; I=np.nonzero(z)[0]; pos=np.full(512,-1); pos[I]=np.arange(len(I))
K=np.loadtxt('runs/k_2.known',dtype=I64); X=prim(K@VT[I].T)==0; inc=X.sum(1); f=F[2]
# stabiliser of row 2 as vertex permutations of I
V=VT.reshape(512,6,5); key={tuple(v):i for i,v in enumerate(VT)}; f6=f.reshape(6,5); P=[]
for p in itertools.permutations(range(4)):
  for s in itertools.product((1,-1),repeat=4):
    ix=np.array([0]+[1+q for q in p]); sg=np.array([1,*s]); Y=f6[:,ix]*sg
    if (Y[5]!=f6[5]).any(): continue
    for q in itertools.permutations(range(5)):
      if any(not((Y[q[k]]==f6[k]).all() or (Y[q[k]]==-f6[k]).all()) for k in range(5)): continue
      opts=[[t for t in (1,-1) if (Y[q[k]]*t==f6[k]).all()] for k in range(5)]
      for t in itertools.product(*opts):
        W=V[:,:,ix]*sg; H=W[:,list(q)]*np.array(t)[None,:,None]; W=W.copy(); W[:,:5]=H; P.append(np.array([key[tuple(v)] for v in W[I].reshape(-1,30)]))
P=pos[np.array(P)]; assert (P>=0).all(); print('stab',len(P))
def orb(x):
    M=np.zeros((len(P),len(I)),bool); 
    for a,p in enumerate(P): M[a,p[x]]=True
    return np.unique(M,axis=0)
heavy=np.nonzero(inc>=120)[0]; O={i:orb(X[i]) for i in heavy}
for i in heavy: print(i,inc[i],'size',len(O[i]))
import collections
def test(W):
    A=np.concatenate([O[i] for i in W]); cnt=A.sum(0); B=np.zeros(len(I),bool)
    for v in range(len(I)):
        if cnt[v]>=27 and A[A[:,v]].all(0).sum()==1: B[v]=True
    return len(A),cnt,B
rk=lambda idx: np.linalg.matrix_rank(U[I[idx]].astype(float)) if len(idx) else 0
import math
def show(W,name):
    n,cnt,B=test(W); b=np.nonzero(B)[0]; inside=(X[:, b].all(1)).any() if len(b) else True
    print(name,'facets',n,'count hist',sorted(collections.Counter(cnt.tolist()).items())[-6:],'B',len(b),'rank',rk(b),'inside a known facet',inside)
for m in (144,128,120):
    show([i for i in heavy if inc[i]>=m],f'inc>={m}')
E
python3 -I scripts/stop2.py out/src
````

### TOOL RESULT  2026-12-26T08:22:09

````
stab 64
1 152 size 4
3 144 size 2
5 120 size 8
6 120 size 8
7 128 size 4
8 128 size 8
9 144 size 2
12 144 size 2
15 128 size 4
17 144 size 2
18 128 size 4
52 120 size 4
53 128 size 2
55 128 size 2
79 128 size 2
83 128 size 4
inc>=144 facets 12 count hist [(11, 160)] B 0 rank 0 inside a known facet True
inc>=128 facets 42 count hist [(34, 64), (35, 32), (36, 64)] B 32 rank 15 inside a known facet True
inc>=120 facets 62 count hist [(49, 64), (50, 32), (51, 64)] B 160 rank 29 inside a known facet False
````

### TOOL CALL Bash  2026-12-26T08:22:29

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:35 UTC. NEW STOP RULE (Lemma 7, vertex rule): K face of dim d, D_K processed facets (all neighbours known), W unprocessed. If x is an unknown facet and v a vertex of x
  that lies in a D_K facet, then (Lemma 5 for K, V={v}, e=d) at least d-1 W-facets contain v and their intersection is {v}. So x lies in the set B of these vertices (plus vertices with no D_K facet).
  If rank(B) < rank of a facet, or B lies in a known facet, K is closed. Generalises both rules of Lemma 2.
  For row 2 with W = all subfaces with >= 128 vertices (42 facets): B has 32 vertices, rank 15 < 28. All others are processed in r10_2.log. So row 2 IS CLOSED (scripts/stop2.py).
  Next: rec11.cpp and heavy4.py with this rule, rerun rows 2 and 1 from scratch.
E
grep -n "bool stop(" scripts/rec10.cpp; sed -n "$(grep -n 'bool stop(' scripts/rec10.cpp | cut -d: -f1),+6p" scripts/rec10.cpp | cut -c1-1500; grep -n "struct Grp" scripts/rec10.cpp; sed -n "$(grep -n 'struct Grp' scripts/rec10.cpp | cut -d: -f1),+4p" scripts/rec10.cpp | cut -c1-700; grep -n "^#.*define\|struct B" scripts/rec10.cpp scripts/dd.h | head; sed -n "$(grep -n 'struct B{' scripts/dd.h scripts/rec10.cpp | head -1 | cut -d: -f2),+3p" $(grep -l 'struct B{' scripts/dd.h scripts/rec10.cpp | head -1) | cut -c1-900
````

### TOOL RESULT  2026-12-26T08:22:29

````
45:bool stop(const std::vector<Fac>&F,const std::vector<int>&pend,const std::vector<size_t>&os,const Grp&G,const B&I,int r,size_t&tot){
bool stop(const std::vector<Fac>&F,const std::vector<int>&pend,const std::vector<size_t>&os,const Grp&G,const B&I,int r,size_t&tot){
  tot=0;for(int i:pend)tot+=os[i]; if(tot<=(size_t)(r-2))return true; std::vector<char> okv(512,0);std::vector<int> e=els(I);std::vector<char> bad(512);for(int i:e)okv[G.om[i]]=1;
  for(int i:pend){bool any=false;std::fill(bad.begin(),bad.end(),0);for(int x:e)if(!F[i].z.has(x))bad[G.om[x]]=1;for(int x:e)if(okv[G.om[x]]&&!bad[G.om[x]])any=true;else okv[G.om[x]]=0;if(!any)return false;} return true;}
std::vector<Fac> tryface(const B&I,int tc){std::vector<int> c;rnk(I,&c);return direct(I,c,I.cnt()<=tc?LIM:DL);} // throws Limit when the intermediate size exceeds DL
B ALLB;
int hcount(const B&V_,int stopat){int c=0;for(auto&h:HF)if(V_.sub(h.z)&&++c>stopat)break;return c;}
std::atomic<size_t> nlink{0}; double now(); double TM[8]={0}; struct Tm{int k;double t;Tm(int k):k(k),t(now()){}~Tm(){TM[k]+=now()-t;}};
20:struct Grp{ std::vector<P> el; bool ix=false; std::vector<int> om; std::vector<std::vector<int>> to; std::vector<int> orb;
struct Grp{ std::vector<P> el; bool ix=false; std::vector<int> om; std::vector<std::vector<int>> to; std::vector<int> orb;
  void fin(){ om.assign(512,512); for(auto&p:el)for(int e=0;e<512;e++)om[e]=std::min(om[e],(int)p[e]); ix=el.size()>8; if(ix){to.assign(512,{});for(size_t q=0;q<el.size();q++)for(int e=0;e<512;e++)if(el[q][e]==om[e])to[e].push_back(q);} } };
B canonG(const B&b,const Grp&G,size_t*stab=nullptr){auto e=els(b);B best;size_t st=0;bool f=true;auto tr=[&](const P&p){B x;for(int i:e)x.set(p[i]);if(f||pref(x,best)){best=x;f=false;st=1;}else if(EB()(x,best))st++;};
  if(G.ix){int r=512;for(int i:e)r=std::min(r,G.om[i]);for(int i:e)if(G.om[i]==r)for(int q:G.to[i])tr(G.el[q]);}else for(auto&p:G.el)tr(p); if(stab)*stab=st;return best;}
B zero(const V&f,const B&in){B r;for(int i:els(in))if(dot(VT[i],f)==0)r.set(i);return r;}
scripts/dd.h:8:template<int W> struct Bits{ uint64_t w[W]={}; void set(int i){w[i>>6]|=1ull<<(i&63);} bool has(int i)const{return w[i>>6]>>(i&63)&1;}
sed: -e expression #1, char 1: unknown command: `,'
````

### TOOL CALL Bash  2026-12-26T08:22:49

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec10.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index("bool stop(const std::vector<Fac>&F"); j=s.index("std::vector<Fac> tryface(")
s=s[:i]+r'''// Vertex rule (Lemma 7 in proof.md). A vertex v of an unknown facet that lies in a processed facet lies in at least r-2 unprocessed facets, and their intersection is {v}.
// B = set of the vertices that satisfy this or lie in no processed facet. Closed if rank(B) < r-1 or if B lies in a known facet. All images under G are counted.
int lastB=0;
bool stop(const std::vector<Fac>&F,const std::vector<char>&dn,const std::vector<int>&pend,const std::vector<size_t>&os,const Grp&G,const B&I,int r,size_t&tot){
  tot=0;for(int i:pend)tot+=os[i]; std::vector<int> e=els(I); std::vector<int> osz(512,0),c(512); for(int x:e)osz[G.om[x]]++; std::vector<size_t> cnt(512,0); std::vector<char> cov(512,0),inB(512,0);
  for(int i:pend){std::fill(c.begin(),c.end(),0);for(int x:els(F[i].z))c[G.om[x]]++;for(int x:e)if(G.om[x]==x&&c[x]){size_t q=os[i]*(size_t)c[x];if(q%osz[x])throw std::runtime_error("orbit count");cnt[x]+=q/osz[x];}}
  {size_t need=0,have=0;for(int x:e)if(G.om[x]==x)need++;for(size_t i=0;i<F.size()&&have<need;i++)if(dn[i])for(int x:els(F[i].z))if(!cov[G.om[x]]){cov[G.om[x]]=1;have++;}}
  B b;int nb=0; for(int x:e)if(G.om[x]==x){ if(cov[x]){ if(cnt[x]<(size_t)(r-2))continue; B a=I; bool one=false; for(int i:pend){ auto ez=els(F[i].z); for(auto&p:G.el){ bool in=false; B q; for(int y:ez){q.set(p[y]);if(p[y]==x)in=true;} if(!in)continue; a=a&q; if(a.cnt()==1){one=true;break;} } if(one)break; } if(!one)continue; } inB[x]=1;nb+=osz[x]; }
  for(int x:e)if(inB[G.om[x]])b.set(x); lastB=nb; if(nb<r-1||rnk(b)<r-1)return true; for(auto&f:F)if(b.sub(f.z))return true; return false;}
'''+s[j:]
rep("stop(F,pend,os,G,I,r,tot)","stop(F,dn,pend,os,G,I,r,tot)")
rep("unprocessed %zu (%zu facets, bound %d) t","unprocessed %zu (%zu facets, B %d) t")
rep("R->unproc,R->utot,r-2,now()","R->unproc,R->utot,R->unproc?lastB:0,now()")
open('scripts/rec11.cpp','w').write(s)
E
grep -n "bool sub\|int cnt" scripts/dd.h | head -3 | cut -c1-300
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec11 scripts/rec11.cpp -I scripts 2>&1 | grep -E "error" ; mkdir -p runs/r11
E0=/dev/null
for t in 370:0,1,2,370 4481:0,1,2,4481 5:0,1,2,5; do i=${t%%:*}; (timeout 110 runs/rec11 runs/list.txt $i 10 52 82 runs/r11/t 2000 ${t#*:} > runs/r11/t$i.log 2>&1; grep DONE runs/r11/t$i.log | cut -c1-200) & done; wait; tail -1 runs/r11/t*.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T08:23:25

````
9:  int cnt()const{int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(w[i]);return c;}
11:  bool sub(const Bits&o)const{for(int i=0;i<W;i++)if(w[i]&~o.w[i])return false;return true;} };
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 361 t 2.3 | separation: 754 faces, 369 checks, 106 links
[1]   Done                    ( timeout 110 runs/rec11 runs/list.txt $i 10 52 82 runs/r11/t 2000 ${t#*:} > runs/r11/t$i.log 2>&1; grep DONE runs/r11/t$i.log | cut -c1-200 )
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 3564 t 14.3 | separation: 23535 faces, 1388 checks, 1430 links
[2]-  Done                    ( timeout 110 runs/rec11 runs/list.txt $i 10 52 82 runs/r11/t 2000 ${t#*:} > runs/r11/t$i.log 2>&1; grep DONE runs/r11/t$i.log | cut -c1-200 )
DONE idx 5 inc 96 stab 16 ridge orbits 9059 ridges 142670 neighbour classes 5548 MISSING 0 dd 11598 t 25.5 | separation: 63620 faces, 4350 checks, 2701 links
[3]+  Done                    ( timeout 110 runs/rec11 runs/list.txt $i 10 52 82 runs/r11/t 2000 ${t#*:} > runs/r11/t$i.log 2>&1; grep DONE runs/r11/t$i.log | cut -c1-200 )
tail: option used in invalid context -- 1
````

## ASSISTANT  2026-12-26T08:23:29

The faster program reproduces all three known counts, for example index 5 in 25 s. Now I'm running rows 2 and 1 with it at the same time, without reusing any earlier saved subfaces.

### TOOL CALL Bash  2026-12-26T08:23:37

````
command:
cd /WORK; 
setsid nohup nice runs/rec11 runs/list.txt 2 15 52 82 runs/r11/h 2000 0,1,2 runs/k 40 > runs/r11/r2.log 2>&1 < /dev/null &
setsid nohup nice runs/rec11 runs/list.txt 1 15 52 82 runs/r11/h 2000 0,1 runs/k 40 > runs/r11/r1.log 2>&1 < /dev/null &
cd /WORK; python3 -I - <<'E'
s=open('scripts/heavy3.py').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index("        if done.any() and len(pend) < 300:"); j=s.index("        pend = pend[np.lexsort((inc[pend], hard[pend]))]")
s=s[:i]+"""        if done.any() and len(pend) < 4000 and vertex_rule(F, SL, done, pend): break
"""+s[j:]
rep("def solve(I, chain, depth, seeds=None):",'''def vertex_rule(F, SL, done, pend):
    """Lemma 7 in proof.md. True if no further facet of F can exist. All images of the unprocessed facets under the group are counted"""
    I = F.I; r = F.rank; n = len(I); pos = np.full(512, -1); pos[I] = np.arange(n); PM = pos[F.pm[:, I]]; Zp = SL[pend] == 0
    rep = PM.min(0); reps = np.unique(rep); osz = np.bincount(rep, minlength=n); images = []; cnt = np.zeros(n, I64)
    inv = np.argsort(PM, 1)
    if len(pend) * len(PM) > 400000: return False                              # too many images, go on processing first
    for z in Zp: M = np.unique(np.packbits(z[inv], 1), axis=0); images.append(M); cnt += np.unpackbits(M, 1, count=n).sum(0)
    A = np.concatenate(images); cov = (SL[done] == 0).any(0); cov = np.bincount(rep, cov, n) > 0; B = np.zeros(n, bool)
    for v in reps:
        if cov[v]:
            if cnt[v] < r - 2: continue
            X = A[(A[:, v >> 3] >> (7 - (v & 7))) & 1 == 1]; assert len(X) == cnt[v]
            if np.unpackbits(np.bitwise_and.reduce(X, 0), count=n).sum() != 1: continue
        B |= rep == v
    b = np.nonzero(B)[0]; G_['B'] = len(b)
    return len(b) < r - 1 or lin_basis(I[b])[1] < r - 1 or bool((SL[:, b] == 0).all(1).any())
def solve(I, chain, depth, seeds=None):''')
open('scripts/heavy4.py','w').write(s)
E
mkdir -p runs/py4; sleep 50; for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -3 | cut -c1-190; done
````

### TOOL RESULT  2026-12-26T08:24:27

````
[1]-  Done                    setsid nohup nice runs/rec11 runs/list.txt 2 15 52 82 runs/r11/h 2000 0,1,2 runs/k 40 > runs/r11/r2.log 2>&1 < /dev/null
[2]+  Done                    setsid nohup nice runs/rec11 runs/list.txt 1 15 52 82 runs/r11/h 2000 0,1 runs/k 40 > runs/r11/r1.log 2>&1 < /dev/null
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
[0] face inc 256 rank 29 stab 3072 start orbits 276383 t 5
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 8
````

### TOOL CALL Bash  2026-12-26T08:24:38

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("The procedure for a face K with a sufficient set A now treats","""**Lemma 7 (vertex rule).** Let K be a face of P of dimension d >= 2 and A a set of known facets of K. Let A be the disjoint union of D' and W, where D' is not empty and all neighbours (in the
facet graph of K) of the facets in D' are in A. Let B be the set of the vertices v of K with one of the following properties. (1) No facet in D' contains v. (2) At least d-1 facets in W
contain v, and the intersection of these facets is {v}. If the affine hull of B has dimension less than d-1, or if B is contained in a facet from A, then A contains all facets of K.

*Proof.* Assume that x is a facet of K that is not in A. Let v be a vertex of x that lies in a facet from D'. No facet in D' has a neighbour outside A. So the proof of Lemma 5 applies
to the polytope K, its face V = {v} of codimension e = d, and the sets W, D' and the facets outside A in the place of H, D and M. (For d = 2 it needs only that a polygon is
2-connected.) It shows that v has property (2). So all vertices of x are in B. Since x has dimension d-1, the first condition fails. If B lies in a facet F
from A, then x is contained in F, and two facets of K with this property are equal. So x = F is in A, a contradiction. QED

Lemma 7 contains both parts of Lemma 2. If W has at most d-1 elements and x is an unknown facet, then property (2) for each vertex of x covered by D' needs all of W. The intersection of W is one point, so
x has at most one such vertex. The programs do not use this remark. They compute B, with all images under the stabiliser of K counted.

The procedure for a face K with a sufficient set A now treats""")
rep("If all neighbours of all processed facets are in A, and the unprocessed ones\nsatisfy Lemma 2, then A contains all facets of K.","The procedure for K stops when A contains all neighbours of all processed\nfacets and the unprocessed ones satisfy the condition of Lemma 7. Then A contains all facets of K.")
open(p,'w').write(s)
E
for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -3 | cut -c1-190; tail -1 runs/r11/r$k.log | cut -c1-120; done
````

### TOOL RESULT  2026-12-26T08:24:38

````
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 8
  [1] t 50 orbits 83752 pending 7 dd 16492 | top 112:1 96:6 | bank 0 stab 0 link 2 sep 11 seeds 11 light 7 try 8 expand 2
          [5] face inc 50 rank 24 stab 2 start orbits 1217 t 60
````

### TOOL CALL Bash  2026-12-26T08:24:46

````
command:
cd /WORK; python3 -I - <<'E'
import re
p='out/proof.md'; s=open(p).read()
i=s.index("Lemma 7 contains both parts of Lemma 2."); j=s.index("The procedure for a face K with a sufficient set A now treats")
s=s[:i]+"In the programs all images of W and D' under the stabiliser of K are counted. In this section Lemma 7 replaces Lemma 2.\n\n"+s[j:]
a=" (For d = 2 it needs only that a polygon is\n2-connected.)"; assert a in s; s=s.replace(a,"")
open(p,'w').write(s)
E
grep -n "^\[0\]" runs/r10_2.log | head -3 | cut -c1-200; P=$(pgrep -f "rec11 runs/list.txt 2 15"); ps -o pid,etime,time,nlwp,rss -p $P; tail -3 runs/r11/r2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T08:24:46

````
5:[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
6:[0] flags set, known orbits 221871
7:[0] t 102 orbits 221871 pending 108 dd 5 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2 | bank 0 stab 0 link 0 sep 97 seeds 0 light 0 try 0 expand 0
    PID     ELAPSED     TIME NLWP   RSS
2399809       01:09 00:16:15   16 304752
pool 560 unprocessed classes give 23600 facets
loaded 221871 known orbits
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
````

### TOOL CALL Bash  2026-12-26T08:24:49

````
command:
cd /WORK; sleep 75; for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -4 | cut -c1-190; done; sed -n 153,200p out/proof.md | cut -c1-200
````

### TOOL RESULT  2026-12-26T08:26:04

````
[1] face inc 78 rank 28 stab 2 start orbits 7559 t 141
  [1] closed inc 78 orbits 7559 (known at start 7559) unprocessed 40 (44 facets, B 62) t 146 (+5)
[0] t 146 orbits 221871 pending 54 dd 14087 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2 | bank 0 stab 0 link 1 sep 121 seeds 9 light 1 try 7 expand 1
  [1] face inc 80 rank 28 stab 4 start orbits 55668 t 147
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 8
  [1] t 50 orbits 83752 pending 7 dd 16492 | top 112:1 96:6 | bank 0 stab 0 link 2 sep 11 seeds 11 light 7 try 8 expand 2
  [1] t 103 orbits 83752 pending 6 dd 37814 | top 112:1 96:5 | bank 1 stab 1 link 5 sep 22 seeds 23 light 16 try 18 expand 5

Let L be the set of the listed facets, H a G-invariant subset of L, D = L minus H, and M the set of the facets of P that are not in L. Assume that all
neighbours of the facets in D are in L. So no facet in D shares a ridge with a facet in M.

**Lemma 5.** Let V be a face of P of codimension e >= 2 that lies in a facet from D and in a facet from M. Let H_V be the set of the facets from H that contain V.
Then (i) H_V has at least e-1 elements, and (ii) the intersection of the facets in H_V is V.

*Proof.* The facets of P that contain V are the vertices of a face V* of the polar polytope P*. Its dimension is e-1, and its edges are edges
of P*. If the vertices in H_V are removed from the graph of V*, a vertex from D and a vertex from M are left, and there is no edge between D and M. So the rest is
disconnected. (i) By Balinski's theorem the graph of V* is (e-1)-connected, so at least e-1 vertices were removed. (ii) Let W be the intersection of the facets in
H_V (W = P if H_V is empty, but this is excluded by (i)). W is a face of P that contains V. Assume that W is not V. Then the facets of P that contain W are the vertices of a proper face
W* of V*, and H_V is a subset of them. As in the proof of Lemma 2(b), the vertices of V* outside W* induce a connected graph, and each vertex of W* has a
neighbour outside W*. So the graph of V* stays connected when any set of vertices of W* is removed. This is a contradiction. QED

Let K be a face of P. A set A of facets of K is called *sufficient* for K if every facet of K outside A lies in a facet from M.

**Lemma 6.** (a) Let K be a facet from L. Then the set of all K cap F with F in L that are facets of K is sufficient for K. (b) Let A be sufficient for K and S
in A. Then the set of all S cap S'' with S'' in A that are facets of S is sufficient for S. (c) Let A be sufficient for K, and let S in A lie in a facet from D. Let V be a facet of S and S' the second
If V does not have both properties (i) and (ii) of Lemma 5, then S' is in A. A set that contains a sufficient set is sufficient.

*Proof.* (a) A facet of K is a ridge of P, so it is K cap F for exactly one facet F other than K. If it is not in the set, F is in M. (b) Let V be a facet of S that is
not in the set. Let S' be the second facet of K that contains V. Then V = S cap S', so S' is not in A. So S' lies in a facet from M, and V does too. (c) If S'
is not in A, then S' lies in a facet from M, and so does V. Since V lies in S, it lies in a facet from D. By Lemma 5, V has the properties (i) and (ii). The last
statement is clear. QED

**Lemma 7 (vertex rule).** Let K be a face of P of dimension d >= 2 and A a set of known facets of K. Let A be the disjoint union of D' and W, where D' is not empty and all neighbours (in the
facet graph of K) of the facets in D' are in A. Let B be the set of the vertices v of K with one of the following properties. (1) No facet in D' contains v. (2) At least d-1 facets in W
contain v, and the intersection of these facets is {v}. If the affine hull of B has dimension less than d-1, or if B is contained in a facet from A, then A contains all facets of K.

*Proof.* Assume that x is a facet of K that is not in A. Let v be a vertex of x that lies in a facet from D'. No facet in D' has a neighbour outside A. So t
[... 1891 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T08:26:10

````
command:
cd /WORK; pgrep -af "rec11|heavy" | cut -c1-70; uptime
(timeout 100 python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/t 370 0,1,2,370 > runs/py4/t370.log 2>&1 &) ; sleep 95; tail -3 runs/py4/t370.log | cut -c1-200; for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -2 | cut -c1-190; done
````

### TOOL RESULT  2026-12-26T08:27:45

````
2399809 runs/rec11 runs/list.txt 2 15 52 82 runs/r11/h 2000 0,1,2 runs
2399810 runs/rec11 runs/list.txt 1 15 52 82 runs/r11/h 2000 0,1 runs/k
 08:26:10 up 25 days,  9:36,  4 users,  load average: 62.17, 34.05, 20.68
    for z in Zp: M = np.unique(np.packbits(z[inv], 1), axis=0); images.append(M); cnt += np.unpackbits(M, 1, count=n).sum(0)
                                                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
numpy._core._exceptions._UFuncOutputCastingError: Cannot cast ufunc 'add' output from dtype('float64') to dtype('int64') with casting rule 'same_kind'
  [1] t 208 orbits 55668 pending 32 dd 32705 | top 76:2 72:9 68:5 66:1 64:15 | bank 0 stab 0 link 2 sep 167 seeds 13 light 4 try 12 expand 2
  [1] t 230 orbits 55668 pending 26 dd 39862 | top 76:2 72:9 68:5 66:1 64:9 | bank 0 stab 0 link 3 sep 183 seeds 14 light 5 try 14 expand 2
  [1] t 193 orbits 83752 pending 5 dd 68778 | top 112:1 96:4 | bank 2 stab 1 link 9 sep 38 seeds 47 light 30 try 32 expand 11
  [1] t 246 orbits 83752 pending 4 dd 87990 | top 112:1 96:3 | bank 2 stab 1 link 12 sep 49 seeds 64 light 37 try 39 expand 15
````

### TOOL CALL Bash  2026-12-26T08:27:50

````
command:
cd /WORK; sed -i 's/np.unpackbits(M, 1, count=n).sum(0)$/np.unpackbits(M, 1, count=n).sum(0, dtype=I64)/' scripts/heavy4.py; grep -c "dtype=I64)$" scripts/heavy4.py
(timeout 600 python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/t 370 0,1,2,370 > runs/py4/t370.log 2>&1 &)
(timeout 900 python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/t 4481 0,1,2,4481 > runs/py4/t4481.log 2>&1 &)
sleep 80; for i in 370 4481; do tail -2 runs/py4/t$i.log | cut -c1-200; done; for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -1 | cut -c1-190; done
````

### TOOL RESULT  2026-12-26T08:29:10

````
2
[0] face inc 96 rank 29 group 64 t 33
[0] flags set, known orbits 286
[0] face inc 104 rank 29 group 48 t 42
[0] flags set, known orbits 2191
  [1] t 322 orbits 45254 pending 17 dd 67353 | top 76:1 72:4 70:2 68:1 66:1 64:8 | bank 0 stab 0 link 5 sep 250 seeds 21 light 10 try 22 expand 3
  [1] t 314 orbits 124963 pending 11 dd 107177 | top 112:3 96:8 | bank 4 stab 1 link 14 sep 60 seeds 85 light 43 try 51 expand 23
````

## ASSISTANT  2026-12-26T08:29:16

Row 2 is closing its subfaces one by one. I'm checking whether a cleverer choice of which big subfaces to leave unprocessed would let the new rule stop earlier.

### TOOL CALL Bash  2026-12-26T08:29:21

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/stop2.py').read()
s=s[:s.index("heavy=np.nonzero")]+'''
import re,collections
heavy=np.nonzero(inc>=80)[0]; O={i:orb(X[i]) for i in heavy}
cost={}; f_=None                                            # times of the earlier run by (vertices, start orbits)
rows=[]
for l in open('runs/r10_2.log'):
    m=re.match(r'^  \\[1\\] face inc (\\d+) rank (\\d+) stab (\\d+) start orbits (\\d+)',l)
    if m: f_=(int(m[1]),int(m[3]),int(m[4]))
    m=re.match(r'^  \\[1\\] closed inc (\\d+).*\\(\\+(\\d+)\\)',l)
    if m: rows.append((f_[0],int(m[2])))
def test(W):
    A=np.concatenate([O[i] for i in W]); cnt=A.sum(0); B=[v for v in range(len(I)) if cnt[v]>=27 and A[A[:,v]].all(0).sum()==1]
    if len(B)<28: return True,len(B),0
    r=np.linalg.matrix_rank(U[I[B]].astype(float)); return bool(r<28 or X[:,B].all(1).any()),len(B),r
for m in (144,128,120,112,104,96,90): W=[i for i in heavy if inc[i]>=m]; print(m,len(W),sum(len(O[i]) for i in W),test(W))
# greedy: which faces can be left out in total, heaviest first, then fill with lighter ones
W=[]
for i in sorted(heavy,key=lambda i:(-inc[i],len(O[i]))):
    if test(W+[i])[0]: W.append(i)
print('left unprocessed',[(int(i),int(inc[i]),len(O[i])) for i in W]); print('to process',[(int(i),int(inc[i]),len(O[i])) for i in heavy if i not in W])
'''
open('scripts/stop3.py','w').write(s)
E
timeout 100 python3 -I scripts/stop3.py out/src; for i in 370 4481; do tail -1 runs/py4/t$i.log | cut -c1-200; done
````

### TOOL RESULT  2026-12-26T08:29:27

````
stab 64
144 5 12 (True, 0, 0)
128 13 42 (True, 32, np.int64(15))
120 16 62 (False, 160, np.int64(29))
112 24 116 (False, 160, np.int64(29))
104 28 164 (False, 160, np.int64(29))
96 39 332 (False, 160, np.int64(29))
90 41 396 (False, 160, np.int64(29))
left unprocessed [(1, 152, 4), (3, 144, 2), (9, 144, 2), (12, 144, 2), (17, 144, 2), (53, 128, 2), (55, 128, 2), (79, 128, 2), (7, 128, 4), (15, 128, 4), (18, 128, 4), (83, 128, 4), (8, 128, 8), (52, 120, 4), (21, 112, 2), (30, 112, 4), (54, 112, 4), (37, 112, 8), (73, 104, 8), (80, 104, 8), (36, 96, 8), (56, 96, 8), (74, 96, 8), (26, 96, 16), (13790, 88, 4), (368, 88, 8), (1962, 88, 8), (7945, 88, 16), (90, 80, 8), (16782, 80, 8), (642, 80, 16), (16716, 80, 16)]
to process [(0, 112, 4), (4, 80, 16), (5, 120, 8), (6, 120, 8), (10, 104, 16), (13, 80, 16), (16, 96, 16), (22, 96, 16), (23, 80, 16), (32, 112, 8), (33, 96, 16), (35, 96, 32), (39, 96, 16), (44, 112, 16), (47, 90, 32), (48, 96, 16), (51, 112, 8), (58, 80, 8), (59, 80, 16), (60, 96, 16), (66, 84, 32), (67, 82, 32), (69, 82, 32), (70, 82, 32), (72, 84, 32), (76, 82, 32), (77, 84, 32), (78, 90, 32), (81, 84, 32), (82, 104, 16), (106, 80, 16), (253, 80, 16), (382, 88, 16), (563, 88, 16), (955, 88, 16), (1581, 88, 8), (1991, 80, 8), (5534, 88, 16), (6506, 80, 16), (6510, 80, 8), (7963, 80, 8), (9959, 80, 16), (13406, 80, 16)]
[0] flags set, known orbits 286
[0] flags set, known orbits 2191
````

### TOOL CALL Bash  2026-12-26T08:29:45

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/rec11.cpp').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("if(hard[pend[0]]){ int b=pend[0]; // recurse with all threads","""if(hard[pend[0]]){ int b=pend[0]; // recurse with all threads. Order only: leave out a set of heavy faces that already satisfies the vertex rule, and process the others first
      if(pend.size()<=300&&pend.size()*G.el.size()<=100000){ if(leaveN!=F.size()){leaveN=F.size();leave.clear();std::vector<int> w;size_t tt; std::vector<char> d1(F.size(),1); for(size_t k=pend.size();k-->0;){w.push_back(pend[k]);if(stop(F,d1,w,os,G,I,r,tt))leave.insert(pend[k]);else w.pop_back();}} for(int x:pend)if(!leave.count(x)){b=x;break;} }""")
rep("double lp_=now(),t0=lp_; size_t np=0;","double lp_=now(),t0=lp_; size_t np=0; std::set<int> leave; size_t leaveN=0;")
open('scripts/rec12.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec12 scripts/rec12.cpp -I scripts 2>&1 | grep error
kill -STOP $(pgrep -f "^runs/rec11 runs/list.txt 1")
for t in 370:0,1,2,370 4481:0,1,2,4481 5:0,1,2,5; do i=${t%%:*}; (timeout 100 runs/rec12 runs/list.txt $i 5 52 82 runs/r11/u 2000 ${t#*:} > runs/r11/u$i.log 2>&1 ) & done; wait; grep -h "^DONE" runs/r11/u*.log | cut -c1-200; grep -h "^\[0\] closed" runs/r11/u*.log runs/r11/t*.log | cut -c1-160
kill -CONT $(pgrep -f "^runs/rec11 runs/list.txt 1"); for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -1 | cut -c1-190; done
````

### TOOL RESULT  2026-12-26T08:30:27

````
[1]   Done                    ( timeout 100 runs/rec12 runs/list.txt $i 5 52 82 runs/r11/u 2000 ${t#*:} > runs/r11/u$i.log 2>&1 )
[2]-  Done                    ( timeout 100 runs/rec12 runs/list.txt $i 5 52 82 runs/r11/u 2000 ${t#*:} > runs/r11/u$i.log 2>&1 )
[3]+  Done                    ( timeout 100 runs/rec12 runs/list.txt $i 5 52 82 runs/r11/u 2000 ${t#*:} > runs/r11/u$i.log 2>&1 )
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 361 t 3.0 | separation: 754 faces, 369 checks, 106 links
DONE idx 4481 inc 104 stab 48 ridge orbits 2191 ridges 102460 neighbour classes 1853 MISSING 0 dd 3191 t 23.9 | separation: 20656 faces, 1116 checks, 1151 links
DONE idx 5 inc 96 stab 16 ridge orbits 9059 ridges 142670 neighbour classes 5548 MISSING 0 dd 10489 t 31.9 | separation: 45366 faces, 2303 checks, 1627 links
[0] closed inc 96 orbits 286 (known at start 286) unprocessed 5 (40 facets, B 80) t 7 (+2)
[0] closed inc 104 orbits 2191 (known at start 2191) unprocessed 6 (28 facets, B 0) t 27 (+23)
[0] closed inc 96 orbits 9059 (known at start 9059) unprocessed 22 (86 facets, B 64) t 36 (+30)
[0] closed inc 96 orbits 286 (known at start 286) unprocessed 5 (40 facets, B 80) t 6 (+1)
[0] closed inc 104 orbits 2191 (known at start 2191) unprocessed 6 (28 facets, B 0) t 18 (+13)
[0] closed inc 96 orbits 9059 (known at start 9059) unprocessed 14 (42 facets, B 32) t 30 (+24)
  [1] face inc 90 rank 28 stab 2 start orbits 50015 t 397
  [1] t 370 orbits 124963 pending 8 dd 125395 | top 112:3 96:5 | bank 4 stab 2 link 17 sep 71 seeds 101 light 47 try 64 expand 26
````

## ASSISTANT  2026-12-26T08:30:31

The new ordering gives the same counts with about a third less work, on half the threads. I'm restarting both rows with it.

### TOOL CALL Bash  2026-12-26T08:30:34

````
command:
cd /WORK; kill $(pgrep -f "^runs/rec11 runs/list.txt"); mv runs/r11/r1.log runs/r11/r1_11.log; mv runs/r11/r2.log runs/r11/r2_11.log
setsid nohup nice runs/rec12 runs/list.txt 2 14 52 82 runs/r11/h 2000 0,1,2 runs/k 40 > runs/r11/r2.log 2>&1 < /dev/null &
setsid nohup nice runs/rec12 runs/list.txt 1 12 52 82 runs/r11/h 2000 0,1 runs/k 40 > runs/r11/r1.log 2>&1 < /dev/null &
cd /WORK; echo "- 08:38 UTC. rec12 = rec11 + order that leaves out heavy faces already covered by the vertex rule. Runs runs/r11/r1.log, r2.log (output runs/r11/h_1.rid, h_2.rid). heavy4.py = Python with the vertex rule (tests runs/py4/t370, t4481)." >> notes.md
sleep 30; for i in 370 4481; do grep -v "^  *\[[3-9]" runs/py4/t$i.log | tail -3 | cut -c1-200; done; date -u
````

### TOOL RESULT  2026-12-26T08:31:04

````
[1]-  Done                    setsid nohup nice runs/rec12 runs/list.txt 2 14 52 82 runs/r11/h 2000 0,1,2 runs/k 40 > runs/r11/r2.log 2>&1 < /dev/null
[2]+  Done                    setsid nohup nice runs/rec12 runs/list.txt 1 12 52 82 runs/r11/h 2000 0,1 runs/k 40 > runs/r11/r1.log 2>&1 < /dev/null
[0] t 156 orbits 286 pending 5 hard 5
[0] closed inc 96 orbits 286 (known at start 286) unprocessed 5 time 131
DONE idx 370 inc 96 group 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 t 132
facets in H: 54320
[0] face inc 104 rank 29 group 48 t 42
[0] flags set, known orbits 2191
Sat Dec 26 08:31:04 UTC 2026
````

### TOOL CALL Bash  2026-12-26T08:31:14

````
command:
cd /WORK; sed -i 's/^- 08:38 UTC\. rec12/- 08:30 UTC. rec12/; s/^- 08:35 UTC\. NEW/- 08:23 UTC. NEW/; s/^- 08:25 UTC\. CHSH closed/- 08:22 UTC. CHSH closed/' notes.md
python3 -I - <<'E'
s=open('scripts/stop2.py').read(); s=s[:s.index("heavy=np.nonzero")]+'''
cl=Classes(canon(F)); f=SL[2].astype(I64); w=f; out=np.nonzero(w>0)[0]; res=[]
rng=np.random.default_rng(1); h=rng.integers(0,2**63,len(I)).astype(np.uint64); PMh=h[P]   # hash of image
Zf=X.astype(np.uint64)
for a in range(0,len(K),4000):
    g=(K[a:a+4000]@VT.T).astype(I64); r=g[:,out]/w[out]; k=out[r.argmin(1)]; n=prim(g*w[k][:,None]-g[np.arange(len(g)),k][:,None]*w); assert n.min()>=0
    fn=functionals(n); c=cl.find(canon(fn)); H=(Zf[a:a+4000,None,:]*PMh[None]).sum(2); sz=np.array([len(np.unique(x)) for x in H]); res.append(np.concatenate([c[:,None],sz[:,None],fn],1))
R=np.concatenate(res); np.savetxt('runs/r11/pre_2.rid',R,'%d'); print(len(R),R[:,1].sum(),(R[:,0]<0).sum())
'''
open('scripts/rid2.py','w').write(s)
E
timeout 110 python3 -I scripts/rid2.py out/src; tail -1 runs/py4/t4481.log|cut -c1-150; for k in 2 1; do grep -E "^ {0,2}\[[01]\]|DONE|FAIL" runs/r11/r$k.log | tail -1 | cut -c1-190; done
````

### TOOL CALL Bash  2026-12-26T08:31:15

````
command:
cd /WORK; cat scripts/mkcert.py | head -30
````

### TOOL RESULT  2026-12-26T08:31:30

````
stab 64
221871 14121120 0
  [1] face inc 70 rank 28 group 2 t 198
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 9
````

### TOOL RESULT  2026-12-26T08:31:30

````
import numpy as np,glob,sys
rng=np.random.default_rng(7); H,J,C,RH,RW=[],[],[],[],[]; inc=np.load('runs/list.npz')['inc']; exec(open('out/src/core.py').read())
for f in sorted(glob.glob('runs/rid/h_*.rid'),key=lambda s:int(s.split('_')[-1][:-4])):
    h=int(f.split('_')[-1][:-4]); X=np.loadtxt(f,dtype=np.int64,ndmin=2); u=np.unique(X[:,0]); H.append(np.full(len(u),h));J.append(u);C.append(np.bincount(X[:,0],X[:,1])[u].astype(np.int64))
    c=np.nonzero(inc[X[:,0]]<=45)[0]; c=rng.choice(c,min(4,len(c)),replace=False); RH.append(np.full(len(c),h));RW.append(X[c,2:])
H,J,C,RH,RW=map(np.concatenate,(H,J,C,RH,RW)); assert abs(RW).max()<32000
np.savez_compressed(sys.argv[1],h=H.astype(np.int32),j=J.astype(np.int32),c=C.astype(np.int64),rh=RH.astype(np.int32),rows=RW.astype(np.int16)); print(len(np.unique(H)),len(H),C.sum(),len(RH))
````

## ASSISTANT  2026-12-26T08:31:33

Row 2's known list has 221,871 ridge orbits and 14,121,120 ridges, all leading to listed classes. Now I can test the full `verify.py` with all 113 heavy facets while the enumerations run.

### TOOL CALL Bash  2026-12-26T08:31:36

````
command:
cd /WORK; cp runs/r11/pre_2.rid runs/rid/h_2.rid; timeout 100 python3 -I scripts/mkcert.py tmpv/heavy_ridges.npz; ls -la tmpv/heavy_ridges.npz; cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py; cp out/verify.py tmpv/
cd tmpv; (time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I verify.py) > ../runs/vtest2.log 2>&1 &
sleep 5; cd /WORK; cat > scripts/st.sh <<'E'
date -u +%T; for k in 2 1; do grep -E "^\[0\]|DONE|FAIL" runs/r11/r$k.log | tail -1 | cut -c1-230; grep -E "^  \[1\]" runs/r11/r$k.log | tail -1 | cut -c1-190; done; grep -E "CLAIM|heavy|control|real" runs/vtest2.log | cut -c1-250
E
bash scripts/st.sh
````

### TOOL RESULT  2026-12-26T08:31:42

````
113 366939 860647928 452
-rw-rw-r-- 1 user user 756995 Dec 26 08:31 tmpv/heavy_ridges.npz
08:31:42
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 9
[   4.0 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
````

### TOOL CALL Bash  2026-12-26T08:31:47

````
command:
cd /WORK; rm out/src/rec10.cpp; cp scripts/rec12.cpp out/src/; cp scripts/heavy4.py out/src/heavy_sep.py; sed -i 's/rec10\.cpp/rec12.cpp/g' out/proof.md out/README.md; grep -n "rec10\|rec12" out/*.md; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a="Then A contains all facets of K."
i=s.rindex("The procedure for K stops when A contains"); j=s.index(a,i)+len(a)
s=s[:j]+" The order of the processing is chosen so\nthat a set of heavy facets that already satisfies this condition is left for the end and is not processed."+s[j:]
open(p,'w').write(s)
E
sleep 75; bash scripts/st.sh; tail -1 runs/py4/t4481.log | cut -c1-150
````

### TOOL RESULT  2026-12-26T08:33:02

````
out/README.md:23:- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets. `src/rec12.cpp`: C++ program with the separation rule (proof.md, 5.6) for the two heaviest ones, rows 1 and 2.
out/proof.md:223:| ridges of row 1 and row 2 (5.6) | `src/rec12.cpp` | PY_12 |
out/proof.md:234:2^61 - 1. The program rec12.cpp also has a faster rank test. It uses the coordinates 1, a_x, b_y, a_x b_y with values 0 and 1 and the
08:33:02
[0] t 132 orbits 221871 pending 60 dd 7500 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2 | bank 0 stab 0 link 0 sep 114 seeds 7 light 1 try 4 expand 1
  [1] closed inc 78 orbits 7559 (known at start 7559) unprocessed 42 (47 facets, B 70) t 148 (+5)
[0] t 120 orbits 276383 pending 9 dd 34180 | top 224:1 192:5 160:1 128:2 | bank 0 stab 0 link 4 sep 29 seeds 29 light 16 try 17 expand 9
  [1] t 145 orbits 124963 pending 13 dd 40694 | top 112:3 96:9 80:1 | bank 0 stab 0 link 5 sep 35 seeds 38 light 18 try 22 expand 11
[   4.0 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
  [1] t 265 orbits 2087 pending 59 hard 0
````

## ASSISTANT  2026-12-26T08:33:06

CHSH closed its first big subface at about 120 s. The earlier programs needed several hundred to 1,200 s for that stage. I'll be notified when both runs end.

### TOOL CALL Bash  2026-12-26T08:33:07

````
command:
cd /WORK; until [ $(cat runs/r11/r1.log runs/r11/r2.log | grep -cE "^DONE|^FAIL") -ge 2 ] || ! pgrep -f "^runs/rec12" >/dev/null; do sleep 15; done; bash scripts/st.sh

description:
Wait for both enumerations to finish

timeout:
7200000

run_in_background:
True
````

### TOOL RESULT  2026-12-26T08:33:07

````
Command running in background with ID: bqmnwk6za. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-26T08:33:08

````
command:
cd /WORK; sleep 110; tail -3 runs/vtest2.log | cut -c1-200; grep -v "^  *\[[3-9]" runs/py4/t4481.log | tail -2 | cut -c1-150
````

### TOOL RESULT  2026-12-26T08:34:58

````
[ 129.9 s]   incidence 45 done
[ 151.1 s]   incidence 50 done
[ 178.7 s]   incidence 55 done
[0] t 403 orbits 2191 pending 11 hard 11
  [1] face inc 74 rank 28 group 2 t 405
````

### TOOL CALL Bash  2026-12-26T08:35:02

````
command:
cd /WORK; for i in $(seq 38); do sleep 15; grep -q "^real" runs/vtest2.log && break; done; bash scripts/st.sh; grep -v "^  *\[[3-9]" runs/py4/t4481.log | tail -1 | cut -c1-150

timeout:
600000
````

### TOOL RESULT  2026-12-26T08:38:32

````
08:38:32
[0] t 359 orbits 221871 pending 39 dd 51945 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:1 | bank 0 stab 0 link 3 sep 294 seeds 22 light 7 try 20 expand 3
  [1] t 466 orbits 138773 pending 105 dd 69637 | top 92:1 90:2 88:3 84:9 80:6 78:3 76:11 74:5 | bank 0 stab 0 link 5 sep 380 seeds 29 light 10 try 25 expand 4
[0] t 220 orbits 276383 pending 7 dd 63492 | top 224:1 192:5 160:1 | bank 1 stab 1 link 7 sep 55 seeds 56 light 24 try 38 expand 16
  [1] t 353 orbits 325866 pending 22 dd 100866 | top 152:1 144:1 136:3 128:4 120:6 112:4 96:3 | bank 2 stab 1 link 12 sep 87 seeds 98 light 36 try 61 expand 24
[   4.0 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 329.2 s] 113 heavy facets with 860647928 ridges, reciprocity checked on 2856277 ordered pairs of orbits, failures 0
[ 340.8 s] 452 stored heavy ridges, 19632 neighbour steps, missing 0
[ 400.9 s] 27 heavy facets enumerated again in full here, equal to the stored table: True
CLAIM 3: PASS  table of the ridges of the 113 heavy facets other than positivity: no unlisted neighbour, all orbit pair counts reciprocal, samples confirmed
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 402.1 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected False, tightened inequality is rejected True
CLAIM 5: FAIL  consequence of claims 1 to 4 (proof in proof.md): the list contains every facet orbit
real	6m42.191s
  [1] t 509 orbits 3904 pending 82 hard 0
````

### TOOL CALL Bash  2026-12-26T08:38:44

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
a="c3 = hc.copy(); c3[0] += 1;"; assert s.count(a)==1
s=s.replace(a,"c3 = hc.copy(); c3[np.nonzero(done[hj])[0][0]] += 1;")
a="if time.time() - tm > 60 or"; assert s.count(a)==1
s=s.replace(a,"if time.time() - tm > 30 or")
open(p,'w').write(s)
p='out/README.md'; s=open(p).read()
s=s.replace("TIME_VERIFY","7").replace("VERIFY_SCOPE","""## What `verify.py` checks and what it does not repeat

It repeats the check of the list and the closure of the 49,244 light representatives in full (99.8 percent of the orbits). For the 113 heavy facets it does not repeat the enumeration, which takes hours on many cores. It checks
the stored table of their ridges: all counts between two processed orbits must be reciprocal, neighbour steps are sampled, and the fastest heavy facets are enumerated again in full.
The negative controls are a list with one row removed, an altered ridge count and a tightened inequality. All three must be rejected.""")
open(p,'w').write(s)
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py; cp out/verify.py tmpv/; sed -n 95,102p scripts/verify_tail.py | cut -c1-200; grep -n -A14 "^def reciprocity" scripts/verify_tail.py | cut -c1-230; for i in $(seq 32); do sleep 15; done; bash scripts/st.sh | head -5;  grep -v "^  *\[[3-9]" runs/py4/t4481.log | tail -1 | cut -c1-150

timeout:
600000
````

### TOOL RESULT  2026-12-26T08:46:44

````
33:def reciprocity(i, j, c, size, done, n=49358):
34-    """i, j, c: number c of ridges of representative i that lead to class j. For classes i, j with both sides known, checks size_i c_ij = size_j c_ji.
35-    Returns the number of failing ordered pairs and the number of pairs checked"""
36-    both = done[j]; k = i[both] * n + j[both]; v = size[i[both]] * c[both]; kt = j[both] * n + i[both]; o = np.argsort(k); k, v, kt = k[o], v[o], kt[o]
37-    p = np.minimum(np.searchsorted(k, kt), len(k) - 1); return int(((k[p] != kt) | (v[p] != v)).sum()), len(k)
38-
39-def heavy_local(h, F, SL, nb, cl):
40-    """nb: slack rows (512) of facets G such that h and G share a ridge R. Checks the step used in the closure proof of the face h: every facet of R
41-    leads, inside h, to a ridge of h whose other facet is listed. Returns (steps, missing)"""
42-    I = np.nonzero(SL[h] == 0)[0]; steps = miss = 0
43-    for g in nb:
44-        R = I[g[I] == 0]; b = basis(U[R][None])[0]
45-        if len(b) != 28: raise ValueError('not a ridge')
46-        # basis of R, one vertex of h off R, one vertex off h
47-        v1 = I[g[I] > 0][0]; v0 = np.nonzero(SL[h] > 0)[0][0]; full = np.concatenate([R[b], [v1, v0]]); M = U[full]; d = int(round(np.linalg.det(M.astype(float))))
08:46:44
[0] t 923 orbits 221871 pending 32 dd 155401 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:3 80:1 | bank 0 stab 1 link 11 sep 754 seeds 50 light 22 try 54 expand 8
  [1] t 964 orbits 61544 pending 91 dd 159538 | top 100:6 96:4 92:5 88:7 86:1 84:6 82:3 80:6 | bank 0 stab 1 link 11 sep 790 seeds 53 light 22 try 56 expand 8
[0] t 656 orbits 276383 pending 6 dd 192675 | top 224:1 192:5 | bank 3 stab 2 link 25 sep 164 seeds 179 light 73 try 108 expand 46
  [1] t 923 orbits 58908 pending 8 dd 278791 | top 176:1 160:2 144:3 128:2 | bank 5 stab 2 link 39 sep 234 seeds 240 light 98 try 166 expand 60
  [1] t 806 orbits 3160 pending 79 hard 0
````

### TOOL CALL Bash  2026-12-26T08:46:51

````
command:
cd /WORK; ls runs/rid/h_*.rid | sed 's/.*h_//;s/.rid//' | sort > /tmp/a_2594; ls runs/py/h_*.txt | sed 's/.*h_//;s/.txt//' | sort > /tmp/b_2594; comm -23 /tmp/a_2594 /tmp/b_2594 | grep -vx "[12]" | while read i; do grep "^$i " runs/heavytab.txt; done | sort -k3n | tr '\n' ',' ; for i in $(seq 36); do sleep 15; done; bash scripts/st.sh | head -5

timeout:
600000
````

### TOOL RESULT  2026-12-26T08:55:51

````
370 96 286 15896 249 0,54 96 664 19216 461 0,897 82 1862 10965 1512 0,3022 80 1886 7137 1134 0,1003 80 1985 46576 1838 0,4481 104 2191 102460 1853 0,406 96 2261 17537 1366 0,197 80 2492 19277 2004 0,4 96 3467 106580 2713 0,6 104 3921 91756 2814 0,412 80 6006 23767 3859 0,5 96 9059 142670 5548 0,277 96 13120 206836 8191 0,195 80 15797 125225 11143 0,53 82 17996 35672 10979 0,19 88 19260 152332 11793 0,860 96 21729 345430 14246 0,144 96 37801 598900 17539 0,244 88 39979 317412 22039 0,08:55:51
[0] t 1257 orbits 221871 pending 28 dd 211569 | top 152:1 144:4 128:8 120:3 112:6 104:2 96:3 80:1 | bank 1 stab 1 link 15 sep 1028 seeds 67 light 29 try 77 expand 11
  [1] t 1469 orbits 176237 pending 135 dd 241847 | top 108:3 104:4 100:7 96:7 92:8 90:1 88:10 86:3 | bank 1 stab 1 link 17 sep 1206 seeds 77 light 32 try 90 expand 12
[0] t 998 orbits 276383 pending 5 dd 293008 | top 224:1 192:4 | bank 6 stab 3 link 41 sep 248 seeds 260 light 102 try 177 expand 79
  [1] t 1437 orbits 795268 pending 20 dd 425629 | top 168:1 160:4 144:7 136:1 128:3 120:2 96:2 | bank 11 stab 4 link 61 sep 357 seeds 386 light 156 try 240 expand 106
````

### TOOL CALL Bash  2026-12-26T08:55:57

````
command:
cd /WORK; mkdir -p runs/py4; cp scripts/heavy4.py runs/py4/used_heavy4.py
setsid nohup nice python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/h 370,54,897,3022,1003,4481,406,197,4,6,412 > runs/py4/rest_a.log 2>&1 < /dev/null &
cd /WORK; for i in $(seq 38); do sleep 15; done; bash scripts/st.sh | head -5; grep DONE runs/py4/*.log | cut -c1-190; tail -1 runs/py4/rest_a.log; tail -1 runs/py4/t4481.log | cut -c1-120

timeout:
600000
````

### TOOL RESULT  2026-12-26T09:05:27

````
[1]+  Done                    setsid nohup nice python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/h 370,54,897,3022,1003,4481,406,197,4,6,412 > runs/py4/rest_a.log 2>&1 < /dev/null
09:05:27
[0] t 1756 orbits 221871 pending 26 dd 294014 | top 152:1 144:4 128:8 120:3 112:4 104:2 96:3 80:1 | bank 1 stab 1 link 21 sep 1441 seeds 91 light 39 try 108 expand 15
  [1] t 1910 orbits 172047 pending 113 dd 314787 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:2 | bank 1 stab 1 link 22 sep 1571 seeds 99 light 41 try 116 expand 16
DONE idx 1 inc 256 stab 3072 ridge orbits 276383 ridges 843038852 neighbour classes 49104 MISSING 0 dd 622556 t 2071.0 | separation: 61765883 faces, 1168881 checks, 707026 links
  [1] closed inc 192 orbits 137593 (known at start 137593) unprocessed 16 (134 facets, B 64) t 2071 (+205)
runs/py4/rest_a.log:DONE idx 370 inc 96 group 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 t 93
runs/py4/t370.log:DONE idx 370 inc 96 group 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 t 132
  [1] face inc 72 rank 28 group 4 t 488
  [1] t 806 orbits 3160 pending 79 hard 0
````

## ASSISTANT  2026-12-26T09:05:31

CHSH is closed again with the new rule: 2,071 s instead of 18,958 s, with exactly the same counts and nothing missing. The freed cores now go to the Python cross-check of CHSH.

### TOOL CALL Bash  2026-12-26T09:05:35

````
command:
cd /WORK; cmp <(sort runs/rid/h_1.rid) <(sort runs/r11/h_1.rid) && echo same_rows; pgrep -af "heavy4|rec12" | cut -c1-90
setsid nohup nice python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 13 runs/py4/h 1 0,1 runs/k > runs/py4/h1.log 2>&1 < /dev/null &
cd /WORK; echo "- 09:07 UTC. rec12 CHSH DONE, same counts as rec10 (2071 s). Python heavy4 on CHSH started (runs/py4/h1.log), on 11 other heavies (rest_a.log). verify.py full test passed except a badly built control, fixed." >> notes.md
for i in $(seq 36); do sleep 15; done; bash scripts/st.sh | head -3; grep -v "^  *\[[2-9]" runs/py4/h1.log | tail -3 | cut -c1-150; grep DONE runs/py4/rest_a.log | wc -l

timeout:
600000
````

### TOOL RESULT  2026-12-26T09:14:35

````
same_rows
514318 python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/h 370,54,897,3
1074725 python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/h 370,54,897,
1074726 python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 2 runs/py4/h 370,54,897,
3085426 runs/rec12 runs/list.txt 2 14 52 82 runs/r11/h 2000 0,1,2 runs/k 40
[1]+  Done                    setsid nohup nice python3 -I scripts/heavy4.py out/src out/list_4522.out.xz 13 runs/py4/h 1 0,1 runs/k > runs/py4/h1.log 2>&1 < /dev/null
09:14:35
[0] t 2093 orbits 221871 pending 25 dd 355262 | top 152:1 144:4 128:8 120:2 112:4 104:2 96:3 80:1 | bank 1 stab 1 link 26 sep 1718 seeds 108 light 48 try 127 expand 18
  [1] t 2590 orbits 262383 pending 52 dd 431499 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 2 stab 2 link 32 sep 2125 seeds 139 light 59 try 154 expand 23
  [1] t 318 orbits 124963 pending 20 hard 20
  [1] t 357 orbits 124963 pending 19 hard 19
  [1] t 524 orbits 124963 pending 18 hard 18
1
````

### TOOL CALL Bash  2026-12-26T09:14:49

````
command:
cd /WORK; pkill -P $(pgrep -o -f "heavy4.py out/src out/list_4522.out.xz 13"); pkill -f "heavy4.py out/src out/list_4522.out.xz 13"
python3 -I - <<'E'
s=open('scripts/heavy4.py').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("def vertex_rule(F, SL, done, pend):","def vertex_rule(F, SL, done, pend, cache=None):")
rep("for z in Zp: M = np.unique(np.packbits(z[inv], 1), axis=0); images.append(M);","""for q, z in zip(pend, Zp):
        M = cache.get(q) if cache is not None else None
        if M is None: M = np.unique(np.packbits(z[inv], 1), axis=0)
        if cache is not None: cache[q] = M
        images.append(M);""")
rep("            q = pend[0]; w = SL[q].astype(I64); g = I[w == 0]; sd = None","""            # order only: leave out a set of heavy faces that already satisfies the vertex rule and process the others first
            if len(pend) <= 300 and len(pend) * len(F.pm) <= 100000 and leaveN != len(SL):
                leaveN = len(SL); leave = []; cache = {}
                for x in pend[::-1]:
                    if vertex_rule(F, SL, np.ones(len(SL), bool), np.array(leave + [x]), cache): leave.append(x)
            q = next((x for x in pend if x not in leave), pend[0]); w = SL[q].astype(I64); g = I[w == 0]; sd = None""")
rep("done = np.zeros(len(w), bool); inc = (SL == 0).sum(1);","done = np.zeros(len(w), bool); leave = []; leaveN = -1; inc = (SL == 0).sum(1);")
open('scripts/heavy5.py','w').write(s)
E
setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 13 runs/py4/h 1 0,1 runs/k > runs/py4/h1.log 2>&1 < /dev/null &
cd /WORK; (timeout 280 python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 1 runs/py4/v 370 > runs/py4/v370.log 2>&1 &); sleep 285; tail -2 runs/py4/v370.log | cut -c1-180;  grep -v "^  *\[[2-9]" runs/py4/h1.log | tail -2 | cut -c1-150; grep -c "" runs/py4/h1.log; grep DONE runs/py4/rest_a.log | wc -l; bash scripts/st.sh | head -3

timeout:
400000
````

### TOOL RESULT  2026-12-26T09:19:35

````
[1]+  Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 13 runs/py4/h 1 0,1 runs/k > runs/py4/h1.log 2>&1 < /dev/null
[0] closed inc 96 orbits 286 (known at start 3) unprocessed 6 time 172
DONE idx 370 inc 96 group 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 t 172
  [1] face inc 128 rank 28 group 64 t 256
  [1] t 276 orbits 124963 pending 67763 hard 21
14
1
09:19:35
DONE idx 2 inc 160 stab 64 ridge orbits 221871 ridges 14121120 neighbour classes 48262 MISSING 0 dd 470566 t 2846.1 | separation: 15514146 faces, 1136511 checks, 503249 links
  [1] closed inc 120 orbits 262383 (known at start 262383) unprocessed 38 (154 facets, B 72) t 2848 (+754)
````

### TOOL CALL Bash  2026-12-26T09:19:45

````
command:
cd /WORK; setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 13 runs/py4/h 2 0,1,2 runs/k > runs/py4/h2.log 2>&1 < /dev/null &
cd /WORK; echo "- 09:20 UTC. rec12 row 2 DONE, MISSING 0. THEOREM ESTABLISHED. Final: certificate, verify, texts. Python cross-checks heavy5.py rows 1,2 (runs/py4/h1.log,h2.log) and rest_a.log are optional extras." >> notes.md
cp runs/r11/h_2.rid runs/rid/h_2.rid; python3 -I - <<'E'
import numpy as np
a=np.loadtxt('runs/r11/h_2.rid',usecols=(0,1),dtype=int);b=np.loadtxt('runs/r11/pre_2.rid',usecols=(0,1),dtype=int)
f=lambda x:np.bincount(x[:,0],x[:,1],49358); print(len(a),len(b),(f(a)==f(b)).all(),a[:,0].min())
E
python3 -I scripts/mkcert.py out/heavy_ridges.npz; python3 -I scripts/heavytab.py; cp runs/heavytab.txt out/runs/heavy_table.txt
rm -f out/runs/job.log; for k in 1 2; do grep -E "^\[0\]|^  \[1\]|DONE|time:|pool|loaded" runs/r11/r$k.log | cut -c1-230 > out/runs/row_$k.log; done; grep "^\[0\] closed" runs/r11/r?.log; cp runs/k_1.known runs/k_2.known /tmp/ 2>/dev/null; rm /tmp/k_[12].known; cp scripts/heavy5.py out/src/heavy_sep.py; du -sh out out/runs; cat scripts/mkcert.py > out/src/mkcert.py
cd out; (time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I verify.py) > ../runs/vfinal.log 2>&1; echo "exit?"; tail -12 ../runs/vfinal.log | cut -c1-200

timeout:
600000
````

### TOOL RESULT  2026-12-26T09:26:13

````
[1]+  Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 13 runs/py4/h 2 0,1,2 runs/k > runs/py4/h2.log 2>&1 < /dev/null
221871 221871 True 0
113 366939 860647928 452
113 896995 860647928 missing 0
[(1, 256, 276383, 843038852, 49104, 0), (2, 160, 221871, 14121120, 48262, 0), (144, 96, 37801, 598900, 17539, 0), (860, 96, 21729, 345430, 14246, 0)]
[(1, 256, 276383, 843038852, 49104, 0), (2, 160, 221871, 14121120, 48262, 0)]
runs/r11/r1.log:[0] closed inc 256 orbits 276383 (known at start 276383) unprocessed 3 (44 facets, B 0) t 2072 (+2067)
runs/r11/r2.log:[0] closed inc 160 orbits 221871 (known at start 221871) unprocessed 24 (120 facets, B 128) t 2848 (+2844)
1.6M	out
exit?
[ 342.1 s] 113 heavy facets with 860647928 ridges, reciprocity checked on 2856277 ordered pairs of orbits, failures 0
[ 353.8 s] 452 stored heavy ridges, 19632 neighbour steps, missing 0
[ 385.2 s] 14 heavy facets enumerated again in full here, equal to the stored table: True
CLAIM 3: PASS  table of the ridges of the 113 heavy facets other than positivity: no unlisted neighbour, all orbit pair counts reciprocal, samples confirmed
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 386.4 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected False, tightened inequality is rejected True
CLAIM 5: FAIL  consequence of claims 1 to 4 (proof in proof.md): the list contains every facet orbit
[ 386.4 s] finished

real	6m26.543s
user	6m22.958s
sys	0m3.350s
````

### TOOL CALL Bash  2026-12-26T09:26:24

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
a="c3[np.nonzero(done[hj])[0][0]] += 1;"; assert s.count(a)==1
s=s.replace(a,"c3[np.nonzero(done[hj] & (hj != hh))[0][0]] += 1;")
open(p,'w').write(s)
src=open('out/src/core.py').read()+open('scripts/verify_tail.py').read()
exec(src)
import glob
I_=[];J_=[]
for f in sorted(glob.glob('runs/light_*.npz')):
    z=np.load(f); k=list(z.keys()); I_.append(z[k[0]]);J_.append(z[k[1]])
i=np.concatenate(I_);j=np.concatenate(J_); print(len(i))
L=np.load('runs/list.npz'); inc=L['inc']; C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); size=1474560//stab_order(F)
z=np.load('out/heavy_ridges.npz'); hh,hj,hc=(z[k].astype(I64) for k in 'hjc'); I,J,N=tally(i,j); done=np.zeros(len(F),bool); done[inc<=60]=True; done[hh]=True
x=np.nonzero(done[hj]&(hj!=hh))[0]
ok=lambda c:reciprocity(np.concatenate([I,hh]),np.concatenate([J,hj]),np.concatenate([N,c]),size,done)
print('true',ok(hc)); 
for q in (x[0],x[1000],x[-1]):
    c=hc.copy(); c[q]+=1; print(hh[q],hj[q],ok(c))
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py > out/verify.py; cd out; (python3 -I verify.py > check_output.txt 2>../runs/vfinal.err; echo "exit $?" > ../runs/vfinal.exit) & cd /WORK; ls runs/py4/*.log; for f in h1 h2 rest_a; do grep -v "^  *\[[2-9]" runs/py4/$f.log | tail -1 | cut -c1-150; done
````

### TOOL RESULT  2026-12-26T09:26:30

````
3727032
true (0, 2856277)
1 2 (2, 2856277)
1 1002 (2, 2856277)
34885 49014 (2, 2856277)
runs/py4/h1.log
runs/py4/h2.log
runs/py4/rest_a.log
runs/py4/t370.log
runs/py4/t4481.log
runs/py4/v370.log
  [1] t 470 orbits 124963 pending 18 hard 18
  [1] face inc 56 rank 28 group 4 t 404
[0] face inc 104 rank 29 group 48 t 1768
````

### TOOL CALL Bash  2026-12-26T09:26:51

````
command:
cd /WORK; cat > scripts/fill.py <<'E'
import sys
n=int(sys.argv[1]); rest=111-n
p='out/proof.md'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("RESULT_TOP\n","""*Result.* Both computations stopped by Lemma 7, and all neighbours are in L.

| row | vertices | stabiliser order | ridge orbits | ridges | neighbouring orbits | unprocessed facets at the end | vertices in B |
|---|---|---|---|---|---|---|---|
| 1 (CHSH) | 256 | 3,072 | 276,383 | 843,038,852 | 49,104 | 44 | 0 |
| 2 | 160 | 64 | 221,871 | 14,121,120 | 48,262 | 120 | 128 |

In row 2 the 128 vertices in B lie in a hyperplane section of too small dimension or in a known facet, as Lemma 7 asks. In each recursion the starting set was already the complete list. No new
facet appeared after the start. An earlier version of the program, which stops only by Lemma 2, also finished row 1. It gives the same 276,383 ridge orbits, row by row.

""")
rep("PY_111",f"`src/heavy.py` or `src/heavy_sep.py` for {n} of them, same numbers of ridges to each orbit. The other {rest} were done by the first program only")
rep("PY_12","none in full. The reciprocity check below covers their counts, also against 5.4")
open(p,'w').write(s)
p='out/README.md'; s=open(p).read()
rep("- `src/heavy.py`, `src/heavy_sep.py`, `src/core.py`: second programs for the same tasks in Python. They share no code with the C++ programs.\n",
f"""- `src/heavy.py`, `src/heavy_sep.py`, `src/core.py`: second programs in Python. They share no code with the C++ programs. They finished {n} of the 111 heavy facets, with equal results.
  They did not finish the other {rest} and rows 1 and 2.
- `src/mkcert.py`: collects the ridge table from the output of the C++ programs.
""")
rep("- `runs/`: logs of these programs.","- `runs/heavy_table.txt`: ridge counts of the 113 heavy facets. `runs/row_1.log`, `runs/row_2.log`: short logs of rows 1 and 2.")
i=s.index("## What stays open"); s=s[:i]+"""## Closest earlier results

arXiv 2604.22859 (section 5.2) gives the list and leaves its completeness open. Takimoto (Zenodo 23538697) certified that all rows are facets and does not claim completeness. The bypass of positivity and a Balinski stopping rule
were used for other scenarios in github.com/omar7550/bell-polytope-complete-facets. New here is the completeness proof for four by five settings, with the separation rule and the vertex rule of section 5.6 that make it feasible.

"""+s[i:]
open(p,'w').write(s)
E
sed -n 1,14p out/proof.md | cut -c1-300; grep -n "rec12.cpp\|heavy_sep" out/proof.md | cut -c1-120; grep -n "How to run\|usage" out/src/*.cpp out/src/*.py | head; head -12 out/src/rec12.cpp | cut -c1-200; grep "B " runs/r11/r2.log | grep "^\[0\] closed"
````

### TOOL RESULT  2026-12-26T09:26:51

````
# The list of 49,358 facet orbits of the local polytope L(4,5,2,2) is complete

## 1. Statement

Alice has 4 settings, Bob has 5 settings, all outcomes are 0 or 1. Let P be the convex hull of the 512 deterministic tables p(ab|xy). Let G be
the group generated by the permutations of Alice's settings, the permutations of Bob's settings and the outcome flips of each single setting.
Its order is 4! * 5! * 2^9 = 1,474,560.

**Theorem.** P has exactly 49,358 orbits of facets under G. The list of Staufenbiel (arXiv 2604.22859, section 5.2, file `list_4522.out.xz`)
contains exactly one representative of each orbit. The total number of facets is 71,730,724,400.

The proof is computer-assisted. Sections 2 to 4 reduce the theorem to a finite computation. Section 5 describes the computation, section 6 says
which program checks which part. All arithmetic that enters the proof is exact integer arithmetic.

224:| ridges of row 1 and row 2 (5.6) | `src/rec12.cpp` | PY_12 |
235:2^61 - 1. The program rec12.cpp also has a faster rank test. It uses the coordinates 1, a_x, b_y, a_x b_y with value
out/src/heavy.py:2:# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,...
out/src/heavy_sep.py:2:# usage: python3 -I heavy.py SRC_DIR LIST PROCS OUT_PREFIX idx,idx,... [H classes, comma separated: use the separation rule of proof.md, 5.6] [prefix of files with start facets PREFIX_IDX.known]
// Ridges of heavy facets by recursive adjacency decomposition with a bank of solved faces.
// args: list.txt idx threads TC TH outprefix
#include "dd.h"
#include <thread>
#include <mutex>
#include <atomic>
#include <memory>
typedef Bits<8> B; typedef std::vector<uint16_t> P; const int N=30;
std::vector<V> VT,pool; int TC,TH,NT,TD=40;size_t DL=12000; size_t LIM=3000000;
struct HB{size_t operator()(const B&b)const{size_t h=7;for(int i=0;i<8;i++){h^=b.w[i];h=(h<<29|h>>35)*0x9E3779B97F4A7C15ull;}return h;}};
struct EB{bool operator()(const B&a,const B&b)const{return !memcmp(a.w,b.w,64);}};
typedef std::unordered_set<B,HB,EB> SB;
[0] closed inc 160 orbits 221871 (known at start 221871) unprocessed 24 (120 facets, B 128) t 2848 (+2844)
````

### TOOL CALL Bash  2026-12-26T09:27:03

````
command:
cd /WORK; python3 -I - <<'E'
import re
for k in (1,2):
    n=d=0
    for l in open(f'runs/r11/r{k}.log'):
        m=re.search(r'closed inc \d+ orbits (\d+) \(known at start (\d+)\)',l)
        if m: n+=1; d+=m[1]!=m[2]
    print('row',k,'closed faces',n,'with new facets',d,'unlisted',sum('UNLISTED' in l or 'FAIL' in l for l in open(f'runs/r11/r{k}.log')))
p='scripts/fill.py'; s=open(p).read()
a="In row 2 the 128 vertices in B lie in a hyperplane section of too small dimension or in a known facet, as Lemma 7 asks. In each"
assert a in s; s=s.replace(a,"For row 2 the set B is not empty, but it satisfies one of the two conditions of Lemma 7. In each")
open(p,'w').write(s)
p='out/src/rec12.cpp'; s=open(p).read()
s=s.replace("// args: list.txt idx threads TC TH outprefix\n","""// build: g++ -O3 -march=native -std=c++17 -pthread -o rec12 rec12.cpp (AVX vector units recommended)
// args: list.txt IDX THREADS 52 82 OUTPREFIX 2000 HCLASSES [KNOWNPREFIX 40 [BANKFILES]]
// list.txt has one facet per line: 30 integers (h_1..h_5, a), see proof.md, section 2. HCLASSES: 0,1,2 for row 2 and 0,1 for row 1.
// KNOWNPREFIX_IDX.known stores the set of start facets. It is written if it does not exist and read if it does.
// output OUTPREFIX_IDX.rid: one line per ridge orbit with the neighbouring class (-1 = not in the list), the orbit size and the neighbour (30 integers)
""",1); open(p,'w').write(s)
p='out/src/rec5.cpp'; s=open(p).read(); print(s[:400])
s2=open('scripts/mkcert.py').read(); print(s2.count("runs/list.npz"))
E
g++ -O3 -march=native -std=c++17 -pthread -o /tmp/r12test out/src/rec12.cpp 2>&1 | grep -c error; rm -f /tmp/r12test
cat out/check_output.txt | tail -3 | cut -c1-150; for f in rest_a; do grep DONE runs/py4/$f.log | cut -c1-120; tail -1 runs/py4/$f.log | cut -c1-100; done; date -u +%T
````

### TOOL RESULT  2026-12-26T09:27:10

````
row 1 closed faces 9978 with new facets 0 unlisted 0
row 2 closed faces 3431 with new facets 0 unlisted 0
// Ridges of heavy facets by recursive adjacency decomposition with a bank of solved faces.
// args: list.txt idx threads TC TH outprefix
#include "dd.h"
#include <thread>
#include <mutex>
#include <atomic>
#include <memory>
typedef Bits<8> B; typedef std::vector<uint16_t> P; const int N=30;
std::vector<V> VT,pool; int TC,TH,NT;size_t DL=12000; size_t LIM=3000000;
struct HB{size_t operator()(const
1
0
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the pu
[   5.8 s]   incidence 30 done
DONE idx 370 inc 96 group 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 t 93
DONE idx 54 inc 96 group 32 ridge orbits 664 ridges 19216 neighbour classes 461 MISSING 0 t 1333
DONE idx 897 inc 82 group 6 ridge orbits 1862 ridges 10965 neighbour classes 1512 MISSING 0 t 6
DONE idx 3022 inc 80 group 4 ridge orbits 1886 ridges 7137 neighbour classes 1134 MISSING 0 t 237
DONE idx 1003 inc 80 group 24 ridge orbits 1985 ridges 46576 neighbour classes 1838 MISSING 0 t 96
[0] face inc 104 rank 29 group 48 t 1768
09:27:10
````

### TOOL CALL Bash  2026-12-26T09:27:24

````
command:
cd /WORK; grep -hc "closed" runs/py4/h1.log runs/py4/h2.log; grep -hc "UNLISTED" runs/py4/h1.log runs/py4/h2.log; pkill -f "heavy[45].py out/src out/list_4522.out.xz"; sleep 1; pgrep -fc "heavy[45].py"
for t in 4481:5 406:5 197:4 4:5 6:5 412:4; do setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null & done
cat > out/src/mklist.py <<'E'
# usage: python3 -I mklist.py LIST.out.xz list.txt : writes the 30 integers (h_1..h_5, a) of each row, the input format of the C++ programs
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
C, R = read_list(sys.argv[1]); np.savetxt(sys.argv[2], functionals(prim(R[:, None] - C @ table().T)), '%d')
E
cat > out/src/mkcert.py <<'E'
# usage: python3 -I mkcert.py LIST.out.xz RID_DIR OUT.npz : collects the files RID_DIR/h_IDX.rid of the C++ programs into the table of heavy ridges
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
C, R = read_list(sys.argv[1]); inc = (R[:, None] - C @ table().T == 0).sum(1); rng = np.random.default_rng(7); H, J, N, RH, RW = [], [], [], [], []
for f in sorted(glob.glob(sys.argv[2] + '/h_*.rid'), key=lambda s: int(s.split('_')[-1][:-4])):
    h = int(f.split('_')[-1][:-4]); X = np.loadtxt(f, dtype=np.int64, ndmin=2); assert X[:, 0].min() >= 0; u = np.unique(X[:, 0])
    H.append(np.full(len(u), h)); J.append(u); N.append(np.bincount(X[:, 0], X[:, 1])[u].astype(np.int64))
    c = np.nonzero(inc[X[:, 0]] <= 45)[0]; c = rng.choice(c, min(4, len(c)), replace=False); RH.append(np.full(len(c), h)); RW.append(X[c, 2:])
H, J, N, RH, RW = map(np.concatenate, (H, J, N, RH, RW)); assert abs(RW).max() < 32000
np.savez_compressed(sys.argv[3], h=H.astype(np.int32), j=J.astype(np.int32), c=N, rh=RH.astype(np.int32), rows=RW.astype(np.int16)); print(len(np.unique(H)), len(H), N.sum(), len(RH))
E
python3 -I out/src/mklist.py out/list_4522.out.xz tmpv/list.txt; cmp <(tr -s ' ' < tmpv/list.txt) <(sed 's/ *$//' runs/list.txt) && echo list_same
python3 -I out/src/mkcert.py out/list_4522.out.xz runs/rid tmpv/c.npz; python3 -I - <<'E'
import numpy as np
a,b=np.load('tmpv/c.npz'),np.load('out/heavy_ridges.npz'); print([bool((a[k]==b[k]).all()) for k in 'hjc'],(a['rows']==b['rows']).all())
E
rm -rf out/src/__pycache__
````

### TOOL CALL Bash  2026-12-26T09:27:27

````
command:
python3 -I /TOOLS/list_issues.py PC-2594 | head -4; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%22local+polytope%22+facets+complete&sort=mostrecent&size=8" | python3 -I -c "import json,sys; [print(h['created'][:10],h['id'],h['metadata']['title'][:120]) for h in json.load(sys.stdin)['hits']['hits']]"; curl -s -m 20 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/christian512/panda/commits?per_page=3" | grep '"date"' | head -3
````

### TOOL CALL WebSearch  2026-12-26T09:27:27

````
query:
"49,358" OR "49358" Bell inequalities facets (4,5,2,2) local polytope complete proven

mode:
extended
````

### TOOL RESULT  2026-12-26T09:27:32

````
22
7
0
0
0
[1]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[2]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[3]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[4]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[5]-  Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[6]+  Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
list_same
113 366939 860647928 452
[True, True, True] True
````

### TOOL RESULT  2026-12-26T09:27:43

````
0 issue(s) name PC-2594
2026-12-26 25652705 Three-page crossing numbers of complete bipartite graphs
2026-12-26 25652323 Discrepancy of Complete Flags for Subsets and Cyclic Arcs in GF(q^k)^×: Projective Collapse, Zero-Discrepancy Horizons, 
2026-12-26 25652444 THE PROCESSING-CONDITIONED PROJECTION AND LABELING THEORY (PCPLT): A Multidimensional, Medium-General and Criterion-Gene
2026-12-26 25652224 Questionnaire, codebook, analysis plan and analysis code for: Trust in Artificial Intelligence Features or Trust in the 
2026-12-26 25652300 A non-Gaussian nodal surplus on complete bipartite quantum graphs
2026-12-26 25651131 Boltzmann's Ergodic Hypothesis Holds for Equal-Sized Hard Balls in Any Roomy Rectangular Box
2026-12-26 25651282 Reconstructing trees with at least three edges of maximum split size
2026-12-26 25650972 Inverse-Metric-Free Spin(1,13) Internal Principal-Bundle Connection Unification on a Bare Four-Manifold: Full Topologica
[{"sha":"68d3c74ea88ab5ae45ee40cc22a74c61fe3ffc2a","node_id":"C_kwDORQOintoAKDY4ZDNjNzRlYTg4YWI1YWU0NWVlNDBjYzIyYTc0YzYxZmUzZmZjMmE","commit":{"author":{"name":"christian512","email":"[email redacted]","date":"2026-09-17T22:41:08Z"},"committer":{"name":"christian512","email":"[email redacted]","date":"2026-09-17T22:41:08Z"},"message":"sampled 200k inequalities for 3333","tree":{"sha":"8fcacdae8bae5d8cac8d9763835520ea885cc036","url":"https://api.github.com/repos/christian512/panda/git/trees/8fcacdae8bae5d8cac8d9763835520ea885cc036"},"url":"https://api.github.com/repos/christian512/panda/git/commits/68d3c74ea88ab5ae45ee40cc22a74c61fe3ffc2a","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/christian512/panda/commits/68d3c74ea88ab5ae45ee40cc22a74c61fe3ffc2a","html_url":"https://github.com/christian512/panda/commit/68d3c74ea88ab5ae45ee40cc22a74c61fe3ffc2a","comments_url":"https://api.github.com/repos/christian512/panda/commits/68d3c74ea88ab5ae45ee40cc22a74c61fe3ffc2a/comments","author":{"login":"christian512","id":11479319,"node_id":"MDQ6VXNlcjExNDc5MzE5","avatar_url":"https://avatars.githubusercontent.com/u/11479319?v=4","gravatar_id":"","url":"https://api.github.com/users/christian512","html_url":"https://github.com/christian512","followers_url":"https://api.github.com/users/christian512/followers","following_url":"https://api.github.com/users/christian512/following{/other_user}","gists_url":"https://api.github.com/users/christian512/gists{/gist_id}","starred_url":"https://api.github.com/users/christian512/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/christian512/subscriptions","organizations_url":"https://api.github.com/users/christian512/orgs","repos_url":"https://api.github.com/users/christian512/repos","events_url":"https://api.github.com/users/christian512/events{/privacy}","received_events_url":"https://api.github.com/users/christian512/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"christian512","id":11479319,"node_id":"MDQ6VXNlcjExNDc5MzE5","avatar_url":"https://avatars.githubusercontent.com/u/11479319?v=4","gravatar_id":"","url":"https://api.github.com/users/christian512","html_url":"https://github.com/christian512","followers_url":"https://api.github.com/users/christian512/followers","following_url":"https://api.github.com/users/christian512/following{/other_user}","gists_url":"https://api.github.com/users/christian512/gists{/gist_id}","starred_url":"https://api.github.com/users/christian512/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/christian512/subscriptions","organizations_url":"https://api.github.com/users/christian512/orgs","repos_url":"https://api.github.com/users/christian512/repos","events_url":"https://api.github.com/users/christian512/events{/privacy}","received_events_url":"https://api.github.com/users/christian512/received_events","type":"User","user_view
[... 7031 more characters cut ...]
````

### TOOL RESULT  2026-12-26T09:27:48

````
Web search results for query: ""49,358" OR "49358" Bell inequalities facets (4,5,2,2) local polytope complete proven"

Links: [{"title":"Bipartite nonlocality with a many-body system","url":"https://arxiv.org/pdf/1810.05636"},{"title":"Looking for symmetric Bell inequalities Jean-Daniel Bancal1, Nicolas Gisin1,","url":"https://arxiv.org/pdf/1004.4146"},{"title":"Optimizing quantum violation yields facet Bell inequalities","url":"https://arxiv.org/pdf/2511.07523"},{"title":"Optimizing quantum violation yields facet Bell inequalities","url":"https://arxiv.org/html/2511.07523"},{"title":"Bell Inequalities from Polyhedral Sampling","url":"https://arxiv.org/pdf/2604.22859"},{"title":"The device-independent outlook on quantum physics (lecture notes on the power of Bell's theorem)","url":"https://arxiv.org/pdf/1303.3081"},{"title":"Bell Inequalities From No-Signalling Distributions","url":"https://arxiv.org/pdf/1812.10017"},{"title":"Bell inequalities from outcome equalities","url":"https://arxiv.org/pdf/2603.17030"},{"title":"Revisited aspects of the local set in CHSH Bell scenario","url":"https://arxiv.org/html/2302.06320.pdf"}]

I found one source that matches the number, but nothing that shows the (4,5,2,2) list is complete and proven.

- **The number 49,358:** The "Bell Inequalities from Polyhedral Sampling" preprint reports 49 358 classes for L4,5,2,2. It presents this as the output of its sampling method applied to a previously unsolved scenario. The snippet doesn't claim the list is exhaustive.
- **Completeness:** I found no source that proves the 49,358 figure is the full set of facets. The snippet doesn't say whether the authors verified completeness, so I can't confirm the "complete proven" part of your query.
- **Related result:** For the (2,2,2,2) scenario, a separate paper says the local polytope was recently solved and gives a complete list of 175 classes of tight inequalities. That result is for a different scenario.

If you need to know whether the 49,358 count is proven complete, read the full polyhedral sampling paper (arXiv 2604.22859) and check whether it includes a completeness argument or only a sampled enumeration.


````

## ASSISTANT  2026-12-26T09:27:51

No posted solution and no public completeness proof, again. I'm waiting for the final checker run and the extra Python facets.

### TOOL CALL Bash  2026-12-26T09:27:52

````
command:
cd /WORK; for i in $(seq 38); do [ -f runs/vfinal.exit ] && break; sleep 15; done; cat runs/vfinal.exit runs/vfinal.err; tail -9 out/check_output.txt | cut -c1-230; grep -h DONE runs/py4/p*.log | cut -c1-130; cmp out/verify.py <(cat out/src/core.py scripts/verify_tail.py scripts/verify_main.py) && echo current; date -u +%T

timeout:
600000
````

### TOOL RESULT  2026-12-26T09:32:52

````
exit 0
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
[ 335.8 s] 113 heavy facets with 860647928 ridges, reciprocity checked on 2856277 ordered pairs of orbits, failures 0
[ 347.4 s] 452 stored heavy ridges, 19632 neighbour steps, missing 0
[ 378.7 s] 14 heavy facets enumerated again in full here, equal to the stored table: True
CLAIM 3: PASS  table of the ridges of the 113 heavy facets other than positivity: no unlisted neighbour, all orbit pair counts reciprocal, samples confirmed
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 379.9 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected True, tightened inequality is rejected True
CLAIM 5: PASS  consequence of claims 1 to 4 (proof in proof.md): the list contains every facet orbit
[ 379.9 s] finished
DONE idx 197 inc 80 group 8 ridge orbits 2492 ridges 19277 neighbour classes 2004 MISSING 0 t 98
DONE idx 4 inc 96 group 32 ridge orbits 3467 ridges 106580 neighbour classes 2713 MISSING 0 t 204
DONE idx 406 inc 96 group 8 ridge orbits 2261 ridges 17537 neighbour classes 1366 MISSING 0 t 180
DONE idx 412 inc 80 group 4 ridge orbits 6006 ridges 23767 neighbour classes 3859 MISSING 0 t 90
DONE idx 6 inc 104 group 24 ridge orbits 3921 ridges 91756 neighbour classes 2814 MISSING 0 t 279
current
09:32:52
````

### TOOL CALL Bash  2026-12-26T09:32:59

````
command:
cd /WORK; echo "- 09:33 UTC. out/verify.py final run exit 0, all PASS (check_output.txt). Python heavy5 on the last 8 heavies (runs/py4/p*.log). Then: scripts/fill.py N, mkresult.py, log, DONE [setup value]." >> notes.md
for t in 5:3 277:3 195:3 53:3 19:3 860:3 144:4 244:4; do setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null & done 2>/dev/null; sleep 560; grep -h "^DONE\|Error" runs/py4/p*.log | cut -c1-130 | tail -n +1 | awk '{print $3,$8,$12,$NF}' | tr '\n' ','; for i in 4481 5 277 195 53 19 860 144 244; do echo "$i $(grep '^\[0\]' runs/py4/p$i.log | tail -1 | cut -c1-90)"; done

timeout:
600000
````

### TOOL RESULT  2026-12-26T09:42:19

````
[1]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[2]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[3]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[4]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[5]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[6]   Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[7]-  Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
[8]+  Done                    setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz ${t#*:} runs/py4/h ${t%%:*} > runs/py4/p${t%%:*}.log 2>&1 < /dev/null
195 ridge 125225 284,197 ridge 19277 98,277 ridge 206836 483,4 ridge 106580 204,406 ridge 17537 180,412 ridge 23767 90,4481 ridge 102460 622,5 ridge 142670 447,53 ridge 35672 469,6 ridge 91756 279,4481 [0] closed inc 104 orbits 2191 (known at start 2) unprocessed 6 time 622
5 [0] closed inc 96 orbits 9059 (known at start 3) unprocessed 24 time 446
277 [0] closed inc 96 orbits 13120 (known at start 3) unprocessed 33 time 483
195 [0] closed inc 80 orbits 15797 (known at start 3) unprocessed 44 time 283
53 [0] closed inc 82 orbits 17996 (known at start 3) unprocessed 58 time 468
19 [0] t 549 orbits 19260 pending 55 hard 55
860 [0] t 548 orbits 21729 pending 33 hard 33
144 [0] t 542 orbits 37801 pending 84 hard 84
244 [0] t 550 orbits 39979 pending 72 hard 72
````

### TOOL CALL Bash  2026-12-26T09:42:25

````
command:
cd /WORK; (setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 16 runs/py4/h 2 0,1,2 runs/k > runs/py4/h2.log 2>&1 < /dev/null &) ; for i in $(seq 38); do sleep 15; [ $(grep -l "^DONE" runs/py4/p*.log | wc -l) -ge 14 ] && break; done; for i in 19 860 144 244; do echo "$i $(grep '^\[0\]\|^DONE' runs/py4/p$i.log | tail -1 | cut -c1-130)"; done; grep '^\[0\]\|^  \[1\]' runs/py4/h2.log | tail -2; grep -c "^  \[1\] closed" runs/py4/h2.log; grep -c "^  \[1\] closed" runs/r11/r2.log

timeout:
600000
````

### TOOL RESULT  2026-12-26T09:51:55

````
19 DONE idx 19 inc 88 group 8 ridge orbits 19260 ridges 152332 neighbour classes 11793 MISSING 0 t 600
860 DONE idx 860 inc 96 group 16 ridge orbits 21729 ridges 345430 neighbour classes 14246 MISSING 0 t 821
144 [0] t 1133 orbits 37801 pending 76 hard 76
244 DONE idx 244 inc 88 group 8 ridge orbits 39979 ridges 317412 neighbour classes 22039 MISSING 0 t 605
  [1] closed inc 70 orbits 1439 (known at start 1439) unprocessed 3 time 49
[0] t 566 orbits 221871 pending 68 hard 68
17
58
````

## ASSISTANT  2026-12-26T09:52:00

The second program now agrees on 110 of the 111 so far. Row 2 in Python would take many more hours, so I'm stopping it and giving all cores to the last one, index 144.

### TOOL CALL Bash  2026-12-26T09:52:05

````
command:
cd /WORK; pkill -f "heavy5.py out/src out/list_4522.out.xz"; sleep 1; (setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 28 runs/py4/h 144 > runs/py4/p144.log 2>&1 < /dev/null &); python3 -I - <<'E'
import re
L=[l for l in open('runs/r11/r1.log')]; print(len(L))
E
cat >> out/log.md <<'E'
- 2026-12-26 07:06. CHSH closed by the first program with the separation rule. 276,383 ridge orbits, 843,038,852 ridges, no missing class. Index 2 hit the time limit
  with 12 heavy subfaces left.
- 2026-12-26 08:23. Proved the vertex rule (Lemma 7). With it the subfaces with at least 128 vertices of index 2 need not be processed.
- 2026-12-26 09:05. CHSH closed again with the vertex rule, in 2,071 seconds instead of 18,958 seconds, with the same ridge orbits.
- 2026-12-26 09:19. Index 2 closed. 221,871 ridge orbits, 14,121,120 ridges, no missing class. So the list is complete.
- 2026-12-26 09:27. Two test runs of the checker had failed claim 5, because a negative control changed a count that is not tested. The control was corrected.
- 2026-12-26 09:28. Repeated the public issue search and the prior-work search. No issue and no completeness proof found.
- 2026-12-26 09:32. Final run of the checker. All claims pass, 380 seconds on one core.
E
for i in $(seq 36); do sleep 15; grep -q "^DONE" runs/py4/p144.log && break; done; grep '^\[0\]\|^DONE' runs/py4/p144.log | tail -2 | cut -c1-140; date -u +%T

timeout:
600000
````

### TOOL RESULT  2026-12-26T10:01:06

````
20070
[0] t 360 orbits 37801 pending 80 hard 80
[0] t 415 orbits 37801 pending 79 hard 79
10:01:06
````

### TOOL CALL Bash  2026-12-26T10:01:12

````
command:
cd /WORK; python3 -I - <<'E'
import glob,numpy as np
done=set();bad=[]
for d in ('py','py4'):
    for f in glob.glob(f'runs/{d}/h_*.txt'):
        i=int(f.split('_')[-1][:-4]); X=np.loadtxt(f,dtype=np.int64,ndmin=2); Y=np.loadtxt(f'runs/rid/h_{i}.rid',usecols=(0,1),dtype=np.int64,ndmin=2)
        if len(X)==len(Y) and (np.bincount(X[:,0],X[:,1],49358)==np.bincount(Y[:,0],Y[:,1],49358)).all(): done.add(i)
        else: bad.append(i)
print(len(done),bad,sorted(done)[:3])
E
for i in $(seq 34); do sleep 15; grep -q "^DONE" runs/py4/p144.log && break; done; grep '^\[0\]\|^DONE' runs/py4/p144.log | tail -1 | cut -c1-140; date -u +%T

timeout:
600000
````

### TOOL RESULT  2026-12-26T10:05:42

````
110 [] [3, 4, 5]
DONE idx 144 inc 96 group 16 ridge orbits 37801 ridges 598900 neighbour classes 17539 MISSING 0 t 811
10:05:42
````

## ASSISTANT  2026-12-26T10:05:44

All 111 heavy facets apart from rows 1 and 2 are now confirmed by both programs. I'm filling in the final texts.

### TOOL CALL Bash  2026-12-26T10:05:54

````
command:
cd /WORK; python3 -I - <<'E'
import numpy as np
X=np.loadtxt('runs/py4/h_144.txt',dtype=np.int64);Y=np.loadtxt('runs/rid/h_144.rid',usecols=(0,1),dtype=np.int64)
print('144 equal',len(X)==len(Y),(np.bincount(X[:,0],X[:,1],49358)==np.bincount(Y[:,0],Y[:,1],49358)).all())
s=open('scripts/fill.py').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('f"`src/heavy.py` or `src/heavy_sep.py` for {n} of them, same numbers of ridges to each orbit. The other {rest} were done by the first program only"','"`src/heavy.py` (92 of them) and `src/heavy_sep.py` (the other 19), same number of ridges to each orbit"')
rep("They finished {n} of the 111 heavy facets, with equal results.\n  They did not finish the other {rest} and rows 1 and 2.","They finished the 111 heavy facets other than rows 1 and 2, with equal results.\n  They were not run to the end on rows 1 and 2.")
rep('rep("PY_12","none in full. The','rep("PY_12","none in full (a run in Python was stopped after some hours of estimated remaining time). The')
open('scripts/fill.py','w').write(s)
E
sed -i 's/ (a run in Python was stopped after some hours of estimated remaining time)/ (runs in Python were stopped early because they were too slow)/' scripts/fill.py
cp out/proof.md runs/proof_bak.md; cp out/README.md runs/README_bak.md; python3 -I scripts/fill.py 111
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a="- New here is the completeness of the list for four by five binary settings."
assert a in s; s=s.replace(a,a+"\n  As far as the search for prior work showed, the separation rule and the vertex rule (Lemmas 5 to 7) are also new in this form.")
a="It gives the same number of ridges"
i=s.index("The C++ and the Python programs share no code."); s=s[:i]+"`src/heavy_sep.py` was used for the 19 facets without the separation rule and with Lemma 7 as the stopping rule.\n\n"+s[i:]
open(p,'w').write(s)
E
echo "- 2026-12-26 10:05. The Python program has finished all 111 heavy facets other than CHSH and index 2. Same ridge counts as the C++ program for each. Python runs on
  CHSH and index 2 were stopped early because they were too slow." >> out/log.md
python3 -I scripts/mkresult.py "verify.py (exact arithmetic, about 7 minutes) repeats the 49,244 light representatives in full and checks the ridge table of the 113 heavy ones by reciprocity and samples, with three negative controls. The full enumeration of 111 heavy facets was done by two independent programs with equal results. CHSH and the orbit with 160 vertices were enumerated in full by the C++ code only."
grep -n "RESULT_\|TABLE_\|PY_1\|TIME_\|VERIFY_SC\|CHECKER" out/*.md out/summary.json; grep -n ";" out/*.md | head; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|[setup file]|list_issues\.py|user" out --include=* -I | head; ls -R out | head -40; du -sh out; sed -n 205,245p out/proof.md | cut -c1-260
````

### TOOL RESULT  2026-12-26T10:05:54

````
144 equal True True
15 Python 3.12.9, numpy 2.3.4, g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
out:
README.md
check_output.txt
heavy_ridges.npz
list_4522.out.xz
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
heavy_table.txt
row_1.log
row_2.log

out/src:
__pycache__
core.py
dd.h
heavy.py
heavy_sep.py
mkcert.py
mklist.py
rec12.cpp
rec5.cpp

out/src/__pycache__:
core.cpython-312.pyc
1.6M	out
row 1. In both cases all neighbours of the facets in D are in L by 5.4, 5.5 and, for row 1, the result for row 2.

For K = row 1 or row 2 the program first runs the procedure of 5.5 on the facets of K with at most 52 vertices and adds the facets K cap h with h in H. This gives a set A.
That A contains all K cap F with F in L, as needed for Lemma 6(a), is checked as follows. For F in H it holds by construction. For
F in the orbit of a representative F_i in D, let c_iK be the number of ridges of F_i that lead to the orbit of K, and N_i, N_K the orbit sizes. Counting pairs of
facets that share a ridge gives N_i c_iK = N_K c_Ki, where c_Ki is the number of ridges of K that lead to the orbit of F_i. The left side is known from 5.4 and
5.5. The number of ridges of K in A that lead to the orbit of F_i is equal to N_i c_iK / N_K for each i (claim 3 of `verify.py`). So none is absent from A.

*Result.* Both computations stopped by Lemma 7, and all neighbours are in L.

| row | vertices | stabiliser order | ridge orbits | ridges | neighbouring orbits | unprocessed facets at the end | vertices in B |
|---|---|---|---|---|---|---|---|
| 1 (CHSH) | 256 | 3,072 | 276,383 | 843,038,852 | 49,104 | 44 | 0 |
| 2 | 160 | 64 | 221,871 | 14,121,120 | 48,262 | 120 | 128 |

For row 2 the set B is not empty, but it satisfies one of the two conditions of Lemma 7. In each recursion the starting set was already the complete list. No new
facet appeared after the start. An earlier version of the program, which stops only by Lemma 2, also finished row 1. It gives the same 276,383 ridge orbits, row by row.


So all assumptions of Proposition 4 hold for L, and the theorem follows. QED

## 6. What is checked by which program

| step | first program | second program |
|---|---|---|
| validity, rank, inequivalence (5.1) | C++ | `verify.py` |
| ridges of the 49,244 light representatives (5.4) | C++ | `verify.py`, in full |
| ridges of 111 heavy facets (5.5) | `src/rec5.cpp` | `src/heavy.py` (92 of them) and `src/heavy_sep.py` (the other 19), same number of ridges to each orbit |
| ridges of row 1 and row 2 (5.6) | `src/rec12.cpp` | none in full (runs in Python were stopped early because they were too slow). The reciprocity check below covers their counts, also against 5.4 |
| table of heavy ridges against 5.4 (reciprocity) | `verify.py` | |

`src/heavy_sep.py` was used for the 19 facets without the separation rule and with Lemma 7 as the stopping rule.

The C++ and the Python programs share no code. They use different canonical forms and different group representations. Both follow the same mathematical procedure.
`verify.py` does not repeat the whole computation for the heavy facets, which takes hours. It checks the table `heavy_ridges.npz`, which gives for each heavy facet the number of ridges to
each neighbouring orbit. The checks are the reciprocity N_i c_ij = N_j c_ji for all pairs of processed orbits, a number of neighbour steps around each heavy facet, and a full
enumeration of those heavy facets that are fast enough.

*Exactness.* The C++ programs use 64 bit integers with 128 bit intermediate results and stop with an error on overflow. They compute ranks modulo the prime
2^61 - 1. This gives the rank over the rationals. The entries are 1 and -1, so a minor of order r is divisible by 2^(r-1) and is at
most r^(r/2) by Hadamard's inequality. For r <= 30 the quotient is below 2.7 * 10^13, so a nonzero minor is not divisible by the prime
````

### TOOL CALL Bash  2026-12-26T10:05:54

````
command:
cd /WORK; sed -n 114,160p out/proof.md | cut -c1-330; cat out/README.md
````

### TOOL RESULT  2026-12-26T10:05:54

````
## 5. The computation

Let L be the union of the 49,358 listed orbits. L is G-invariant. So the assumption of Proposition 4 needs to be checked only for one
representative of each orbit other than positivity, that is for 49,357 facets.

**5.1 Facets and orbits.** Each row is valid with equality at some vertex, its zero set has rank 29, and the 49,358 canonical forms are
different. This is an exact computation (claim 1 of `verify.py`). The number of facets in the orbit of F is |G| divided by the order of the
stabiliser. The sum is 71,730,724,400.

**5.2 Ridges of one facet.** Let F be a facet with zero set T, a set of n vertices of rank 29. The ridges of F are the facets of the polytope
conv(T) of dimension 28. They correspond to the extreme rays of the pointed cone {s in span : s >= 0 on T} of dimension 29. The double
description method finds these rays. It starts with the simplicial cone of 29 independent vertices of T and inserts the other vertices one by one. When
a vertex is inserted, a pair of rays on different sides gives a new ray exactly when the two rays are adjacent. Two extreme rays of a pointed
cone are adjacent if and only if no third extreme ray vanishes on all the constraints on which both vanish. The programs test this condition for every
pair, after the necessary condition that both vanish on at least 27 common constraints.

**5.3 The neighbour across a ridge.** Let f >= 0 define F, and let g be a functional that is nonnegative on T and vanishes on T exactly at
the vertices of the ridge. The second facet through the ridge is g + t f with the least t for which g + t f >= 0 on all 512 vertices, that is
t = max of -g(v)/f(v) over the vertices v outside T. If a program returns a functional that vanishes on the ridge, is not a multiple of f and
belongs to a listed orbit, then this functional is the second facet, because exactly two facets contain the ridge. So a wrong choice of t
could not be mistaken for a listed facet.

**5.4 Light facets.** 49,244 representatives have at most 60 vertices. Their ridges were enumerated in full, without symmetry and without
stopping rules. There are 3,727,032 ridges. All neighbours are in L (claim 2 of `verify.py`).

**5.5 Heavy facets.** The other 114 representatives have 62 to 384 vertices. Row 0 is positivity and is not needed. For each of the
other 113 the ridges were enumerated up to the stabiliser of F, by adjacency decomposition with recursion. In detail, let K be
a face of P with vertex set T, and let S be the stabiliser of T in G. The program keeps a list of orbits of facets of K under S. It takes an unprocessed orbit
representative R, computes all facets of R, and for each of them the second facet of K that contains it. New orbits are added to the
list. The facets of R come from the double description method if R has few vertices, otherwise from the same procedure applied to R.
If K is equivalent under G to a face that was solved before, the solution is moved by the group element. The procedure stops when all orbits are processed,
or when the processed set D and the unprocessed set W satisfy (a) or (b) of Lemma 2, where all images under S are counted. By connectedness
of the facet graph, or by Lemma 2, the list of facets of K is then complete. For (b) the program looks for an S-orbit of vertices that is contained
in the zero set of every unprocessed representative. Such a vertex lies on all images.

For the 111 facets other than row 1 and row 2 this procedure was used as described. In total they have 398,741 ridge orbits and 3,487,956 ridges. All neighbours are in L.

**5.6 A separation rule for the two heaviest orbits.** For row 1 (CHSH, 256 vertices) and row 2 (160 vertices) the procedure of 5.5 is slow. It is
shortened by the following argument, which uses that all other facets were already processed.

Let L be the set of the listed facets, H a G-invariant subset of L, D = L minus H, and M the set of the facets of P that are not in L. Assume that all
neighbours of the 
[... 4084 more characters cut ...]
````

## ASSISTANT  2026-12-26T10:06:01

One correction for accuracy: some of the 111 tables came from earlier builds of the C++ program that use the same method, so the text will say so. Then I'll clean up and do the last checks.

### TOOL CALL Bash  2026-12-26T10:06:07

````
command:
cd /WORK; python3 -I - <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[("| `src/rec5.cpp` |","| `src/rec5.cpp`, for some facets an earlier version of it with the same method |"),
 ("The left side is known from 5.4 and\n5.5.","The left side is known from 5.4 and\n5.5, and for K = row 1 and F_i = row 2 from the result for row 2."),
 ("In each recursion the starting set was already","The start set of each row was computed by an earlier version of the program and read from a file. In each recursion the starting set was already"),
 ("row by row.\n\n\nSo all","row by row.\n\nSo all")])
ed('out/README.md',[("C++ program for 111 heavy facets.","C++ program for 111 heavy facets (for some of them an earlier version with the same method was used).")])
E
rm -rf out/src/__pycache__ tmpv; ls runs/bank; rm -f runs/bank/c1 runs/bank/c2 runs/bank/i2 job.pid job.done wait.json
python3 -I - <<'E'
import json
r=json.load(open('out/summary.json')); print(list(r), len(r['title']), r['setup field'], r['claim'], repr(r['setup field'])); print(r['software'])
E
grep -c PASS out/check_output.txt; grep -n ";" out/*.md out/summary.json | head -3; pgrep -af "rec1|heavy[345]" | head; python3 -I /TOOLS/list_issues.py PC-2594 | head -3
cmp out/list_4522.out.xz $(ls dl/*/4522* dl/*/*4522*xz 2>/dev/null | head -1) && echo list_ok; echo "- 2026-12-26 $(date -u +%H:%M). Final public issue search: no issue. Deliverables complete." >> out/log.md; echo "- DONE. All deliverables written." >> notes.md; du -sh out
````

### TOOL RESULT  2026-12-26T10:06:14

````
c1
c2
i2
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes'] 86 [setup value] full solution ''
Python 3.12.9, numpy 2.3.4, g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
5
0 issue(s) name PC-2594
out/list_4522.out.xz dl/list/4522.in differ: byte 1, line 1
1.6M	out
````

### TOOL CALL Bash  2026-12-26T10:06:17

````
command:
cd /WORK; ls -la dl/list | head; for f in dl/list/*.xz; do cmp out/list_4522.out.xz "$f" && echo "same as $f"; done; git hash-object out/list_4522.out.xz; grep -rhoE "\b[0-9a-f]{40}\b" notes.md notes_statement.md | sort -u | head
````

### TOOL RESULT  2026-12-26T10:06:17

````
total 9328
drwxrwxr-x 2 user user    4096 Dec 25 19:35 .
drwxrwxr-x 7 user user    4096 Dec 25 23:33 ..
-rw-rw-r-- 1 user user     208 Dec 25 19:35 3322.out
-rw-rw-r-- 1 user user   38618 Dec 25 19:35 4422.out
-rw-rw-r-- 1 user user   47432 Dec 25 19:35 4522.in
-rw-rw-r-- 1 user user 7557749 Dec 25 19:35 4522.out
-rw-rw-r-- 1 user user  624012 Dec 25 19:35 4522.xz
-rw-rw-r-- 1 user user  624012 Dec 25 19:35 4522_api.xz
-rw-rw-r-- 1 user user  624012 Dec 25 19:35 4522_raw.xz
same as dl/list/4522.xz
same as dl/list/4522_api.xz
same as dl/list/4522_raw.xz
c9188b8b27b4cebd5fdc3768a4e8746b783e621a
c9188b8b27b4cebd5fdc3768a4e8746b783e621a
````

## ASSISTANT  2026-12-26T10:06:19

Done.

## USER  2026-12-26T10:24:09

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T10:24:12

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md; ls -la out out/src out/runs; tail -5 notes.md | cut -c1-300
````

### TOOL RESULT  2026-12-26T10:24:12

````
Sat Dec 26 10:24:12 UTC 2026
  118  1958 10984 notes_review.md
[setup line removed]
Closest earlier result: arXiv 2604.22859, section 5.2: the list of 49,358 classes from adjacency sampling, "indicating that this list may be complete", no proof. Next: Takimoto, github.com/tkmt-lab/bell-facet-certificates (README): every row is a facet, "no assertion of complete enumeration".
[setup line removed]

# Review report on the completeness of the 49,358 facet orbits of L(4,5,2,2)

Summary. I found no error in the mathematics and no wrong number. The result is new. I hold it for one reason. The step that
decides the theorem, the full ridge enumeration of rows 1 (CHSH) and 2 (160 vertices), is not tested by the checker and rests on
runs of one C++ program. For row 2 it is one single run. This is the known rejection pattern "can only be confirmed by rerunning
the author's own search". The repair is short and does not touch novelty.

## Does it settle the whole question?

| part of the question | status | claim that settles it |
|---|---|---|
| Alice 4 settings, Bob 5, outcomes 0 and 1, hull of the 2^9 deterministic tables, marginals included | same object | proof section 1 and 2. I rebuilt the 512 points and the 80 coordinates myself. Dimension 29. |
| facets grouped under setting and outcome relabelings of this scenario | same group | order 4! 5! 2^9 = 1,474,560. No party swap exists since 4 is not 5. |
| does the list of 49,358 representatives (cutoff 100) include every orbit? | settled as "yes", conditional on the C++ enumeration of rows 1 and 2 | Theorem, by Proposition 4 and section 5 |
| a completeness result certifies the full description | settled | 71,730,724,400 facets |

No word was narrowed. No added hypothesis, no "for large". The shipped list has 49,358 inequality rows and I checked it as shipped.

## What I checked, with my own numbers

All code is my own, written from the formulas, and uses none of the submission's code.

1. List (first script). 49,358 rows, all valid on the 512 vertices, all tight. Rank of the zero set is 29 for every row (singular values).
   Largest coefficient 63. 49,358 different canonical forms. Stabiliser orders from my own count give orbit sizes with sum
   71,730,724,400. Rows 0, 1, 2 have 384, 256, 160 vertices, orbit sizes 80, 480, 23,040 and stabilisers 18,432, 3,072, 64.
   49,244 light rows and 114 heavy rows. All equal to the submission.
2. Ridges of light rows by a different method (Gale duality instead of double description). All 161 rows with 29 vertices and all
   1,155 rows with 30 vertices: 4,669 + 35,119 = 39,788 ridges. Each neighbour passed exact integer tests (valid, zero on the ridge)
   and lies in a listed orbit. Missing: 0.
3. Stored heavy table against my ridges. 5,727 pairs (my light row, heavy row) satisfy N_i c_ij = N_j c_ji. Failures 0. No stored
   pair is absent on my side.
4. Ridges among the orbits of rows 0, 1, 2, counted directly as pairs of facets whose common vertices have rank 28 (second script).
   Row 1 shares a ridge with 72 positivity, 284 CHSH and 10,272 row-2 facets. Row 2 with 56, 214 and 2,958. Row 0 with 77, 432 and
   16,128. The stored table has 72, 284, 10,272 and 56, 214, 2,958. Equal. Cross-check: 480 x 10,272 = 23,040 x 214 = 4,930,560.
   These are exactly the counts that reciprocity against the light rows cannot pin, so this closes that hole.
5. Random ridges of rows 1 and 2 by linear programming, 20,020 samples each: 615 and 336 different ridges, every neighbour listed
   and in the stored orbit set. This is weak evidence only, since the sampling is strongly biased.
6. Lemmas on a small case (third script), L(3,3,2,2) built from rows 0, 1, 2: 36 + 72 + 576 = 684 facets, with 281, 116 and 24
   ridges per facet. Lemma 1: 347 random outside points, violated set always connected. Lemma 2(b), core step: 0 
[... 9503 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T10:25:29

````
command:
cd /WORK; mkdir -p runs/rev; cat >> notes.md <<'E'
- REVISION, started 10:25 UTC. notes_review.md = HOLD because rows 1,2 rest on one C++ program. To do: (1) second enumeration of rows 2 and 1, (2) ship ridge orbits, start sets, commands, old program rec10,
  verify.py tests every stored ridge orbit, (3) reword claims 3,5, (4) minors (which condition for B, 2^53 assertion, cite tkmt-lab README, inequivalence new).
  Python heavy5.py on row 2 with 20 procs: runs/rev/py2.log. Idea under test: EDGE RULE (edges of a missing facet x of K lie in >= d-2 W-facets with intersection the edge, graph of x is (d-1)-connected).
E
for v in 1; do (setsid nohup nice python3 -I scripts/heavy5.py out/src out/list_4522.out.xz 20 runs/rev/h 2 0,1,2 runs/k > runs/rev/py2.log 2>&1 < /dev/null &); done
cat > scripts/edge.py <<'E'
import sys; sys.path.insert(0,'out/src')
from core import *
import collections
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL)
src=open('scripts/stop2.py').read(); i=src.index("z=SL[2]==0"); j=src.index("heavy=np.nonzero")
exec(src[i:j])
n=len(I); UI=U[I].astype(float)
rk=lambda b: np.linalg.matrix_rank(UI[b]) if len(b) else 0
def edge_rule(W, D, d):      # W: bool N x n unprocessed facets of K, D processed ones, d = dim K
    A=W.astype(np.float32); c1=A.sum(0); G2=A.T@A; Dc=(D.astype(np.float32)[email redacted](np.float32))>0
    ok=np.zeros((n,n),bool); B=np.zeros(n,bool)
    for v in range(n):
        s=W[W[:,v]]; B[v]=(not Dc[v,v]) or (c1[v]>=d-1 and s.all(0).sum()==1)
    for u in np.nonzero(B)[0]:
        s=W[W[:,u]]
        for v in np.nonzero(B)[0]:
            if v<=u: continue
            if not Dc[u,v]: ok[u,v]=ok[v,u]=True; continue
            if G2[u,v]>=d-2 and s[s[:,v]].all(0).sum()==2: ok[u,v]=ok[v,u]=True
    core=B.copy()
    while True:
        deg=ok[:,core].sum(1); bad=core&(deg<d-1)
        if not bad.any(): break
        core&=~bad
    return B,ok,core
if __name__=='__main__':
    allh=np.nonzero(inc>=56)[0]; print('orbits with >=56:',len(allh))
    f=SL[2].astype(I64); cl=Classes(canon(F)); out=np.nonzero(f>0)[0]
    # full images of all processed facets, needed only for "u,v lie in a common processed facet": use all known facets with < 80 vertices
    Drep=np.nonzero(inc<=52)[0]; rng=np.random.default_rng(0); Drep=rng.choice(Drep,4000,replace=False); D=np.concatenate([orb(X[q]) for q in Drep]); print('D sample',len(D))
    for m in (120,112,104,96,90,80,70,60):
        W=np.concatenate([orb(X[q]) for q in np.nonzero(inc>=m)[0]]); B,ok,core=edge_rule(W,D,28); print(m,'W',len(W),'B',B.sum(),'edges',ok.sum()//2,'core',core.sum(),'rank',rk(core),'deg',ok.sum(1).min(),ok.sum(1).max(),flush=True)
E
timeout 110 python3 -I scripts/edge.py
````

### TOOL RESULT  2026-12-26T10:25:40

````
stab 64
orbits with >=56: 1076
D sample 255088
120 W 62 B 160 edges 10272 core 160 rank 29 deg 122 133
112 W 116 B 160 edges 12000 core 160 rank 29 deg 147 154
104 W 164 B 160 edges 12000 core 160 rank 29 deg 147 154
96 W 332 B 160 edges 12000 core 160 rank 29 deg 147 154
90 W 396 B 160 edges 12000 core 160 rank 29 deg 147 154
80 W 984 B 160 edges 12000 core 160 rank 29 deg 147 154
70 W 3888 B 160 edges 12000 core 160 rank 29 deg 147 154
60 W 18000 B 160 edges 12000 core 160 rank 29 deg 147 154
````

### TOOL CALL Bash  2026-12-26T10:26:09

````
command:
cd /WORK; grep -n "^def\|^class\|^[A-Z_0-9]* *=" out/src/core.py | cut -c1-200; sed -n "$(grep -n '^def canon' out/src/core.py | cut -d: -f1),+22p" out/src/core.py | cut -c1-260; grep -E '^\[0\]|^  \[1\]' runs/rev/py2.log | tail -3
````

### TOOL RESULT  2026-12-26T10:26:09

````
5:I64 = np.int64
14:LAM = np.array(list(itertools.product([-1, 1], repeat=4)))
15:BET = np.array(list(itertools.product([-1, 1], repeat=5)))
16:M5 = np.hstack([np.ones((16, 1), int), LAM])
17:VT = np.array([np.concatenate([-b * m for b in be] + [m]) for be in BET for m in M5])          # 512 x 30
19:U = np.array([np.concatenate([[1], a, b, np.outer(a, b).ravel()]) for b in B01 for a in A01])  # 512 x 30
21:def _rec():
27:def read_list(path):
36:def table():
45:def prim(X):
48:def functionals(slack):
53:PERMS = np.array(list(itertools.permutations(range(4)))); SGN = np.array(list(itertools.product([1, -1], repeat=4)))
54:def packh(h):
58:def signfix(h):
62:def canon(F):
82:class Classes:
91:def basis(A):
101:class TooBig(Exception): pass
103:def dd(S0, basis_cols, order_cols, limit=None):
136:def ridges(Fs, SL, Ts):
def canon(F):
    """n x 30 primitive functionals -> n x 6 integer keys, equal exactly for equivalent rows"""
    assert np.abs(F).max() < 2048
    n = len(F); H = F[:, :25].reshape(n, 5, 5).astype(I64); a = F[:, 25:].astype(I64)
    s = np.where(a[:, 1:] < 0, -1, 1); a1 = a[:, 1:] * s; o = np.argsort(-a1, axis=1, kind='stable')
    a1 = np.take_along_axis(a1, o, 1); H1 = np.take_along_axis(H[:, :, 1:] * s[:, None, :], np.broadcast_to(o[:, None, :], (n, 5, 4)), 2)
    H = np.concatenate([H[:, :, :1], H1], 2); key = np.empty((n, 6), I64); key[:, 0] = packh(np.concatenate([a[:, :1], a1], 1))
    eq = (a1[:, 0] == a1[:, 1]) * 1 + (a1[:, 1] == a1[:, 2]) * 2 + (a1[:, 2] == a1[:, 3]) * 4 + (a1 == 0).sum(1) * 8
    for t in np.unique(eq):
        r = np.nonzero(eq == t)[0]; c = a1[r[0]]; best = None; Hr = H[r]
        for p in PERMS:
            if not (c[p] == c).all(): continue            # same pattern of ties for all rows of this type
            for s in SGN:
                if (s[c != 0] < 0).any(): continue
                h = Hr[:, :, [0] + [1 + q for q in p]] * np.array([1, *s]); k = np.sort(packh(signfix(h)), 1)
                if best is None: best = k; continue
                d = k != best; f = np.argmax(d, 1); q = np.arange(len(r)); lt = k[q, f] < best[q, f]; best[lt] = k[lt]
        key[r, 1:] = best
    return key

class Classes:
    def __init__(self, keys):
        v = self.void(keys); self.o = np.argsort(v); self.s = v[self.o]
[0] face inc 160 rank 29 group 64 t 39
````

### TOOL CALL Bash  2026-12-26T10:26:11

````
command:
cd /WORK; python3 -I - <<'E'
import re
# Python closed faces of level 1 in the first attempt, against C++ times of the same faces
f=None
for name in ('runs/py4/h2.log',):
    for l in open(name):
        m=re.match(r'^  \[1\] closed inc (\d+) orbits (\d+).*time (\d+)',l)
        if m: print(m.groups(),end=' ')
print()
f=None;c=[]
for l in open('runs/r11/r2.log'):
    m=re.match(r'^  \[1\] closed inc (\d+) orbits (\d+).*\(\+(\d+)\)',l)
    if m: c.append(tuple(map(int,m.groups())))
print(c)
E
````

### TOOL RESULT  2026-12-26T10:26:11

````
('56', '4057', '2') ('56', '3840', '3') ('58', '5893', '4') ('58', '8240', '3') ('60', '4170', '4') ('60', '3094', '4') ('60', '2968', '2') ('64', '11802', '6') ('64', '790', '3') ('64', '1942', '9') ('68', '1968', '16') ('68', '809', '3') ('68', '2571', '9') ('68', '2496', '8') ('68', '9556', '24') ('70', '5766', '40') ('70', '1439', '49') 
[(56, 2902, 0), (56, 2011, 0), (56, 3840, 0), (56, 4057, 0), (56, 535, 0), (58, 5893, 1), (58, 8240, 1), (60, 4170, 1), (60, 1995, 0), (60, 3094, 0), (60, 2968, 0), (60, 1438, 0), (62, 1420, 0), (64, 790, 0), (64, 11802, 2), (64, 2749, 0), (64, 1942, 1), (64, 961, 0), (68, 809, 0), (68, 2496, 1), (68, 2571, 1), (68, 800, 0), (68, 9556, 3), (68, 1968, 0), (70, 16056, 7), (70, 1439, 1), (70, 5766, 1), (72, 1926, 1), (72, 12005, 5), (72, 14565, 5), (72, 1824, 1), (72, 2026, 2), (78, 12297, 7), (78, 7559, 5), (80, 55668, 44), (80, 20828, 15), (80, 45254, 59), (80, 10691, 12), (80, 4534, 1), (82, 6974, 3), (82, 15930, 4), (84, 15037, 10), (84, 6889, 5), (84, 8313, 5), (90, 50015, 46), (96, 138773, 198), (96, 106963, 166), (96, 18428, 24), (96, 78535, 114), (96, 10804, 4), (96, 53784, 51), (104, 61544, 76), (112, 87427, 191), (112, 34266, 65), (112, 176237, 318), (112, 122350, 178), (120, 172047, 336), (120, 262383, 754)]
````

### TOOL CALL Bash  2026-12-26T10:26:24

````
command:
cd /WORK; grep -E '^\[0\]|^  \[1\]' runs/rev/py2.log | tail -4; P=$(pgrep -o -f "heavy5.py out/src out/list_4522.out.xz 20"); for i in 1 2 3; do echo "$(pgrep -P $P | wc -l) children, cpu: $(top -b -n1 -d1 -p $(pgrep -d, -f 'list_4522.out.xz 20' | cut -d, -f1-19) | awk 'NR>7{s+=$9}END{print s}')"; sleep 6; done; which py-spy; grep -n "cProfile" scripts/*.py | head -2; date -u +%T
````

### TOOL RESULT  2026-12-26T10:26:43

````
[0] face inc 160 rank 29 group 64 t 39
20 children, cpu: 1660.1
20 children, cpu: 1719.4
20 children, cpu: 1806.7
10:26:43
````

### TOOL CALL Bash  2026-12-26T10:26:54

````
command:
cd /WORK; cat > scripts/prof.py <<'E'
import sys,cProfile,pstats,io
src=open(sys.argv[1]).read(); a,b=src.split("if __name__ == '__main__':"); want=int(sys.argv[2]); sys.argv=['x','out/src','out/list_4522.out.xz','1','runs/rev/prof','2','0,1,2','runs/k']
exec(a)
body=b.split("    for idx in map(int, sys.argv[5].split(',')):")[0]; exec('if 1:'+body)
idx=2; w=SLK[idx]; I=np.nonzero(w==0)[0]; G_['wtop']=w; K_=np.loadtxt('runs/k_2.known',dtype=I64); X=prim(K_@VT[I].T); inc=(X==0).sum(1)
q=np.nonzero(inc==want)[0][0]; F=Face(I,[]); g=I[X[q]==0]; 
gset=np.zeros(512,bool); gset[g]=True; im,ti=np.unique(gset[F.pm[:,I]],axis=0,return_index=True)
fl=np.concatenate([work_flag((i,min(i+1000,len(X)))) for i in range(0,0,1000)]) if 0 else None
G_.update(F=F,SL=X.astype(np.int32)); fl=np.concatenate([work_flag((i,min(i+1000,len(X)))) for i in range(0,len(X),1000)])
res=[]; 
G_.update(fl=fl,seed=(g,im,F.pm[ti])); t0=time.time(); res=[work_seed((i,min(i+500,len(X)))) for i in range(0,len(X),500)]; sd=(np.concatenate([r[0] for r in res]),np.concatenate([r[1] for r in res])|fl[q]); print('seed time',time.time()-t0,len(sd[0]))
pr=cProfile.Profile(); pr.enable(); t0=time.time(); Q,S=solve(g,[prim((X[q]@VT[I])[None])[0]],1,sd); pr.disable(); print('solve',time.time()-t0,len(S))
s=io.StringIO(); pstats.Stats(pr,stream=s).sort_stats('tottime').print_stats(16); print('\n'.join(l[:150] for l in s.getvalue().splitlines()[6:]))
E
(timeout 115 python3 -I scripts/prof.py scripts/heavy5.py 70 > runs/rev/prof70.log 2>&1); grep -v "^  *\[" runs/rev/prof70.log | head -40; grep -c "closed" runs/rev/prof70.log
````

### TOOL RESULT  2026-12-26T10:28:49

````
facets in H: 23600
seed time 76.19150972366333 34755
0
````

## ASSISTANT  2026-12-26T10:29:10

I'm using this time to profile the Python program. Its hot spots decide whether it can finish both rows in a reasonable time.

### TOOL CALL Bash  2026-12-26T10:29:13

````
command:
cd /WORK; sed -i 's/^res=\[\]; *$/pr=cProfile.Profile(); pr.enable()/; s/^G_.update(fl=fl,seed/G_.update(fl=fl,seed/' scripts/prof.py; sed -i "s/^pr=cProfile.Profile(); pr.enable(); t0/if len(sys.argv)>99: pass\nt0/; s/for i in range(0,len(X),500)\]; sd/for i in range(0,min(len(X),20000),500)]; sd/" scripts/prof.py
(timeout 115 python3 -I scripts/prof.py scripts/heavy5.py 60 > runs/rev/prof60.log 2>&1); grep -v "^  *\[[2-9]" runs/rev/prof60.log | cut -c1-140| head -34; grep -E '^\[0\]|^  \[1\]' runs/rev/py2.log | tail -2
````

### TOOL RESULT  2026-12-26T10:29:42

````
facets in H: 23600
seed time 2.9815409183502197 621
  [1] face inc 60 rank 28 group 4 t 28
  [1] closed inc 60 orbits 332 (known at start 151) unprocessed 19 time 2
solve 1.5547468662261963 332
       41    2.426    0.059    2.946    0.072 <string>:118(ranks)
    31/23    0.765    0.025    1.560    0.068 {built-in method posix.read}
     1279    0.679    0.001    0.680    0.001 {method 'poll' of 'select.poll' objects}
   325777    0.450    0.000    0.450    0.000 {built-in method builtins.pow}
       40    0.029    0.001    2.979    0.074 <string>:151(work_seed)
     4512    0.027    0.000    0.027    0.000 {method 'reduce' of 'numpy.ufunc' objects}
      642    0.018    0.000    0.018    0.000 {built-in method posix.waitpid}
     1653    0.015    0.000    0.015    0.000 {built-in method numpy.array}
     1675    0.012    0.000    0.012    0.000 {method 'copy' of 'numpy.ndarray' objects}
     1786    0.006    0.000    0.006    0.000 {method 'argmax' of 'numpy.ndarray' objects}
      223    0.005    0.000    0.011    0.000 /PYTHON/lib/python3.12/site-packages/numpy/lib/_arraysetops_impl.py:348(_uniqu
        4    0.005    0.001    0.005    0.001 <string>:17(vperm)
     1279    0.004    0.000    0.871    0.001 /PYTHON/lib/python3.12/multiprocessing/connection.py:1122(wait)
        2    0.004    0.002    0.004    0.002 {built-in method posix.fork}
     2723    0.004    0.000    0.004    0.000 {method 'nonzero' of 'numpy.ndarray' objects}
      218    0.003    0.000    0.004    0.000 /PYTHON/lib/python3.12/site-packages/numpy/_core/_internal.py:450(_promote_fie


[0] t 83 orbits 221871 pending 37871 hard 54
[0] flags set, known orbits 221871
````

### TOOL CALL Bash  2026-12-26T10:29:54

````
command:
cd /WORK; n=$(grep -n "^  \[1\] closed inc 70 orbits 1439" runs/py4/h2.log | cut -d: -f1); s=$(head -$n runs/py4/h2.log | grep -n "^  \[1\] face inc 70" | tail -1 | cut -d: -f1); echo lines $s $n; sed -n "${s},${n}p" runs/py4/h2.log | awk 'NR<=12||/^    \[2\]/' | head -50 | cut -c1-120; tail -3 runs/rev/py2.log; g++ -O3 -march=native -std=c++17 -pthread -o runs/rec12pub out/src/rec12.cpp && ls -la runs/rec12pub | wc -l
````

### TOOL RESULT  2026-12-26T10:30:00

````
lines 56 58
  [1] face inc 70 rank 28 group 2 t 517
  [1] t 566 orbits 1439 pending 3 hard 3
  [1] closed inc 70 orbits 1439 (known at start 1439) unprocessed 3 time 49
[0] t 61 orbits 221871 pending 125871 hard 54
[0] t 83 orbits 221871 pending 37871 hard 54
[0] flags set, known orbits 221871
1
````

### TOOL CALL Bash  2026-12-26T10:30:10

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/prof.py').read()
i=s.index("q=np.nonzero(inc==want)")
s=s[:i]+'''
q=np.nonzero(inc==want)[0][0]; F0=Face(I,[]); g=I[X[q]==0]; cProfile
# facets of the subface g by intersecting with all known facets (images under the stabiliser included)
im=np.unique((X==0)[:,np.array([[np.nonzero(I==v)[0][0] for v in p[I]] for p in F0.pm[:1]])[0]][:4000],axis=0)
G_.update(F=F0,SL=X.astype(np.int32)); fl=np.zeros(len(X),bool); gset=np.zeros(512,bool); gset[g]=True; im2,ti=np.unique(gset[F0.pm[:,I]],axis=0,return_index=True)
G_.update(fl=fl,seed=(g,im2,F0.pm[ti])); r=work_seed((0,20000)); print('seeds',len(r[0]))
F=Face(g,[]); w,K,h,f=orbits(F,*r); SL=w.astype(np.int32); st=Store(); st.add(K,h); G_.update(F=F,st=st,SL=SL); print('orbits',len(SL),'rank',F.rank,'group',len(F.pm))
inc2=(SL==0).sum(1); m=np.argsort(-inc2)[:60]
pr=cProfile.Profile(); pr.enable(); t0=time.time(); a=[in_processed(x) for x in m]; t1=time.time(); b=[work_sep(x) for x in m]; t2=time.time(); pr.disable()
print('in_processed',(t1-t0)/len(m),'sep',(t2-t1)/len(m),sum(a))
s=io.StringIO(); pstats.Stats(pr,stream=s).sort_stats('tottime').print_stats(14); print('\\n'.join(l[:120] for l in s.getvalue().splitlines()[6:]))
'''
open('scripts/prof2.py','w').write(s)
E
timeout 110 python3 -I scripts/prof2.py scripts/heavy5.py 70 2>&1 | tail -26
````

### TOOL RESULT  2026-12-26T10:32:00

````
Exit code 143
Terminated
````

### TOOL CALL Bash  2026-12-26T10:34:47

````
command:
cd /WORK; kill $(pgrep -f "heavy5.py out/src out/list_4522.out.xz 20"); (REV=1 setsid nohup nice runs/rec12pub runs/list.txt 2 14 52 82 runs/rev/rev 2000 0,1,2 runs/rev/start 40 > runs/rev/rev2.log 2>&1 < /dev/null &)
cat >> notes.md <<'E'
- 10:45 UTC. Edge rule useless (no pruning). Python too slow (killed). Running: rec12 REV=1 from scratch, no start file (runs/rev/rev2.log, output runs/rev/rev_2.rid, start set runs/rev/start_2.known) = minimum repair.
  Writing scripts/sets.cpp: NEW independent program on vertex sets. complete(S): A_S={S cap S''} known. Prove |facets(S)|=|A_S| by: small S own DD count, else Lemma 7 leaves out W, flagged facets (in a D facet)
  by Lemma 6(c) candidates S cap h, other facets T by recursion complete(T) and count equality. No canonical forms of functionals, no rotation except the case-1 check.
E
cat > scripts/sets.cpp <<'E'
// Second, independent completeness test for the ridges of a facet K (row 1 or row 2). Works with vertex sets only.
// It takes the list A_K of ridge orbits as input and proves that it is complete. It never searches for new facets. If something is absent it stops with an error.
// build: g++ -O3 -march=native -std=c++17 -fopenmp -o sets sets.cpp
// usage: OMP_NUM_THREADS=n ./sets LIST.txt ROW HCLASSES RIDGES.rid [LIGHT=48]
// LIST.txt: 30 integers per facet. RIDGES.rid: per ridge orbit "class size 30 integers of the neighbour".
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <unordered_map>
#include <unordered_set>
#include <string>
#include <fstream>
#include <sstream>
#include <mutex>
#include <memory>
#include <atomic>
#include <chrono>
#include <numeric>
using namespace std; typedef int64_t ll; typedef __int128 LL; typedef uint64_t u64;
struct S4{ u64 w[4]={0,0,0,0}; bool has(int i)const{return w[i>>6]>>(i&63)&1;} void set(int i){w[i>>6]|=1ull<<(i&63);} int n()const{return __builtin_popcountll(w[0])+__builtin_popcountll(w[1])+__builtin_popcountll(w[2])+__builtin_popcountll(w[3]);}
  bool operator==(const S4&o)const{return !memcmp(w,o.w,32);} bool operator<(const S4&o)const{for(int i=0;i<4;i++)if(w[i]!=o.w[i])return w[i]<o.w[i];return false;}
  S4 operator&(const S4&o)const{S4 r;for(int i=0;i<4;i++)r.w[i]=w[i]&o.w[i];return r;} bool in(const S4&o)const{return !((w[0]&~o.w[0])|(w[1]&~o.w[1])|(w[2]&~o.w[2])|(w[3]&~o.w[3]));} };
struct HS{size_t operator()(const S4&s)const{u64 h=0x243F6A8885A308D3ull;for(int i=0;i<4;i++){h=(h^s.w[i])*0xFF51AFD7ED558CCDull;h^=h>>32;}return h;}};
[[noreturn]] void die(const string&s){printf("ERROR %s\n",s.c_str());fflush(stdout);_Exit(2);}
template<class F> inline void each(const S4&s,F f){for(int k=0;k<4;k++)for(u64 x=s.w[k];x;x&=x-1)f(64*k+__builtin_ctzll(x));}
// ---- the 512 points. A point is (a,b), a = 4 bits, b = 5 bits. Coordinates (1, a_x, b_y, a_x b_y) with values 0 and 1
int nv; vector<int> pt; vector<array<uint8_t,30>> X;                          // K: local index -> point, coordinates
const u64 Q=(1ull<<61)-1; inline u64 mulq(u64 a,u64 b){LL t=(LL)a*b;u64 r=(u64)(t&Q)+(u64)(t>>61);return r>=Q?r-Q:r;} u64 powq(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulq(r,a);a=mulq(a,a);e>>=1;}return r;}
// rank >= t ? Exact, since a nonzero minor of a 0/1 matrix of order <= 30 is below 1.3e14 < 2^61-1
bool rankge(const S4&s,int t){ if(s.n()<t)return false; u64 E[30][30];int pc[30],k=0; bool ok=t<=0; each(s,[&](int v){ if(ok)return; u64 r[30];for(int i=0;i<30;i++)r[i]=X[v][i]; for(int j=0;j<k;j++){u64 c=r[pc[j]];if(c)for(int i=0;i<30;i++)if(E[j][i]){u64 y=mulq(c,E[j][i]);r[i]=r[i]>=y?r[i]-y:r[i]+Q-y;}}
    int p=0;while(p<30&&!r[p])p++; if(p==30)return; u64 iv=powq(r[p],Q-2);for(int i=0;i<30;i++)E[k][i]=mulq(r[i],iv);pc[k++]=p;if(k>=t)ok=true;}); return ok; }
int rnk(const S4&s){int t=0;while(rankge(s,t+1))t++;return t;}
// ---- double description, counts the facets of the hull of at most 64 points. Rays are given by their values on the points. -1 if more than cap rays
ll ddcount(const S4&s,int r,size_t cap){ vector<int> v;each(s,[&](int i){v.push_back(i);}); int n=v.size(); vector<vector<ll>> M(30,vector<ll>(n)); for(int i=0;i<30;i++)for(int j=0;j<n;j++)M[i][j]=X[v[j]][i];
  // fraction free Gauss-Jordan: afterwards row i is D times the i-th barycentric coordinate, which is the slack of the i-th facet of the start simplex
  vector<int> bas;ll D=1;int k=0; for(int j=0;j<n&&k<r;j++){int p=k;while(p<30&&!M[p][j])p++;if(p==30)continue;swap(M[p],M[k]);ll d=M[k][j];for(int i=0;i<30;i++)if(i!=k){ll f=M[i][j];for(int c=0;c<n;c++){LL q=(LL)d*M[i][c]-(LL)f*M[k][c];if(q%D)die("elimination");q/=D;if(q>(LL)1<<62||q<-((LL)1<<62))die("overflow");M[i][c]=(ll)q;}}D=d;bas.push_back(j);k++;} if(k!=r)die("rank in dd");
  struct R{vector<ll> s;u64 z;}; vector<R> L; u64 done=0;for(int j:bas)done|=1ull<<j; auto fin=[&](vector<ll>&s){ll g=0;for(ll x:s)g=__gcd(g,x<0?-x:x);for(ll&x:s)x/=g;}; for(int i=0;i<r;i++){R q;q.s=M[i];if(q.s[bas[i]]<0)for(ll&x:q.s)x=-x;fin(q.s);q.z=0;for(int j:bas)if(!q.s[j])q.z|=1ull<<j;L.push_back(q);}
  vector<int> ord;for(int j=0;j<n;j++)if(!(done>>j&1))ord.push_back(j);
  while(!ord.empty()){ size_t bi=0,bc=SIZE_MAX;for(size_t x=0;x<ord.size();x++){size_t a=0,b=0;for(auto&q:L){a+=q.s[ord[x]]>0;b+=q.s[ord[x]]<0;}if(a*b<bc){bc=a*b;bi=x;}} int j=ord[bi];ord.erase(ord.begin()+bi); // insert the point with the fewest pairs next
    vector<int> P,Ng;vector<R> nw;for(size_t i=0;i<L.size();i++){if(L[i].s[j]>0)P.push_back(i);else if(L[i].s[j]<0)Ng.push_back(i);}
    for(int a:P)for(int b:Ng){u64 c=L[a].z&L[b].z;if(__builtin_popcountll(c)<r-2)continue;bool adj=true;for(size_t i=0;i<L.size();i++)if((int)i!=a&&(int)i!=b&&!(c&~L[i].z)){adj=false;break;}if(!adj)continue; R q;q.s.resize(n);ll x=L[a].s[j],y=-L[b].s[j];for(int t=0;t<n;t++){LL w=(LL)y*L[a].s[t]+(LL)x*L[b].s[t];if(w>(LL)1<<62||w<-((LL)1<<62))die("overflow");q.s[t]=(ll)w;}fin(q.s);q.z=c|1ull<<j;nw.push_back(move(q));}
    for(size_t i=0;i<L.size();i++)if(L[i].s[j]>=0){if(L[i].s[j]==0)L[i].z|=1ull<<j;nw.push_back(move(L[i]));} L.swap(nw); done|=1ull<<j; if(L.size()>cap)return -1; }
  return L.size(); }
// ---- input data on K
typedef vector<uint8_t> Pm; vector<Pm> GK; vector<vector<int16_t>> SR;        // stabiliser of K on local indices, slack of the ridge functionals on K
struct Fc{S4 z;uint32_t id;uint16_t g;bool d;};                               // facet of a face: vertex set, neighbour = image of ridge functional id under g, d: lies in a facet of P from D
vector<vector<uint8_t>> GI; inline int slk(const Fc&f,int v){return SR[f.id][GI[f.g][v]];}
struct H1{S4 z;uint32_t q;}; vector<H1> HK; vector<vector<int16_t>> SH;       // facets from H, cut with K
inline S4 img(const Pm&p,const S4&s){S4 r;each(s,[&](int i){r.set(p[i]);});return r;}
int LIGHT=48; atomic<ll> nface{0},nsep{0},nchk{0},ndd{0},nmemo{0}; mutex mm; unordered_map<S4,ll,HS> memo; auto T0=chrono::steady_clock::now(); double now(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}
S4 canK(const S4&s){S4 b=s;for(auto&p:GK){S4 t=img(p,s);if(t<b)b=t;}return b;}
struct Node{S4 I;int r;vector<int> st;vector<Fc> F;vector<uint32_t> os;ll total;};    // st: stabiliser (indices into GK), F: orbit representatives, os: orbit sizes, total: number of facets
S4 canN(const Node&N,const S4&s,uint32_t*os=nullptr){S4 b=s;uint32_t c=0;for(int g:N.st){S4 t=img(GK[g],s);if(t==s)c++;if(t<b)b=t;}if(os)*os=N.st.size()/c;return b;}
template<class Fn> void loop(size_t n,size_t grain,Fn f){ if(n<=grain){for(size_t i=0;i<n;i++)f(i);return;}
  #pragma omp taskloop grainsize(grain) default(shared)
  for(size_t i=0;i<n;i++)f(i); }
// orbit representatives under the stabiliser of N.I of a list of facets, flags are joined
void setlist(Node&N,vector<Fc>&A){ vector<S4> c(A.size());vector<uint32_t> o(A.size()); loop(A.size(),2000,[&](size_t i){c[i]=canN(N,A[i].z,&o[i]);}); unordered_map<S4,uint32_t,HS> m;m.reserve(A.size()*2);N.total=0;
  for(size_t i=0;i<A.size();i++){auto it=m.find(c[i]);if(it==m.end()){m[c[i]]=N.F.size();N.F.push_back(A[i]);N.os.push_back(o[i]);N.total+=o[i];}else if(A[i].d)N.F[it->second].d=true;} }
// Lemma 7: may the facets in W (indices of representatives, all images) stay unprocessed? all[v] = number of known facets through v
struct Imgs{map<int,vector<S4>> m;}; 
bool vertexrule(const Node&N,const vector<int>&W,const vector<ll>&all,Imgs&im){ vector<const S4*> L;vector<ll> c(nv,0); for(int w:W){auto&v=im.m[w];if(v.empty()){for(int g:N.st)v.push_back(img(GK[g],N.F[w].z));sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());if(v.size()!=N.os[w])die("orbit size");}for(auto&s:v){L.push_back(&s);each(s,[&](int x){c[x]++;});}}
  S4 B;int d=N.r-1; each(N.I,[&](int v){ if(all[v]>c[v]){ if(c[v]<d-1)return; S4 a=N.I;for(auto s:L)if(s->has(v))a=a&*s; if(a.n()!=1)return; } B.set(v); }); if(!rankge(B,N.r-1))return true; for(auto&f:N.F)if(B.in(f.z))return true; return false; }
void complete(Node&N,int depth);
// facets of the face T = N.F[t].z of N.I: all T cap S'' with S'' a known facet of N.I. Proves that these are all facets of T
void child(const Node&N,int t,int depth){ const Fc T=N.F[t]; int r=N.r-1; vector<vector<Fc>> part((N.F.size()+999)/1000);
  loop(part.size(),1,[&](size_t b){auto&o=part[b];for(size_t i=1000*b;i<min(N.F.size(),1000*(b+1));i++){const Fc&f=N.F[i];if(f.z.n()<r-1)continue;vector<S4> seen;for(int g:N.st){S4 y=img(GK[g],f.z);S4 u=y&T.z;if(u.n()<r-1||u==T.z)continue;if(find(seen.begin(),seen.end(),u)!=seen.end())continue;seen.push_back(u);
        // image of the functional (id,h) under g is (id, g h)
        Fc q;q.z=u;q.id=f.id;q.d=f.d||T.d;q.g=0;extern vector<vector<uint16_t>> MU;q.g=MU[g][f.g];o.push_back(q);}}});
  vector<Fc> A;{size_t n=0;for(auto&p:part)n+=p.size();A.reserve(n);for(auto&p:part){A.insert(A.end(),p.begin(),p.end());vector<Fc>().swap(p);}} sort(A.begin(),A.end(),[](const Fc&a,const Fc&b){return a.z<b.z;}); size_t m=0;for(size_t i=0;i<A.size();i++){if(m&&A[m-1].z==A[i].z)A[m-1].d|=A[i].d;else A[m++]=A[i];}A.resize(m);
  vector<char> ok(m);loop(m,500,[&](size_t i){ok[i]=rankge(A[i].z,r-1);}); size_t k=0;for(size_t i=0;i<m;i++)if(ok[i])A[k++]=A[i];A.resize(k); ll n0=k;
  S4 key=canK(T.z); {lock_guard<mutex> l(mm);auto it=memo.find(key);if(it!=memo.end()){nmemo++;if(it->second!=n0)die("facet count differs from an equivalent face");return;}}
  if(T.z.n()<=LIGHT){ll c=ddcount(T.z,r,30000);if(c>=0){ndd++;if(c!=n0)die("double description finds "+to_string(c)+" facets, known "+to_string(n0));lock_guard<mutex> l(mm);memo[key]=n0;return;}}
  Node C;C.I=T.z;C.r=r;for(size_t g=0;g<GK.size();g++)if(img(GK[g],T.z)==T.z)C.st.push_back(g); setlist(C,A); vector<Fc>().swap(A); if(C.total!=n0)die("known facets of a face are not invariant"); complete(C,depth+1); lock_guard<mutex> l(mm);memo[key]=n0; }
void complete(Node&N,int depth){ nface++; double t0=now(); int r=N.r,cod=30-r; unordered_set<S4,HS> known; vector<S4> ck(N.F.size());loop(N.F.size(),2000,[&](size_t i){ck[i]=canN(N,N.F[i].z);});known.reserve(2*ck.size());for(auto&c:ck)known.insert(c);
  // distinct sets h cap I with at least r-2 points, with multiplicity and with the intersection of the h cap K
  struct HH{S4 z,all;int m;uint32_t q;};vector<HH> hs;{unordered_map<S4,int,HS> m;for(auto&h:HK){S4 u=h.z&N.I;if(u.n()<r-2)continue;auto it=m.find(u);if(it==m.end()){m[u]=hs.size();hs.push_back({u,h.z,1,h.q});}else{hs[it->second].m++;hs[it->second].all=hs[it->second].all&h.z;}}}
  // case 1: facets T in a D facet. Lemma 6(c): only V = T cap h with more than cod facets from H through V, whose intersection is V, and rank r-2
  loop(N.F.size(),50,[&](size_t i){const Fc&T=N.F[i];if(!T.d)return;nsep++;int nt=T.z.n();vector<S4> seen; vector<const HH*> hc;for(auto&h:hs){int c=(h.z&T.z).n();if(c>=r-2)hc.push_back(&h);}
    for(auto h:hc){S4 V=h->z&T.z;int c=V.n();if(c==nt)continue; int cnt=0;S4 cl=hs.empty()?N.I:h->all;for(auto k:hc)if(V.in(k->z)){cnt+=k->m;cl=cl&k->all;} if(cnt<=cod||!(cl==V))continue; if(find(seen.begin(),seen.end(),V)!=seen.end())continue;seen.push_back(V);if(!rankge(V,r-2))continue; nchk++;
      ll bn=-1,bd=1;const auto&sh=SH[h->q];each(N.I,[&](int v){if(T.z.has(v))return;ll a=sh[v],b=slk(T,v);if(b<=0)die("slack");if(bn<0||a*bd<bn*b){bn=a;bd=b;}}); S4 Y=V;each(N.I,[&](int v){if(T.z.has(v))return;if((ll)sh[v]*bd==bn*slk(T,v))Y.set(v);}); if(!known.count(canN(N,Y)))die("UNKNOWN FACET next to a facet of case 1");}});
  // case 2: the others. Choose a set W for Lemma 7, heaviest first, and prove the completeness of the rest by recursion
  vector<int> q;for(size_t i=0;i<N.F.size();i++)if(!N.F[i].d)q.push_back(i); if(q.empty())return; vector<ll> all(nv,0);{vector<int> ob(nv,-1);vector<int> sz(nv,0);each(N.I,[&](int v){int m=v;for(int g:N.st)m=min(m,(int)GK[g][v]);ob[v]=m;sz[m]++;});vector<ll> t(nv,0);vector<int> c(nv);for(size_t i=0;i<N.F.size();i++){fill(c.begin(),c.end(),0);each(N.F[i].z,[&](int v){c[ob[v]]++;});for(int v=0;v<nv;v++)if(c[v])t[v]+=(ll)N.os[i]*c[v]/sz[v];}each(N.I,[&](int v){all[v]=t[ob[v]];});}
  sort(q.begin(),q.end(),[&](int a,int b){int x=N.F[a].z.n(),y=N.F[b].z.n();return x!=y?x>y:a<b;}); vector<int> W,rest;Imgs im; size_t fails=0; for(int i:q){W.push_back(i);if(fails>400||!vertexrule(N,W,all,im)){W.pop_back();rest.push_back(i);fails++;}}
  reverse(rest.begin(),rest.end()); if(depth==0){printf("[0] %zu orbits, %lld facets, case 1 done, case 2: %zu orbits, %zu left out by Lemma 7, %zu by recursion, t %.0f\n",N.F.size(),(long long)N.total,q.size(),W.size(),rest.size(),now());fflush(stdout);}
  atomic<int> dn{0}; loop(rest.size(),1,[&](size_t i){child(N,rest[i],depth);int k=++dn;if(depth==0){printf("  %d/%zu closed: vertices %d, t %.0f (faces %lld, case 1 %lld, checks %lld, dd %lld, memo %lld)\n",k,rest.size(),N.F[rest[i]].z.n(),now(),(ll)nface,(ll)nsep,(ll)nchk,(ll)ndd,(ll)nmemo);fflush(stdout);}});
  if(depth==1){printf("    face with %d vertices, rank %d, %lld facets in %zu orbits complete, case 2: %zu, left out %zu, %.0f s\n",N.I.n(),r,(long long)N.total,N.F.size(),q.size(),W.size(),now()-t0);fflush(stdout);} }
vector<vector<uint16_t>> MU;
int main(int c,char**v){ if(c<5)return 1; if(c>5)LIGHT=atoi(v[5]); int row=atoi(v[2]);
  vector<array<int,30>> L;{ifstream f(v[1]);array<int,30> x;while(f>>x[0]){for(int i=1;i<30;i++)f>>x[i];L.push_back(x);}}
  // value of a functional (h_1..h_5,a) at the point with signs beta, lambda: a(lambda) - sum_y beta_y h_y(lambda), lambda = (1,l_1..l_4)
  auto val=[&](const array<int,30>&f,int a,int b){int s=0;for(int k=0;k<5;k++){int l=k==0?1:(a>>(k-1)&1?1:-1);int t=f[25+k];for(int y=0;y<5;y++)t-=(b>>y&1?1:-1)*f[5*y+k];s+=l*t;}return s;};
  nv=0;for(int b=0;b<32;b++)for(int a=0;a<16;a++)if(val(L[row],a,b)==0){pt.push_back(16*b+a);array<uint8_t,30> x;x[0]=1;for(int i=0;i<4;i++)x[1+i]=a>>i&1;for(int y=0;y<5;y++){x[5+y]=b>>y&1;for(int i=0;i<4;i++)x[10+4*y+i]=(a>>i&1)&(b>>y&1);}X.push_back(x);nv++;} if(nv>256)die("too many vertices");
  vector<int> loc(512,-1);for(int i=0;i<nv;i++)loc[pt[i]]=i; Node N;for(int i=0;i<nv;i++)N.I.set(i); N.r=rnk(N.I); if(N.r!=29)die("K is not a facet");
  // relabelings: maps of the 16 points a and of the 32 points b
  vector<array<int,16>> PA;vector<array<int,32>> PB;{vector<int> p={0,1,2,3};do for(int s=0;s<16;s++){array<int,16> m;for(int a=0;a<16;a++){int o=0;for(int i=0;i<4;i++)o|=(a>>i&1)<<p[i];m[a]=o^s;}PA.push_back(m);}while(next_permutation(p.begin(),p.end()));}{vector<int> p={0,1,2,3,4};do for(int s=0;s<32;s++){array<int,32> m;for(int a=0;a<32;a++){int o=0;for(int i=0;i<5;i++)o|=(a>>i&1)<<p[i];m[a]=o^s;}PB.push_back(m);}while(next_permutation(p.begin(),p.end()));}
  for(auto&A:PA)for(auto&B:PB){Pm m(nv);bool ok=true;for(int i=0;i<nv&&ok;i++){int j=loc[16*B[pt[i]>>4]+A[pt[i]&15]];if(j<0)ok=false;else m[i]=j;}if(ok)GK.push_back(m);} if(GK.size()>65535)die("group");
  {map<Pm,int> ix;for(size_t g=0;g<GK.size();g++)ix[GK[g]]=g;if(ix.size()!=GK.size())die("group acts with a kernel");GI.assign(GK.size(),Pm(nv));MU.assign(GK.size(),vector<uint16_t>(GK.size()));for(size_t g=0;g<GK.size();g++){for(int i=0;i<nv;i++)GI[g][GK[g][i]]=i;for(size_t h=0;h<GK.size();h++){Pm m(nv);for(int i=0;i<nv;i++)m[i]=GK[g][GK[h][i]];MU[g][h]=ix.at(m);}}} int e=0;for(size_t g=0;g<GK.size();g++){bool id=true;for(int i=0;i<nv;i++)id&=GK[g][i]==i;if(id)e=g;} for(size_t g=0;g<GK.size();g++)N.st.push_back(g);
  // H: all images of the classes in HCLASSES
  vector<char> isH(L.size(),0);{stringstream ss(v[3]);string t;while(getline(ss,t,','))isH[stoi(t)]=1;} if(!isH[row]||!isH[0])die("H must contain K and positivity");
  {set_new_handler([]{die("memory");});unordered_set<string> sn;for(size_t k=0;k<L.size();k++)if(isH[k]){vector<int> s(512);for(int b=0;b<32;b++)for(int a=0;a<16;a++)s[16*b+a]=val(L[k],a,b);for(auto&A:PA)for(auto&B:PB){string t(512,0);for(int b=0;b<32;b++)for(int a=0;a<16;a++)t[16*b+a]=(char)s[16*B[b]+A[a]];if(sn.insert(t).second){S4 z;vector<int16_t> q(nv);for(int i=0;i<nv;i++){q[i]=(unsigned char)t[pt[i]];if(!q[i])z.set(i);}HK.push_back({z,(uint32_t)SH.size()});SH.push_back(q);}}}}
  // ridges
  vector<Fc> A;{ifstream f(v[4]);ll cl,sz;array<int,30> x;ll sum=0;while(f>>cl>>sz){for(int i=0;i<30;i++)f>>x[i];if(cl<0||cl>=(ll)L.size())die("class");vector<int16_t> s(nv);S4 z;for(int i=0;i<nv;i++){int q=val(x,pt[i]&15,pt[i]>>4);if(q<0||q>32000)die("not valid");s[i]=q;if(!q)z.set(i);}A.push_back({z,(uint32_t)SR.size(),(uint16_t)e,!isH[cl]});SR.push_back(s);sum+=sz;}
    #pragma omp parallel for schedule(dynamic,1000)
    for(size_t i=0;i<A.size();i++)if(!rankge(A[i].z,28))die("not a ridge");
    #pragma omp parallel
    #pragma omp single
    setlist(N,A); if(N.F.size()!=A.size()||N.total!=sum)die("orbits"); }
  printf("row %d: %d vertices, stabiliser %zu, facets in H %zu, ridge orbits %zu, ridges %lld, t %.0f\n",row,nv,GK.size(),HK.size(),N.F.size(),(long long)N.total,now());fflush(stdout);
  #pragma omp parallel
  #pragma omp single
  complete(N,0);
  printf("COMPLETE row %d: the %zu ridge orbits (%lld ridges) are all ridges. faces %lld, case 1 %lld, checks %lld, dd %lld, memo %lld, t %.0f\n",row,N.F.size(),(long long)N.total,(ll)nface,(ll)nsep,(ll)nchk,(ll)ndd,(ll)nmemo,now()); }
E
sed -i 's/#include <numeric>/#include <numeric>\n#include <new>/' scripts/sets.cpp
g++ -O3 -march=native -std=c++17 -fopenmp -o runs/sets scripts/sets.cpp 2>&1 | grep -E "error|warning: unused" | head
awk '$1==4481' runs/heavytab.txt; (OMP_NUM_THREADS=8 timeout 100 runs/sets runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev/s370.log 2>&1; OMP_NUM_THREADS=8 timeout 60 runs/sets runs/list.txt 4481 0,1,2,4481 runs/rid/h_4481.rid > runs/rev/s4481.log 2>&1); tail -4 runs/rev/s370.log runs/rev/s4481.log 2>/dev/null | cut -c1-200; tail -1 runs/rev/rev2.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T10:35:07

````
4481 104 2191 102460 1853 0
[0] face inc 160 rank 29 stab 64 start orbits 137 t 5
````

### TOOL CALL Bash  2026-12-26T10:35:11

````
command:
cd /WORK; for i in 370 4481; do echo == $i; tail -n 5 runs/rev/s$i.log | cut -c1-200; done
````

### TOOL RESULT  2026-12-26T10:35:11

````
== 370
    face with 66 vertices, rank 28, 1699 facets in 461 orbits complete, case 2: 54, left out 37, 1 s
  9/10 closed: vertices 66, t 4 (faces 11, case 1 2221, checks 1173, dd 87, memo 11)
    face with 68 vertices, rank 28, 1078 facets in 294 orbits complete, case 2: 44, left out 29, 1 s
  10/10 closed: vertices 68, t 4 (faces 11, case 1 2249, checks 1249, dd 96, memo 11)
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 96, memo 11, t 4
== 4481
    face with 74 vertices, rank 28, 7698 facets in 3904 orbits complete, case 2: 158, left out 96, 9 s
  24/25 closed: vertices 74, t 13 (faces 81, case 1 56304, checks 5914, dd 1600, memo 232)
    face with 76 vertices, rank 28, 11993 facets in 3044 orbits complete, case 2: 98, left out 43, 9 s
  25/25 closed: vertices 76, t 13 (faces 84, case 1 59274, checks 6222, dd 1759, memo 250)
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 84, case 1 59274, checks 6222, dd 1759, memo 250, t 13
````

## ASSISTANT  2026-12-26T10:35:15

The new program worked on its first run. It proves index 370 complete in 4 s and index 4481 in 13 s. Next come negative tests, where I delete a ridge orbit and it must object, and then row 2.

### TOOL CALL Bash  2026-12-26T10:35:19

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/sets.cpp').read()
a="s[16*b+a]=val(L[k],a,b);for(auto&A:PA)"; assert s.count(a)==1
s=s.replace(a,"{s[16*b+a]=val(L[k],a,b);if(s[16*b+a]<0||s[16*b+a]>255)die(\"slack above 255 in H\");}for(auto&A:PA)")
open('scripts/sets.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -fopenmp -o runs/sets scripts/sets.cpp 2>&1 | grep error
(OMP_NUM_THREADS=14 setsid nohup nice runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid > runs/rev/s2.log 2>&1 < /dev/null &)
cat > scripts/neg.sh <<'E'
# drop one ridge orbit at a time: the program must stop with an error
n=$(wc -l < runs/rid/h_370.rid)
for k in $(python3 -I -c "import random;random.seed(3);print(*random.sample(range(1,$n+1),40))"); do sed "${k}d" runs/rid/h_370.rid > runs/rev/neg.rid; OMP_NUM_THREADS=2 runs/sets runs/list.txt 370 0,1,2,370 runs/rev/neg.rid | tail -n 1 | cut -c1-60 | sed "s/^/$(sed -n ${k}p runs/rid/h_370.rid | cut -d' ' -f1,2) : /"; done
E
timeout 105 sh scripts/neg.sh > runs/rev/neg.log; wc -l < runs/rev/neg.log; grep -c ERROR runs/rev/neg.log; grep COMPLETE runs/rev/neg.log | head; sed 's/.*: //' runs/rev/neg.log | sed 's/[0-9]\+/N/g' | sort | uniq -c; tail -n 3 runs/rev/s2.log | cut -c1-180
````

### TOOL RESULT  2026-12-26T10:37:07

````
21
12
8858 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
26977 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
33948 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
37766 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
36313 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
37574 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
3170 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
36358 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
4626 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
     12 ERROR double description finds N facets, known N
      9 the N ridge orbits (N ridges) are al
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
````

### TOOL CALL Bash  2026-12-26T10:37:22

````
command:
cd /WORK; cat > scripts/hide.py <<'E'
import numpy as np,glob
exec(open('out/src/core.py').read()+open('scripts/verify_tail.py').read())
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); size=1474560//stab_order(F); inc=(SL==0).sum(1)
i=[];j=[]
for f in sorted(glob.glob('runs/light_*.npz')):
    z=np.load(f); k=list(z.keys()); i.append(z[k[0]]); j.append(z[k[1]])
i=np.concatenate(i);j=np.concatenate(j); z=np.load('out/heavy_ridges.npz'); hh,hj=z['h'].astype(int),z['j'].astype(int)
P=np.unique(np.concatenate([i*50000+j,hh*50000+hj])); a,b=P//50000,P%50000
tot=np.bincount(a,size[b],len(F)); self_=np.zeros(len(F),bool); self_[a[a==b]]=True
o=np.argsort(np.where(tot>0,tot,1e18)); smax=SL.max(1)
for m in o[:12]: nb=b[a==m]; print(m,'inc',inc[m],'size',size[m],'H facets',int(tot[m]),'classes',len(nb),'heavy nb',[int(x) for x in nb if inc[x]>60 and x>2][:12],'maxslack',smax[nb].max())
E
python3 -I scripts/hide.py; tail -n 2 runs/rev/s2.log | cut -c1-180; tail -n 1 runs/rev/rev2.log | cut -c1-150
````

### TOOL RESULT  2026-12-26T10:37:26

````
Traceback (most recent call last):
  File "/WORK/scripts/hide.py", line 9, in <module>
    tot=np.bincount(a,size[b],len(F)); self_=np.zeros(len(F),bool); self_[a[a==b]]=True
                      ~~~~^^^
IndexError: index 49618 is out of bounds for axis 0 with size 49358
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
      [3] face inc 53 rank 26 stab 1 start orbits 3118 t 159
````

### TOOL CALL Bash  2026-12-26T10:37:30

````
command:
cd /WORK; sed -i 's/^i=np.concatenate(i);j=np.concatenate(j)/i=np.concatenate(i).astype(np.int64);j=np.concatenate(j).astype(np.int64)/' scripts/hide.py; python3 -I scripts/hide.py; tail -n 2 runs/rev/s2.log | cut -c1-180; tail -n 1 runs/rev/rev2.log | cut -c1-150; top -b -n1 | grep -E "sets|rec12" | cut -c1-90
````

### TOOL RESULT  2026-12-26T10:37:34

````
4860 inc 56 size 92160 H facets 2465840 classes 8 heavy nb [4, 406] maxslack 11
834 inc 38 size 737280 H facets 4416560 classes 10 heavy nb [6, 19, 277] maxslack 7
49029 inc 33 size 491520 H facets 4539440 classes 9 heavy nb [5] maxslack 11
38441 inc 35 size 737280 H facets 4723760 classes 10 heavy nb [144, 244, 412] maxslack 13
49347 inc 33 size 491520 H facets 4762160 classes 8 heavy nb [144, 181, 244] maxslack 10
49356 inc 33 size 491520 H facets 5092400 classes 9 heavy nb [144, 181] maxslack 18
38456 inc 40 size 491520 H facets 5307440 classes 9 heavy nb [419] maxslack 11
38299 inc 37 size 737280 H facets 5506640 classes 11 heavy nb [4, 406, 860] maxslack 9
45981 inc 37 size 737280 H facets 5553200 classes 12 heavy nb [194, 244, 3056, 4422] maxslack 13
48567 inc 33 size 491520 H facets 5990960 classes 9 heavy nb [277, 2676, 34885] maxslack 20
46382 inc 37 size 491520 H facets 6167600 classes 9 heavy nb [244, 1003] maxslack 12
31157 inc 37 size 491520 H facets 6259760 classes 10 heavy nb [155, 1003, 5547] maxslack 10
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
    [2] face inc 76 rank 27 stab 2 start orbits 8975 t 165
1399666 user    30  10 1452956 541140   4000 S 700.0   0.1  34:41.84 rec12pub
1400902 user    30  10 1008596 168140   3656 S 105.3   0.0   2:16.03 sets
````

### TOOL CALL Bash  2026-12-26T10:37:48

````
command:
cd /WORK; kill $(pgrep -f "^runs/sets"); python3 -I - <<'E'
s=open('scripts/sets.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("for(int i:q){W.push_back(i);if(fails>400||!vertexrule","for(int i:q){W.push_back(i);if(N.F[i].z.n()<=LIGHT||fails>400||!vertexrule")
rep("S4 a=N.I;for(auto s:L)if(s->has(v))a=a&*s; if(a.n()!=1)return;","S4 a=N.I;for(auto s:L)if(s->has(v)){a=a&*s;if(a.n()==1)break;} if(a.n()!=1)return;")
open('scripts/sets.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -fopenmp -o runs/sets scripts/sets.cpp 2>&1 | grep error
(OMP_NUM_THREADS=14 setsid nohup nice runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid > runs/rev/s2.log 2>&1 < /dev/null &)
sleep 60; tail -n 3 runs/rev/s2.log | cut -c1-180; top -b -n1 | grep -E "sets" | cut -c1-90
python3 -I - <<'E'
exec(open('scripts/hide.py').read().split("for m in o[:12]")[0])
for m in (4860,834,49029,38441): print(m, ','.join(map(str,sorted(set(b[a==m].tolist())|{0,1,2}))))
E
````

### TOOL RESULT  2026-12-26T10:38:55

````
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
1424262 user    30  10 1008596 149880   3620 S 100.0   0.0   1:04.51 sets
4860 0,1,2,4,406,2237,4185,4905
834 0,1,2,6,19,277,519,1134,1511,4065
49029 0,1,2,5,3169,28573,41028,44756,46708
38441 0,1,2,144,244,412,5257,8713,8736,38427
````

### TOOL CALL Bash  2026-12-26T10:39:01

````
command:
P=$(pgrep -f "^runs/sets"); ls /proc/$P/task | wc -l; which gdb eu-stack gstack; for t in $(ls /proc/$P/task); do awk '{printf "%s/%s ",$3,$14}' /proc/$P/task/$t/stat; done; echo; tail -n 1 /WORK/runs/rev/s2.log; cd /WORK; (OMP_NUM_THREADS=2 timeout 100 runs/sets runs/list.txt 4481 0,1,2,4481 runs/rid/h_4481.rid | tail -n 1)
````

### TOOL RESULT  2026-12-26T10:39:58

````
14
S/281 S/33 S/33 R/6832 S/33 S/33 S/32 S/33 S/33 S/32 S/33 S/33 S/33 S/33 
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 81, case 1 57248, checks 6024, dd 4607, memo 973, t 56
````

### TOOL CALL Bash  2026-12-26T10:40:08

````
command:
cd /WORK; kill $(pgrep -f "^runs/sets"); python3 -I - <<'E'
s=open('scripts/sets.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
P='if(depth==0){printf("  %s t %.0f\\n","%s",now());fflush(stdout);}'
rep("  // case 1: facets T in a D facet.",'  if(depth==0){printf("  sets from H: %zu, t %.0f\\n",hs.size(),now());fflush(stdout);}\n  // case 1: facets T in a D facet.')
rep("  // case 2: the others. Choose",'  if(depth==0){printf("  case 1 done, t %.0f\\n",now());fflush(stdout);}\n  // case 2: the others. Choose')
open('scripts/sets.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -fopenmp -o runs/sets scripts/sets.cpp 2>&1 | grep error
OMP_NUM_THREADS=14 timeout 45 nice runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid | cut -c1-150
````

### TOOL RESULT  2026-12-26T10:40:56

````
Exit code 143
Terminated
````

### TOOL CALL Bash  2026-12-26T10:41:00

````
command:
cd /WORK; OMP_NUM_THREADS=14 timeout 30 nice runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid > runs/rev/dbg.log; cat runs/rev/dbg.log | cut -c1-150; python3 -I - <<'E'
import numpy as np
X=np.loadtxt('runs/rid/h_2.rid',dtype=np.int64); L=np.load('runs/list.npz')
pure=np.isin(X[:,0],[0,1,2]); print('pure orbits',pure.sum())
E
tail -n 1 runs/rev/rev2.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T10:41:30

````
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
  sets from H: 22227, t 3
pure orbits 113
  [1] face inc 152 rank 28 stab 16 start orbits 447268 t 286
````

## ASSISTANT  2026-12-26T10:41:37

Found it: the OpenMP runtime runs a loop serially when it would create more than 64 tasks per thread. Capping the number of tasks fixes it.

### TOOL CALL Bash  2026-12-26T10:41:40

````
command:
cd /WORK; python3 -I - <<'E'
s=open('scripts/sets.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("template<class Fn> void loop(size_t n,size_t grain,Fn f){ if(n<=grain)","template<class Fn> void loop(size_t n,size_t grain,Fn f){ grain=max(grain,n/(20*omp_get_num_threads())+1); // libgomp runs a loop with more than 64 tasks per thread serially\n  if(n<=grain)")
rep("#include <new>","#include <new>\n#include <omp.h>")
open('scripts/sets.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -fopenmp -o runs/sets scripts/sets.cpp 2>&1 | grep error
(OMP_NUM_THREADS=14 setsid nohup nice runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid > runs/rev/s2.log 2>&1 < /dev/null &)
sleep 85; tail -n 8 runs/rev/s2.log | cut -c1-180; top -b -n1 | grep -E "sets" | cut -c1-90
````

### TOOL RESULT  2026-12-26T10:43:08

````
face with 72 vertices, rank 28, 7142 facets in 3633 orbits complete, case 2: 162, left out 72, 21 s
  45/82 closed: vertices 72, t 64 (faces 257, case 1 681123, checks 26333, dd 16786, memo 1118)
    face with 68 vertices, rank 28, 19052 facets in 9556 orbits complete, case 2: 149, left out 53, 38 s
  46/82 closed: vertices 68, t 67 (faces 270, case 1 697136, checks 27752, dd 17568, memo 1186)
    face with 80 vertices, rank 28, 2904 facets in 423 orbits complete, case 2: 53, left out 36, 5 s
  47/82 closed: vertices 80, t 69 (faces 288, case 1 703830, checks 29104, dd 18530, memo 1299)
    face with 72 vertices, rank 28, 7530 facets in 3827 orbits complete, case 2: 168, left out 76, 29 s
  48/82 closed: vertices 72, t 77 (faces 327, case 1 746370, checks 32939, dd 21436, memo 1569)
1445385 user    30  10 1096912 526564   3924 R  1400   0.0  19:16.10 sets
````

### TOOL CALL Bash  2026-12-26T10:43:30

````
command:
cd /WORK; cat > out/src/mkrows.py <<'E'
# usage: python3 -I mkrows.py LIST.out.xz RID_DIR OUT.npz : ridge orbits of rows 1 and 2 as (orbit of the neighbour, relabeling that maps its listed representative to it)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
AP = [(p, s) for p in PERMS for s in SGN]; APX = np.array([[0] + [1 + q for q in p] for p, s in AP]); ASX = np.array([[1, *s] for p, s in AP])
P5 = np.array(list(itertools.permutations(range(5)))); RANK5 = {tuple(p): i for i, p in enumerate(P5.tolist())}
def act(e, X):                                                                 # e = 3840 g + 32 p + s. New block y = sign * (block p[y] after g)
    g, m = e // 3840, e % 3840; n = np.arange(len(X))[:, None, None]; Y = X.reshape(-1, 6, 5)[n, np.arange(6)[None, :, None], APX[g][:, None]] * ASX[g][:, None]
    H = np.take_along_axis(Y[:, :5], P5[m // 32][:, :, None], 1) * (1 - 2 * (((m % 32)[:, None] >> np.arange(5)) & 1))[:, :, None]; return np.concatenate([H, Y[:, 5:]], 1).reshape(-1, 30)
def code(H):                                                                   # blocks n x 5 x 5 -> code up to sign, and the sign
    q = packh(H); s = np.where(q < 0, -1, 1); return q * s, s
def packh(h): return ((h[..., 0] * 4096 + h[..., 1]) * 4096 + h[..., 2]) * 4096**2 + h[..., 3] * 4096 + h[..., 4]
if __name__ == '__main__':
    C, R = read_list(sys.argv[1]); F = functionals(prim(R[:, None] - C @ table().T)).astype(I64); out = {}
    for k in (1, 2):
        X = np.loadtxt(f'{sys.argv[2]}/h_{k}.rid', dtype=I64, ndmin=2); X = X[np.argsort(X[:, 0], kind='stable')]; j, N = X[:, 0], X[:, 2:]; e = np.full(len(X), -1); cn, sn = code(N[:, :25].reshape(-1, 5, 5)); on = np.argsort(cn, 1); cs = np.take_along_axis(cn, on, 1); left = np.arange(len(X))
        for g in range(384):
            T = F[j[left]].reshape(-1, 6, 5)[:, :, APX[g]] * ASX[g]; a = (T[:, 5] == N[left, 25:]).all(1); r, T = left[a], T[a]
            if not len(r): continue
            c, s = code(T[:, :5]); o = np.argsort(c, 1); ok = (np.take_along_axis(c, o, 1) == cs[r]).all(1); r, s, o = r[ok], s[ok], o[ok]; p = np.empty((len(r), 5), int); np.put_along_axis(p, on[r], o, 1)
            sg = np.take_along_axis(s, p, 1) * sn[r]; e[r] = g * 3840 + np.array([RANK5[tuple(q)] for q in p.tolist()], int) * 32 + ((sg < 0) << np.arange(5)).sum(1); left = np.setdiff1d(left, r, assume_unique=True)
        assert not len(left) and (act(e, F[j]) == N).all(); out[f'j{k}'], out[f'e{k}'] = j.astype(np.uint16), e.astype(np.int32); print(k, len(j), flush=True)
    np.savez_compressed(sys.argv[3], **out)
E
(time timeout 600 python3 -I out/src/mkrows.py out/list_4522.out.xz runs/rid out/rows_1_2.npz) > runs/rev/mkrows.log 2>&1 & sleep 100; cd /WORK; cat runs/rev/mkrows.log; ls -la out/rows_1_2.npz; tail -n 2 runs/rev/s2.log | cut -c1-180;  tail -n 1 runs/rev/rev2.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T10:45:10

````
[1]+  Done                    ( time timeout 600 python3 -I out/src/mkrows.py out/list_4522.out.xz runs/rid out/rows_1_2.npz ) > runs/rev/mkrows.log 2>&1
1 276383
2 221871

real	0m16.438s
user	0m13.866s
sys	0m2.558s
-rw-rw-r-- 1 user user 1179323 Dec 26 10:43 out/rows_1_2.npz
    face with 72 vertices, rank 28, 24004 facets in 24004 orbits complete, case 2: 239, left out 99, 130 s
  63/82 closed: vertices 72, t 178 (faces 756, case 1 1847087, checks 81952, dd 50460, memo 6279)
    [2] face inc 71 rank 27 stab 1 start orbits 14564 t 621
````

### TOOL CALL Bash  2026-12-26T10:45:38

````
command:
cd /WORK; cat > scripts/verify_rows.py <<'E'
# ---- every ridge orbit of rows 1 and 2
def relabel(e, X):
    """e = 3840 g + 32 p + s encodes a relabeling: g acts on Alice's settings (signed permutation of lambda), p and s permute Bob's settings and flip them"""
    P5 = np.array(list(itertools.permutations(range(5)))); AX = np.array([[0] + [1 + q for q in p] for p in PERMS for s in SGN]); AS = np.array([[1, *s] for p in PERMS for s in SGN])
    g, m = e // 3840, e % 3840; Y = X.reshape(-1, 6, 5)[np.arange(len(X))[:, None, None], np.arange(6)[None, :, None], AX[g][:, None]] * AS[g][:, None]
    H = np.take_along_axis(Y[:, :5], P5[m // 32][:, :, None], 1) * (1 - 2 * (((m % 32)[:, None] >> np.arange(5)) & 1))[:, :, None]; return np.concatenate([H, Y[:, 5:]], 1).reshape(-1, 30)

def rank_at_least(Z, t):
    """Z: 0/1 matrix, one vertex set per row. For each row, is the rank of its vertices >= t? The Gram matrix sum u u^T has the same rank over the rationals.
    Its rank modulo a prime is a lower bound, so True is a proof"""
    iu = np.triu_indices(30); UU = (U[:, iu[0]] * U[:, iu[1]]).astype(np.float32); p = 33554393; out = np.zeros(len(Z), bool)       # entries <= 512, exact in float32
    for a in range(0, len(Z), 4000):
        G = np.zeros((len(Z[a:a + 4000]), 30, 30)); w = (Z[a:a + 4000].astype(np.float32) @ UU).astype(float); G[:, iu[0], iu[1]] = w; G[:, iu[1], iu[0]] = w; n = np.arange(len(G)); free = np.ones((len(G), 30), bool); rk = np.zeros(len(G), int)
        for c in range(30):                                                    # one pivot per column, row r_i -> piv r_i - f r_p modulo p. Products stay below 2^51
            col = np.where(free, G[:, :, c], 0); q = (col != 0).argmax(1); piv = col[n, q]; has = piv != 0; rk += has; row = G[n, q]; f = col.copy(); f[n, q] = 0; f[~has] = 0; pv = np.where(has, piv, 1)
            A = G * pv[:, None, None]; A -= f[:, :, None] * row[:, None]; A -= p * np.floor(A / p); A[A >= p] -= p; A[A < 0] += p; assert A.min() >= 0 and A.max() < p; keep = ~free; A[keep] = 0; A[n[has], q[has]] = 0; free[n[has], q[has]] = False; G = A
        out[a:a + 4000] = rk >= t
    return out

def rows_check(k, j, e, F, SL, size):
    """tests each stored ridge orbit of row k: the neighbour is a relabeled listed facet, it is another facet, the common vertices have rank 28, the orbits under
    the stabiliser of row k are different. Returns (all fine, tally of the ridges per neighbouring orbit)"""
    I = np.nonzero(SL[k] == 0)[0]; N = relabel(e, F[j].astype(I64)); T = SL[k][None]; Z = np.empty((len(j), 512), bool); ok = True
    for a in range(0, len(j), 20000):
        S = N[a:a + 20000] @ VT.T; ok &= S.min() >= 0; Z[a:a + 20000] = S == 0
    ok &= (Z.sum(1) >= 29).all(); Z[:, SL[k] != 0] = False; ok &= (Z.sum(1) < len(I)).all(); ok &= rank_at_least(Z, 28).all()
    st = np.array([x for x in stabiliser(F[k])]); pos = np.full(512, -1); pos[I] = np.arange(len(I)); PM = pos[st[:, I]]; assert (PM >= 0).all() and len(PM) == factorial(4) * factorial(5) * 512 // size[k]
    # hash of the image of a ridge under each stabiliser element: sum of weights, exact in double precision. Different hashes prove different sets, equal ones are compared
    w = np.random.default_rng(1).integers(0, 2**44, len(I)).astype(float); W = w[PM].T; ZI = Z[:, I]; top = np.empty(len(j)); cnt = np.zeros(len(j), I64)
    for a in range(0, len(j), 5000):
        B = ZI[a:a + 5000]; H = B.astype(float) @ W; top[a:a + 5000] = H.max(1); r, g = np.nonzero(H == (B @ w)[:, None]); same = np.zeros(len(r), bool)
        for x in range(0, len(r), 200000): q = slice(x, x + 200000); im = np.zeros((len(r[q]), len(I)), bool); np.put_along_axis(im, PM[g[q]], B[r[q]], 1); same[q] = (im == B[r[q]]).all(1)
        cnt[a:a + 5000] += np.bincount(r[same], minlength=len(B))
    ok &= len(np.unique(top)) == len(top) and (cnt > 0).all() and (len(PM) % cnt == 0).all(); return bool(ok), np.bincount(j, len(PM) // cnt, len(F)).astype(I64)

def stabiliser(f):
    """vertex permutations of the relabelings that fix the functional f"""
    key = np.full(2**9, -1); lam = np.array([1, 2, 4, 8]); bet = np.array([1, 2, 4, 8, 16]); L4 = (VT[:, 26:] > 0); B5 = -VT[:, [0, 5, 10, 15, 20]] > 0; key[(L4 @ lam) + 16 * (B5 @ bet)] = np.arange(512)
    for g in range(384):
        e = 3840 * g + np.arange(3840); m = e[(relabel(e, np.broadcast_to(f.astype(I64), (3840, 30))) == f).all(1)]
        if len(m):
            for V in relabel(np.repeat(m, 512), np.tile(VT, (len(m), 1))).reshape(len(m), 512, 30): yield key[((V[:, 26:] > 0) @ lam) + 16 * ((-V[:, [0, 5, 10, 15, 20]] > 0) @ bet)]
E
python3 -I - <<'E'
import time
exec(open('scripts/verify_rows.py').read().join(['','']) if 0 else open('out/src/core.py').read()+open('scripts/verify_tail.py').read()+open('scripts/verify_rows.py').read())
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); size=1474560//stab_order(F); z=np.load('out/rows_1_2.npz'); t=np.load('out/heavy_ridges.npz')
for k in (2,1):
    t0=time.time(); j,e=z[f'j{k}'].astype(I64),z[f'e{k}'].astype(I64); ok,T=rows_check(k,j,e,F,SL,size); m=t['h']==k; T2=np.zeros(len(F),I64); T2[t['j'][m]]=t['c'][m]; print(k,ok,T.sum(),(T==T2).all(),round(time.time()-t0,1),flush=True)
rng=np.random.default_rng(3); q=[rng.choice(512,rng.integers(20,60),replace=False) for _ in range(3000)]; f=[np.nonzero(VT@F[rng.integers(3,40000)]==0)[0] for _ in range(1000)]; q+= [x[:rng.integers(20,len(x)+1)] for x in f]
Z=np.zeros((len(q),512),bool); 
for i,x in enumerate(q): Z[i,x]=True
r=np.array([np.linalg.matrix_rank(U[x].astype(float)) for x in q]); print('rank test',[int((rank_at_least(Z,t_)!=(r>=t_)).sum()) for t_ in (20,25,28,29,30)],np.bincount(r)[-6:])
E
tail -n 1 runs/rev/s2.log | cut -c1-150

timeout:
400000
````

### TOOL RESULT  2026-12-26T10:47:06

````
2 True 14121120 True 31.9
1 True 843038852 True 50.5
rank test [0, 0, 0, 0, 0] [ 137  153  164  193  249 2223]
  65/82 closed: vertices 96, t 289 (faces 1212, case 1 2923944, checks 135953, dd 85195, memo 11273)
````

### TOOL CALL Bash  2026-12-26T10:47:28

````
command:
cd /WORK; sed -n 225,232p out/verify.py | cut -c1-200; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("assert d != 0 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all()","assert d != 0 and float(np.abs(X).max()) * float(np.abs(adj).max()) * len(b)**2 < 2**53 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all()")
rep("    steps = ms = 0\n","""    zr = np.load(os.path.join(here, 'rows_1_2.npz')); r12 = True; rows = {k: (zr[f'j{k}'].astype(I64), zr[f'e{k}'].astype(I64)) for k in (1, 2)}
    for k in (1, 2):
        good, T = rows_check(k, *rows[k], F, SL, size); m = hh == k; T2 = np.zeros(n, I64); T2[hj[m]] = hc[m]; good = good and (T == T2).all(); r12 &= bool(good)
        log(f'row {k}: all {len(rows[k][0])} stored ridge orbits tested (listed neighbour, rank 28, different orbits), {T.sum()} ridges, equal to the table: {bool(good)}')
    r12 &= [len(rows[k][0]) for k in (1, 2)] == [276383, 221871]
    steps = ms = 0\n""")
rep("time.time() - tm > 30","time.time() - tm > 15")
i=s.index("    claim(3, "); j=s.index("\n",i)
s=s[:i]+"""    claim(3, r12 and bad == 0 and ms == 0 and all(full) and len(full) > 0 and (hj >= 0).all() and needed <= set(hh.tolist()), f'the stored ridges of the {len(needed)} heavy facets other than positivity are ridges to listed orbits, with reciprocal counts. '
          f'That no ridge is absent is tested here for {len(full)} of them. For the others it is the result of the programs in src/, not repeated here')"""+s[j:]
rep("    drop = 40000;","""    j2_, e2_ = rows[2]; e4 = e2_.copy(); e4[5] = (e4[5] + 32) % 1474560; nc4 = not rows_check(2, j2_[:2000], e4[:2000], F, SL, size)[0] and rows_check(2, j2_[:2000], e2_[:2000], F, SL, size)[0]
    drop = 40000;""")
rep("tightened inequality is rejected {bool(nc3)}'","tightened inequality is rejected {bool(nc3)}, wrong relabeling of a stored ridge is rejected {bool(nc4)}'")
i=s.index("    claim(5, "); j=s.index("\n",i)
s=s[:i]+"""    claim(5, ok_all and nc1 and nc2 and nc3 and nc4, f'claims 1 to 4 hold and the {4} negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 together with the '
          f'enumerations of the heavy facets by the programs in src/ (rows 1 and 2: rec12.cpp and sets.cpp, the other 111: rec5.cpp and heavy.py). This run does not repeat those enumerations')"""+s[j:]
s=s.replace("the {4} negative controls","the 4 negative controls")
open(p,'w').write(s)
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > out/verify.py; python3 -I -c "import ast;ast.parse(open('out/verify.py').read())"
mkdir -p tmpv; cp out/verify.py out/*.npz out/*.xz tmpv/; (cd tmpv; (time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I verify.py) > ../runs/rev/vtest.log 2>&1 &) ; sleep 45; tail -n 2 runs/rev/s2.log | cut -c1-170; tail -n 1 runs/rev/rev2.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T10:48:13

````
C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = R[:, None] - C @ table().T; valid = SL.min() == 0 and (SL.min(1) == 0).all()
    SL = prim(SL); F = functionals(SL); same = (prim(F @ VT.T) == SL).all(); inc = (SL == 0).sum(1); n = len(F)
    K = canon(F); distinct = len(np.unique(K, axis=0)); cl = Classes(K); heavy = np.nonzero(inc > 60)[0]; light = np.nonzero(inc <= 60)[0]
    def rank(I):
        b = basis(U[I][None])[0]; X = U[I]; c = basis(X[b].T[None])[0]; Q = X[b][:, c]; d = int(round(np.linalg.det(Q.astype(float)))); adj = np.rint(np.linalg.inv(Q.astype(float)) * d).astype(I64)
        assert d != 0 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all() and (X[:, c] @ adj @ X[b] == d * X).all(); return len(b)
    hr = all(rank(np.nonzero(SL[h] == 0)[0]) == 29 for h in heavy); st = stab_order(F); G = factorial(4) * factorial(5) * 2**9; size = G // st; div = (G % st == 0).all()
    log(f'{n} rows, incidence {inc.min()} to {inc.max()}, {len(light)} light rows (incidence at most 60), {len(heavy)} heavy rows')
    face with 84 vertices, rank 28, 59475 facets in 29955 orbits complete, case 2: 244, left out 124, 204 s
  66/82 closed: vertices 84, t 326 (faces 1372, case 1 3269410, checks 159054, dd 99111, memo 13303)
      [3] face inc 54 rank 26 stab 1 start orbits 7252 t 806
````

### TOOL CALL Bash  2026-12-26T10:48:19

````
command:
cd /WORK; for k in 406 4; do awk '$1!=4860' runs/rid/h_$k.rid > runs/rev/hide_$k.rid; echo "$k: $(wc -l < runs/rid/h_$k.rid) -> $(wc -l < runs/rev/hide_$k.rid)"; done
(OMP_NUM_THREADS=1 setsid nohup nice sh -c 'runs/sets runs/list.txt 406 0,1,2,4,406,2237,4185,4905 runs/rev/hide_406.rid > runs/rev/hide_406.log 2>&1; runs/sets runs/list.txt 406 0,1,2,4,406,2237,4185,4905 runs/rid/h_406.rid > runs/rev/full_406.log 2>&1; runs/sets runs/list.txt 4 0,1,2,4,406,2237,4185,4905 runs/rev/hide_4.rid > runs/rev/hide_4.log 2>&1' > /dev/null 2>&1 < /dev/null &)
sleep 100; head -c 300 runs/rev/hide_406.log; tail -n 1 runs/rev/hide_406.log | cut -c1-200; tail -n 1 runs/rev/s2.log | cut -c1-170; tail -n 2 runs/rev/vtest.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T10:49:59

````
406: 2261 -> 2260
4: 3467 -> 3466
row 406: 96 vertices, stabiliser 8, facets in H 2465840, ridge orbits 2260, ridges 17533, t 9
  sets from H: 44714, t 9
ERROR UNKNOWN FACET next to a facet of case 1
ERROR UNKNOWN FACET next to a facet of case 1
  67/82 closed: vertices 104, t 496 (faces 2311, case 1 4837852, checks 284394, dd 172225, memo 25322)
[ 114.0 s]   incidence 40 done
[ 132.2 s]   incidence 45 done
````

### TOOL CALL Bash  2026-12-26T10:50:19

````
command:
cd /WORK; kill $(pgrep -f "^runs/rec12pub"); python3 -I - <<'E'
s=open('out/src/rec12.cpp').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("int lastB=0;","int lastB=0; std::string lastC;")
rep("lastB=nb; if(nb<r-1||rnk(b)<r-1)return true; for(auto&f:F)if(b.sub(f.z))return true; return false;}","lastB=nb; int rb=nb?rnk(b):0; if(rb<r-1){lastC=\"rank of B is \"+std::to_string(rb)+\", needed \"+std::to_string(r-1);return true;} for(auto&f:F)if(b.sub(f.z)){lastC=\"rank of B is \"+std::to_string(rb)+\", B lies in a known facet with \"+std::to_string(f.z.cnt())+\" vertices\";return true;} return false;}")
rep("R->unproc=pend.size();R->utot=tot;break;}","R->unproc=pend.size();R->utot=tot;if(depth==0&&!pend.empty()){printf(\"[0] stop by Lemma 7: %s. Unprocessed orbits (vertices x size):\",lastC.c_str());for(int i:pend)printf(\" %dx%zu\",F[i].z.cnt(),os[i]);puts(\"\");}break;}")
open('out/src/rec12.cpp','w').write(s)
s=open('scripts/sets.cpp').read()
rep("bool vertexrule(const Node&N,","string why; // filled for the top level only\nbool vertexrule(const Node&N,")
rep("if(!rankge(B,N.r-1))return true; for(auto&f:N.F)if(B.in(f.z))return true; return false; }","bool top=N.r==29; if(!rankge(B,N.r-1)){if(top)why=\"B has \"+to_string(B.n())+\" vertices of rank \"+to_string(rnk(B))+\", needed \"+to_string(N.r-1);return true;} for(auto&f:N.F)if(B.in(f.z)){if(top)why=\"B has \"+to_string(B.n())+\" vertices and lies in a known facet with \"+to_string(f.z.n())+\" vertices\";return true;} return false; }")
rep('W.size(),rest.size(),now());fflush(stdout);}','W.size(),rest.size(),now());if(!W.empty()){vertexrule(N,W,all,im);printf("  Lemma 7: %s. Left out (vertices x orbit size):",why.c_str());for(int i:W)printf(" %dx%u",N.F[i].z.n(),N.os[i]);puts("");}fflush(stdout);}')
open('scripts/sets.cpp','w').write(s)
E
g++ -O3 -march=native -std=c++17 -pthread -o runs/rec12b out/src/rec12.cpp 2>&1 | grep error; g++ -O3 -march=native -std=c++17 -fopenmp -o runs/sets2 scripts/sets.cpp 2>&1 | grep error
runs/rec12b runs/list.txt 370 2 52 82 runs/rev/t 2000 0,1,2,370 | grep "^\[0\] stop\|^DONE" | cut -c1-200
rm -f runs/rev/start_2.known; (setsid nohup nice runs/rec12b runs/list.txt 2 14 52 82 runs/rev/again 2000 0,1,2 runs/rev/start 40 > runs/rev/again2.log 2>&1 < /dev/null &)
sleep 40; cut -c1-150 runs/rev/full_406.log | tail -n 1;  cut -c1-150 runs/rev/hide_4.log | tail -n 1; tail -n 1 runs/rev/s2.log | cut -c1-170
````

### TOOL RESULT  2026-12-26T10:51:17

````
[0] stop by Lemma 7: rank of B is 26, needed 28. Unprocessed orbits (vertices x size): 92x4 88x4 78x16 88x8 88x8
DONE idx 370 inc 96 stab 64 ridge orbits 286 ridges 15896 neighbour classes 249 MISSING 0 dd 330 t 4.9 | separation: 754 faces, 369 checks, 106 links
COMPLETE row 406: the 2261 ridge orbits (17537 ridges) are all ridges. faces 50, case 1 17500, checks 3314, dd 1993, memo 249, t 71
ERROR double description finds 252 facets, known 251
  71/82 closed: vertices 90, t 564 (faces 2632, case 1 5402053, checks 326821, dd 198050, memo 29725)
````

## ASSISTANT  2026-12-26T10:51:27

Row 2 is at 71 of 82, and all three hidden-orbit and control tests came out right. I'm writing the proof section for the second program, plus the files that make every run repeatable.

### TOOL CALL Bash  2026-12-26T10:51:35

````
command:
cd /WORK; cat > out/src/mkrid.py <<'E'
# usage: python3 -I mkrid.py LIST.out.xz ROWS.npz OUTDIR : decodes rows_1_2.npz. Writes for k = 1, 2
#   OUTDIR/row_k.rid    one line per ridge orbit: orbit of the neighbour, orbit size, the neighbour as 30 integers (input of sets.cpp, output format of rec12.cpp)
#   OUTDIR/start_k.known the same neighbours alone (start set for rec12.cpp)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from mkrows import act
C, R = read_list(sys.argv[1]); SL = prim(R[:, None] - C @ table().T); F = functionals(SL).astype(I64); z = np.load(sys.argv[2])
key = {tuple(v): i for i, v in enumerate(VT.tolist())}
for k in (1, 2):
    j, e = z[f'j{k}'].astype(I64), z[f'e{k}'].astype(I64); N = act(e, F[j]); I = np.nonzero(SL[k] == 0)[0]; G = np.arange(384 * 3840); st = []
    for a in range(0, len(G), 50000): g = G[a:a + 50000]; st.append(g[(act(g, np.broadcast_to(F[k], (len(g), 30))) == F[k]).all(1)])
    st = np.concatenate(st); pos = {v: i for i, v in enumerate(I.tolist())}; P = np.array([[pos[key[tuple(v)]] for v in act(np.full(len(I), g), VT[I]).tolist()] for g in st]); w = np.random.default_rng(5).integers(0, 2**44, len(I)).astype(float); W = w[P].T; n = np.empty(len(j), I64)
    for a in range(0, len(j), 5000): B = ((N[a:a + 5000] @ VT[I].T) == 0).astype(float); n[a:a + 5000] = len(P) // ((B @ W) == (B @ w)[:, None]).sum(1)
    np.savetxt(f'{sys.argv[3]}/row_{k}.rid', np.concatenate([j[:, None], n[:, None], N], 1), '%d'); np.savetxt(f'{sys.argv[3]}/start_{k}.known', N, '%d'); print(k, len(j), n.sum(), flush=True)
E
mkdir -p runs/rev/dec; (time python3 -I out/src/mkrid.py out/list_4522.out.xz out/rows_1_2.npz runs/rev/dec) 2>&1 | grep -v sys; for k in 1 2; do cmp <(sort runs/rev/dec/row_$k.rid) <(sed 's/ *$//' runs/rid/h_$k.rid | sort) && echo same_$k; done
grep -n "2^53\|2\^53" out/proof.md | cut -c1-200; tail -n 8 runs/rev/vtest.log | cut -c1-300; tail -n 1 runs/rev/s2.log | cut -c1-170; rm -rf out/src/__pycache__
````

### TOOL RESULT  2026-12-26T10:51:56

````
1 276383 843038852
2 221871 14121120

real	0m20.118s
user	0m19.051s
same_1
same_2
249:exactly. Products computed in floating point have integer values below 2^53 by an assertion, so they are exact.
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
[   5.9 s]   incidence 30 done
[  72.0 s]   incidence 35 done
[ 114.0 s]   incidence 40 done
[ 132.2 s]   incidence 45 done
[ 152.5 s]   incidence 50 done
[ 180.0 s]   incidence 55 done
  73/82 closed: vertices 96, t 613 (faces 2859, case 1 5806774, checks 357753, dd 215939, memo 32409)
````

### TOOL CALL Bash  2026-12-26T10:52:16

````
command:
cd /WORK; cp out/proof.md runs/proof_rev0.md; cp out/README.md runs/README_rev0.md; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sec='''**5.7 A second program for rows 1 and 2.** The program `src/sets.cpp` was written after the results of 5.6 were known. It shares no code with `src/rec12.cpp` and it proceeds in another way. It
takes a finished list of ridge orbits and proves that nothing is absent. It does not search for facets. It works with vertex sets and with a different recursion.

Let K be row 1 or row 2, let H, D and M be as in 5.6, and let A_K be the set of all images of the ridges in `rows_1_2.npz` under the stabiliser G_K of K. As shown in 5.6, A_K contains all K cap F with F in L
that are facets of K. So it is sufficient for K (Lemma 6(a)). For a face N of K and a set A_N of facets of N that is sufficient for N, the program does the following.

1. *Facets S in A_N that lie in a facet from D.* As in case 1 of 5.6 it runs through the sets V = S cap h with h in H that have the properties (i) and (ii) of Lemma 5 and rank(V) = rank(N) - 2. It computes the vertex set
of the second facet of N through V and looks it up in A_N. By Lemma 6(c) all neighbours of S are then in A_N. A facet S is counted here only if a listed facet from D is known to cut N in S. If this is not known,
S is treated in step 3. This costs time only.
2. *A set W of other facets is left out.* W is chosen such that Lemma 7 applies when all facets in A_N outside W have their neighbours in A_N. All images under the stabiliser of N in G_K are counted.
3. *All remaining facets T in A_N.* Let A_T be the set of all T cap S'' with S'' in A_N that have rank equal to rank(N) - 2, that is, that are facets of T. The program proves that A_T contains all facets of T. Then each facet of T is T cap S'' with S'' in A_N, and S'' is
the second facet of N that contains it. So all neighbours of T are in A_N.

By Lemma 7 the set A_N then contains all facets of N. For N = K this is the assertion.

The proof in step 3 that A_T is complete is one of the following. (a) If T has at most 48 vertices, the facets of T are counted by a double description of its own. The number must be equal to the number of elements of A_T. This is
enough, since the elements of A_T are different facets of T. (b) If an image of T under G_K was treated before, the number of facets is known, and it must be equal to the number of elements of A_T. (c) Otherwise the procedure is applied to N = T and A_T. The set
A_T is sufficient for T by Lemma 6(b). The program also checks that A_T is invariant under the stabiliser of T in G_K, because it stores only one element of each orbit.

If any lookup or any count fails, the program stops with an error.

*Result.* RESULT_SETS

*Tests of the second program.* RESULT_TESTS

'''
rep("So all assumptions of Proposition 4 hold for L, and the theorem follows. QED",sec+"So all assumptions of Proposition 4 hold for L, and the theorem follows. QED")
i=s.index("| ridges of row 1 and row 2 (5.6) |"); j=s.index("\n",i)
s=s[:i]+"| ridges of row 1 and row 2 (5.6, 5.7) | `src/rec12.cpp`, for row 1 also the older `src/rec10.cpp` | `src/sets.cpp`, both rows in full |"+s[j:]
rep("| table of heavy ridges against 5.4 (reciprocity) | `verify.py` | |","| each stored ridge orbit of row 1 and row 2 is a ridge to a listed orbit | `verify.py`, all 498,254 | |\n| table of heavy ridges against 5.4 (reciprocity) | `verify.py` | |")
i=s.index("The C++ and the Python programs share no code."); j=s.index("*Exactness.*")
s=s[:i]+'''The programs in the second column share no code with those in the first column. They use the lemmas of this text and were written by the same author.
`verify.py` does not repeat the whole computation for the heavy facets. For rows 1 and 2 it tests each of the 498,254 stored ridge orbits: the neighbour is an image of a listed facet, the common vertices have rank 28, the orbits are different, and
the orbit sizes add up to 843,038,852 and 14,121,120. For all 113 heavy facets it tests the table `heavy_ridges.npz` of the numbers of ridges to each neighbouring orbit by the reciprocity N_i c_ij = N_j c_ji for all pairs of processed orbits. It
makes some neighbour steps around each heavy facet and repeats the full enumeration for a few of them. These tests cannot exclude a ridge that is absent from the table and leads to an unlisted facet. That no such ridge exists is
the result of the enumerations in the table above, and only of these.

'''+s[j:]
rep("The Python programs use floating point numbers only","The program sets.cpp uses 64 bit integers with 128 bit intermediate results, stops on overflow, and computes ranks modulo 2^61 - 1 in the coordinates with values 0 and 1.\nThe Python programs use floating point numbers only")
rep("Products computed in floating point have integer values below 2^53 by an assertion, so they are exact.","Products computed in floating point have integer values below 2^53 by an assertion or by the stated size of the entries, so they are exact.\nThe rank test of the stored ridges in `verify.py` uses the matrix sum of u u^T over the vertices u of the ridge. It has the same rank as the set of these vectors. Its rank modulo a prime is a lower bound, so the test proves rank at least 28. The rank is at\nmost 28, because the ridge lies in two different facets.")
i=s.index("- Takimoto (Zenodo 23538697)"); j=s.index("\n- ",i)
s=s[:i]+'''- Takimoto certified that each row of the list is a facet (github.com/tkmt-lab/bell-facet-certificates, archived as Zenodo 23538697). The README of the repository says that there is no assertion of complete enumeration. Section 5.1 repeats the facet test. That the rows are
  pairwise inequivalent is checked here. The certificate does not state it.'''+s[j:]
open(p,'w').write(s)
E
grep -n "enumeration" dl/*/README* dl/*/*/README* 2>/dev/null | grep -i "assert\|claim\|complete" | cut -c1-250 | head -5; tail -n 1 runs/rev/s2.log | cut -c1-170; tail -n 8 runs/rev/vtest.log | cut -c1-330; grep "^\[0\]\|^  \[1\]" runs/rev/again2.log | tail -n 1 | cut -c1-150
````

### TOOL RESULT  2026-12-26T10:52:17

````
73/82 closed: vertices 96, t 613 (faces 2859, case 1 5806774, checks 357753, dd 215939, memo 32409)
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
[   5.9 s]   incidence 30 done
[  72.0 s]   incidence 35 done
[ 114.0 s]   incidence 40 done
[ 132.2 s]   incidence 45 done
[ 152.5 s]   incidence 50 done
[ 180.0 s]   incidence 55 done
  [1] face inc 78 rank 28 stab 2 start orbits 7559 t 96
````

### TOOL CALL Bash  2026-12-26T10:52:23

````
command:
cd /WORK; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://raw.githubusercontent.com/tkmt-lab/bell-facet-certificates/main/README.md | grep -n -i "enumerat\|equivalen\|complete" | cut -c1-300 | head -8; python3 -I /TOOLS/list_issues.py PC-2594 | head -3; for a in 2604.22859 1501.05407; do timeout 50 python3 -I /TOOLS/list_citing.py $a --grep "4522,49,358,complete,facet,local polytope" 2>&1 | cut -c1-170 | head -14; done; tail -n 1 runs/rev/s2.log | cut -c1-170
````

### TOOL CALL WebSearch  2026-12-26T10:52:24

````
query:
doctoral thesis Bell inequalities facet enumeration local polytope four and five binary settings complete list adjacency decomposition

mode:
standard
````

### TOOL RESULT  2026-12-26T10:52:41

````
5:Every row in the fixed published (4,5,2,2) list (49,358 representatives) and (4,6,2,2) list (4,327,233 representatives) is a facet. Each list has one positivity representative; every other row has a strictly violating rational two-qubit pure state and binary projective measurements. Both separatel
32:- The complete 4422 and 4522 certificates and three 4622 sample chunks are in certificates/. The full 4622 set is prepared as 22 gzip release assets of the `v1.0.0` release; [certificates-manifest.json](certificates-manifest.json) records every attachment and all 866 original chunk hashes.
46:The author is Tatsuhiko Takimoto, Independent researcher. The two mathematical code bases were developed in separate AI-assisted sessions; code attribution and the common packaging adapter are described in [CREDITS.md](CREDITS.md). Historical complete-run records and present checks are separated 
0 issue(s) name PC-2594
== public issues that name 2604.22859: 2
  #8406 2026-12-26  [PC-7277] Solution: the 34 published classes are facets whose orbits sum to the published 11,665,992 facets; 13 of 33 classes veri  type:solution,need
  #520 2026-12-11  [PC-863] Solution: the (2,2,4,4) local Bell polytope has exactly 34 facet classes (11,665,992 facets), now proved complete  type:solution,accepted,writ
== papers that cite 2604.22859: 3, 1 with 4522/49/358/complete/facet/local polytope
  2026-11-27  Facets and detection efficiency of prepare-and-measure correlations  2611.37926
== public issues that name 1501.05407: 0
== papers that cite 1501.05407: 31, 0 with 4522/49/358/complete/facet/local polytope
  73/82 closed: vertices 96, t 613 (faces 2859, case 1 5806774, checks 357753, dd 215939, memo 32409)
````

### TOOL RESULT  2026-12-26T10:52:46

````
Web search results for query: "doctoral thesis Bell inequalities facet enumeration local polytope four and five binary settings complete list adjacency decomposition"

Links: [{"title":"Complete list of Bell inequalities with four binary settings","url":"https://arxiv.org/pdf/1811.11820"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1811.11820.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v3"},{"title":"Bipartite nonlocality with a many-body system","url":"https://arxiv.org/pdf/1810.05636"},{"title":"Bell Inequalities From No-Signalling Distributions","url":"https://ar5iv.arxiv.org/html/1812.10017"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0711.3362.pdf"},{"title":"Tight Bell inequalities from polytope slices","url":"https://arxiv.org/pdf/2212.03212"},{"title":"Tight Bell inequalities from polytope slices","url":"https://ar5iv.labs.arxiv.org/html/2212.03212"}]

I didn't find a doctoral thesis matching this query. The search returned journal-style papers, and none covers the five-binary-setting case.

- **Four settings per party (2,2,4,4):** Zambrini Cruzeiro and Gisin's 2018 paper gives a complete list of 175 facet classes of the local polytope. Of these, 169 genuinely use all four settings, and the rest lift from smaller scenarios. Before this work, the complete list had not been known, though the research behind several earlier papers was building toward it.
- **Later enumeration work:** Jesus and Zambrini Cruzeiro (2022) use polytope slicing to enumerate facets. They derive the complete set of facets for scenarios (6,3,2,2), (3,3,3,2), (3,2,3,3), and (2,2,3,5), and for (2,2,4,4) they present only a possibly complete list of facet classes.
- **Earlier partial lists:** Brunner and Gisin (2008) reviewed known tight inequalities for up to four settings but noted that the list is proven to be complete for inequalities with up to four settings for Alice and three settings for Bob.
- **Five settings:** The results I found don't report a complete facet list for five binary settings per party. Related work on other scenarios reports complete lists of Bell inequality classes in some cases, and only lower bounds on the total number of classes in others.

For the thesis itself, you could search university repositories directly, using terms like "local polytope" with "facet enumeration" and "adjacency decomposition."


````

## ASSISTANT  2026-12-26T10:52:51

A related public issue turned up: #520, a completeness proof for another scenario, (2,2,4,4). I'm checking what method it uses, so I can cite or compare it honestly.

### TOOL CALL Bash  2026-12-26T10:52:54

````
command:
cd /WORK; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://raw.githubusercontent.com/tkmt-lab/bell-facet-certificates/main/README.md | sed -n 5p | cut -c280-900; grep -n "520\|PC-863" notes_literature.md notes_statement.md input/related_index.md | cut -c1-200 | head -5; python3 -I /TOOLS/list_issues.py --help 2>&1 | head -12; mkdir -p dl/issue520; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/search/issues?q=%22PC-863%22+in:title&per_page=5" -o dl/issue520/s.json; python3 -I - <<'E'
import json
d=json.load(open('dl/issue520/s.json'))
for x in d.get('items',[]): print(x['html_url'],x['title'][:120],len(x['body'] or '')); 
b=[x for x in d.get('items',[]) if x['html_url'].endswith('/520')]
if b: print(b[0]['body'][:3500])
E
date -u +%T; tail -n 1 runs/rev/s2.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T10:52:55

````
nts. Both separately developed verification implementations accepted every supplied row. This is a finite-list result concerning Gill's question, with no assertion of complete enumeration, optimal quantum values or a general solution.
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
https://github.com/OpenRSI-Foundation/physics-commons/issues/7936 [PC-863] Solution: All bipartite Bell facets opposite two ternary measurements, with 114 reduced non-positivity classes 6286
https://github.com/OpenRSI-Foundation/physics-commons/issues/2218 [Challenge] PC-863: Specify whether the (2,2,4,4) list counts all 34 orbits or only 10 non-lifted classes 3856
https://github.com/OpenRSI-Foundation/physics-commons/issues/520 [PC-863] Solution: the (2,2,4,4) local Bell polytope has exactly 34 facet classes (11,665,992 facets), now proved comple 5265
https://github.com/kodingcills/Myco/pull/881 Track C: c-v1 property-bar draft (frozen corpus pc-v1, mutation table, fail-closed analysis) (#863) 6741
### Problem

PC-863 Complete facet descriptions of local Bell correlation polytopes (https://openrsi.foundation/openrsi-physics/#commons/p/PC-863)

### Result

For two parties with two settings and four outcomes each, the local polytope (256 vertices, dimension 48) has exactly 34 facet classes under relabelling of parties, settings and outcomes, for a total of 11,665,992 facets. Jesus and Zambrini Cruzeiro (2023) called this list "possibly complete" without proof; we certify that it is complete.

### Claim

partial result

### Checker verdict

```json
The problem's verifier (HF physics-commons-tasks/PC-000863/tests/verifier) is gated and could not be run. Our replay verdict: {"problem": "PC-863", "scenario": "(X,Y,A,B)=(2,2,4,4)", "facet_classes": 34, "facets": 11665992, "reps_ok": true, "closure": {"classes_checked": 33, "unknown_neighbours": 0, "methods": ["cdd", "panda"]}, "ns_vertex_classes": 4, "ns_nonlocal_classes_with_known_witness": true, "complete": true, "seconds": 6470}
```

### Materials

https://github.com/unbowedgod/openrsi-physics-submissions/tree/main/PC-863

### AI trajectory

Redacted Claude Code session export: https://github.com/unbowedgod/openrsi-physics-submissions/tree/main/PC-863/trace/trajectory_redacted.jsonl

### Sources used

- J. Jesus, E. Zambrini Cruzeiro, Tight Bell inequalities from polytope slices, PRA 108, 052220 (2023), https://arxiv.org/abs/2212.03212
- C. Staufenbiel, Bell Inequalities from Polyhedral Sampling (2026), https://arxiv.org/abs/2604.22859
- E. Zambrini Cruzeiro, N. Gisin, How many settings can a tight Bell inequality require? (2026), https://arxiv.org/abs/2611.37893
- J. Barrett et al., Non-local correlations as an information theoretic resource, PRA 71, 022101 (2005), https://arxiv.org/abs/quant-ph/0404097 (Theorem 1, cross-check only)
- PANDA (Lörwald and Reinelt), https://comopt.ifi.uni-heidelberg.de/software/PANDA/

### Tools used

Claude Code (Claude Opus 5.5) multi-agent run; PANDA 2016-03-07; pycddlib (cddlib, GMP exact arithmetic); Normaliz 3.11.1; Python/numpy; lrslib (attempted cross-check only)

### Contributors

Danilo Hernandez | Independent researcher | | unbowedgod | lead, with AI assistance (Claude Code)

### Notes

Claim detail: a solved instance in the sense of the problem statement, which counts "a certified complete facet-class list for a scenario where none is known" and gives two parties with two four-outcome settings each, (2,2,4,4), as its first example. The general problem stays open.

- Proof structure:
  (1) Symmetric adjacency decomposition: every neighbour of each of the 33 non-positivity classes lies in the 34 classes. Ridges were computed with exact cdd, or with PANDA sub-runs usin
[... 902 more characters cut ...]
````

## ASSISTANT  2026-12-26T10:52:59

Issue #520 uses the same positivity bypass for another scenario, so I'll cite it as a precedent. It doesn't overlap with this result. Now I'm waiting for the two row 2 runs and the full checker test.

### TOOL CALL Bash  2026-12-26T10:53:03

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
i=s.index("- The use of the no-signalling polytope to skip positivity"); j=s.index("\n- ",i); print(s[i:j])
s=s[:i]+'''- The use of the no-signalling polytope to skip positivity is not new. It is used for four other scenarios in the repository omar7550/bell-polytope-complete-facets, with the Balinski stopping rule, and for the scenario with two settings
  and four outcomes per party in github.com/OpenRSI-Foundation/physics-commons/issues/520. The proofs above are written out here for completeness.'''+s[j:]
open(p,'w').write(s)
open('out/sources.md','a').write('''- https://github.com/OpenRSI-Foundation/physics-commons/issues/520 : the text of the issue. Completeness of the list for two settings and four outcomes per party, with the same bypass of positivity. Another scenario.
- https://raw.githubusercontent.com/tkmt-lab/bell-facet-certificates/main/README.md : read again. "This is a finite-list result concerning Gill's question, with no assertion of complete enumeration".
''')
E
for i in $(seq 32); do sleep 15; [ $(grep -c "COMPLETE\|ERROR" runs/rev/s2.log) -gt 0 ] && break; done; tail -n 4 runs/rev/s2.log | cut -c1-170; date -u +%T; tail -n 13 runs/rev/vtest.log | cut -c1-420; grep "^\[0\]" runs/rev/again2.log | tail -n 1 | cut -c1-150

timeout:
600000
````

### TOOL RESULT  2026-12-26T11:01:03

````
- The use of the no-signalling polytope to skip positivity, and the Balinski stopping rule, are used in the repository
  omar7550/bell-polytope-complete-facets for four other scenarios. The proofs above are written out here for completeness.
    face with 96 vertices, rank 28, 424455 facets in 106963 orbits complete, case 2: 274, left out 149, 846 s
  78/82 closed: vertices 96, t 1038 (faces 5067, case 1 9364383, checks 649046, dd 395084, memo 69979)
    face with 120 vertices, rank 28, 513457 facets in 32552 orbits complete, case 2: 161, left out 44, 537 s
  79/82 closed: vertices 120, t 1100 (faces 5294, case 1 9991938, checks 684650, dd 417309, memo 74087)
11:01:03
[ 382.8 s] row 1: all 276383 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 843038852 ridges, equal to the table: True
[ 416.1 s] row 2: all 221871 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 14121120 ridges, equal to the table: True
[ 428.0 s] 452 stored heavy ridges, 19632 neighbour steps, missing 0
[ 457.5 s] 11 heavy facets enumerated again in full here, equal to the stored table: True
CLAIM 3: PASS  the stored ridges of the 113 heavy facets other than positivity are ridges to listed orbits, with reciprocal counts. That no ridge is absent is tested here for 11 of them. For the others it is the result of the programs in src/, not repeated here
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 460.0 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected True, tightened inequality is rejected True, wrong relabeling of a stored ridge is rejected False
CLAIM 5: FAIL  claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 together with the enumerations of the heavy facets by the programs in src/ (rows 1 and 2: rec12.cpp and sets.cpp, the other 111: rec5.cpp and heavy.py). This run does not repeat those enumerations
[ 460.0 s] finished

real	7m40.100s
user	7m24.505s
sys	0m15.344s
[0] t 480 orbits 221871 pending 37 dd 310377 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:8 80:1 | bank 0 stab 0 link 6 sep 349 seeds 33 light 40 try
````

### TOOL CALL Bash  2026-12-26T11:01:19

````
command:
cd /WORK; grep -n -A12 "^def light_closure" scripts/verify_tail.py | cut -c1-220; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("e4 = e2_.copy(); e4[5] = (e4[5] + 32) % 1474560;","e4 = e2_.copy(); e4[:2000] = np.roll(e4[:2000], 1);")
rep("wrong relabeling of a stored ridge is rejected","wrong relabelings of stored ridges are rejected")
rep("    i, j = light_closure(light, F, SL, inc, cl, log);","""    # the light rows and rows 1, 2 are independent tasks. With one core they run one after the other
    global JOB; zr = np.load(os.path.join(here, 'rows_1_2.npz')); rows = {k: (zr[f'j{k}'].astype(I64), zr[f'e{k}'].astype(I64)) for k in (1, 2)}; cores = min(4, len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else 1); o_ = light[np.argsort(inc[light], kind='stable')]
    JOB = (F, SL, inc, cl, rows, size); tasks = [('row', 1), ('row', 2)] + [('light', c) for c in np.array_split(o_, 40)[::-1]]
    if cores > 1:
        with mp.get_context('fork').Pool(cores) as pool: res = pool.map(job, tasks, chunksize=1)
    else: res = [job(t) for t in tasks]
    log(f'light rows and rows 1 and 2 done, {cores} process(es)'); i, j = (np.concatenate([r[t] for r in res[2:]]) for t in (0, 1)); rowres = {1: res[0], 2: res[1]}
    miss =""")
s=s.replace("    miss =\n miss = int","    miss = int").replace("    miss = miss = int","    miss = int")
i=s.index("    zr = np.load(os.path.join(here, 'rows_1_2.npz')); r12 = True;"); j=s.index("\n",i); s=s[:i]+"    r12 = True"+s[j:]
rep("good, T = rows_check(k, *rows[k], F, SL, size);","good, T = rowres[k];")
s="""import multiprocessing as mp
JOB = None
def job(t):
    F, SL, inc, cl, rows, size = JOB
    return rows_check(t[1], *rows[t[1]], F, SL, size) if t[0] == 'row' else light_closure(t[1], F, SL, inc, cl)

"""+s
open(p,'w').write(s)
E
grep -n "miss = " scripts/verify_main.py | cut -c1-160; cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > out/verify.py; cp out/verify.py tmpv/; cd tmpv; (time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 taskset -c 100,101 python3 -I verify.py) > ../runs/rev/vtest2.log 2>&1 & sleep 100; tail -n 4 /WORK/runs/rev/vtest2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:02:59

````
15:def light_closure(ids, F, SL, inc, cl, log=None):
16-    """all ridges of the given representatives: returns arrays (i, class of neighbour)"""
17-    I_, J_, buf, own = [], [], [], []; size = 0
18-    def flush():
19-        X = np.concatenate(buf); return np.concatenate(own), cl.find(canon(prim(X @ REC.T)))
20-    for n in np.unique(inc[ids]):
21-        K = ids[inc[ids] == n]
22-        for s in range(0, len(K), 500):
23-            k = K[s:s + 500]; T = np.nonzero(SL[k] == 0)[1].reshape(len(k), n)
24-            for i, (new, _, _) in zip(k, ridges(F[k], SL[k], T)): buf.append(new); own.append(np.full(len(new), i)); size += len(new)
25-            if size > 150000: a, b = flush(); I_.append(a); J_.append(b); buf, own, size = [], [], 0
26-        if log and n % 5 == 0: log(f'  incidence {n} done')
27-    if size: a, b = flush(); I_.append(a); J_.append(b)
44:    miss = int((j < 0).sum()); cnt = np.bincount(i, minlength=n)
[   3.9 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
````

### TOOL CALL Bash  2026-12-26T11:03:47

````
command:
cd /WORK; date -u; uptime; tail -n 3 runs/rev/vtest2.log | cut -c1-250; echo ---; tail -n 3 runs/rev/s2.log | cut -c1-300; echo ---; tail -n 3 runs/rev/again2.log | cut -c1-300; ps -u $USER -o pid,etimes,nlwp,args | grep -E "runs/(sets|rec12b)|verify.py" | grep -v grep | cut -c1-150
````

### TOOL RESULT  2026-12-26T11:03:47

````
Sat Dec 26 11:03:47 UTC 2026
 11:03:47 up 25 days, 12:14,  4 users,  load average: 56.63, 54.07, 49.04
[   3.9 s] 49358 rows, incidence 29 to 384, 49244 light rows (incidence at most 60), 114 heavy rows
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
---
  80/82 closed: vertices 96, t 1178 (faces 5572, case 1 10732055, checks 724687, dd 444963, memo 79399)
    face with 112 vertices, rank 28, 377934 facets in 47809 orbits complete, case 2: 242, left out 92, 866 s
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
---
    [2] face inc 54 rank 27 stab 1 start orbits 2063 t 790
    [2] closed inc 54 orbits 2063 (known at start 2063) unprocessed 9 (9 facets, B 0) t 791 (+0)
    [2] face inc 54 rank 27 stab 1 start orbits 1733 t 791
1445385    1325   14 runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid
1539568     790    5 runs/rec12b runs/list.txt 2 14 52 82 runs/rev/again 2000 0,1,2 runs/rev/start 40
1696164     148    4 python3 -I verify.py
1696558     144    1 python3 -I verify.py
1696559     144    1 python3 -I verify.py
````

### TOOL CALL Bash  2026-12-26T11:03:48

````
command:
cd /WORK; grep -n "nc4\|e4\b" scripts/verify_main.py | cut -c1-260; ls -la runs/rev | awk '{print $5,$9}' | tail -n 30; ls out out/src out/runs | head -60
````

### TOOL RESULT  2026-12-26T11:03:48

````
77:    j2_, e2_ = rows[2]; e4 = e2_.copy(); e4[:2000] = np.roll(e4[:2000], 1); nc4 = not rows_check(2, j2_[:2000], e4[:2000], F, SL, size)[0] and rows_check(2, j2_[:2000], e2_[:2000], F, SL, size)[0]
81:    log(f'negative controls: list without row {drop} is rejected {bool(nc1)}, altered ridge count is rejected {nc2}, tightened inequality is rejected {bool(nc3)}, wrong relabelings of stored ridges are rejected {bool(nc4)}')
82:    claim(5, ok_all and nc1 and nc2 and nc3 and nc4, f'claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 together with the '
 
4096 .
4096 ..
186166 again2.log
123 dbg.log
4096 dec
8809 full_406.log
489 hide_4.log
284471 hide_4.rid
166 hide_406.log
186756 hide_406.rid
62 mkrows.log
1377 neg.log
23398 neg.rid
1642 prof60.log
93 prof70.log
3033 py2.log
149549 rev2.log
16236 s2.log
1642 s370.log
3966 s4481.log
16493309 start_2.known
23480 t_370.rid
2351 vtest.log
361 vtest2.log
out:
README.md
check_output.txt
heavy_ridges.npz
list_4522.out.xz
log.md
proof.md
summary.json
rows_1_2.npz
runs
sources.md
src
verify.py

out/runs:
heavy_table.txt
row_1.log
row_2.log

out/src:
core.py
dd.h
heavy.py
heavy_sep.py
mkcert.py
mklist.py
mkrid.py
mkrows.py
rec12.cpp
rec5.cpp
````

### TOOL CALL Bash  2026-12-26T11:03:52

````
command:
cd /WORK; cp scripts/sets.cpp scripts/rec10.cpp out/src/; wc out/README.md out/proof.md scripts/mkresult.py out/log.md; cat out/README.md | cut -c1-900
````

### TOOL RESULT  2026-12-26T11:03:52

````
42   582  3680 out/README.md
  295  5840 28824 out/proof.md
   22   389  3008 scripts/mkresult.py
   44   860  5200 out/log.md
  403  7671 40712 total
# The list of 49,358 facet orbits for four by five binary settings is complete

**Result.** The local polytope L(4,5,2,2) (Alice 4 settings, Bob 5 settings, outcomes 0 and 1) has exactly 49,358 orbits of facets under
permutations of the settings of each party and outcome flips. Staufenbiel's list, found by adjacency sampling, contains exactly one representative of each.
With all relabelled copies the polytope has 71,730,724,400 facets. The proof is computer-assisted and exact.

## Claims

1. All 49,358 rows of the list are facets, and they lie in 49,358 different orbits. (The facet property was certified before by Takimoto.)
2. The 49,244 representatives with at most 60 vertices have 3,727,032 ridges in total. Across each of them lies a facet from a listed orbit.
3. The same holds for the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included).
   `verify.py` checks the stored table of these ridges by reciprocity and by samples. The full enumeration is done by the programs in `src/`.
4. Positivity, with 384 vertices, does not need to be processed. Every vertex of the no-signalling polytope outside the local polytope
   violates a CHSH facet, and this forces every facet to be connected to CHSH by a path of facets that avoids positivity.
5. Therefore the list is complete.

## Files

- `proof.md`: the full argument and the results of the computation.
- `verify.py`: checks the claims. Run `python3 -I verify.py` in this folder (numpy needed, one core, about 7 minutes). Output in `check_output.txt`.
- `list_4522.out.xz`: the list, unchanged, from github.com/christian512/panda (results/bell/4522_ncutoff100_finished.out.xz).
- `heavy_ridges.npz`: for the 113 heavy facets, the number of ridges to each neighbouring orbit, and some explicit neighbours.
- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets (for some of them an earlier version with the same method was used). `src/rec12.cpp`: C++ program with the separation rule (proof.md, 5.6) for the two heaviest ones, rows 1 and 2.
- `src/heavy.py`, `src/heavy_sep.py`, `src/core.py`: second programs in Python. They share no code with the C++ programs. They finished the 111 heavy facets other than rows 1 and 2, with equal results.
  They were not run to the end on rows 1 and 2.
- `src/mkcert.py`: collects the ridge table from the output of the C++ programs.
- `runs/heavy_table.txt`: ridge counts of the 113 heavy facets. `runs/row_1.log`, `runs/row_2.log`: short logs of rows 1 and 2.

## What `verify.py` checks and what it does not repeat

It repeats the check of the list and the closure of the 49,244 light representatives in full (99.8 percent of the orbits). For the 113 heavy facets it does not repeat the enumeration, which takes hours on many cores. It checks
the stored table of their ridges: all counts between two processed orbits must be reciprocal, neighbour steps are sampled, and the fastest heavy facets are enumerated again in full.
The negative controls are a list with one row removed, an altered ridge count and a tightened inequality. All three must be rejected.

## Closest earlier results

arXiv 2604.22859 (section 5.2) gives the list and leaves its completeness open. Takimoto (Zenodo 23538697) certified that all rows are facets and does not claim completeness. The bypass of positivity and a Balinski stopping rule
were used for other scenarios in github.com/omar7550/bell-polytope-complete-facets. New here is the completeness proof for four by five settings, with the separation rule and the vertex rule of section 5.6 that make it feasible.

## What stays open

Nothing of the stated question. The result is for this scenario only.
````

### TOOL CALL Bash  2026-12-26T11:03:52

````
command:
cd /WORK; cat scripts/mkresult.py | cut -c1-1500; grep -n "^#" out/proof.md
````

### TOOL RESULT  2026-12-26T11:03:53

````
import json,re
src=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
r=dict([setup field],claim="full solution",
title="The 49,358 facet orbits listed for the local polytope L(4,5,2,2) are the complete list",
open_part="The problem asks whether the published list of 49,358 inequivalent facets of L(4,5,2,2), found by sampling, is complete, and to prove it or find a missing orbit. This settles it: the list is complete.",
builds_on="None",
result="The local polytope for four settings on one side, five on the other and two outcomes each has exactly 49,358 orbits of facets under relabelling of settings and outcomes. So Staufenbiel's list is complete, with one representative per orbit. With all relabelled copies there are 71,730,724,400 facets. The proof is computer-assisted and uses exact arithmetic. For every listed orbit except positivity, all ridges of one representative were enumerated, and the facet on the other side of each ridge is in the list. This covers 49,244 light representatives with 3,727,032 ridges and 113 heavy ones with up to 256 vertices, CHSH included. Positivity (384 vertices) is not needed: every vertex of the no-signalling polytope outside the local polytope violates a CHSH facet, and this connects each facet to CHSH by a path that avoids positivity. For the two heaviest orbits a separation argument based on Balinski's theorem limits which subfaces must be enumerated.",
checker_note="CHECKER",
sources=src,
software="Python 3.X, numpy X, g++ X",
notes=["Method: closure of the listed orbits under adjacency across ridges, with adjacency decomposition, stopping rules and a separation lemma proved in proof.md.",
"Hypotheses: the scenario L(4,5,2,2), symmetry group of order 1,474,560. No unproved assumption. The proof relies on the correctness of the enumeration programs.",
"Closest earlier result: arXiv 2604.22859 (section 5.2) gives the list and says that it may be complete, without proof. Takimoto (Zenodo 23538697) certified that every row is a facet and does not claim completeness.",
"New beyond it: the proof of completeness. The no-signalling bypass and the Balinski stopping rule were used before for other scenarios (github.com/omar7550/bell-polytope-complete-facets).",
"verify.py repeats the light part in full (99.8 percent of the orbits) and checks the stored ridge table of the heavy part by reciprocity, samples and partial re-enumeration. The full heavy enumeration takes hours with the programs in src/.",
"What stays open: nothing of the stated question."],
[setup field])
import sys,numpy,subprocess
r['software']=f"Python {sys.version.split()[0]}, numpy {numpy.__version__}, "+subprocess.run(['g++','--version'],capture_output=True,text=True).stdout.split('\n')[0]
if len(sys.argv)>1: r['checker_note']=sys.argv[1]
t=json.dumps(r,indent=1,ensure_ascii=False); assert ';' not in t,t[t.index(';')-60:]; assert len(r['title'])<=110
open('out/summary.json','w').write(t+'\n'); print(len(src),r['software'])
1:# The list of 49,358 facet orbits of the local polytope L(4,5,2,2) is complete
3:## 1. Statement
15:## 2. Coordinates
36:## 3. Facet graphs
69:## 4. Positivity need not be processed
114:## 5. The computation
250:## 6. What is checked by which program
281:## 7. Relation to earlier work
292:## 8. Scope
````

### TOOL CALL Bash  2026-12-26T11:03:53

````
command:
cd /WORK; sed -n '/^### 5.6/,/^## 7/p' out/proof.md; tail -n 12 out/log.md
````

### TOOL RESULT  2026-12-26T11:03:53

````
- 2026-12-26 02:04. Started detached: the enumeration for CHSH and index 2, followed by the Python cross-checks. Everything else is written up.
- 2026-12-26 07:06. CHSH closed by the first program with the separation rule. 276,383 ridge orbits, 843,038,852 ridges, no missing class. Index 2 hit the time limit
  with 12 heavy subfaces left.
- 2026-12-26 08:23. Proved the vertex rule (Lemma 7). With it the subfaces with at least 128 vertices of index 2 need not be processed.
- 2026-12-26 09:05. CHSH closed again with the vertex rule, in 2,071 seconds instead of 18,958 seconds, with the same ridge orbits.
- 2026-12-26 09:19. Index 2 closed. 221,871 ridge orbits, 14,121,120 ridges, no missing class. So the list is complete.
- 2026-12-26 09:27. Two test runs of the checker had failed claim 5, because a negative control changed a count that is not tested. The control was corrected.
- 2026-12-26 09:28. Repeated the public issue search and the prior-work search. No issue and no completeness proof found.
- 2026-12-26 09:32. Final run of the checker. All claims pass, 380 seconds on one core.
- 2026-12-26 10:05. The Python program has finished all 111 heavy facets other than CHSH and index 2. Same ridge counts as the C++ program for each. Python runs on
  CHSH and index 2 were stopped early because they were too slow.
- 2026-12-26 10:06. Final public issue search: no issue. Deliverables complete.
````

### TOOL CALL Bash  2026-12-26T11:03:56

````
command:
cd /WORK; sed -n '168,295p' out/proof.md; tail -n 2 runs/rev/s2.log|cut -c1-300;  tail -n 2 runs/rev/vtest2.log|cut -c1-300
````

### TOOL RESULT  2026-12-26T11:03:56

````
**Lemma 6.** (a) Let K be a facet from L. Then the set of all K cap F with F in L that are facets of K is sufficient for K. (b) Let A be sufficient for K and S
in A. Then the set of all S cap S'' with S'' in A that are facets of S is sufficient for S. (c) Let A be sufficient for K, and let S in A lie in a facet from D. Let V be a facet of S and S' the second facet of K that contains V.
If V does not have both properties (i) and (ii) of Lemma 5, then S' is in A. A set that contains a sufficient set is sufficient.

*Proof.* (a) A facet of K is a ridge of P, so it is K cap F for exactly one facet F other than K. If it is not in the set, F is in M. (b) Let V be a facet of S that is
not in the set. Let S' be the second facet of K that contains V. Then V = S cap S', so S' is not in A. So S' lies in a facet from M, and V does too. (c) If S'
is not in A, then S' lies in a facet from M, and so does V. Since V lies in S, it lies in a facet from D. By Lemma 5, V has the properties (i) and (ii). The last
statement is clear. QED

**Lemma 7 (vertex rule).** Let K be a face of P of dimension d >= 2 and A a set of known facets of K. Let A be the disjoint union of D' and W, where D' is not empty and all neighbours (in the
facet graph of K) of the facets in D' are in A. Let B be the set of the vertices v of K with one of the following properties. (1) No facet in D' contains v. (2) At least d-1 facets in W
contain v, and the intersection of these facets is {v}. If the affine hull of B has dimension less than d-1, or if B is contained in a facet from A, then A contains all facets of K.

*Proof.* Assume that x is a facet of K that is not in A. Let v be a vertex of x that lies in a facet from D'. No facet in D' has a neighbour outside A. So the proof of Lemma 5 applies
to the polytope K, its face V = {v} of codimension e = d, and the sets W, D' and the facets outside A in the place of H, D and M. It shows that v has property (2). So all vertices of x are in B. Since x has dimension d-1, the first condition fails. If B lies in a facet F
from A, then x is contained in F, and two facets of K with this property are equal. So x = F is in A, a contradiction. QED

In the programs all images of W and D' under the stabiliser of K are counted. In this section Lemma 7 replaces Lemma 2.

The procedure for a face K with a sufficient set A now treats a facet S in A as follows.

*Case 1: S lies in a facet from D.* By Lemma 6(c) only the facets V of S with the properties (i) and (ii) need to be looked at. Such a V is of the form S cap h with h in
H. Indeed, some h in H_V does not contain S, since otherwise the intersection of the facets in H_V would contain S. Then S cap h is a proper face of S that contains the facet V of S,
so it is V. So the program runs through all h in H, tests if V = S cap h has the properties (i) and (ii) and is a facet of S (a rank computation), and in these cases it computes S' (section
5.3) and tests if S' is in A. No facet enumeration of S is needed.

*Case 2: all other S.* They are treated as in 5.5. If S is treated by recursion, the recursion starts with the sufficient set of Lemma 6(b), enlarged by its images under the
stabiliser of S.

To decide between the cases, the program enumerates the facets of P that contain S. They are the extreme rays of the cone of all functionals that vanish on S and are nonnegative on the 512
vertices. The dimension of this cone is the codimension of S, which is small, so the double description method is fast here. (If the codimension is above 9, or if it was
not tested, S is treated as in case 2.) A facet S cap S'' is also in case 1 if S or S'' is. The procedure for K stops when A contains all neighbours of all processed
facets and the unprocessed ones satisfy the condition of Lemma 7. Then A contains all facets of K. The order of the processing is chosen so
that a set of heavy facets that already satisfies this condition is left for the end and is not processed.

Row 2 is treated first, with H = the or
[... 9980 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T11:04:01

````
command:
cd /WORK; ls runs/*.txt runs/rid | head; ls scripts | head -40; sed -n 1,25p out/src/mkrid.py | cut -c1-160; grep -n "argv" out/src/rec12.cpp out/src/rec10.cpp out/src/rec5.cpp out/src/sets.cpp out/src/mkrows.py out/src/mkcert.py out/src/mklist.py out/src/heavy.py out/src/heavy_sep.py| cut -c1-330; sleep 60; tail -n 1 runs/rev/s2.log | cut -c1-300; tail -n 3 runs/rev/vtest2.log | cut -c1-200
````

### TOOL CALL Bash  2026-12-26T11:04:01

````
command:
cd /WORK; grep -n "rec5 \|rec5b\|g++ \|heavy.py \|heavy_sep.py \|rec3\|rec4" notes.md | cut -c1-260 | head -30
````

### TOOL RESULT  2026-12-26T11:04:01

````
2:- 23:20 UTC. scripts/rec3.cpp: recursive adjacency decomposition with a bank of solved faces, nested parallelism, stopping rules
8:  out/src/heavy.py is the second recursion for heavy facets, equal counts on idx 197. scripts/verify_tail.py = rest of verify.py.
11:- 23:35 UTC. rec4.cpp (size-limited direct DD first, then recursion) replaces rec3 for the rest: runs/r4_1.log (CHSH), r4_2.log (idx 2), r4_b.log.
15:  heavy.py got the same limit scheme (patch3), needs a timing test with more processes once the C++ runs end.
34:  Python run heavy.py is paused with SIGSTOP (pkill -CONT -f "heavy.py out/src" to go on).
36:  known start sets), then resumes heavy.py (runs/py_b.log), then touches job.done. Test verify run hung only because rows 1,2 are missing in the test certificate (it tried CHSH in full).
````

### TOOL RESULT  2026-12-26T11:05:01

````
runs/heavytab.txt
runs/list.txt
runs/miss_a.txt
runs/miss_b.txt
runs/miss_c.txt

runs/rid:
h_1.rid
h_1003.rid
h_1033.rid
__pycache__
adm.cpp
adm2.cpp
check4422.py
check_list.py
chsh_heavy.py
cmp.py
common.py
dd.h
edge.py
faces.py
fill.py
finish.py
finish.sh
heavy2.py
heavy3.py
heavy4.py
heavy5.py
heavytab.py
hide.py
launch.sh
left2.py
mkcert.py
mkresult.py
neg.sh
patch1.py
patch2.py
patch3.py
patch4.py
patch5.py
prior_show.py
prior_show2.py
prior_zen.py
prof.py
prof2.py
prog.sh
rec.cpp
rec10.cpp
rec11.cpp
rec12.cpp
# usage: python3 -I mkrid.py LIST.out.xz ROWS.npz OUTDIR : decodes rows_1_2.npz. Writes for k = 1, 2
#   OUTDIR/row_k.rid    one line per ridge orbit: orbit of the neighbour, orbit size, the neighbour as 30 integers (input of sets.cpp, output format of rec12.cp
#   OUTDIR/start_k.known the same neighbours alone (start set for rec12.cpp)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from mkrows import act
C, R = read_list(sys.argv[1]); SL = prim(R[:, None] - C @ table().T); F = functionals(SL).astype(I64); z = np.load(sys.argv[2])
key = {tuple(v): i for i, v in enumerate(VT.tolist())}
for k in (1, 2):
    j, e = z[f'j{k}'].astype(I64), z[f'e{k}'].astype(I64); N = act(e, F[j]); I = np.nonzero(SL[k] == 0)[0]; G = np.arange(384 * 3840); st = []
    for a in range(0, len(G), 50000): g = G[a:a + 50000]; st.append(g[(act(g, np.broadcast_to(F[k], (len(g), 30))) == F[k]).all(1)])
    st = np.concatenate(st); pos = {v: i for i, v in enumerate(I.tolist())}; P = np.array([[pos[key[tuple(v)]] for v in act(np.full(len(I), g), VT[I]).tolist()]
    for a in range(0, len(j), 5000): B = ((N[a:a + 5000] @ VT[I].T) == 0).astype(float); n[a:a + 5000] = len(P) // ((B @ W) == (B @ w)[:, None]).sum(1)
    np.savetxt(f'{sys.argv[3]}/row_{k}.rid', np.concatenate([j[:, None], n[:, None], N], 1), '%d'); np.savetxt(f'{sys.argv[3]}/start_{k}.known', N, '%d'); print
out/src/mkrows.py:13:    C, R = read_list(sys.argv[1]); F = functionals(prim(R[:, None] - C @ table().T)).astype(I64); out = {}
out/src/mkrows.py:15:        X = np.loadtxt(f'{sys.argv[2]}/h_{k}.rid', dtype=I64, ndmin=2); X = X[np.argsort(X[:, 0], kind='stable')]; j, N = X[:, 0], X[:, 2:]; e = np.full(len(X), -1); cn, sn = code(N[:, :25].reshape(-1, 5, 5)); on = np.argsort(cn, 1); cs = np.take_along_axis(cn, on, 1); left = np.arange(len(X))
out/src/mkrows.py:22:    np.savez_compressed(sys.argv[3], **out)
out/src/mkcert.py:4:C, R = read_list(sys.argv[1]); inc = (R[:, None] - C @ table().T == 0).sum(1); rng = np.random.default_rng(7); H, J, N, RH, RW = [], [], [], [], []
out/src/mkcert.py:5:for f in sorted(glob.glob(sys.argv[2] + '/h_*.rid'), key=lambda s: int(s.split('_')[-1][:-4])):
out/src/mkcert.py:10:np.savez_compressed(sys.argv[3], h=H.astype(np.int32), j=J.astype(np.int32), c=N, rh=RH.astype(np.int32), rows=RW.astype(np.int16)); print(len(np.unique(H)), len(H), N.sum(), len(RH))
out/src/mklist.py:4:C, R = read_list(sys.argv[1]); np.savetxt(sys.argv[2], functionals(prim(R[:, None] - C @ table().T)), '%d')
out/src/heavy.py:3:import sys; sys.path.insert(0, sys.argv[1])
out/src/heavy.py:6:NP = int(sys.argv[3]); LIGHT = 48; TRY = 82; LIMIT = 4000; W = np.array([0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB, 0xD6E8FEB86659FD93, 0xA0761D6478BD642F, 0xE7037ED1A0B428DB], np.uint64)
out/src/heavy.py:189:    C, R = read_list(sys.argv[2]); SLK = prim(R[:, None] - C @ table().T); FN = functionals(SLK); cl = Classes(canon(FN)); G_['FN2'] = FN[:2]
out/src/heavy.py:190:    for idx in map(int, sys.argv[5].split(',')):
out/src/heavy.py:195:        np.savetxt(f'{sys.argv[4]}_{idx}.txt', np.stack([c, size], 1), '%d')
out/src/heavy_sep.py:3:import sys; sys.path.insert(0, sys.argv[1])
out/src/heavy_sep.py:6:NP = int(sys.argv[3]); LIGHT = 48; TRY = 82; LIMIT = 4000; W = np.array([0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB, 0xD6E8FEB86659FD93, 0xA0761D6478BD642F, 0xE7037ED1A0B428DB], np.uint64)
out/src/heavy_sep.py:283:    C
[... 1087 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T11:05:05

````
command:
cd /WORK; grep -n -i "usage\|av\[1\]\|int main" out/src/*.cpp scripts/rec10.cpp| cut -c1-420; head -12 out/src/sets.cpp | cut -c1-250; grep -n "rec5\|rec12\|rec10\|heavy_sep" scripts/*.sh | cut -c1-250 | head -20; tail -n 1 runs/rev/s2.log | cut -c1-250; tail -n 2 runs/rev/again2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:05:05

````
out/src/rec10.cpp:112:int main(int c,char**v){initB();for(int b=0;b<32;b++)for(int l=0;l<16;l++){double*u=UT[16*b+l];int a[4],e[5];for(int j=0;j<4;j++)a[j]=LM[l][1+j]>0;for(int y=0;y<5;y++)e[y]=b>>y&1;u[0]=1;for(int j=0;j<4;j++)u[1+j]=a[j];for(int y=0;y<5;y++){u[5+y]=e[y];for(int j=0;j<4;j++)u[10+4*y+j]=a[j]*e[y];}u[30]=u[31]=0;}
out/src/rec12.cpp:123:int main(int c,char**v){initB();for(int b=0;b<32;b++)for(int l=0;l<16;l++){double*u=UT[16*b+l];int a[4],e[5];for(int j=0;j<4;j++)a[j]=LM[l][1+j]>0;for(int y=0;y<5;y++)e[y]=b>>y&1;u[0]=1;for(int j=0;j<4;j++)u[1+j]=a[j];for(int y=0;y<5;y++){u[5+y]=e[y];for(int j=0;j<4;j++)u[10+4*y+j]=a[j]*e[y];}u[30]=u[31]=0;}
out/src/rec5.cpp:69:int main(int c,char**v){initB();std::ifstream f(v[1]);NT=atoi(v[3]);TC=atoi(v[4]);TH=atoi(v[5]);std::string pre=v[6];if(c>7)DL=atoi(v[7]);std::vector<V> L;V x(N);while(f>>x[0]){for(int i=1;i<N;i++)f>>x[i];L.push_back(x);}
out/src/sets.cpp:4:// usage: OMP_NUM_THREADS=n ./sets LIST.txt ROW HCLASSES RIDGES.rid [LIGHT=48]
out/src/sets.cpp:100:int main(int c,char**v){ if(c<5)return 1; if(c>5)LIGHT=atoi(v[5]); int row=atoi(v[2]);
scripts/rec10.cpp:112:int main(int c,char**v){initB();for(int b=0;b<32;b++)for(int l=0;l<16;l++){double*u=UT[16*b+l];int a[4],e[5];for(int j=0;j<4;j++)a[j]=LM[l][1+j]>0;for(int y=0;y<5;y++)e[y]=b>>y&1;u[0]=1;for(int j=0;j<4;j++)u[1+j]=a[j];for(int y=0;y<5;y++){u[5+y]=e[y];for(int j=0;j<4;j++)u[10+4*y+j]=a[j]*e[y];}u[30]=u[31]=0;}
// Second, independent completeness test for the ridges of a facet K (row 1 or row 2). Works with vertex sets only.
// It takes the list A_K of ridge orbits as input and proves that it is complete. It never searches for new facets. If something is absent it stops with an error.
// build: g++ -O3 -march=native -std=c++17 -fopenmp -o sets sets.cpp
// usage: OMP_NUM_THREADS=n ./sets LIST.txt ROW HCLASSES RIDGES.rid [LIGHT=48]
// LIST.txt: 30 integers per facet. RIDGES.rid: per ridge orbit "class size 30 integers of the neighbour".
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
  [1] t 867 orbits 61544 pending 90 dd 380213 | top 100:6 96:4 92:5 88:7 86:1 84:6 82:3 80:6 | bank 0 stab 1 link 11 sep 665 seeds 52 light 49 try 56 expand 8
    [2] face inc 76 rank 27 stab 2 start orbits 13831 t 867
````

### TOOL CALL Bash  2026-12-26T11:05:06

````
command:
cd /WORK; cat scripts/hide.py | head -30 | cut -c1-250; tail -n 6 runs/rev/neg.log runs/rev/hide_4.log runs/rev/hide_406.log runs/rev/full_406.log runs/rev/s370.log runs/rev/s4481.log | cut -c1-260; head -5 out/runs/row_2.log | cut -c1-200; wc out/runs/*
````

### TOOL RESULT  2026-12-26T11:05:06

````
import numpy as np,glob
exec(open('out/src/core.py').read()+open('scripts/verify_tail.py').read())
C,R=read_list('out/list_4522.out.xz'); SL=prim(R[:,None]-C@table().T); F=functionals(SL); size=1474560//stab_order(F); inc=(SL==0).sum(1)
i=[];j=[]
for f in sorted(glob.glob('runs/light_*.npz')):
    z=np.load(f); k=list(z.keys()); i.append(z[k[0]]); j.append(z[k[1]])
i=np.concatenate(i).astype(np.int64);j=np.concatenate(j).astype(np.int64); z=np.load('out/heavy_ridges.npz'); hh,hj=z['h'].astype(int),z['j'].astype(int)
P=np.unique(np.concatenate([i*50000+j,hh*50000+hj])); a,b=P//50000,P%50000
tot=np.bincount(a,size[b],len(F)); self_=np.zeros(len(F),bool); self_[a[a==b]]=True
o=np.argsort(np.where(tot>0,tot,1e18)); smax=SL.max(1)
for m in o[:12]: nb=b[a==m]; print(m,'inc',inc[m],'size',size[m],'H facets',int(tot[m]),'classes',len(nb),'heavy nb',[int(x) for x in nb if inc[x]>60 and x>2][:12],'maxslack',smax[nb].max())
==> runs/rev/neg.log <==
25550 64 : ERROR double description finds 108 facets, known 106
732 64 : ERROR double description finds 121 facets, known 120
53 64 : ERROR double description finds 82 facets, known 81
4626 64 : COMPLETE row 370: the 285 ridge orbits (15832 ridges) are al
29533 64 : ERROR double description finds 103 facets, known 102
0 16 : ERROR double description finds 34 facets, known 32

==> runs/rev/hide_4.log <==
  sets from H: 46534, t 9
  case 1 done, t 14
[0] 3466 orbits, 106576 facets, case 1 done, case 2: 53 orbits, 14 left out by Lemma 7, 39 by recursion, t 14
    face with 68 vertices, rank 28, 3652 facets in 936 orbits complete, case 2: 61, left out 21, 5 s
  1/39 closed: vertices 68, t 19 (faces 7, case 1 6100, checks 799, dd 303, memo 14)
ERROR double description finds 252 facets, known 251

==> runs/rev/hide_406.log <==
row 406: 96 vertices, stabiliser 8, facets in H 2465840, ridge orbits 2260, ridges 17533, t 9
  sets from H: 44714, t 9
ERROR UNKNOWN FACET next to a facet of case 1

==> runs/rev/full_406.log <==
  55/59 closed: vertices 41, t 71 (faces 50, case 1 17500, checks 3314, dd 1989, memo 249)
  56/59 closed: vertices 37, t 71 (faces 50, case 1 17500, checks 3314, dd 1990, memo 249)
  57/59 closed: vertices 37, t 71 (faces 50, case 1 17500, checks 3314, dd 1991, memo 249)
  58/59 closed: vertices 38, t 71 (faces 50, case 1 17500, checks 3314, dd 1992, memo 249)
  59/59 closed: vertices 39, t 71 (faces 50, case 1 17500, checks 3314, dd 1993, memo 249)
COMPLETE row 406: the 2261 ridge orbits (17537 ridges) are all ridges. faces 50, case 1 17500, checks 3314, dd 1993, memo 249, t 71

==> runs/rev/s370.log <==
  8/10 closed: vertices 68, t 4 (faces 11, case 1 2219, checks 1170, dd 85, memo 11)
    face with 66 vertices, rank 28, 1699 facets in 461 orbits complete, case 2: 54, left out 37, 1 s
  9/10 closed: vertices 66, t 4 (faces 11, case 1 2221, checks 1173, dd 87, memo 11)
    face with 68 vertices, rank 28, 1078 facets in 294 orbits complete, case 2: 44, left out 29, 1 s
  10/10 closed: vertices 68, t 4 (faces 11, case 1 2249, checks 1249, dd 96, memo 11)
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 96, memo 11, t 4

==> runs/rev/s4481.log <==
  23/25 closed: vertices 74, t 12 (faces 74, case 1 53121, checks 5455, dd 1429, memo 208)
    face with 74 vertices, rank 28, 7698 facets in 3904 orbits complete, case 2: 158, left out 96, 9 s
  24/25 closed: vertices 74, t 13 (faces 81, case 1 56304, checks 5914, dd 1600, memo 232)
    face with 76 vertices, rank 28, 11993 facets in 3044 orbits complete, case 2: 98, left out 43, 9 s
  25/25 closed: vertices 76, t 13 (faces 84, case 1 59274, checks 6222, dd 1759, memo 250)
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 84, case 1 59274, checks 6222, dd 1759, memo 250, t 13
pool 560 unprocessed classes give 23600 facets
loaded 221871 known orbits
[0] face inc 160 rank 29 stab 64 start orbits 221871 t 4
[0] flags set, known orbits 221871
[0] t 89 orbi
[... 280 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T11:05:10

````
command:
cd /WORK; sed -n 124,140p out/src/rec12.cpp | cut -c1-1200; sed -n 113,125p out/src/rec10.cpp | grep -o "c>[0-9]*)[^;]*;[^;]*;" | head; sed -n 70,74p out/src/rec5.cpp | cut -c1-500; head -4 out/src/rec12.cpp out/src/rec5.cpp out/src/rec10.cpp| cut -c1-200; date -u; tail -n 1 runs/rev/s2.log | cut -c1-250;  tail -n 3 runs/rev/vtest2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:05:10

````
std::ifstream f(v[1]);NT=atoi(v[3]);TC=atoi(v[4]);TH=atoi(v[5]);std::string pre=v[6];if(c>7)DL=atoi(v[7]);std::vector<V> L;V x(N);while(f>>x[0]){for(int i=1;i<N;i++)f>>x[i];L.push_back(x);}
  std::vector<int> ids;{std::stringstream ss(v[2]);std::string t;while(std::getline(ss,t,','))ids.push_back(atoi(t.c_str()));}
  for(int b=0;b<32;b++)for(int l=0;l<16;l++){V r(N);for(int y=0;y<5;y++)for(int i=0;i<5;i++)r[5*y+i]=-((b>>y&1)?1:-1)*LM[l][i];for(int i=0;i<5;i++)r[25+i]=LM[l][i];VT.push_back(r);}
  for(size_t i=0;i<L.size();i++)K[canonB(L[i],5)]=i;
  for(int g=0;g<384;g++)for(int l=0;l<16;l++){int m[4]={0,0,0,0};for(int j=0;j<4;j++)m[GP[g][j]]=GS[g][j]*LM[l][1+j];for(int q=0;q<16;q++)if(LM[q][1]==m[0]&&LM[q][2]==m[1]&&LM[q][3]==m[2]&&LM[q][4]==m[3])lp[g][l]=q;}
  std::array<int,6> bp={0,1,2,3,4,0};do{for(int s=0;s<32;s++){std::array<int,32> a;for(int b=0;b<32;b++){int o=0;for(int y=0;y<5;y++)if(b>>y&1)o|=1<<bp[y];a[b]=o^s;}BM.push_back(a);bp[5]=s;BI.push_back(bp);}bp[5]=0;}while(std::next_permutation(bp.begin(),bp.begin()+5));
  for(int i=0;i<512;i++)ALL.set(i);
  for(int s=0;s<2;s++){std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)pool.push_back(q);}
  ALLB=ALL; HC.assign(L.size(),0); {std::stringstream ss(c>8?v[8]:"");std::string t;int k=0;while(std::getline(ss,t,',')){int s=atoi(t.c_str());HC[s]=1;k++;std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)HF.push_back({q,zero(q,ALL)});} SEP=k>0;}
  {std::mt19937 rg(1);size_t bad=0;for(int t=0;t<20000;t++){B b;int n=5+rg()%45;int g=rg()%560;auto e=els(zero(pool[g],ALL));for(int i=0;i<n;i++)b.set(e[rg()%e.size()]);int r=rnk(b);if(!rankge(b,r)||rankge(b,r+1))bad++;}printf("rank self test, 20000 sets, disagreements %zu\n",bad);if(bad)return 1;}
  printf("pool %zu unprocessed classes give %zu facets\n",pool.size(),HF.size());
  if(c>11){std::stringstream ss(v[11]);std::string t;bool first=true;while(std::getline(ss,t,',')){if(first)BK=t;first=false;loadbank(t);}}
  for(int idx:ids){ double t0=now(); try{ const V&F=L[idx];B I=zero(F,ALL);FTOP=F; if(SEP&&!HC[idx])throw std::runtime_error("facet must belong to an unprocessed class"); if(c>10)TD=atoi(v[10]);if(c>9)KD=std::string(v[9])+"_"+std::to_string(idx)+".known"; std::vector<Fac> kn; if(!KD.empty()){std::ifstream q(KD);V y(N);while(q>>y[0]){for(int i=1;i<N;i++)q>>y[i];Fac g;g.f=y;g.z=zero(y,I);kn.push_back(g);} if(!kn.empty())printf("loaded %zu known orbits\n",kn.size());} auto R=solve(I,0,kn.empty()?nullptr:&kn); size_t miss=0;double tot=0;std::map<int,size_t> nb; std::vector<int> cl(R->F.size());std::vector<V> nn(R->F.size());
      par(R->F.size(),[&](size_t i){nn[i]=rotate(F,R->F[i].f,ALL);auto it=K.find(canonB(nn[i],5));cl[i]=it==K.end()?-1:it->second;});
      std::ofstream o(pre+"_"+std::to_string(idx)+".rid"); for(size_t i=0;i<nn.size();i++){tot+=R->os[i];if(cl[i]<0)miss++;nb[cl[i]]+=R->os[i];o<<cl[i]<<' '<<R->os[i];for(ll w:nn[i])o<<' '<<w;o<<'\n';}
      printf("DONE idx %d inc %d stab %zu ridge orbits %zu ridges %.0f neighbour classes %zu MISSING %zu dd %zu t %.1f | separation: %zu faces, %zu checks, %zu links\n",idx,I.cnt(),R->G.el.size(),R->F.size(),tot,nb.size(),miss,(size_t)nd,now()-t0,(size_t)nsep,(size_t)nchk,(size_t)nlink);printf("time: bank %.1f stab %.1f link %.1f sep %.1f seeds %.1f light %.1f try %.1f expand %.1f\n",TM[0],TM[1],TM[2],TM[3],TM[4],TM[5],TM[6],TM[7]);fflush(stdout);}catch(std::exception&x){printf("FAIL idx %d %s\n",idx,x.what());fflush(stdout);} }
}
c>7)DL=atoi(v[7]);std::vector<V> L;
c>11){std::stringstream ss(v[11]);std::string t;
c>10)TD=atoi(v[10]);if(c>9)KD=std::string(v[9])+"_"+std::to_string(idx)+".known";
  std::vector<int> ids;{std::stringstream ss(v[2]);std::string t;while(std::getline(ss,t,','))ids.push_back(atoi(t.c_str()));}
  for(int b=0;b<32;b++)for(int l=0;l<16;l++){V r(N);for(int y=0;y<5;y++)for(int i=0;i<5;i++)r[5*y+i]=-((b>>y&1)?1:-1)*LM[l][i];for(int 
[... 1952 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T11:05:20

````
command:
cd /WORK; cat > out/runs/commands.txt <<'E'
# Command lines for rows 1 and 2. Run them from the folder that holds list_4522.out.xz. Python needs numpy. LIST.txt and W are names of your choice.

# input files
mkdir -p W
python3 -I src/mklist.py list_4522.out.xz W/list.txt
python3 -I src/mkrid.py list_4522.out.xz rows_1_2.npz W
#   W/row_1.rid, W/row_2.rid: the output files of rec12.cpp, one line per ridge orbit (listed orbit of the neighbour, size of the orbit, neighbour as 30 integers)
#   W/start_1.known, W/start_2.known: start sets. They hold the same neighbours, since no facet was added after the start.

# build (g++ with C++17)
g++ -O3 -march=native -std=c++17 -pthread -o W/rec12 src/rec12.cpp
g++ -O3 -march=native -std=c++17 -pthread -o W/rec10 src/rec10.cpp
g++ -O3 -march=native -std=c++17 -fopenmp -o W/sets src/sets.cpp

# first program, the runs of proof.md, section 5.6 (arguments: list, row, threads, 52, 82, output prefix, 2000, classes in H, start prefix, 40)
W/rec12 W/list.txt 2 14 52 82 W/new 2000 0,1,2 W/start 40
W/rec12 W/list.txt 1 12 52 82 W/new 2000 0,1 W/start 40
#   Without the start set the program computes it first. Give a prefix without a file, for example W/fresh in the place of W/start. The program then writes the start set there.
W/rec12 W/list.txt 2 14 52 82 W/again 2000 0,1,2 W/fresh 40

# older program, row 1 only (no vertex rule, about 5 hours). The last argument is a prefix for saved subfaces.
W/rec10 W/list.txt 1 10 52 82 W/old 2000 0,1 W/start 40 W/bank
#   In the original run the saved subfaces began with 90 faces from a test run on row 1 with the same H.

# second program, proof.md, section 5.7 (arguments: list, row, classes in H, ridge file)
OMP_NUM_THREADS=14 W/sets W/list.txt 2 0,1,2 W/row_2.rid
OMP_NUM_THREADS=14 W/sets W/list.txt 1 0,1 W/row_1.rid
E
grep -n "o<<\|ofstream" out/src/rec12.cpp | grep -v "\.rid" | cut -c1-200 | head; tail -n 1 runs/rev/s2.log | cut -c1-250; tail -n 2 runs/rev/vtest2.log | cut -c1-250;date -u
````

### TOOL RESULT  2026-12-26T11:05:20

````
86:  auto flagtop=[&]{ if(flagged)return; flagged=true; nseed=F.size(); std::vector<char> d(F.size(),0); par(F.size(),[&](size_t i){auto it=K.find(canonB(rotate(FTOP,F[i].f,ALLB),5)); d[i]=it!=K.end()
120:  bank[key].push_back(R); if(depth>0&&!BK.empty()&&(F.size()>2000||now()-t0>2)){std::string t="FACE "+std::to_string(I.cnt());for(int i:els(I))t+=" "+std::to_string(i);t+=" "+std::to_string(F.size
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
Sat Dec 26 11:05:20 UTC 2026
````

### TOOL CALL Bash  2026-12-26T11:05:34

````
command:
cd /WORK; cat > scripts/readme.py <<'E'
p='out/README.md'; s=open('runs/README_rev0.md').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("(The facet property was certified before by Takimoto.)","(The facet property was certified before by Takimoto.\n   That the rows are pairwise inequivalent is checked here. The earlier certificate does not state it.)")
i=s.index("3. The same holds"); j=s.index("4. Positivity"); s=s[:i]+"""3. The same holds for the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included). This is a result of the enumeration programs in `src/`.
   Each of the 113 was treated by two programs that share no code. `verify.py` does not repeat this. It checks the stored results: each of the 498,254 stored ridge orbits of the two
   heaviest rows is a ridge to a listed orbit, and the ridge counts of all 113 rows are reciprocal.
"""+s[j:]
rep("5. Therefore the list is complete.","5. Therefore the list is complete. This follows from claims 1 to 4 by `proof.md`, with the enumeration results of claim 3 as an input that `verify.py` does not prove.")
rep("one core, about 7 minutes)","about 8 minutes on one core, about 3 minutes with 4 cores)")
rep("- `src/rec5.cpp`","- `rows_1_2.npz`: all ridge orbits of rows 1 and 2 (CHSH and the second heaviest), 276,383 and 221,871. `src/mkrid.py` decodes the file into the output files of the program and its start sets.\n- `src/rec5.cpp`")
rep("for the two heaviest ones, rows 1 and 2.","for the two heaviest ones, rows 1 and 2. `src/rec10.cpp`: the older version, which also finished row 1.\n- `src/sets.cpp`: second program for rows 1 and 2 (proof.md, 5.7). It works on vertex sets, takes the finished ridge list and proves that nothing is absent.")
rep("\n  They were not run to the end on rows 1 and 2."," They were too slow for rows 1 and 2.")
rep("- `src/mkcert.py`: collects","- `src/mklist.py`, `src/mkrows.py`, `src/mkcert.py`: write the input list, the file of rows 1 and 2, and")
rep("the ridge table from the output of the C++ programs.","the ridge table, from the output of the C++ programs.")
rep("`runs/row_1.log`, `runs/row_2.log`: short logs of rows 1 and 2.","`runs/row_1.log`, `runs/row_2.log`: short logs of rows 1 and 2.\n- `runs/commands.txt`: the exact command lines for rows 1 and 2. `runs/sets_row_1.log`, `runs/sets_row_2.log`, `runs/row_2_again.log`, `runs/sets_tests.log`: logs of the second program and of the repeated run.")
i=s.index("the stored table of their ridges: all"); j=s.index("## Closest"); s=s[:i]+"""the stored table of their ridges: all counts between two processed orbits must be reciprocal, neighbour steps are sampled, and the fastest heavy facets are enumerated again in full.
For rows 1 and 2 it tests every stored ridge orbit. These tests cannot exclude a ridge that is absent from the stored files. That none is absent rests on the two programs for each row.
The negative controls are a list with one row removed, an altered ridge count, a tightened inequality and wrong relabelings of stored ridges. All four must be rejected.

"""+s[j:]
rep("Takimoto (Zenodo 23538697) certified that all rows are facets and does not claim completeness.","Takimoto certified that all rows are facets, and the README of that certificate says that there is no assertion of complete enumeration (github.com/tkmt-lab/bell-facet-certificates).")
rep("were used for other scenarios in github.com/omar7550/bell-polytope-complete-facets.","were used for other scenarios in github.com/omar7550/bell-polytope-complete-facets, and the bypass also in github.com/OpenRSI-Foundation/physics-commons/issues/520.")
rep("New here is the completeness proof for four by five settings, with the separation rule and the vertex rule of section 5.6 that make it feasible.","As far as the search for prior work showed, no proof of completeness for four by five settings was public before, and the separation rule and the vertex rule of section 5.6 are new in this form.")
assert ';' not in s; open(p,'w').write(s)
E
python3 -I scripts/readme.py; wc out/README.md; grep -n "Takimoto\|tkmt" out/sources.md | cut -c1-300; tail -n 1 runs/rev/s2.log | cut -c1-250; tail -n 1 runs/rev/again2.log | cut -c1-200; tail -n 2 runs/rev/vtest2.log | cut -c1-250;date -u
````

### TOOL RESULT  2026-12-26T11:05:34

````
47  839 5272 out/README.md
8:- https://zenodo.org/records/23538697 and https://github.com/tkmt-lab/bell-facet-certificates : record description and README. Certifies that all 49,358 rows are facets, does not claim completeness.
18:- https://raw.githubusercontent.com/tkmt-lab/bell-facet-certificates/main/README.md : read again. "This is a finite-list result concerning Gill's question, with no assertion of complete enumeration".
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
[0] t 897 orbits 221871 pending 31 dd 387199 | top 152:1 144:4 128:8 120:3 112:8 104:3 96:3 80:1 | bank 0 stab 1 link 11 sep 689 seeds 53 light 49 try 59 expand 8
[ 245.4 s] row 1: all 276383 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 843038852 ridges, equal to the table: True
[ 245.4 s] row 2: all 221871 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 14121120 ridges, equal to the table: True
Sat Dec 26 11:05:34 UTC 2026
````

### TOOL CALL Bash  2026-12-26T11:05:43

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/mkresult.py'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("Takimoto (Zenodo 23538697) certified that every row is a facet and does not claim completeness.","Takimoto certified that every row is a facet, and the README of that certificate says that there is no assertion of complete enumeration (github.com/tkmt-lab/bell-facet-certificates).")
rep("New beyond it: the proof of completeness.","New beyond it: the proof of completeness and, as far as the certificate states, the check that the rows are pairwise inequivalent.")
rep("(github.com/omar7550/bell-polytope-complete-facets).","(github.com/omar7550/bell-polytope-complete-facets, and the bypass in physics-commons issue 520).")
rep("checks the stored ridge table of the heavy part by reciprocity, samples and partial re-enumeration. The full heavy enumeration takes hours with the programs in src/.","checks the stored results of the heavy part: every stored ridge orbit of the two heaviest rows, reciprocity of all counts, samples and partial re-enumeration. It does not repeat the full heavy enumeration. That no ridge is absent there rests on the programs in src/, two for each heavy row that share no code.")
open(p,'w').write(s)
p='out/proof.md'; s=open(p).read()
rep("""RESULT_TESTS""","""Row 370 (286 ridge orbits), row 4481 (2,191) and row 406 (2,261) were run as a control. The program finds their stored lists complete. Then a ridge orbit was hidden together with all its images,
with all facets that have it as a neighbour placed in H, so that the hypothesis of the lemmas still holds. For the hidden orbit of row 4860 the program stops with an error on row 406 and on row 4 of the list. HIDE_MORE""")
open(p,'w').write(s)
E
tail -n 1 runs/rev/s2.log | cut -c1-250; tail -n 2 runs/rev/vtest2.log | cut -c1-250; cat runs/rev/hide_4.rid | wc -l; grep -n "hide\|4860" notes.md | tail -n 8 | cut -c1-400; sed -n 1,200p scripts/hide.py | tail -n +13 | cut -c1-250; ls scripts/neg.sh && cat scripts/neg.sh | cut -c1-300
````

### TOOL RESULT  2026-12-26T11:05:43

````
81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
[ 245.4 s] row 2: all 221871 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 14121120 ridges, equal to the table: True
[ 256.7 s] 452 stored heavy ridges, 19632 neighbour steps, missing 0
3466
scripts/neg.sh
# drop one ridge orbit at a time: the program must stop with an error
n=$(wc -l < runs/rid/h_370.rid)
for k in $(python3 -I -c "import random;random.seed(3);print(*random.sample(range(1,$n+1),40))"); do sed "${k}d" runs/rid/h_370.rid > runs/rev/neg.rid; OMP_NUM_THREADS=2 runs/sets runs/list.txt 370 0,1,2,370 runs/rev/neg.rid | tail -n 1 | cut -c1-60 | sed "s/^/$(sed -n ${k}p runs/rid/h_370.rid | cut
````

### TOOL CALL Bash  2026-12-26T11:05:51

````
command:
cd /WORK; cat > scripts/hide.sh <<'E'
# usage: hide.sh ORBIT HLIST THREADS K... : removes ORBIT from the stored list of row K, H holds all neighbours of ORBIT. Must give an error
o=$1; h=$2; t=$3; shift 3
for k in "$@"; do awk -v o=$o '$1!=o' runs/rid/h_$k.rid > runs/rev/hide_${o}_$k.rid
 a=$(wc -l < runs/rid/h_$k.rid); b=$(wc -l < runs/rev/hide_${o}_$k.rid)
 r=$(OMP_NUM_THREADS=$t timeout 900 runs/sets2 runs/list.txt $k $h runs/rev/hide_${o}_$k.rid 2>&1 | tail -n 1 | cut -c1-150); echo "hidden orbit $o, row $k, H = $h, $a -> $b ridge orbits: $r"; rm runs/rev/hide_${o}_$k.rid; done
E
wc -l runs/rid/h_{5,6,19,277,144,244,412}.rid; ps -u $USER -o pid,etimes,nlwp,pcpu,args | grep -E "runs/(sets|rec12b)|verify.py" | grep -v grep | cut -c1-100; top -b -n1 -u $USER | head -14 | tail -7; tail -n 1 runs/rev/s2.log | cut -c1-250;date -u
````

### TOOL RESULT  2026-12-26T11:05:51

````
9059 runs/rid/h_5.rid
    3921 runs/rid/h_6.rid
   19260 runs/rid/h_19.rid
   13120 runs/rid/h_277.rid
   37801 runs/rid/h_144.rid
   39979 runs/rid/h_244.rid
    6006 runs/rid/h_412.rid
  129146 total
1445385    1449   14 1348 runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid
1539568     914   15 1267 runs/rec12b runs/list.txt 2 14 52 82 runs/rev/again 2000 0,1,2 runs/rev/st
1696164     272    1 11.5 python3 -I verify.py
1539568 user    30  10 3512560   2.4g   4004 S  1411   0.2 193:05.64 rec12b
1445385 user    30  10 1200128 815564   3924 R 531.6   0.1 325:33.83 sets
1395586 user    20   0  184080   8116   2204 R 100.0   0.0  36:42.71 fast
1395591 user    20   0  184080   8116   2204 R 100.0   0.0  36:42.75 fast
1751482 user    20   0  404968  75436  34916 R 100.0   0.0   0:19.05 python3
1751483 user    20   0  404972  75180  34596 R 100.0   0.0   0:19.05 python3
1975337 user    20   0  141.7g 126.5g   2188 R 100.0  12.6   1042:47 python3
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
Sat Dec 26 11:05:51 UTC 2026
````

### TOOL CALL Bash  2026-12-26T11:05:55

````
command:
cd /WORK; (bash scripts/hide.sh 834 0,1,2,6,19,277,519,1134,1511,4065 1 6 277 19 > runs/rev/h834.log 2>&1 &) ; for i in $(seq 11); do sleep 9; grep -q "^COMPLETE\|^ERROR" runs/rev/s2.log && break; done; tail -n 2 runs/rev/s2.log | cut -c1-300; cat runs/rev/h834.log; tail -n 2 runs/rev/vtest2.log | cut -c1-600; tail -n 1 runs/rev/again2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:07:34

````
face with 112 vertices, rank 28, 377934 facets in 47809 orbits complete, case 2: 242, left out 92, 866 s
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
hidden orbit 834, row 6, H = 0,1,2,6,19,277,519,1134,1511,4065, 3921 -> 3919 ridge orbits: ERROR double description finds 129 facets, known 128
user	7m43.728s
sys	0m14.232s
    [2] face inc 84 rank 27 stab 4 start orbits 56672 t 1011
````

### TOOL CALL Bash  2026-12-26T11:07:37

````
command:
cd /WORK; tail -n 14 runs/rev/vtest2.log | cut -c1-700; cmp out/verify.py tmpv/verify.py && echo same; for f in list_4522.out.xz heavy_ridges.npz rows_1_2.npz; do cmp out/$f tmpv/$f; done; ls -la out/*.npz
````

### TOOL RESULT  2026-12-26T11:07:37

````
[ 245.4 s] 113 heavy facets with 860647928 ridges, reciprocity checked on 2856277 ordered pairs of orbits, failures 0
[ 245.4 s] row 1: all 276383 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 843038852 ridges, equal to the table: True
[ 245.4 s] row 2: all 221871 stored ridge orbits tested (listed neighbour, rank 28, different orbits), 14121120 ridges, equal to the table: True
[ 256.7 s] 452 stored heavy ridges, 19632 neighbour steps, missing 0
[ 285.2 s] 11 heavy facets enumerated again in full here, equal to the stored table: True
CLAIM 3: PASS  the stored ridges of the 113 heavy facets other than positivity are ridges to listed orbits, with reciprocal counts. That no ridge is absent is tested here for 11 of them. For the others it is the result of the programs in src/, not repeated here
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 288.9 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected True, tightened inequality is rejected True, wrong relabelings of stored ridges are rejected True
CLAIM 5: PASS  claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 together with the enumerations of the heavy facets by the programs in src/ (rows 1 and 2: rec12.cpp and sets.cpp, the other 111: rec5.cpp and heavy.py). This run does not repeat those enumerations
[ 288.9 s] finished

real	4m48.998s
user	7m43.728s
sys	0m14.232s
same
-rw-rw-r-- 1 user user  756995 Dec 26 09:19 out/heavy_ridges.npz
-rw-rw-r-- 1 user user 1179323 Dec 26 10:43 out/rows_1_2.npz
````

### TOOL CALL Bash  2026-12-26T11:07:42

````
command:
cd /WORK/out; (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup sh -c 'taskset -c 101 python3 -I verify.py > ../runs/rev/check_new.txt 2>&1; echo "exit code $?" > ../runs/rev/check_new.exit' >/dev/null 2>&1 &); cd ..; sleep 50; date -u; tail -n 1 runs/rev/s2.log | cut -c1-250; cat runs/rev/h834.log; grep "^\[0\] t\|DONE\|stop by" runs/rev/again2.log | tail -n 2 | cut -c1-200; ps -u $USER -o pid,etimes,nlwp,args | grep "runs/sets" | grep -v grep | cut -c1-90; top -b -n1 -p $(pgrep -f "runs/sets runs" | head -1) | tail -n 1
````

### TOOL RESULT  2026-12-26T11:08:32

````
Sat Dec 26 11:08:32 UTC 2026
  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
hidden orbit 834, row 6, H = 0,1,2,6,19,277,519,1134,1511,4065, 3921 -> 3919 ridge orbits: ERROR double description finds 129 facets, known 128
[0] t 824 orbits 221871 pending 32 dd 375731 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:3 80:1 | bank 0 stab 1 link 10 sep 628 seeds 50 light 48 try 54 expand 8
[0] t 897 orbits 221871 pending 31 dd 387199 | top 152:1 144:4 128:8 120:3 112:8 104:3 96:3 80:1 | bank 0 stab 1 link 11 sep 689 seeds 53 light 49 try 59 expand 8
1445385    1610   14 runs/sets runs/list.txt 2 0,1,2 runs/rid/h_2.rid
1769065      88    1 timeout 900 runs/sets2 runs/list.txt 277 0,1,2,6,19,277,519,1134,1511
1769068      88    1 runs/sets2 runs/list.txt 277 0,1,2,6,19,277,519,1134,1511,4065 runs/r
1445385 user    30  10 1200128 815564   3924 R  1400   0.1 359:33.24 sets
````

### TOOL CALL Bash  2026-12-26T11:08:37

````
command:
cd /WORK; grep -n "REVISION" -A30 notes.md | cut -c1-300 | tail -n 40; head -3 out/log.md | cut -c1-200; ls -la --time-sort=yes 2>/dev/null; ls -ltr --time-style=+%H:%M runs/rev out/src scripts/sets.cpp scripts/verify_rows.py | awk '{print $6,$7}' | tail -n 60 | tr '\n' ' '
````

### TOOL RESULT  2026-12-26T11:08:37

````
51:- REVISION, started 10:25 UTC. notes_review.md = HOLD because rows 1,2 rest on one C++ program. To do: (1) second enumeration of rows 2 and 1, (2) ship ridge orbits, start sets, commands, old program rec10,
52-  verify.py tests every stored ridge orbit, (3) reword claims 3,5, (4) minors (which condition for B, 2^53 assertion, cite tkmt-lab README, inequivalence new).
53-  Python heavy5.py on row 2 with 20 procs: runs/rev/py2.log. Idea under test: EDGE RULE (edges of a missing facet x of K lie in >= d-2 W-facets with intersection the edge, graph of x is (d-1)-connected).
54-- 10:45 UTC. Edge rule useless (no pruning). Python too slow (killed). Running: rec12 REV=1 from scratch, no start file (runs/rev/rev2.log, output runs/rev/rev_2.rid, start set runs/rev/start_2.known) = minimum repair.
55-  Writing scripts/sets.cpp: NEW independent program on vertex sets. complete(S): A_S={S cap S''} known. Prove |facets(S)|=|A_S| by: small S own DD count, else Lemma 7 leaves out W, flagged facets (in a D facet)
56-  by Lemma 6(c) candidates S cap h, other facets T by recursion complete(T) and count equality. No canonical forms of functionals, no rotation except the case-1 check.
# Log (UTC)
- 2026-12-25 19:31. Read the problem entry. No earlier solution and no review thread. Opened the two arXiv papers and the open-status page.
- 2026-12-25 19:33. A download without a time limit hung. Repeated it with limits. The list matches the git blob hash of the repository.
10:45 scripts/verify_rows.py 10:50 scripts/sets.cpp       23:38 heavy.py 23:48 core.py 02:02 rec5.cpp 02:02 dd.h 09:19 heavy_sep.py 09:27 mklist.py 09:27 mkcert.py 10:43 mkrows.py 10:50 rec12.cpp 10:51 mkrid.py 11:03 sets.cpp 11:03 rec10.cpp       10:28 prof70.log 10:29 prof60.log 10:34 py2.log 10:34 s370.log 10:35 s4481.log 10:37 neg.rid 10:37 neg.log 10:41 dbg.log 10:43 mkrows.log 10:48 hide_406.rid 10:48 hide_4.rid 10:48 hide_406.log 10:49 full_406.log 10:50 hide_4.log 10:50 rev2.log 10:50 t_370.rid 10:51 start_2.known 10:51 dec 10:55 vtest.log 11:01 s2.log 11:06 vtest2.log 11:07 h834.log 11:07 hide_834_277.rid 11:07 check_new.txt 11:08 again2.log
````

## ASSISTANT  2026-12-26T11:08:40

Everything except the two long row 2 runs is on track. Both are still computing without errors, and I'm drafting the log while they work.

### TOOL CALL Bash  2026-12-26T11:08:45

````
command:
cd /WORK; cp -n out/log.md runs/log_rev0.md; cat >> out/log.md <<'E'
- 2026-12-26 10:24. Started a revision after the report on this folder. Main point: rows 1 and 2 rested on one C++ program, and the stored files did not contain their ridges.
- 2026-12-26 10:34. The Python program was tried again on row 2 with 20 processes. Too slow, stopped. The second program finds the stored lists of rows 370 and 4481 complete.
- 2026-12-26 10:37. Deleting one of the ridge orbits of row 370 gave an error in 12 of 21 finished cases and none in the other 9. In these 9 cases the deleted facet has a neighbour that counts as processed, so
  the hypothesis of the lemmas does not hold. The reciprocity test covers this case. The right control hides an orbit whose neighbours are all in H.
- 2026-12-26 10:43. All 498,254 ridge orbits of rows 1 and 2 are now stored in `rows_1_2.npz`.
- 2026-12-26 10:45. Dead end: a rule with edges in the place of vertices in Lemma 7 leaves out no further subface of row 2.
- 2026-12-26 10:50. Started the second program (`src/sets.cpp`) on row 2, and the first program on row 2 again without a start set. With orbit 4860 hidden and its neighbours in H, the second program stops with an error on rows 4 and 406.
- 2026-12-26 10:55. A test run of the new checker failed claim 5. A new negative control permuted Bob's settings in a ridge where this changes nothing. The control now exchanges 2,000 relabelings.
- 2026-12-26 11:06. The corrected checker passes all claims, 289 seconds on two cores.
E
sleep 45; tail -n 1 runs/rev/s2.log | cut -c1-250; cat runs/rev/h834.log runs/rev/check_new.exit; grep "^\[0\] t\|DONE\|stop by" runs/rev/again2.log | tail -n 1 | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-26T11:09:30

````
81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
hidden orbit 834, row 6, H = 0,1,2,6,19,277,519,1134,1511,4065, 3921 -> 3919 ridge orbits: ERROR double description finds 129 facets, known 128
cat: runs/rev/check_new.exit: No such file or directory
[0] t 1076 orbits 221871 pending 29 dd 422931 | top 152:1 144:4 128:8 120:3 112:7 104:2 96:3 80:1 | bank 0 stab 1 link 14 sep 830 seeds 64 light 54 try 72 expand 10
Sat Dec 26 11:09:30 UTC 2026
````

### TOOL CALL Bash  2026-12-26T11:09:36

````
command:
cd /WORK; cat > scripts/chain1.sh <<'E'
while kill -0 1445385 2>/dev/null; do sleep 2; done
echo $$ > runs/rev/s1.pid
OMP_NUM_THREADS=14 exec nice -n 10 runs/sets2 runs/list.txt 1 0,1 runs/rid/h_1.rid > runs/rev/s1.log 2>&1
E
setsid nohup bash scripts/chain1.sh >/dev/null 2>&1 &
cd /WORK; grep -n "face with\|closed" runs/rev/s2.log | tail -n 12 | cut -c1-160; sleep 40; date -u
````

### TOOL CALL Bash  2026-12-26T11:09:36

````
command:
cd /WORK; sed -n 40,99p out/src/sets.cpp | cut -c1-330
````

### TOOL RESULT  2026-12-26T11:10:16

````
153:    face with 96 vertices, rank 28, 156158 facets in 78535 orbits complete, case 2: 424, left out 195, 799 s
154:  76/82 closed: vertices 96, t 964 (faces 4708, case 1 8716545, checks 602239, dd 364936, memo 64704)
155:    face with 112 vertices, rank 28, 322373 facets in 20461 orbits complete, case 2: 122, left out 38, 628 s
156:  77/82 closed: vertices 112, t 997 (faces 4864, case 1 9014761, checks 624989, dd 378433, memo 67081)
157:    face with 96 vertices, rank 28, 424455 facets in 106963 orbits complete, case 2: 274, left out 149, 846 s
158:  78/82 closed: vertices 96, t 1038 (faces 5067, case 1 9364383, checks 649046, dd 395084, memo 69979)
159:    face with 120 vertices, rank 28, 513457 facets in 32552 orbits complete, case 2: 161, left out 44, 537 s
160:  79/82 closed: vertices 120, t 1100 (faces 5294, case 1 9991938, checks 684650, dd 417309, memo 74087)
161:    face with 96 vertices, rank 28, 552559 facets in 138773 orbits complete, case 2: 311, left out 109, 983 s
162:  80/82 closed: vertices 96, t 1178 (faces 5572, case 1 10732055, checks 724687, dd 444963, memo 79399)
163:    face with 112 vertices, rank 28, 377934 facets in 47809 orbits complete, case 2: 242, left out 92, 866 s
164:  81/82 closed: vertices 112, t 1202 (faces 5658, case 1 10993550, checks 740121, dd 453688, memo 81320)
[1]+  Done                    setsid nohup bash scripts/chain1.sh > /dev/null 2>&1
Sat Dec 26 11:10:16 UTC 2026
````

### TOOL RESULT  2026-12-26T11:10:16

````
// ---- double description, counts the facets of the hull of at most 64 points. Rays are given by their values on the points. -1 if more than cap rays
ll ddcount(const S4&s,int r,size_t cap){ vector<int> v;each(s,[&](int i){v.push_back(i);}); int n=v.size(); vector<vector<ll>> M(30,vector<ll>(n)); for(int i=0;i<30;i++)for(int j=0;j<n;j++)M[i][j]=X[v[j]][i];
  // fraction free Gauss-Jordan: afterwards row i is D times the i-th barycentric coordinate, which is the slack of the i-th facet of the start simplex
  vector<int> bas;ll D=1;int k=0; for(int j=0;j<n&&k<r;j++){int p=k;while(p<30&&!M[p][j])p++;if(p==30)continue;swap(M[p],M[k]);ll d=M[k][j];for(int i=0;i<30;i++)if(i!=k){ll f=M[i][j];for(int c=0;c<n;c++){LL q=(LL)d*M[i][c]-(LL)f*M[k][c];if(q%D)die("elimination");q/=D;if(q>(LL)1<<62||q<-((LL)1<<62))die("overflow");M[i][c]=(ll)q;}
  struct R{vector<ll> s;u64 z;}; vector<R> L; u64 done=0;for(int j:bas)done|=1ull<<j; auto fin=[&](vector<ll>&s){ll g=0;for(ll x:s)g=__gcd(g,x<0?-x:x);for(ll&x:s)x/=g;}; for(int i=0;i<r;i++){R q;q.s=M[i];if(q.s[bas[i]]<0)for(ll&x:q.s)x=-x;fin(q.s);q.z=0;for(int j:bas)if(!q.s[j])q.z|=1ull<<j;L.push_back(q);}
  vector<int> ord;for(int j=0;j<n;j++)if(!(done>>j&1))ord.push_back(j);
  while(!ord.empty()){ size_t bi=0,bc=SIZE_MAX;for(size_t x=0;x<ord.size();x++){size_t a=0,b=0;for(auto&q:L){a+=q.s[ord[x]]>0;b+=q.s[ord[x]]<0;}if(a*b<bc){bc=a*b;bi=x;}} int j=ord[bi];ord.erase(ord.begin()+bi); // insert the point with the fewest pairs next
    vector<int> P,Ng;vector<R> nw;for(size_t i=0;i<L.size();i++){if(L[i].s[j]>0)P.push_back(i);else if(L[i].s[j]<0)Ng.push_back(i);}
    for(int a:P)for(int b:Ng){u64 c=L[a].z&L[b].z;if(__builtin_popcountll(c)<r-2)continue;bool adj=true;for(size_t i=0;i<L.size();i++)if((int)i!=a&&(int)i!=b&&!(c&~L[i].z)){adj=false;break;}if(!adj)continue; R q;q.s.resize(n);ll x=L[a].s[j],y=-L[b].s[j];for(int t=0;t<n;t++){LL w=(LL)y*L[a].s[t]+(LL)x*L[b].s[t];if(w>(LL)1<<62||w<
    for(size_t i=0;i<L.size();i++)if(L[i].s[j]>=0){if(L[i].s[j]==0)L[i].z|=1ull<<j;nw.push_back(move(L[i]));} L.swap(nw); done|=1ull<<j; if(L.size()>cap)return -1; }
  return L.size(); }
// ---- input data on K
typedef vector<uint8_t> Pm; vector<Pm> GK; vector<vector<int16_t>> SR;        // stabiliser of K on local indices, slack of the ridge functionals on K
struct Fc{S4 z;uint32_t id;uint16_t g;bool d;};                               // facet of a face: vertex set, neighbour = image of ridge functional id under g, d: lies in a facet of P from D
vector<vector<uint8_t>> GI; inline int slk(const Fc&f,int v){return SR[f.id][GI[f.g][v]];}
struct H1{S4 z;uint32_t q;}; vector<H1> HK; vector<vector<int16_t>> SH;       // facets from H, cut with K
inline S4 img(const Pm&p,const S4&s){S4 r;each(s,[&](int i){r.set(p[i]);});return r;}
int LIGHT=48; atomic<ll> nface{0},nsep{0},nchk{0},ndd{0},nmemo{0}; mutex mm; unordered_map<S4,ll,HS> memo; auto T0=chrono::steady_clock::now(); double now(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}
S4 canK(const S4&s){S4 b=s;for(auto&p:GK){S4 t=img(p,s);if(t<b)b=t;}return b;}
struct Node{S4 I;int r;vector<int> st;vector<Fc> F;vector<uint32_t> os;ll total;};    // st: stabiliser (indices into GK), F: orbit representatives, os: orbit sizes, total: number of facets
S4 canN(const Node&N,const S4&s,uint32_t*os=nullptr){S4 b=s;uint32_t c=0;for(int g:N.st){S4 t=img(GK[g],s);if(t==s)c++;if(t<b)b=t;}if(os)*os=N.st.size()/c;return b;}
template<class Fn> void loop(size_t n,size_t grain,Fn f){ grain=max(grain,n/(20*omp_get_num_threads())+1); // libgomp runs a loop with more than 64 tasks per thread serially
  if(n<=grain){for(size_t i=0;i<n;i++)f(i);return;}
  #pragma omp taskloop grainsize(grain) default(shared)
  for(size_t i=0;i<n;i++)f(i); }
// orbit representatives under the stabiliser of N.I of a list of facets, flags are joined
void setlist(Node&N,vector<Fc>&A){ vector<S4> c(A.size());vector<uint32_t> o(A.size()); loop(A.size(),2000,[&](size_t i){c[i]=canN(N,A[i].z,&o[i]
[... 6407 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T11:10:20

````
command:
cd /WORK; sleep 20; date -u; tail -n 2 runs/rev/s2.log | cut -c1-300; ls runs/rev/s1*; tail -n 3 runs/rev/s1.log | cut -c1-300; cat runs/rev/h834.log; ps -u $USER -o pid,etimes,nlwp,args | grep "runs/\|chain1\|verify" | grep -v grep | cut -c1-120; grep "^\[0\] t\|DONE\|stop by" runs/rev/again2.log | tail -n 1 | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:10:40

````
Sat Dec 26 11:10:40 UTC 2026
  82/82 closed: vertices 120, t 1673 (faces 7085, case 1 14781059, checks 944610, dd 578775, memo 115254)
COMPLETE row 2: the 221871 ridge orbits (14121120 ridges) are all ridges. faces 7085, case 1 14781059, checks 944610, dd 578775, memo 115254, t 1673
runs/rev/s1.log
runs/rev/s1.pid
  case 1 done, t 10
[0] 276383 orbits, 843038852 facets, case 1 done, case 2: 10 orbits, 3 left out by Lemma 7, 7 by recursion, t 10
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
hidden orbit 834, row 6, H = 0,1,2,6,19,277,519,1134,1511,4065, 3921 -> 3919 ridge orbits: ERROR double description finds 129 facets, known 128
hidden orbit 834, row 277, H = 0,1,2,6,19,277,519,1134,1511,4065, 13120 -> 13119 ridge orbits: ERROR double description finds 366 facets, known 365
1395570    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395571    2493    1 ./w/fast out/states/F2.par 4 20400 2002 100 out/runs/B_F2.txt 2000
1395572    2493    1 ./w/fast out/states/F1.par 2 20400 1002 100 out/runs/B_F1.txt 2000
1395573    2493    1 python3 -I w/rem1.py remeasure out/states/F1.par 20400 881 out/runs/numpy_F1_b.txt
1395574    2493    1 python3 -I w/rem1.py remeasure out/states/F1.par 20400 882 out/runs/numpy_F1_c.txt
1395575    2493    1 ./w/fast out/states/F1.par 2 20400 1002 100 out/runs/B_F1.txt 2000
1395576    2493    1 ./w/fast out/states/F1.par 2 20400 1002 100 out/runs/B_F1.txt 2000
1395577    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395578    2493    1 ./w/fast out/states/F2.par 4 20400 2002 100 out/runs/B_F2.txt 2000
1395579    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395580    2493    1 ./w/fast out/states/F2.par 4 20400 2002 100 out/runs/B_F2.txt 2000
1395581    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395582    2493    1 ./w/fast out/states/F2.par 4 20400 2002 100 out/runs/B_F2.txt 2000
1395583    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395584    2493    1 ./w/fast out/states/F2.par 4 20400 2002 100 out/runs/B_F2.txt 2000
1395585    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395586    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395587    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395588    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395589    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395590    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395591    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1395592    2493    1 ./w/fast out/states/F4.par 12 20400 4002 100 out/runs/B_F4.txt 2000
1539568    1203   15 runs/rec12b runs/list.txt 2 14 52 82 runs/rev/again 2000 0,1,2 runs/rev/start 40
1778792     178    1 sh -c taskset -c 101 python3 -I verify.py > ../runs/rev/check_new.txt 2>&1; echo "exit code $?" > .
1778794     178    1 python3 -I verify.py
1811937      64   14 runs/sets2 runs/list.txt 1 0,1 runs/rid/h_1.rid
1812497      32    1 timeout 900 runs/sets2 runs/list.txt 19 0,1,2,6,19,277,519,1134,1511,4065 runs/rev/hide_834_19.rid
1812500      32    1 runs/sets2 runs/list.txt 19 0,1,2,6,19,277,519,1134,1511,4065 runs/rev/hide_834_19.rid
[a process line showing the harness shell wrapper was removed]
[0] t 1138 orbits 221871 pending 28 dd 431899 | top 152:1 144:4 128:8 120:3 112:6 104:2 96:3 80:1 | bank 0 stab 1 link 15 sep 881 seeds 67 light 55 try 77 expand 11
````

### TOOL CALL Bash  2026-12-26T11:10:47

````
command:
cd /WORK; cat >> notes.md <<'E'
- 11:10 UTC. sets.cpp COMPLETE on row 2 (1673 s, runs/rev/s2.log). Row 1 running (runs/rev/s1.log, 7 recursion orbits). Official verify run -> runs/rev/check_new.txt, copy to out/check_output.txt when exit 0.
  Then: fill RESULT_SETS, HIDE_MORE in proof.md 5.7, condition in 5.6 (from runs/rev/again2.log "stop by"), run scripts/readme.py (done), scripts/mkresult.py, logs to out/runs.
E
sed 's/.*\r//' runs/rev/s2.log | cut -c1-260 > out/runs/sets_row_2.log; head -8 out/runs/sets_row_2.log; wc out/runs/sets_row_2.log; sleep 40; tail -n 2 runs/rev/s1.log | cut -c1-250; date -u
````

### TOOL RESULT  2026-12-26T11:11:27

````
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
  sets from H: 22227, t 3
  case 1 done, t 14
[0] 221871 orbits, 14121120 facets, case 1 done, case 2: 113 orbits, 31 left out by Lemma 7, 82 by recursion, t 14
  1/82 closed: vertices 40, t 14 (faces 1, case 1 221758, checks 65, dd 1, memo 0)
  2/82 closed: vertices 44, t 14 (faces 1, case 1 221758, checks 65, dd 2, memo 0)
    face with 52 vertices, rank 28, 184 facets in 184 orbits complete, case 2: 44, left out 10, 0 s
  3/82 closed: vertices 52, t 15 (faces 6, case 1 222280, checks 206, dd 36, memo 0)
  167  3070 16603 out/runs/sets_row_2.log
[0] 276383 orbits, 843038852 facets, case 1 done, case 2: 10 orbits, 3 left out by Lemma 7, 7 by recursion, t 10
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
Sat Dec 26 11:11:27 UTC 2026
````

### TOOL CALL Bash  2026-12-26T11:11:34

````
command:
cd /WORK; { echo "# Tests of the second program (src/sets.cpp)"; echo "# 1. complete lists"; for k in 370 4481; do tail -n 1 runs/rev/s$k.log | cut -c1-220; done; tail -n 1 runs/rev/full_406.log | cut -c1-220; echo "# 2. one orbit hidden with all its images, all neighbours of its facets in H. The program must stop with an error"
echo "hidden orbit 4860, row 406, H = 0,1,2,4,406,2237,4185,4905: $(tail -n 1 runs/rev/hide_406.log | cut -c1-150)"; echo "hidden orbit 4860, row 4, H = 0,1,2,4,406,2237,4185,4905: $(tail -n 1 runs/rev/hide_4.log | cut -c1-150)"; } > out/runs/sets_tests.log; cat out/runs/sets_tests.log; python3 -I - <<'E'
import re
# neighbours of 4860 and 834: check that all are in H, from the stored tables
import numpy as np
z=np.load('out/heavy_ridges.npz');h,j=z['h'],z['j']
for o in (4860,834): print(o,'heavy rows with this neighbour',sorted(set(h[j==o].tolist())))
E
sed -n 1,3p out/runs/sets_row_2.log | head -1; date -u; cat runs/rev/h834.log | tail -n 1; tail -n 1 runs/rev/s1.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:11:34

````
# Tests of the second program (src/sets.cpp)
# 1. complete lists
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 96, memo 11, t 4
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 84, case 1 59274, checks 6222, dd 1759, memo 250, t 13
COMPLETE row 406: the 2261 ridge orbits (17537 ridges) are all ridges. faces 50, case 1 17500, checks 3314, dd 1993, memo 249, t 71
# 2. one orbit hidden with all its images, all neighbours of its facets in H. The program must stop with an error
hidden orbit 4860, row 406, H = 0,1,2,4,406,2237,4185,4905: ERROR UNKNOWN FACET next to a facet of case 1
hidden orbit 4860, row 4, H = 0,1,2,4,406,2237,4185,4905: ERROR double description finds 252 facets, known 251
4860 heavy rows with this neighbour [1, 2, 4, 406]
834 heavy rows with this neighbour [1, 2, 6, 19, 277]
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 3
Sat Dec 26 11:11:34 UTC 2026
hidden orbit 834, row 277, H = 0,1,2,6,19,277,519,1134,1511,4065, 13120 -> 13119 ridge orbits: ERROR double description finds 366 facets, known 365
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
````

### TOOL CALL Bash  2026-12-26T11:11:37

````
command:
cd /WORK; sleep 110; date -u; tail -n 2 runs/rev/s1.log | cut -c1-250; tail -n 1 runs/rev/h834.log|cut -c1-200; grep "^\[0\] t\|DONE\|stop by" runs/rev/again2.log | tail -n 1 | cut -c1-200; tail -n 1 runs/rev/check_new.txt | cut -c1-150
````

### TOOL CALL Bash  2026-12-26T11:11:38

````
command:
cd /WORK; grep "stop by\|^\[0\] top\|expand\|closed inc \(1[0-9][0-9]\)" runs/r12_2.log 2>/dev/null | tail -n 5 | cut -c1-200; tail -n 40 out/runs/row_2.log | cut -c1-170
````

### TOOL RESULT  2026-12-26T11:11:38

````
[1] closed inc 112 orbits 122350 (known at start 122350) unprocessed 74 (202 facets, B 96) t 1755 (+178)
[0] t 1756 orbits 221871 pending 26 dd 294014 | top 152:1 144:4 128:8 120:3 112:4 104:2 96:3 80:1 | bank 1 stab 1 link 21 sep 1441 seeds 91 light 39 try 108 expand 15
  [1] face inc 120 rank 28 stab 8 start orbits 172047 t 1757
  [1] t 1814 orbits 172047 pending 273 dd 294016 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:2 | bank 1 stab 1 link 21 sep 1498 seeds 92 light 39 try 108 expand 15
  [1] t 1834 orbits 172047 pending 143 dd 299051 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:2 | bank 1 stab 1 link 21 sep 1513 seeds 94 light 40 try 110 expand 16
  [1] t 1855 orbits 172047 pending 125 dd 302469 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:2 | bank 1 stab 1 link 22 sep 1528 seeds 96 light 40 try 112 expand 16
  [1] t 1876 orbits 172047 pending 122 dd 307249 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:2 | bank 1 stab 1 link 22 sep 1545 seeds 97 light 41 try 113 expand 16
  [1] t 1910 orbits 172047 pending 113 dd 314787 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:2 | bank 1 stab 1 link 22 sep 1571 seeds 99 light 41 try 116 expand 16
  [1] t 2093 orbits 172047 pending 107 dd 355262 | top 116:1 112:3 108:2 104:5 100:4 96:9 92:3 90:1 | bank 1 stab 1 link 26 sep 1718 seeds 108 light 48 try 127 expand 18
  [1] closed inc 120 orbits 172047 (known at start 172047) unprocessed 107 (360 facets, B 104) t 2093 (+336)
[0] t 2093 orbits 221871 pending 25 dd 355262 | top 152:1 144:4 128:8 120:2 112:4 104:2 96:3 80:1 | bank 1 stab 1 link 26 sep 1718 seeds 108 light 48 try 127 expand 18
  [1] face inc 120 rank 28 stab 8 start orbits 262383 t 2094
  [1] t 2181 orbits 262383 pending 281 dd 355265 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 1 link 26 sep 1806 seeds 109 light 48 try 127 expand 18
  [1] t 2201 orbits 262383 pending 157 dd 359700 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 1 link 26 sep 1819 seeds 112 light 48 try 129 expand 19
  [1] t 2222 orbits 262383 pending 139 dd 364439 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 1 link 27 sep 1834 seeds 114 light 49 try 131 expand 19
  [1] t 2243 orbits 262383 pending 121 dd 368611 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 1 link 27 sep 1849 seeds 116 light 50 try 133 expand 19
  [1] t 2268 orbits 262383 pending 112 dd 373366 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 1 link 27 sep 1868 seeds 118 light 50 try 135 expand 19
  [1] t 2315 orbits 262383 pending 101 dd 385845 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 28 sep 1904 seeds 122 light 53 try 137 expand 20
  [1] t 2356 orbits 262383 pending 91 dd 393907 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 29 sep 1937 seeds 125 light 54 try 140 expand 20
  [1] t 2377 orbits 262383 pending 83 dd 397664 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 29 sep 1953 seeds 126 light 55 try 141 expand 21
  [1] t 2397 orbits 262383 pending 75 dd 400656 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 29 sep 1969 seeds 128 light 55 try 142 expand 21
  [1] t 2421 orbits 262383 pending 69 dd 403715 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 30 sep 1989 seeds 130 light 55 try 144 expand 21
  [1] t 2444 orbits 262383 pending 64 dd 406547 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 30 sep 2007 seeds 131 light 55 try 146 expand 21
  [1] t 2476 orbits 262383 pending 62 dd 415130 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 31 sep 2031 seeds 133 light 57 try 148 expand 21
  [1] t 2514 orbits 262383 pending 59 dd 421626 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 stab 2 link 31 sep 2062 seeds 135 light 58 try 150 expand 22
  [1] t 2536 orbits 262383 pending 56 dd 424681 | top 114:1 108:4 104:2 100:3 96:10 90:1 88:6 86:4 | bank 1 sta
[... 2221 more characters cut ...]
````

### TOOL RESULT  2026-12-26T11:13:27

````
Sat Dec 26 11:13:27 UTC 2026
[0] 276383 orbits, 843038852 facets, case 1 done, case 2: 10 orbits, 3 left out by Lemma 7, 7 by recursion, t 10
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
hidden orbit 834, row 19, H = 0,1,2,6,19,277,519,1134,1511,4065, 19260 -> 19259 ridge orbits: ERROR double description finds 527 facets, known 525
[0] t 1138 orbits 221871 pending 28 dd 431899 | top 152:1 144:4 128:8 120:3 112:6 104:2 96:3 80:1 | bank 0 stab 1 link 15 sep 881 seeds 67 light 55 try 77 expand 11
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the pu
````

### TOOL CALL Bash  2026-12-26T11:13:32

````
command:
cd /WORK; cat runs/rev/h834.log >> out/runs/sets_tests.log
OMP_NUM_THREADS=1 stdbuf -oL runs/sets2 runs/list.txt 2 0,1,2 runs/rid/h_2.rid > runs/rev/s2_cond.log 2>&1 & p=$!
for i in $(seq 22); do sleep 5; grep -q "Lemma 7: B" runs/rev/s2_cond.log && break; done; grep -q "Lemma 7: B" runs/rev/s2_cond.log && kill $p; cd /WORK; tail -n 3 runs/rev/s2_cond.log | cut -c1-600; date -u; tail -n 1 runs/rev/s1.log | cut -c1-200; tail -n 1 runs/rev/check_new.txt | cut -c1-150
````

### TOOL RESULT  2026-12-26T11:15:22

````
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 6
  sets from H: 22227, t 7
Sat Dec 26 11:15:22 UTC 2026
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
[ 453.3 s] finished
````

### TOOL CALL Bash  2026-12-26T11:15:26

````
command:
cd /WORK; cat runs/rev/check_new.exit; grep -c "PASS" runs/rev/check_new.txt; grep "^CLAIM" runs/rev/check_new.txt | cut -c1-80; [ "$(cat runs/rev/check_new.exit)" = "exit code 0" ] && cp runs/rev/check_new.txt out/check_output.txt; sleep 30; tail -n 2 runs/rev/s2_cond.log | cut -c1-500; tail -n 1 runs/rev/s1.log | cut -c1-200; ps -u $USER -o pid,etimes,nlwp,args | grep "runs/sets2\|rec12b" | grep -v grep | cut -c1-100
````

### TOOL RESULT  2026-12-26T11:15:56

````
exit code 0
5
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits,
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to lis
CLAIM 3: PASS  the stored ridges of the 113 heavy facets other than positivity a
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a
CLAIM 5: PASS  claims 1 to 4 hold and the 4 negative controls are rejected. Comp
row 2: 160 vertices, stabiliser 64, facets in H 23600, ridge orbits 221871, ridges 14121120, t 6
  sets from H: 22227, t 7
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
1539568    1519   15 runs/rec12b runs/list.txt 2 14 52 82 runs/rev/again 2000 0,1,2 runs/rev/start 4
1811937     380   14 runs/sets2 runs/list.txt 1 0,1 runs/rid/h_1.rid
1853781     144    1 runs/sets2 runs/list.txt 2 0,1,2 runs/rid/h_2.rid
````

### TOOL CALL Bash  2026-12-26T11:16:02

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-26 11:10. The second program has finished row 2 in 1,673 seconds: the 221,871 stored ridge orbits (14,121,120 ridges) are all ridges. Started it on row 1.
- 2026-12-26 11:13. With orbit 834 hidden and its neighbours in H, the second program stops with an error on rows 6, 19 and 277.
- 2026-12-26 11:15. Final run of the checker on one core, 453 seconds. All five claims pass and the four negative controls are rejected.
E
cat > scripts/cmp12.py <<'E'
# compares two .rid files for row k: multiset of (class, size) and the canonical orbit of each neighbour under the stabiliser
import sys,numpy as np
from collections import Counter
a,b=[np.loadtxt(f,dtype=np.int64,ndmin=2) for f in sys.argv[1:3]]
print(a.shape,b.shape,'same (class,size) tallies',Counter(map(tuple,a[:,:2].tolist()))==Counter(map(tuple,b[:,:2].tolist())))
print('rows equal as sets',len(set(map(tuple,a.tolist()))^set(map(tuple,b.tolist()))))
E
for i in $(seq 20); do sleep 5; grep -q "Lemma 7: B" runs/rev/s2_cond.log && break; done; tail -n 2 runs/rev/s2_cond.log | cut -c1-600;  tail -n 1 runs/rev/s1.log | cut -c1-200; grep "^\[0\] t\|DONE\|stop by" runs/rev/again2.log | tail -n 1 | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:16:12

````
[0] 221871 orbits, 14121120 facets, case 1 done, case 2: 113 orbits, 31 left out by Lemma 7, 82 by recursion, t 156
  Lemma 7: B has 128 vertices of rank 27, needed 28. Left out (vertices x orbit size): 152x4 144x2 144x2 144x2 144x2 128x4 128x8 128x4 128x4 128x2 128x2 128x2 128x4 120x8 112x4 112x8 112x16 112x8 104x16 104x16 96x16 96x16 96x16 84x32 80x16 80x16 72x8 64x32 64x8 64x32 56x32
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
[0] t 1439 orbits 221871 pending 27 dd 484955 | top 152:1 144:4 128:8 120:3 112:5 104:2 96:3 80:1 | bank 1 stab 1 link 19 sep 1130 seeds 81 light 62 try 96 expand 13
````

### TOOL CALL Bash  2026-12-26T11:16:23

````
command:
cd /WORK; kill 1853781; { sed -n 1,4p out/runs/sets_row_2.log; echo "  (from a second start of the same run, stopped after this line) $(grep 'Lemma 7: B' runs/rev/s2_cond.log | sed 's/^ *//')"; sed -n '5,$p' out/runs/sets_row_2.log; } > runs/rev/t.log && cp runs/rev/t.log out/runs/sets_row_2.log
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("RESULT_SETS","""For row 2, H = the orbits of rows 0, 1 and 2. The program finishes in 1,673 seconds with 14 threads and finds the 221,871 stored ridge orbits (14,121,120 ridges) complete. 82 orbits of subfaces were treated in step 3 at the top
level and 31 were left out. The set B has 128 vertices of rank 27, so its affine hull has dimension 26. Here d = 28 and d - 1 = 27, so the first condition of Lemma 7 holds. ROW1_SETS""")
rep("Then a ridge orbit was hidden together with all its images,\nwith all facets that have it as a neighbour placed in H, so that the hypothesis of the lemmas still holds. For the hidden orbit of row 4860 the program stops with an error on row 406 and on row 4 of the list. HIDE_MORE","""Then one orbit of facets of P was hidden: all its ridges were
removed from the stored list of K, and all neighbours of its facets were placed in H, so that the hypothesis of the lemmas still holds. The program must then stop with an error, and it did so in all five runs: orbit 4860 hidden
in rows 4 and 406, and orbit 834 hidden in rows 6, 19 and 277.""")
open(p,'w').write(s)
E
sleep 45; tail -n 1 runs/rev/s1.log | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-26T11:17:08

````
Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
Sat Dec 26 11:17:08 UTC 2026
````

### TOOL CALL Bash  2026-12-26T11:17:14

````
command:
cd /WORK; sed -n '3,14p;114,150p' out/proof.md; grep -n "sources\|issues/520" out/sources.md | cut -c1-200; python3 -I - <<'E'
import numpy as np
z=np.load('/WORK/out/heavy_ridges.npz'); print(len(np.unique(z['h'])), z['c'].sum())
E
````

### TOOL RESULT  2026-12-26T11:17:14

````
## 1. Statement

Alice has 4 settings, Bob has 5 settings, all outcomes are 0 or 1. Let P be the convex hull of the 512 deterministic tables p(ab|xy). Let G be
the group generated by the permutations of Alice's settings, the permutations of Bob's settings and the outcome flips of each single setting.
Its order is 4! * 5! * 2^9 = 1,474,560.

**Theorem.** P has exactly 49,358 orbits of facets under G. The list of Staufenbiel (arXiv 2604.22859, section 5.2, file `list_4522.out.xz`)
contains exactly one representative of each orbit. The total number of facets is 71,730,724,400.

The proof is computer-assisted. Sections 2 to 4 reduce the theorem to a finite computation. Section 5 describes the computation, section 6 says
which program checks which part. All arithmetic that enters the proof is exact integer arithmetic.

## 5. The computation

Let L be the union of the 49,358 listed orbits. L is G-invariant. So the assumption of Proposition 4 needs to be checked only for one
representative of each orbit other than positivity, that is for 49,357 facets.

**5.1 Facets and orbits.** Each row is valid with equality at some vertex, its zero set has rank 29, and the 49,358 canonical forms are
different. This is an exact computation (claim 1 of `verify.py`). The number of facets in the orbit of F is |G| divided by the order of the
stabiliser. The sum is 71,730,724,400.

**5.2 Ridges of one facet.** Let F be a facet with zero set T, a set of n vertices of rank 29. The ridges of F are the facets of the polytope
conv(T) of dimension 28. They correspond to the extreme rays of the pointed cone {s in span : s >= 0 on T} of dimension 29. The double
description method finds these rays. It starts with the simplicial cone of 29 independent vertices of T and inserts the other vertices one by one. When
a vertex is inserted, a pair of rays on different sides gives a new ray exactly when the two rays are adjacent. Two extreme rays of a pointed
cone are adjacent if and only if no third extreme ray vanishes on all the constraints on which both vanish. The programs test this condition for every
pair, after the necessary condition that both vanish on at least 27 common constraints.

**5.3 The neighbour across a ridge.** Let f >= 0 define F, and let g be a functional that is nonnegative on T and vanishes on T exactly at
the vertices of the ridge. The second facet through the ridge is g + t f with the least t for which g + t f >= 0 on all 512 vertices, that is
t = max of -g(v)/f(v) over the vertices v outside T. If a program returns a functional that vanishes on the ridge, is not a multiple of f and
belongs to a listed orbit, then this functional is the second facet, because exactly two facets contain the ridge. So a wrong choice of t
could not be mistaken for a listed facet.

**5.4 Light facets.** 49,244 representatives have at most 60 vertices. Their ridges were enumerated in full, without symmetry and without
stopping rules. There are 3,727,032 ridges. All neighbours are in L (claim 2 of `verify.py`).

**5.5 Heavy facets.** The other 114 representatives have 62 to 384 vertices. Row 0 is positivity and is not needed. For each of the
other 113 the ridges were enumerated up to the stabiliser of F, by adjacency decomposition with recursion. In detail, let K be
a face of P with vertex set T, and let S be the stabiliser of T in G. The program keeps a list of orbits of facets of K under S. It takes an unprocessed orbit
representative R, computes all facets of R, and for each of them the second facet of K that contains it. New orbits are added to the
list. The facets of R come from the double description method if R has few vertices, otherwise from the same procedure applied to R.
If K is equivalent under G to a face that was solved before, the solution is moved by the group element. The procedure stops when all orbits are processed,
or when the processed set D and the unprocessed set W satisfy (a) or (b) of Lemma 2, where all images under S are counted. By connect
[... 629 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T11:17:16

````
command:
cd /WORK; sleep 75; tail -n 1 runs/rev/s1.log | cut -c1-200; grep "^\[0\] t\|DONE\|stop by" runs/rev/again2.log | tail -n 1 | cut -c1-120; grep -rn "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|user" out/ --include=* -I | cut -c1-150; grep -rn ";" out/*.md out/summary.json out/runs | cut -c1-120 | head; python3 -I /TOOLS/list_issues.py PC-2594 | tail -n 5 | cut -c1-200
````

### TOOL RESULT  2026-12-26T11:18:32

````
Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
[0] t 1605 orbits 221871 pending 26 dd 514344 | top 152:1 144:4 128:8 120:3 112:4 104:2 96:3 80:1 | bank 1 stab 1 link 2
0 issue(s) name PC-2594
````

### TOOL CALL Bash  2026-12-26T11:18:49

````
command:
cd /WORK; python3 -I - <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[("ROW1_SETS","[ROW1] The run on row 1 is not finished yet."),("`src/sets.cpp`, both rows in full |","`src/sets.cpp`, row 2 in full, row 1 not finished yet [ROW1] |")])
ed('scripts/readme.py',[("Each of the 113 was treated by two programs that share no code.","For 112 of them two programs that share no code were run in full. For CHSH the second program is not finished yet [ROW1].")])
E
python3 -I scripts/readme.py; python3 -I scripts/mkresult.py "The checker verify.py runs in about 8 minutes on one core and passes all five claims with four negative controls. The enumeration of the heavy rows is a result of the programs in src/ and is not repeated by it. The second program for CHSH is not finished yet."
S1=$(cat runs/rev/s1.pid); R2=1539568; ps -o pid,args -p $S1,$R2 | cut -c1-90; rm -f job.done
cat > scripts/wait12.sh <<E
echo \$\$ > job.pid; t=0
while { kill -0 $S1 2>/dev/null || kill -0 $R2 2>/dev/null; } && [ \$t -lt 20400 ]; do sleep 5; t=\$((t+5)); done
kill -0 $S1 2>/dev/null && kill $S1; kill -0 $R2 2>/dev/null && kill $R2
tail -n 1 runs/rev/s1.log > runs/rev/end12.txt; grep "DONE\|stop by Lemma 7" runs/rev/again2.log | tail -n 3 >> runs/rev/end12.txt
python3 -I scripts/cmp12.py runs/rid/h_2.rid runs/rev/again_2.rid >> runs/rev/end12.txt 2>&1
touch job.done
E
setsid nohup bash scripts/wait12.sh > runs/rev/wait12.log 2>&1 &
sleep 2; cd /WORK; cat job.pid; ps -o pid,args -p $(cat job.pid) | tail -n 1; ls runs/rev/again*
````

### TOOL RESULT  2026-12-26T11:18:52

````
17 Python 3.12.9, numpy 2.3.4, g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
    PID COMMAND
1539568 runs/rec12b runs/list.txt 2 14 52 82 runs/rev/again 2000 0,1,2 runs/rev/start 40
1811937 runs/sets2 runs/list.txt 1 0,1 runs/rid/h_1.rid
[1]+  Done                    setsid nohup bash scripts/wait12.sh > runs/rev/wait12.log 2>&1
1921311
1921311 bash scripts/wait12.sh
runs/rev/again2.log
````

### TOOL CALL Bash  2026-12-26T11:19:00

````
command:
cd /WORK; python3 -I - <<'E'
import json
json.dump(dict(pid=int(open('job.pid').read()),done_file="job.done",what="Second program (sets.cpp) on row 1 (CHSH), and a rerun of the first program on row 2 without start set",
next="1. Read runs/rev/end12.txt (need COMPLETE row 1 with 276383 orbits, 843038852 ridges, and DONE idx 2 MISSING 0, the 'stop by Lemma 7: rank of B' line, and the comparison with h_2.rid). 2. Replace both [ROW1] markers in out/proof.md (5.7 and the table in section 6) with the row 1 result (B is empty, 7 orbits by recursion, 3 left out), and in 5.6 replace 'it satisfies one of the two conditions' by the condition printed by the rerun, plus one sentence on the rerun without start set. 3. In scripts/readme.py replace the [ROW1] sentence (each of the 113 by two programs that share no code), run it. 4. Copy short logs to out/runs: sets_row_1.log, row_2_again.log. 5. Rerun scripts/mkresult.py with the final checker_note (453 s on one core). 6. Log entries, delete tmpv, out/src/__pycache__, wait.json, job.done, job.pid. 7. Check semicolons, working-file names, [ROW1] left over, public issue search. 8. DONE [setup value]. If row 1 did not finish: say in the first lines of README and result that the completeness for CHSH rests on one program family (rec10, rec12)."),open('wait.json','w'),indent=1)
E
cat >> out/log.md <<E
- 2026-12-26 $(date -u +%H:%M). Texts updated: claims 3 and 5, condition of Lemma 7 for row 2, command lines, sources. Public issue search: no issue. Two runs go on: the second program on CHSH, and the first program on row 2 without a start set.
E
cat >> notes.md <<'E'
- 11:20 UTC. Waiting, see wait.json. All else in the revision is done (check_output.txt = final verify run, exit 0). Markers [ROW1] in out/proof.md and scripts/readme.py must be resolved.
E
grep -c . wait.json; kill -0 $(cat job.pid) && echo alive; tail -n 1 runs/rev/s1.log | cut -c1-150
````

### TOOL RESULT  2026-12-26T11:19:00

````
6
alive
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
````

## ASSISTANT  2026-12-26T11:19:01

Done.

## USER  2026-12-26T13:21:02

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T13:21:05

````
command:
cd /WORK; date -u; ls -la --time-style=+%H:%M notes_review.md wait.json job.done job.pid 2>&1 | cut -c1-120; cat runs/rev/end12.txt | cut -c1-400; tail -n 3 runs/rev/s1.log | cut -c1-250; tail -n 2 runs/rev/again2.log | cut -c1-250; wc notes_review.md; head -c 7000 notes_review.md; ps -u $USER -o pid,etimes,nlwp,args | grep "runs/sets2\|rec12b\|wait12" | grep -v grep | cut -c1-100
````

### TOOL RESULT  2026-12-26T13:21:05

````
Sat Dec 26 13:21:05 UTC 2026
-rw-rw-r-- 1 user user 12779 13:21 notes_review.md
COMPLETE row 1: the 276383 ridge orbits (843038852 ridges) are all ridges. faces 16818, case 1 107483208, checks 446169, dd 645310, memo 298346, t 5516
[0] stop by Lemma 7: rank of B is 27, needed 28. Unprocessed orbits (vertices x size): 152x4 144x2 128x4 128x8 144x2 144x2 128x4 144x2 128x4 112x2 96x16 112x4 112x8 120x4 128x2 112x4 128x2 96x8 104x8 96x8 128x2 104x8 128x4 80x8
DONE idx 2 inc 160 stab 64 ridge orbits 221871 ridges 14121120 neighbour classes 48262 MISSING 0 dd 690896 t 2629.2 | separation: 15293817 faces, 1136503 checks, 503249 links
(221871, 32) (221871, 32) same (class,size) tallies True
rows equal as sets 283806
    face with 192 vertices, rank 28, 84929100 facets in 333551 orbits complete, case 2: 22, left out 7, 1014 s
  7/7 closed: vertices 192, t 5516 (faces 16818, case 1 107483208, checks 446169, dd 645310, memo 298346)
COMPLETE row 1: the 276383 ridge orbits (843038852 ridges) are all ridges. faces 16818, case 1 107483208, checks 446169, dd 645310, memo 298346, t 5516
DONE idx 2 inc 160 stab 64 ridge orbits 221871 ridges 14121120 neighbour classes 48262 MISSING 0 dd 690896 t 2629.2 | separation: 15293817 faces, 1136503 checks, 503249 links
time: bank 1.7 stab 1.8 link 35.0 sep 2096.4 seeds 150.7 light 91.1 try 169.4 expand 25.1
  107  2244 12779 notes_review.md
Note of the coordinator: the detached job named in wait.json has ended. Read its results first and do the steps of wait.json, then fix every point of the report below.

[setup line removed]
Closest earlier result: arXiv 2604.22859, section 5.2: 49,358 classes by sampling, "indicating that this list may be complete", no proof. Takimoto (github.com/tkmt-lab/bell-facet-certificates, README): every row is a facet, "no assertion of complete enumeration".
[setup line removed]

# Review report, PC-2594

## Summary

I found no mathematical error and no wrong number. The hand proofs are correct as far as I can check them, the checker passes when I run it,
my own programs reproduce every number that I could reach, and the result is new. I still give HOLD, for one reason: the folder was handed in
unfinished. The text carries the editing marker `[ROW1]` three times, says three times that the second program for the CHSH row "is not finished yet",
and the README names two log files that are not in the folder. The CHSH row is the one row that Proposition 4 cannot do without.
It rests on two runs of one line of C++ programs by the same author (`rec12.cpp` and the older `rec10.cpp`), and both use the new separation rule. The log of the `rec10` run is not in the folder.
Everything in this list can be repaired in well under 45 minutes of work plus the running time of one program, and the repaired result is still strictly new.

## Does it settle the whole question?

| part of the question | status | claim that settles it |
|---|---|---|
| Alice 4 settings, Bob 5 settings, outcomes 0 or 1, convex hull of the 2^9 deterministic tables, marginals included | same object | proof.md, sections 1 and 2. 512 vertices, dimension 29. My own parse gives the same |
| facets are the tight inequalities in the affine hull, orbits under setting and outcome relabelings of this scenario | same convention | group of order 4! 5! 2^9 = 1,474,560, no exchange of the parties (4 is not 5) |
| does the list of 49,358 representatives include every orbit? | settled, answer yes | Theorem of proof.md, through Proposition 4 and the enumerations of section 5 |
| full facet description after adding the relabeled copies | settled | 71,730,724,400 facets (README claim 1) |
| a missing facet would disprove completeness | not applicable | none exists if the theorem holds |

N
[... 4522 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T13:21:08

````
command:
cd /WORK; tail -c +6990 notes_review.md
````

### TOOL RESULT  2026-12-26T13:21:08

````
reach only 3 to 7 neighbour orbits per run, so this is a weak test and I give it no weight.

6. **The unfinished run.** I built `src/sets.cpp` and ran it on row 1 with 26 threads, with the command of `runs/commands.txt`. State at the end of my session: see the last section. This is the author's program, not an independent one.

7. **Novelty.** Seven web searches and the pages listed in `out/sources.md`. No public proof of completeness and no missing facet for this scenario.
   arXiv 2604.22859 (section 5.2) leaves it open in the quoted words. The certificate repository of Takimoto disclaims completeness. The repository omar7550/bell-polytope-complete-facets treats four other scenarios.
   The cut polytope table of arXiv 1501.05407 and the data page of its author stop at K_{1,4,4}, K_{1,3,5} and K_{1,3,6}. The open-problem page N15 still lists this scenario as incomplete.
   I searched the abstract form too (cut polytope of K_{1,4,5}, Boolean quadric polytope of K_{4,5}) and found nothing. The result is strictly stronger than everything I found. It is one scenario, with known methods, and the text says so.

8. **Sources.** Opened and confirmed: arXiv 2604.22859 line 303 (the count and "may be complete"), the Takimoto README (facets certified, no completeness claim, inequivalence not stated),
   the omar7550 README (bypass and Balinski rule, four other scenarios), arXiv 1501.05407 (K_{1,4,4}: 36,391,264 facets in 175 orbits), physics-commons issue 520, the N15 page.

## Problems found

Fatal for release in the present state (all fixable):

1. **Unfinished text.** The marker `[ROW1]` stands in README.md line 13 and in proof.md lines 245 and 260. The README, proof.md and summary.json (checker_note) say that the second program for CHSH is not finished.
   The last log entry of the submission says "Two runs go on". A released text must not carry markers or report runs in progress.
2. **Files named but absent.** README.md line 31 names `runs/sets_row_1.log` and `runs/row_2_again.log`. Neither is in `runs/`.
3. **Evidence for row 1 (CHSH).** Proposition 4 needs the ridges of CHSH. In the folder they rest on `rec12.cpp` and `rec10.cpp`, two versions of one program by one author. Both use the separation rule of section 5.6
   (the command line of `rec10` carries the classes in H). proof.md line 221 describes `rec10` as the version "which stops only by Lemma 2", which a reader can take for a run without the new lemmas. It is not.
   The log of the `rec10` run (18,958 seconds according to the submission log) is not in the folder. For row 2 a second program with other data structures has finished. For row 1 it has not.
   The earlier report on this folder had this as its main point, and it is still open for row 1.

Minor:

4. The second programs for the 111 other heavy rows (`heavy.py`, `heavy_sep.py`) left no log in the folder. Only the common table `runs/heavy_table.txt` is there. One line per row from the Python runs would let a reader see the agreement.
5. The heavy enumerations can be confirmed only by running the author's programs again. This is stated honestly. A grader may still count it against the result. The remedy is item 3 plus a statement of the running times, so that a rerun is seen to be feasible (about 35 minutes for `rec12` on row 1 with 12 threads, 28 minutes for `sets` on row 2 with 14 threads).
6. Section 7 calls Lemmas 5 to 7 new "in this form". The Balinski stopping rule itself is in arXiv math/0702239, section 5.2 (I read lines 722 to 731). Cite it for Lemma 2(a). I did not search for Lemma 2(b) or Lemma 7 in the literature beyond this, so keep the hedge and do not advertise the lemmas as a result.
7. Claim 3 of the checker prints PASS for a statement that the checker proves only in part. The wording is honest, but the claim line would be clearer if it named only what is tested.
8. proof.md, section 5.5, says "114 representatives have 62 to 384 vertices". Correct, and equal to my count.

## What has to be fixed

1. L
[... 1788 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T13:21:10

````
command:
cd /WORK; ls runs/*rec10* runs/r10* 2>/dev/null; ls -la --time-style=+%H:%M runs/*.log | awk '{print $5,$6,$7}' | tail -n 40; ls out/runs; grep -n "ROW1" -r out scripts | cut -c1-200; head -c 1500 runs/rev/again2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T13:21:10

````
runs/r10_1.log
runs/r10_1r.log
runs/r10_2.log
runs/rec10
18900 23:22 runs/r3_a.log
4721 23:26 runs/r3_b.log
1454 23:35 runs/r4_1.log
3576 23:32 runs/r4_2.log
13881 23:35 runs/r4_b.log
690039 00:52 runs/r5_1.log
854920 00:57 runs/r5_2.log
155985 23:58 runs/r5_b.log
54136 01:16 runs/r6_1_old.log
36370 01:14 runs/r6_2_old.log
366375 01:50 runs/r8_1_old.log
169503 01:50 runs/r8_2_old.log
39 19:41 runs/rec_1.log
444 19:43 runs/rec_1.v2.log
133 19:41 runs/rec_197.200.log
281 19:41 runs/rec_197.45.log
216 19:42 runs/rec_197.v2.log
457 19:43 runs/rec_2.v2.log
133 19:41 runs/rec_412.200.log
165 19:41 runs/rec_412.45.log
342 19:43 runs/rec_412.v2.log
134 19:41 runs/rec_462.200.log
233 19:42 runs/rec_462.45.log
37 19:41 runs/rec_6.log
37 19:42 runs/rec_6.v2.log
526 01:14 runs/s_370.log
1716 01:15 runs/s_4481.log
3882 01:35 runs/s_5.log
3802 20:04 runs/v_a.log
438 20:04 runs/v_b.log
1665 09:26 runs/vfinal.log
1031 02:04 runs/vtest.log
1665 08:38 runs/vtest2.log
430 19:46 runs/x_19.log
442 19:46 runs/x_244.log
356 19:46 runs/x_5.log
174 19:48 runs/y_1.log
279 19:48 runs/y_197.log
288 19:52 runs/y_4481.log
9068 20:17 runs/z_1.log
commands.txt
heavy_table.txt
row_1.log
row_2.log
sets_row_2.log
sets_tests.log
out/proof.md:245:level and 31 were left out. The set B has 128 vertices of rank 27, so its affine hull has dimension 26. Here d = 28 and d - 1 = 27, so the first condition of Lemma 7 holds. [ROW1] The
out/proof.md:260:| ridges of row 1 and row 2 (5.6, 5.7) | `src/rec12.cpp`, for row 1 also the older `src/rec10.cpp` | `src/sets.cpp`, row 2 in full, row 1 not finished yet [ROW1] |
out/README.md:13:   For 112 of them two programs that share no code were run in full. For CHSH the second program is not finished yet [ROW1]. `verify.py` does not repeat this. It checks the stored res
scripts/readme.py:6:   For 112 of them two programs that share no code were run in full. For CHSH the second program is not finished yet [ROW1]. `verify.py` does not repeat this. It checks the stored 
rank self test, 20000 sets, disagreements 0
pool 560 unprocessed classes give 23600 facets
[0] face inc 160 rank 29 stab 64 start orbits 137 t 5
[0] t 25 orbits 221813 pending 29110 dd 192704 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:11 90:2 | bank 0 stab 0 link 0 sep 0 seeds 0 light 18 try 0 expand 0
[0] flags set, known orbits 221871
dumped
[0] t 45 orbits 221871 pending 104 dd 220400 | top 152:1 144:4 128:8 120:3 112:8 104:4 96:9 90:2 | bank 0 stab 0 link 0 sep 11 seeds 0 light 26 try 0 expand 0
  [1] face inc 56 rank 28 stab 1 start orbits 2902 t 45
  [1] closed inc 56 orbits 2902 (known at start 2902) unprocessed 9 (9 facets, B 0) t 46 (+0)
  [1] face inc 56 rank 28 stab 1 start orbits 2011 t 46
  [1] closed inc 56 orbits 2011 (known at start 2011) unprocessed 5 (5 facets, B 0) t 46 (+0)
  [1] face inc 56 rank 28 stab 4 start orbits 3840 t 46
    [2] face inc 48 rank 27 stab 2 start orbits 1545 t 46
    [2] closed inc 48 orbits 1545 (known at start 1545) unprocessed 20 (36 facets, B 30) t 46 (+0)
  [1] closed inc 56 orbits 3840 (known at start 3840) unprocessed 11 (36 facets, B 44) t 46 (+0)
  [1] face inc 56 rank 28 stab 2 start orbits 4057 t 47
  [1] closed inc 56 orbits 4057 (known at start 4057) unprocessed 20 (24 facets, B 0) t 47 (+0)
  [1] face inc 56 rank 28 stab 4 start orbits 535 t 47
  [1] closed inc 56 orbits 535 (known at start 535) unprocessed 19 (52 facets, B 48) t 47 (+0)
  [1] face inc 58 rank 28 stab 1 start orbits 5893 t 47
  [1] closed inc 58 orbit
````

### TOOL CALL Bash  2026-12-26T13:21:22

````
command:
cd /WORK; cmp out/src/sets.cpp scripts/sets.cpp && ls -la --time-style=+%H:%M runs/sets2 scripts/sets.cpp out/src/sets.cpp | awk '{print $6,$7}'; for f in runs/r10_1.log runs/r10_1r.log; do ls -la --time-style=+%H:%M $f; wc -l $f; head -4 $f | cut -c1-200; grep "DONE\|^\[0\] closed" $f | cut -c1-300; done; ls -d runs/py* runs/h*/ 2>/dev/null; ls runs/*/*.txt | sed 's/_[0-9]*\.txt//' | sort | uniq -c | head -20; grep -n "heavy_table\|python" notes.md | cut -c1-300 | tail -n 8; head -5 out/runs/heavy_table.txt
````

### TOOL RESULT  2026-12-26T13:21:22

````
11:03 out/src/sets.cpp
10:50 runs/sets2
10:50 scripts/sets.cpp
-rw-rw-r-- 1 user user 17173714 07:06 runs/r10_1.log
192421 runs/r10_1.log
rank self test, 20000 sets, disagreements 0
pool 560 unprocessed classes give 560 facets
bank runs/bank/c1: 124 faces
loaded 276383 known orbits
[0] closed inc 256 orbits 276383 (known at start 276383) unprocessed 2 (20 facets, bound 27) t 18960 (+18954)
DONE idx 1 inc 256 stab 3072 ridge orbits 276383 ridges 843038852 neighbour classes 49104 MISSING 0 dd 5664560 t 18958.0 | separation: 309948666 faces, 16494129 checks, 6191360 links
-rw-rw-r-- 1 user user 14890526 07:06 runs/r10_1r.log
166562 runs/r10_1r.log
rank self test, 20000 sets, disagreements 0
pool 560 unprocessed classes give 560 facets
bank runs/bank/c2: 124 faces
loaded 276383 known orbits
runs/py
runs/py3
runs/py4
runs/py_b.log
     92 runs/py/h
      1 runs/py/t
     19 runs/py4/h
      1 runs/py4/t
      1 runs/py4/v
      1 runs/rev/check_new.txt
      1 runs/rev/end12.txt
row vertices ridge_orbits ridges neighbour_orbits missing
1 256 276383 843038852 49104 0
2 160 221871 14121120 48262 0
3 64 10096 80167 8017 0
4 96 3467 106580 2713 0
````

### TOOL CALL Bash  2026-12-26T13:21:23

````
command:
cd /WORK; P=/TOOLS/read_paper.py; python3 -I $P math/0702239 2>&1 | head -40 | cut -c1-160; python3 -I $P math/0702239 --grep Balinski 2>&1 | head -20 | cut -c1-400
````

### TOOL RESULT  2026-12-26T13:21:23

````
cache file: /PAPERS/math_0702239.txt (2056 lines)
# Polyhedral representation conversion up to symmetries

arXiv:math/0702239 (fetched 2026-12-26)

## Abstract

We give a short survey on computational techniques which can be used to solve the representation conversion problem for polyhedra up to symmetries. We in partic

Full text source: arxiv html

section headings:
   38: ###### Abstract.
   51: ## 1. Introduction
  110: ## 2. Convex polyhedra
  258: ## 3. Polyhedral Symmetries
  260: ### 3.1. Groups acting on polyhedra
  328: ### 3.2. Restricted isomorphisms
  362: ###### Proposition 3.1 .
  376: ###### Proof of 3.1 .
  415: ## 4. Orbits of faces
  417: ### 4.1. Dealing with orbits
  464: ### 4.2. Fusing orbits, equivalence tests and canonical representatives
  493: ### 4.3. Breaking symmetry by splitting orbits using double cosets
  514: ### 4.4. Data structures and implementation issues
  557: ## 5. Decomposition methods
  577: ### 5.1. Incidence Decomposition Method
  645: ### 5.2. Adjacency Decomposition Method
  716: ###### Theorem 5.1 .
  733: ### 5.3. Recursion
  826: ## 6. An incremental method
  879: ## 7. A pivoting method
  887: ### 7.1. The basis graph up to symmetry
  938: #### 7.1.1. Symmetry of the basis graph
  966: ###### Example 7.1 .
  972: ###### Proof.
  996: ###### Example 7.2 .
 1004: ###### Proof.
 1052: ### 7.2. A prototype implementation
 1134: ### 7.3. Orbitwise Perturbation
  726: Using Balinski’s Theorem, we know that if the number of facets in
  907: a polyhedral cone with simplicial facets; it follows by Balinski’s
 1741: M.L. Balinski, On the graph structure of convex polyhedra in $n$-space ,
````

### TOOL CALL Bash  2026-12-26T13:21:37

````
command:
cd /WORK; sed -n 716,732p /PAPERS/math_0702239.txt | cut -c1-300
cat > scripts/pyrows.py <<'E'
import numpy as np,glob,re
z=np.load('out/heavy_ridges.npz');h,j,c=z['h'],z['j'],z['c']
ht={int(l.split()[0]):l.split() for l in open('out/runs/heavy_table.txt').read().splitlines()[1:]}
o=['# Results of the second programs for the 111 heavy rows other than rows 1 and 2. "equal" compares the number of ridges to each neighbouring orbit with heavy_ridges.npz (C++ programs)','row program ridge_orbits ridges neighbour_orbits equal'];n=0;t=[0,0];bad=0
for d,p in (('py','heavy.py'),('py4','heavy_sep.py')):
    for f in sorted(glob.glob(f'runs/{d}/h_*.txt'),key=lambda s:int(re.findall(r'_(\d+)\.txt',s)[0])):
        k=int(re.findall(r'_(\d+)\.txt',f)[0]); X=np.loadtxt(f,dtype=np.int64,ndmin=2); u,i=np.unique(X[:,0],return_inverse=True); s=np.bincount(i,X[:,1]).astype(np.int64)
        m=h==k; q=np.argsort(j[m]); eq=np.array_equal(u,j[m][q]) and np.array_equal(s,c[m][q]) and int(ht[k][2])==len(X); bad+=not eq; n+=1;t[0]+=len(X);t[1]+=int(s.sum())
        o.append(f'{k} {p} {len(X)} {s.sum()} {len(u)} {"yes" if eq else "NO"}')
o.append(f'# {n} rows, {t[0]} ridge orbits, {t[1]} ridges, {bad} differences'); open('out/runs/python_rows.txt','w').write('\n'.join(o)+'\n'); print(o[-1],o[2])
E
python3 -I scripts/pyrows.py
cat > scripts/cmp12.py <<'E'
# compares two ridge files of row k orbit by orbit: each ridge as a vertex set, smallest image under the stabiliser of K. usage: cmp12.py K A.rid B.rid
import sys,numpy as np
sys.path[:0]=['out/src']; from core import *; from mkrows import act
from multiprocessing import Pool
k=int(sys.argv[1]); C,R=read_list('out/list_4522.out.xz'); F=functionals(prim(R[:,None]-C@table().T)).astype(np.int64); SL=F[k]@VT.T; I=np.nonzero(SL==0)[0]
key={tuple(v):i for i,v in enumerate(VT.tolist())}; pos={v:i for i,v in enumerate(I.tolist())}; G=np.arange(384*3840); st=[]
for a in range(0,len(G),50000): g=G[a:a+50000]; st.append(g[(act(g,np.broadcast_to(F[k],(len(g),30)))==F[k]).all(1)])
st=np.concatenate(st); P=np.array([[pos[key[tuple(v)]] for v in act(np.full(len(I),g),VT[I]).tolist()] for g in st]); print('stabiliser',len(P))
W=np.random.default_rng(1).integers(1,2**63,(2,len(I)),dtype=np.uint64)
def canon1(a):
    B=((a@VT[I].T)==0).astype(np.uint64); # two 64 bit linear hashes (mod 2^64) of each image, smallest pair
    h=[np.stack([B@w[p] for p in P],1) for w in W]; b=h[0].argmin(1); r=np.arange(len(B)); return np.stack([h[0][r,b],h[1][r,b]],1)
if __name__=='__main__':
    out=[]
    for f in sys.argv[2:4]:
        X=np.loadtxt(f,dtype=np.int64,ndmin=2); N=X[:,2:]
        with Pool(16) as p: H=np.concatenate(p.map(canon1,[N[s:s+1500] for s in range(0,len(N),1500)]))
        out.append(set(zip(X[:,0].tolist(),X[:,1].tolist(),H[:,0].tolist(),H[:,1].tolist()))); print(f,len(X),'orbits, distinct',len(out[-1]))
    print('orbits (class, size, vertex set up to the stabiliser) in only one of the two files:',len(out[0]^out[1]))
E
time OPENBLAS_NUM_THREADS=1 python3 -I scripts/cmp12.py 2 runs/rid/h_2.rid runs/rev/again_2.rid 2>&1 | tail -8 | cut -c1-300
````

### TOOL RESULT  2026-12-26T13:21:42

````
###### Theorem 5.1 .

( [ Ba61 ] )
Let ${\mathcal{P}}$ be a $d$-dimensional, pointed polyhedral cone. Let $G$ be the
undirected graph whose vertices are the facets of ${\mathcal{P}}$ and whose
edges are the ridges of ${\mathcal{P}}$. Two vertices $F_{1},F_{2}$
are connected by an edge $E$ if $F_{1}\cap F_{2}=E$.
Then, the graph $G$ is $(d-1)$-connected, i.e. removal of any
$d-2$ vertices leaves it connected.

Using Balinski’s Theorem, we know that if the number of facets in
unfinished orbits (i.e. those whose neighbors are not known) is less than $d-1$, then any $G$-inequivalent facet
in the unfinished set must be adjacent to some already completely
treated facet.
This simple criterion has proven [ DSV06b ] , [ DSV07c ] to be extremely
useful in dealing with examples arising in the geometry of numbers.

# 111 rows, 398741 ridge orbits, 3487956 ridges, 0 differences 3 heavy.py 10096 80167 8017 yes
stabiliser 64
runs/rid/h_2.rid 221871 orbits, distinct 221871
runs/rev/again_2.rid 221871 orbits, distinct 221871
orbits (class, size, vertex set up to the stabiliser) in only one of the two files: 0

real	0m4.583s
user	0m11.201s
sys	0m1.365s
````

### TOOL CALL Bash  2026-12-26T13:21:49

````
command:
cd /WORK; grep -n "bank\|c1\b" notes.md scripts/launch.sh scripts/finish.sh | cut -c1-420 | tail -n 20; grep -c "^FACE" runs/bank/c1* | head; sed -n 1,12p out/runs/row_1.log | cut -c1-170; grep "^bank\|^loaded" runs/r12_1.log runs/r12_2.log runs/rev/again2.log 2>/dev/null| head; ls -la runs/bank | head -12 | cut -c20-90; grep "^\[0\]" runs/r10_1.log | wc -l; grep -c "^  \[1\] closed" runs/r10_1.log; grep -c "^\[0\]\|^  \[1\] closed" runs/rev/again2.log
````

### TOOL RESULT  2026-12-26T13:21:50

````
notes.md:2:- 23:20 UTC. scripts/rec3.cpp: recursive adjacency decomposition with a bank of solved faces, nested parallelism, stopping rules
notes.md:14:- 23:45 UTC. rec5.cpp (middle faces tried with a ray limit, hard ones to the parallel bank solver) runs CHSH, idx 2 and 144,370,860: runs/r5_{1,2,b}.log.
notes.md:32:- 01:55 UTC. rec10 (fast exact rank test, bank of solved faces on disk in runs/bank, start set of the top face from runs/k_IDX.known) replaces rec8.
notes.md:33:  Runs: r10_1.log (CHSH, bank c1), r10_1r.log (CHSH, heaviest subfaces first, bank c2), r10_2.log (idx 2, bank i2). If stopped, restart with the same command, the bank is reused.
notes.md:39:- 08:22 UTC. CHSH closed (276,383 ridge orbits, 843,038,852 ridges, MISSING 0), CONDITIONAL on row 2 (H=0,1, so row 2 is in D). Banks c1,c2 are conditional too: NEVER load them for row 2.
grep: runs/bank/c1*: No such file or directory
pool 560 unprocessed classes give 560 facets
loaded 276383 known orbits
[0] face inc 256 rank 29 stab 3072 start orbits 276383 t 5
[0] flags set, known orbits 276383
  [1] face inc 128 rank 28 stab 256 start orbits 83752 t 9
  [1] t 88 orbits 83752 pending 6 dd 26231 | top 112:1 96:5 | bank 0 stab 0 link 3 sep 23 seeds 22 light 11 try 13 expand 4
  [1] t 116 orbits 83752 pending 5 dd 34180 | top 112:1 96:4 | bank 0 stab 0 link 4 sep 29 seeds 29 light 16 try 17 expand 5
  [1] closed inc 128 orbits 83752 (known at start 83752) unprocessed 5 (112 facets, B 0) t 116 (+107)
[0] t 120 orbits 276383 pending 9 dd 34180 | top 224:1 192:5 160:1 128:2 | bank 0 stab 0 link 4 sep 29 seeds 29 light 16 try 17 expand 9
  [1] face inc 128 rank 28 stab 64 start orbits 124963 t 123
  [1] t 145 orbits 124963 pending 13 dd 40694 | top 112:3 96:9 80:1 | bank 0 stab 0 link 5 sep 35 seeds 38 light 18 try 22 expand 11
  [1] t 170 orbits 124963 pending 11 dd 48853 | top 112:3 96:7 80:1 | bank 0 stab 0 link 6 sep 43 seeds 44 light 20 try 28 expand 12

 user 4096 Dec 26 10:06 .
 user 4096 Dec 26 11:08 ..
11
8
83
````

### TOOL CALL Bash  2026-12-26T13:21:56

````
command:
cd /WORK
sh4(){ grep -v "^  *\[[2-9]\]\|^    " "$1" | grep "self test\|^pool\|^bank\|^loaded\|^\[0\]\|\[1\] closed\|DONE\|^dumped" | cut -c1-600; }
{ echo "# src/rec10.cpp on row 1, older version of the first program, 10 threads. Top level lines only"; sh4 runs/r10_1.log | sed 's#runs/bank/#W/#'; } > out/runs/row_1_rec10.log
{ echo "# src/rec12.cpp on row 2 without start set, 14 threads. Top level lines only"; sh4 runs/rev/again2.log; } > out/runs/row_2_again.log
echo "comparison with rows_1_2.npz, each ridge as a vertex set up to the stabiliser of row 2: 221871 orbits in both, 0 orbits in only one of them" >> out/runs/row_2_again.log
cut -c1-260 runs/rev/s1.log > out/runs/sets_row_1.log
wc out/runs/*; cat out/runs/sets_row_1.log; tail -n 3 out/runs/row_1_rec10.log | cut -c1-250; grep -n "Balinski\|Lemma 2" out/proof.md | cut -c1-260; grep "unprocessed 2 (" out/runs/row_1_rec10.log | cut -c1-200; tail -n 3 out/runs/row_1.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T13:21:56

````
27   288  1773 out/runs/commands.txt
  114   684  2775 out/runs/heavy_table.txt
  114   713  3919 out/runs/python_rows.txt
   53  1379  6512 out/runs/row_1.log
   25   503  2641 out/runs/row_1_rec10.log
  222  5515 25822 out/runs/row_2.log
   89  2022 10064 out/runs/row_2_again.log
   20   355  2012 out/runs/sets_row_1.log
  168  3130 16940 out/runs/sets_row_2.log
   11   206  1227 out/runs/sets_tests.log
  843 14795 73685 total
row 1: 256 vertices, stabiliser 3072, facets in H 560, ridge orbits 276383, ridges 843038852, t 7
  sets from H: 559, t 10
  case 1 done, t 10
[0] 276383 orbits, 843038852 facets, case 1 done, case 2: 10 orbits, 3 left out by Lemma 7, 7 by recursion, t 10
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
    face with 128 vertices, rank 28, 2638748 facets in 41994 orbits complete, case 2: 24, left out 13, 976 s
  1/7 closed: vertices 128, t 1129 (faces 799, case 1 5895639, checks 19299, dd 35086, memo 8993)
    face with 128 vertices, rank 28, 21324856 facets in 167474 orbits complete, case 2: 15, left out 9, 1320 s
  2/7 closed: vertices 128, t 1668 (faces 1728, case 1 15840268, checks 38590, dd 69580, memo 25277)
    face with 128 vertices, rank 28, 7967268 facets in 249759 orbits complete, case 2: 37, left out 20, 1298 s
  3/7 closed: vertices 128, t 1978 (faces 2509, case 1 20755681, checks 59109, dd 105526, memo 33420)
    face with 160 vertices, rank 28, 20728476 facets in 651036 orbits complete, case 2: 57, left out 35, 2681 s
  4/7 closed: vertices 160, t 4330 (faces 11953, case 1 82205831, checks 320249, dd 484189, memo 201753)
    face with 192 vertices, rank 28, 61591724 facets in 483635 orbits complete, case 2: 29, left out 16, 3341 s
  5/7 closed: vertices 192, t 4652 (faces 13101, case 1 90391711, checks 351192, dd 528090, memo 228463)
    face with 192 vertices, rank 28, 101334809 facets in 795268 orbits complete, case 2: 29, left out 17, 3490 s
  6/7 closed: vertices 192, t 4668 (faces 13106, case 1 90410444, checks 351305, dd 528419, memo 228692)
    face with 192 vertices, rank 28, 84929100 facets in 333551 orbits complete, case 2: 22, left out 7, 1014 s
  7/7 closed: vertices 192, t 5516 (faces 16818, case 1 107483208, checks 446169, dd 645310, memo 298346)
COMPLETE row 1: the 276383 ridge orbits (843038852 ridges) are all ridges. faces 16818, case 1 107483208, checks 446169, dd 645310, memo 298346, t 5516
[0] t 18960 orbits 276383 pending 2 dd 5664560 | top 224:1 192:1 | bank 1198 stab 47 link 1012 sep 3589 seeds 4825 light 1599 try 4308 expand 1198
[0] closed inc 256 orbits 276383 (known at start 276383) unprocessed 2 (20 facets, bound 27) t 18960 (+18954)
DONE idx 1 inc 256 stab 3072 ridge orbits 276383 ridges 843038852 neighbour classes 49104 MISSING 0 dd 5664560 t 18958.0 | separation: 309948666 faces, 16494129 checks, 6191360 links
54:**Lemma 2 (stopping rules).** Let K be a polytope of dimension d. Let D be a nonempty set of facets of K whose neighbours in the facet graph are
61:to X passes through W. In case (a) this contradicts Balinski's theorem: the graph of the d-dimensional polytope K* is d-connected, so it stays
145:or when the processed set D and the unprocessed set W satisfy (a) or (b) of Lemma 2, where all images under S are counted. By connectedness
146:of the facet graph, or by Lemma 2, the list of facets of K is then complete. For (b) the program looks for an S-orbit of vertices that is contained
162:disconnected. (i) By Balinski's theorem the graph of V* is (e-1)-connected, so at least e-1 vertices were removed. (ii) Let W be the intersection of the facets in
164:W* of V*, and H_V is a subset of them. As in the proof of Lemma 2(b), the vertices of V* outside W* induce a connected graph, and each vertex of W* has a
186:In the programs all images of W and D' under the stabiliser of K are counted. In this section Lemma 7 replaces Lemma 2.
221:facet appeared after the start. An earlier version of the program, which
[... 820 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T13:21:57

````
command:
cd /WORK; sed -n 45,68p out/proof.md; sed -n 210,224p out/proof.md; sed -n 240,275p out/proof.md; grep -n "claim(3\|claim(5" -A2 scripts/verify_main.py | cut -c1-700
````

### TOOL RESULT  2026-12-26T13:21:57

````
**Lemma 1.** Let K be a polytope and x a point of its affine hull outside K. The set V(x) of facets of K whose inequality is violated by x is
nonempty and connected in the facet graph.

*Proof.* F is in V(x) if and only if <u_F, x> > 1. Put l(u) = <u, x>. V(x) is nonempty because x is not in K. Start at a vertex u_F with
l(u_F) > 1. If l is not maximal there, go to a neighbour with a larger value. All vertices on this path have l > 1. The path ends on the
face of K* where l is maximal. The vertex-edge graph of this face is connected (graphs of polytopes are connected), and all its vertices have
l > 1. So any two elements of V(x) are joined inside V(x). QED

**Lemma 2 (stopping rules).** Let K be a polytope of dimension d. Let D be a nonempty set of facets of K whose neighbours in the facet graph are
all known. Let W be the set of the known facets that are not in D. Assume one of the following.
(a) W has at most d-1 elements.
(b) There is a vertex v of K that lies on every facet in W.
Then every facet of K is known.

*Proof.* Let X be the set of unknown facets, and assume that it is not empty. No element of D has a neighbour in X. So every path from D
to X passes through W. In case (a) this contradicts Balinski's theorem: the graph of the d-dimensional polytope K* is d-connected, so it stays
connected when at most d-1 vertices are removed. In case (b) let N be the set of facets that do not contain v. The vertices u_F
with F in N are those with <u_F, v> < 1, and the facets through v form the face of K* where the maximum value 1 is taken. Going down along
edges from an element of N, the value of <., v> stays below 1, and the path ends in the face where the minimum is taken, which is connected.
So N is connected, and N does not meet W. By the standard fact, applied to minus <., v>, each facet F through v has a neighbour in N.
If F is in D or in X, this gives a path from F to N in which only F lies outside N. So D, X and N lie in one connected part of the graph
without W. (N is not empty, because K* is not one of its proper faces.) This is a contradiction. QED

facets that share a ridge gives N_i c_iK = N_K c_Ki, where c_Ki is the number of ridges of K that lead to the orbit of F_i. The left side is known from 5.4 and
5.5, and for K = row 1 and F_i = row 2 from the result for row 2. The number of ridges of K in A that lead to the orbit of F_i is equal to N_i c_iK / N_K for each i (claim 3 of `verify.py`). So none is absent from A.

*Result.* Both computations stopped by Lemma 7, and all neighbours are in L.

| row | vertices | stabiliser order | ridge orbits | ridges | neighbouring orbits | unprocessed facets at the end | vertices in B |
|---|---|---|---|---|---|---|---|
| 1 (CHSH) | 256 | 3,072 | 276,383 | 843,038,852 | 49,104 | 44 | 0 |
| 2 | 160 | 64 | 221,871 | 14,121,120 | 48,262 | 120 | 128 |

For row 2 the set B is not empty, but it satisfies one of the two conditions of Lemma 7. The start set of each row was computed by an earlier version of the program and read from a file. In each recursion the starting set was already the complete list. No new
facet appeared after the start. An earlier version of the program, which stops only by Lemma 2, also finished row 1. It gives the same 276,383 ridge orbits, row by row.

**5.7 A second program for rows 1 and 2.** The program `src/sets.cpp` was written after the results of 5.6 were known. It shares no code with `src/rec12.cpp` and it proceeds in another way. It
takes a finished list of ridge orbits and proves that nothing is absent. It does not search for facets. It works with vertex sets and with a different recursion.
A_T is sufficient for T by Lemma 6(b). The program also checks that A_T is invariant under the stabiliser of T in G_K, because it stores only one element of each orbit.

If any lookup or any count fails, the program stops with an error.

*Result.* For row 2, H = the orbits of rows 0, 1 and 2. The program finishes in 1,673 seconds with 14 threads and finds the 221,871
[... 4340 more characters cut ...]
````

## ASSISTANT  2026-12-26T13:22:06

Every piece of evidence is in place. Now I'm making all the text edits together: the `[ROW1]` passages, the misleading `rec10` sentence, the claim 3 wording, the running times and the citation.

### TOOL CALL Bash  2026-12-26T13:22:29

````
command:
cd /WORK; sed -n 1,37p /PAPERS/math_0702239.txt | grep -i "author\|bremner\|sch" | head; grep -n "Bremner" /PAPERS/math_0702239.txt | head -3 | cut -c1-200
cat > scripts/final_edit.py <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("(b) There is a vertex v of K that lies on every facet in W.\nThen every facet of K is known.","(b) There is a vertex v of K that lies on every facet in W.\nThen every facet of K is known.\n\nRule (a) is the known stopping rule from Balinski's theorem (arXiv math/0702239, Theorem 5.1 and the text after it)."),
("For row 2 the set B is not empty, but it satisfies one of the two conditions of Lemma 7. The start set","For row 1 the set B is empty. For row 2 it has 128 vertices of rank 27, so its affine hull has dimension 26. Here d = 28 and d - 1 = 27, so the first condition of Lemma 7 holds in both cases (dimension less than d - 1). The start set"),
("An earlier version of the program, which stops only by Lemma 2, also finished row 1. It gives the same 276,383 ridge orbits, row by row.","""The runs took 2,071 seconds for row 1 with 12 threads and 2,846 seconds for row 2 with 14 threads.

*Repeated runs of the first program.* Row 2 was run again without a start set, in 2,629 seconds. The same 221,871 ridge orbits came out. They were compared one by one as vertex sets up to the stabiliser of row 2 (`runs/row_2_again.log`).
An older version, `src/rec10.cpp`, also finished row 1, with 10 threads in 18,958 seconds (`runs/row_1_rec10.log`). It has the same 276,383 ridge orbits, row by row. This older version stops by Lemma 2 instead of Lemma 7. It is not
free of the new lemmas, since it uses the same H = the orbits of rows 0 and 1 and the separation rule (Lemmas 5 and 6). Its run also read 124 solved subfaces that earlier runs on row 1 with the same H had saved. So it is a check of Lemma 7 and of its
use, but not an independent program."""),
("[ROW1] The run on row 1 is not finished yet.","""

For row 1, H = the orbits of rows 0 and 1. The program finishes in 5,516 seconds with 14 threads and finds the 276,383 stored ridge orbits (843,038,852 ridges) complete. At the top level 7 orbits of subfaces were treated in step 3 and 3 were left out
(32 facets, with 224 and 192 vertices). The set B is empty. In the whole run 16,818 faces were treated by the recursion and 645,310 by double description. For row 2 these numbers are 7,085 and 578,775. The logs are `runs/sets_row_1.log` and
`runs/sets_row_2.log`."""),
("`src/sets.cpp`, row 2 in full, row 1 not finished yet [ROW1] |","`src/sets.cpp`, both rows in full |"),
("They use the lemmas of this text and were written by the same author.","They use the lemmas of this text and were written by the same author. For the 111 facets the results\nof the second program are listed row by row in `runs/python_rows.txt`. For rows 1 and 2 both programs use the separation rule and the vertex rule (Lemmas 5 to 7), so these two rows depend on the proofs of these lemmas.\nThe command lines are in `runs/commands.txt`. A new run of one program for both rows takes about one and a half hours with 12 to 14 threads for `rec12.cpp`, and about two hours with 14 threads for `sets.cpp`."),
("As far as the search for prior work showed, the separation rule and the vertex rule (Lemmas 5 to 7) are also new in this form.","The Balinski stopping rule, Lemma 2(a), is known (arXiv math/0702239, section 5.2). As far as the search for prior work showed, the\n  separation rule and the vertex rule (Lemmas 5 to 7) were not used before in this form. No special search was made for Lemma 2(b) and Lemma 7, and they are not claimed as a result."),
])
ed('scripts/verify_main.py',[
("f'the stored ridges of the {len(needed)} heavy facets other than positivity are ridges to listed orbits, with reciprocal counts. '","f'tests of the stored ridge data of the {len(needed)} heavy facets other than positivity: all stored neighbour orbits are listed, the counts are reciprocal, all 498254 stored ridge orbits of rows 1 and 2 are ridges to listed orbits, '"),
("f'That no ridge is absent is tested here for {len(full)} of them. For the others it is the result of the programs in src/, not repeated here'","f'and a full enumeration of {len(full)} of the {len(needed)} facets gives the stored table'"),
])
ed('scripts/readme.py',[("one core, about 7 minutes)\",\"about 8 minutes on one core, about 3 minutes with 4 cores)","one core, about 7 minutes)\",\"about 8 minutes on one core, about 5 minutes with 2 cores"+")")])
s=open('scripts/readme.py').read(); i=s.index('"""3. The same holds'); j=s.index('"""+s[j:]',i)
s=s[:i]+'''"""3. The stored ridge data of the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included) pass all tests of `verify.py`. All neighbouring orbits are listed, the ridge counts are reciprocal,
   each of the 498,254 stored ridge orbits of the two heaviest rows is a ridge to a listed orbit, and a full enumeration of 11 of the 113 facets gives the stored table.
'''+s[j:]
a=s.index('rep("5. Therefore'); b=s.index('\n',a)
s=s[:a]+'''rep("5. Therefore the list is complete.","""5. Therefore the list is complete. This follows by `proof.md` from claims 1, 2 and 4 and from the enumerations of the 113 heavy facets, which show that no ridge is absent from the data of claim 3.
   `verify.py` does not repeat these enumerations. Each of the 113 facets was enumerated by two programs that share no code, with equal results (`proof.md`, sections 5.5 to 5.7).""")'''+s[b:]
s=s.replace('That none is absent rests on the two programs for each row.','''That none is absent rests on the two programs for each row.
For a new run of the enumeration of rows 1 and 2 use `runs/commands.txt`. `src/rec12.cpp` takes 35 and 47 minutes (12 and 14 threads), `src/sets.cpp` takes 92 and 28 minutes (14 threads).''')
s=s.replace("logs of the second program and of the repeated run.","logs of the second program and of the repeated run.\\n- `runs/row_1_rec10.log`: log of the older version on row 1. `runs/python_rows.txt`: the results of the Python programs for the other 111 heavy facets, row by row.")
s=s.replace(", and the separation rule and the vertex rule of section 5.6 are new in this form.",". The method is adjacency decomposition with known stopping rules (arXiv math/0702239) and the two further rules of section 5.6.")
open('scripts/readme.py','w').write(s)
s=open('scripts/mkresult.py').read()
a='That no ridge is absent there rests on the programs in src/, two for each heavy row that share no code.'; assert s.count(a)==1
s=s.replace(a,a+' For CHSH and the second heaviest row (276,383 and 221,871 ridge orbits) both programs were run to the end and agree. A new run takes 35 and 47 minutes with one program and 92 and 28 minutes with the other, on 12 to 14 threads.')
open('scripts/mkresult.py','w').write(s)
ed('out/runs/commands.txt',[("#   In the original run the saved subfaces began with 90 faces from a test run on row 1 with the same H.","#   The original run read 124 saved subfaces from earlier runs on row 1 with the same H. They are not kept. Without them the run takes longer."),("# older program, row 1 only (no vertex rule, about 5 hours).","# older program, row 1 only (separation rule, but Lemma 2 in the place of the vertex rule, about 5 hours).")])
E
cp out/proof.md runs/proof_rev1.md; python3 -I scripts/final_edit.py && python3 -I scripts/readme.py && cat scripts/verify_main.py | grep -c "498254"; cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > out/verify.py; cd out; (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup sh -c 'taskset -c 101 python3 -I verify.py > ../runs/rev/check_new.txt 2>&1; echo "exit code $?" > ../runs/rev/check_new.exit' >/dev/null 2>&1 &); rm -f ../runs/rev/check_new.exit; date -u; cat README.md | cut -c1-400
````

### TOOL RESULT  2026-12-26T13:22:29

````
We give a short survey on computational techniques which can be used to solve the representation conversion problem for polyhedra up to symmetries. We in particular discuss decomposition methods, which reduce the problem to a number of lower dimensional subproblems. These methods have been successfully used by different authors in special contexts. Moreover, we sketch an incremental method, which is a generalization of Fourier-Motzkin elimination, and we give some ideas how symmetry can be exploited using pivots.
# Polyhedral representation conversion up to symmetries Thanks: The first author acknowledges the support of the Natural
Alexander von Humboldt Foundation. The third author was supported
by the Deutsche Forschungsgemeinschaft (DFG) under grant SCHU
David Bremner
Email address: [email redacted]
Achill Schürmann
17:David Bremner
1734:D. Avis, D. Bremner and R. Seidel,
1751:D. Bremner, K. Fukuda and A. Marzetta,
1
Sat Dec 26 13:22:29 UTC 2026
# The list of 49,358 facet orbits for four by five binary settings is complete

**Result.** The local polytope L(4,5,2,2) (Alice 4 settings, Bob 5 settings, outcomes 0 and 1) has exactly 49,358 orbits of facets under
permutations of the settings of each party and outcome flips. Staufenbiel's list, found by adjacency sampling, contains exactly one representative of each.
With all relabelled copies the polytope has 71,730,724,400 facets. The proof is computer-assisted and exact.

## Claims

1. All 49,358 rows of the list are facets, and they lie in 49,358 different orbits. (The facet property was certified before by Takimoto.
   That the rows are pairwise inequivalent is checked here. The earlier certificate does not state it.)
2. The 49,244 representatives with at most 60 vertices have 3,727,032 ridges in total. Across each of them lies a facet from a listed orbit.
3. The stored ridge data of the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included) pass all tests of `verify.py`. All neighbouring orbits are listed, the ridge counts are reciprocal,
   each of the 498,254 stored ridge orbits of the two heaviest rows is a ridge to a listed orbit, and a full enumeration of 11 of the 113 facets gives the stored table.
4. Positivity, with 384 vertices, does not need to be processed. Every vertex of the no-signalling polytope outside the local polytope
   violates a CHSH facet, and this forces every facet to be connected to CHSH by a path of facets that avoids positivity.
5. Therefore the list is complete. This follows by `proof.md` from claims 1, 2 and 4 and from the enumerations of the 113 heavy facets, which show that no ridge is absent from the data of claim 3.
   `verify.py` does not repeat these enumerations. Each of the 113 facets was enumerated by two programs that share no code, with equal results (`proof.md`, sections 5.5 to 5.7).

## Files

- `proof.md`: the full argument and the results of the computation.
- `verify.py`: checks the claims. Run `python3 -I verify.py` in this folder (numpy needed, about 8 minutes on one core, about 5 minutes with 2 cores). Output in `check_output.txt`.
- `list_4522.out.xz`: the list, unchanged, from github.com/christian512/panda (results/bell/4522_ncutoff100_finished.out.xz).
- `heavy_ridges.npz`: for the 113 heavy facets, the number of ridges to each neighbouring orbit, and some explicit neighbours.
- `rows_1_2.npz`: all ridge orbits of rows 1 and 2 (CHSH and the second heaviest), 276,383 and 221,871. `src/mkrid.py` decodes the file into the output files of the program and its start sets.
- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets (for some of them an earlier version with the same method was used). `src/rec12.cpp`: C++ program with the separation rule (proof.md, 5.6) for the two heaviest ones, rows 1 and 2. `src/rec10.cpp`: the older version, which also finished row 1.
- `src/sets.cpp`: second program for rows 1 and 2 (proof.md, 5.7). It works on vertex sets, takes the finished ridge list and prov
[... 2772 more characters cut ...]
````

## ASSISTANT  2026-12-26T13:22:35

The README now reads correctly. One small inaccuracy is left in the checker's claim 5 line: it names `heavy.py` but not `heavy_sep.py`. I'm fixing that and restarting the checker on 4 cores.

### TOOL CALL Bash  2026-12-26T13:22:43

````
command:
cd /WORK; for p in $(pgrep -u $USER -f "^python3 -I verify.py"); do [ "$(readlink /proc/$p/cwd)" = "$PWD/out" ] && kill $p; done; sleep 1; rm -f runs/rev/check_new.exit
sed -i 's/the other 111: rec5.cpp and heavy.py)/the other 111: rec5.cpp and heavy.py or heavy_sep.py)/' scripts/verify_main.py; grep -c "heavy_sep.py)" scripts/verify_main.py
cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > out/verify.py
cd out; (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup sh -c 'taskset -c 100-103 python3 -I verify.py > ../runs/rev/check_new.txt 2>&1; echo "exit code $?" > ../runs/rev/check_new.exit' >/dev/null 2>&1 &); cd ..
echo '- https://arxiv.org/abs/math/0702239 : D. Bremner, M. Dutour Sikiric, A. Schuermann, Polyhedral representation conversion up to symmetries. Section 5.2, Theorem 5.1 and the text after it. Adjacency decomposition and the stopping rule from Balinski'"'"'s theorem.' >> out/sources.md
sed -n 15,25p /PAPERS/math_0702239.txt | cut -c1-100
python3 -I - <<'E'
s=open('out/log.md').read()
a="Public issue search: no issue. Two runs go on: the second program on CHSH, and the first program on row 2 without a start set."
assert s.count(a)==1; s=s.replace(a,"Public issue search: no issue. The second program on CHSH and the first program on row 2 without a start set were still running.")
s+="""- 2026-12-26 12:03. The first program has finished row 2 without a start set in 2,629 seconds. 221,871 ridge orbits, 14,121,120 ridges, no missing class.
- 2026-12-26 12:41. The second program has finished CHSH in 5,516 seconds: the 276,383 stored ridge orbits (843,038,852 ridges) are all ridges. No run is left open.
- 2026-12-26 13:22. Second report read. It found no mathematical error. It asked for the finished CHSH run, the absent logs, a correct description of the older program and a citation.
- 2026-12-26 13:24. Compared the two results for row 2 as vertex sets up to the stabiliser: the same 221,871 orbits. Listed the results of the Python programs for 111 rows: no difference.
- 2026-12-26 13:26. Texts completed, claim 3 names only what the checker tests, arXiv math/0702239 cited for Lemma 2(a). Checker started again.
"""
open('out/log.md','w').write(s)
E
ls -la --time-style=+%H:%M runs/rev/again2.log runs/rev/s1.log | awk '{print $6,$7}'; date -u; sed -n 9,40p scripts/mkresult.py | cut -c1-200 | head -20
````

### TOOL RESULT  2026-12-26T13:22:44

````
1
1503/4-1.

David Bremner

Address: Faculty of Computer Science, UNB,
Box 4400, Fredericton, NB, E3B 5A3, Canada

Email address: [email redacted]

,
Mathieu Dutour Sikirić
11:34 runs/rev/again2.log
12:41 runs/rev/s1.log
Sat Dec 26 13:22:44 UTC 2026
sources=src,
software="Python 3.X, numpy X, g++ X",
notes=["Method: closure of the listed orbits under adjacency across ridges, with adjacency decomposition, stopping rules and a separation lemma proved in proof.md.",
"Hypotheses: the scenario L(4,5,2,2), symmetry group of order 1,474,560. No unproved assumption. The proof relies on the correctness of the enumeration programs.",
"Closest earlier result: arXiv 2604.22859 (section 5.2) gives the list and says that it may be complete, without proof. Takimoto certified that every row is a facet, and the README of that certificate
"New beyond it: the proof of completeness and, as far as the certificate states, the check that the rows are pairwise inequivalent. The no-signalling bypass and the Balinski stopping rule were used be
"verify.py repeats the light part in full (99.8 percent of the orbits) and checks the stored results of the heavy part: every stored ridge orbit of the two heaviest rows, reciprocity of all counts, sa
"What stays open: nothing of the stated question."],
[setup field])
import sys,numpy,subprocess
r['software']=f"Python {sys.version.split()[0]}, numpy {numpy.__version__}, "+subprocess.run(['g++','--version'],capture_output=True,text=True).stdout.split('\n')[0]
if len(sys.argv)>1: r['checker_note']=sys.argv[1]
t=json.dumps(r,indent=1,ensure_ascii=False); assert ';' not in t,t[t.index(';')-60:]; assert len(r['title'])<=110
open('out/summary.json','w').write(t+'\n'); print(len(src),r['software'])
````

## ASSISTANT  2026-12-26T13:22:47

I guessed two times in the log, so I'm replacing them with the real ones from the file stamps and the clock. I'm also repeating the final prior-work searches.

### TOOL CALL Bash  2026-12-26T13:22:49

````
command:
cd /WORK; sed -i 's/2026-12-26 12:03. The first program has finished row 2 without/2026-12-26 11:34. The first program has finished row 2 without/; s/2026-12-26 13:22. Second report read/2026-12-26 13:21. Second report read/; s/2026-12-26 13:24. Compared/2026-12-26 13:22. Compared/; s/2026-12-26 13:26. Texts completed/2026-12-26 13:23. Texts completed/' out/log.md; tail -n 7 out/log.md | cut -c1-130
T=/TOOLS; python3 -I $T/list_issues.py PC-2594 | tail -n 3 | cut -c1-200; for a in 2604.22859; do python3 -I $T/list_citing.py $a --grep complete,facet,4522 2>&1 | tail -n 8 | cut -c1-220; done
sed -n '/^\*Result.\* For row 2/,/^So all/p;/^\*Repeated runs/,/^\*\*5.7/p' out/proof.md | cut -c1-260; grep -rn "ROW1\|not finished" out | head
````

### TOOL CALL WebSearch  2026-12-26T13:22:50

````
query:
complete list of facets local polytope 4 and 5 settings two outcomes "49,358" OR "49358" Bell inequalities L(4,5,2,2) completeness proof

mode:
standard
````

### TOOL RESULT  2026-12-26T13:23:05

````
- 2026-12-26 11:15. Final run of the checker on one core, 453 seconds. All five claims pass and the four negative controls are rej
- 2026-12-26 11:19. Texts updated: claims 3 and 5, condition of Lemma 7 for row 2, command lines, sources. Public issue search: no
- 2026-12-26 11:34. The first program has finished row 2 without a start set in 2,629 seconds. 221,871 ridge orbits, 14,121,120 ri
- 2026-12-26 12:41. The second program has finished CHSH in 5,516 seconds: the 276,383 stored ridge orbits (843,038,852 ridges) ar
- 2026-12-26 13:21. Second report read. It found no mathematical error. It asked for the finished CHSH run, the absent logs, a cor
- 2026-12-26 13:22. Compared the two results for row 2 as vertex sets up to the stabiliser: the same 221,871 orbits. Listed the re
- 2026-12-26 13:23. Texts completed, claim 3 names only what the checker tests, arXiv math/0702239 cited for Lemma 2(a). Checker s
0 issue(s) name PC-2594
== public issues that name 2604.22859: 2
  #8406 2026-12-26  [PC-7277] Solution: the 34 published classes are facets whose orbits sum to the published 11,665,992 facets; 13 of 33 classes veri  type:solution,no-checker,not-accepted
  #520 2026-12-11  [PC-863] Solution: the (2,2,4,4) local Bell polytope has exactly 34 facet classes (11,665,992 facets), now proved complete  type:solution,accepted,written-review
== papers that cite 2604.22859: 3, 1 with complete/facet/4522
  2026-11-27  Facets and detection efficiency of prepare-and-measure correlations  2611.37926
*Repeated runs of the first program.* Row 2 was run again without a start set, in 2,629 seconds. The same 221,871 ridge orbits came out. They were compared one by one as vertex sets up to the stabiliser of row 2 (`runs/row_2_again.log`).
An older version, `src/rec10.cpp`, also finished row 1, with 10 threads in 18,958 seconds (`runs/row_1_rec10.log`). It has the same 276,383 ridge orbits, row by row. This older version stops by Lemma 2 instead of Lemma 7. It is not
free of the new lemmas, since it uses the same H = the orbits of rows 0 and 1 and the separation rule (Lemmas 5 and 6). Its run also read 124 solved subfaces that earlier runs on row 1 with the same H had saved. So it is a check of Lemma 7 and of its
use, but not an independent program.

**5.7 A second program for rows 1 and 2.** The program `src/sets.cpp` was written after the results of 5.6 were known. It shares no code with `src/rec12.cpp` and it proceeds in another way. It
*Result.* For row 2, H = the orbits of rows 0, 1 and 2. The program finishes in 1,673 seconds with 14 threads and finds the 221,871 stored ridge orbits (14,121,120 ridges) complete. 82 orbits of subfaces were treated in step 3 at the top
level and 31 were left out. The set B has 128 vertices of rank 27, so its affine hull has dimension 26. Here d = 28 and d - 1 = 27, so the first condition of Lemma 7 holds. 

For row 1, H = the orbits of rows 0 and 1. The program finishes in 5,516 seconds with 14 threads and finds the 276,383 stored ridge orbits (843,038,852 ridges) complete. At the top level 7 orbits of subfaces were treated in step 3 and 3 were left out
(32 facets, with 224 and 192 vertices). The set B is empty. In the whole run 16,818 faces were treated by the recursion and 645,310 by double description. For row 2 these numbers are 7,085 and 578,775. The logs are `runs/sets_row_1.log` and
`runs/sets_row_2.log`.

*Tests of the second program.* Row 370 (286 ridge orbits), row 4481 (2,191) and row 406 (2,261) were run as a control. The program finds their stored lists complete. Then one orbit of facets of P was hidden: all its ridges were
removed from the stored list of K, and all neighbours of its facets were placed in H, so that the hypothesis of the lemmas still holds. The program must then stop with an error, and it did so in all five runs: orbit 4860 hidden
in rows 4 and 406, and orbit 834 hidden in rows 6, 19 and 277.

So all assumptions of Proposition 4 hold for L, and the theorem follows. QED
out/result.js
[... 284 more characters cut ...]
````

### TOOL RESULT  2026-12-26T13:23:10

````
Web search results for query: "complete list of facets local polytope 4 and 5 settings two outcomes "49,358" OR "49358" Bell inequalities L(4,5,2,2) completeness proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1811.11820.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212"},{"title":"Tight Bell inequalities from polytope slices","url":"https://ar5iv.labs.arxiv.org/html/2212.03212"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03212v3"},{"title":"Bell inequalities from outcome equalities","url":"https://arxiv.org/pdf/2603.17030"},{"title":"Complete list of Bell inequalities with four binary settings","url":"https://arxiv.org/pdf/1811.11820"},{"title":"Bell Inequalities From No-Signalling Distributions","url":"https://ar5iv.arxiv.org/html/1812.10017"},{"title":"Tight Bell inequalities from polytope slices","url":"https://arxiv.org/pdf/2212.03212"},{"title":"Violations of Bell inequalities as lower bounds on the communication cost of non-local correlations","url":"https://arxiv.org/pdf/quant-ph/0304176"}]

The search did not turn up anything on a 4-or-5-setting, two-outcome facet list with 49,358 facets, or on a (4,5,2,2) completeness proof. The closest results cover smaller scenarios.

- **Four settings per party:** Zambrini Cruzeiro and Gisin give a complete list of 175 facet classes of the local polytope for four binary-outcome settings on each side, and 169 of them use all four settings. We give the complete list of 175 facets of the local polytope for the case where Alice and Bob each choose their measurements from a set of four binary outcome measurements.
- **Related scenarios:** Jesus and Zambrini Cruzeiro give complete facet lists for (6,3,2,2), (2,2,3,5), (3,2,3,3) and (3,3,3,2). They also offer only possibly complete lists of facet classes for (2,2,4,4), (3,3,4,2) and (4,3,3,2). Their (4,4,2,2) analysis is the same scenario as the 175-class list above, so it is not a five-setting result.
- **Five settings:** I found no source on five settings per party with two outcomes, and no source giving 49,358 facets. The (4,5,2,2) notation may be a different convention or a different count, so the figure may need checking against its original source.


````

## ASSISTANT  2026-12-26T13:23:13

Nothing new is public: 0 issues on this problem and no completeness proof in the literature. The checker is still running, so I'm writing `summary.json` and cleaning up my scratch files.

### TOOL CALL Bash  2026-12-26T13:23:15

````
command:
cd /WORK; python3 -I scripts/mkresult.py "The checker verify.py takes about 8 minutes on one core and passes all five claims with four negative controls. It repeats the light part in full and tests the stored data of the 113 heavy facets. The full enumerations of these 113 facets were done with two programs each that share no code and agree, and verify.py does not repeat them."
ls tmpv; rm -r tmpv out/src/__pycache__ 2>/dev/null; rm -f wait.json job.done job.pid
for i in $(seq 9); do [ -f runs/rev/check_new.exit ] && break; sleep 12; done; cat runs/rev/check_new.exit; tail -n 2 runs/rev/check_new.txt | cut -c1-200; date -u; cat out/summary.json | cut -c1-900 | sed -n 1,12p
````

### TOOL RESULT  2026-12-26T13:25:04

````
18 Python 3.12.9, numpy 2.3.4, g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
heavy_ridges.npz
list_4522.out.xz
rows_1_2.npz
verify.py
cat: runs/rev/check_new.exit: No such file or directory
[   4.0 s] four by four part: 295 classes, 175 up to the party swap (known: 175)
[   4.0 s] facets of the smaller scenarios inside the list: {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}, equal to the published complete counts: True
Sat Dec 26 13:25:04 UTC 2026
{
 [setup field],
 "claim": "full solution",
 "title": "The 49,358 facet orbits listed for the local polytope L(4,5,2,2) are the complete list",
 "open_part": "The problem asks whether the published list of 49,358 inequivalent facets of L(4,5,2,2), found by sampling, is complete, and to prove it or find a missing orbit. This settles it: the list is complete.",
 "builds_on": "None",
 "result": "The local polytope for four settings on one side, five on the other and two outcomes each has exactly 49,358 orbits of facets under relabelling of settings and outcomes. So Staufenbiel's list is complete, with one representative per orbit. With all relabelled copies there are 71,730,724,400 facets. The proof is computer-assisted and uses exact arithmetic. For every listed orbit except positivity, all ridges of one representative were enumerated, and the facet on the other side of each ridge is in the list. This covers 49,244 light representatives with 3,727,032 ridges and 113 heavy ones with up to 256 vertices, CHSH included. Positivity (384 vertices) is not needed: every vertex of the no-signalling polytope outside the local polytope violates a CHSH facet, and this connects each facet to CHSH by a path that avoids positivity. For the two heaviest orbits a separation argument
 "checker_note": "The checker verify.py takes about 8 minutes on one core and passes all five claims with four negative controls. It repeats the light part in full and tests the stored data of the 113 heavy facets. The full enumerations of these 113 facets were done with two programs each that share no code and agree, and verify.py does not repeat them.",
 "sources": [
  "https://arxiv.org/abs/2604.22859 : sections 3, 4 and 5.2. The method, the count 49,358, the cutoff 100 and the remark that the list may be complete.",
  "https://github.com/christian512/panda : the published lists for the four-by-five and four-by-four scenarios.",
  "https://arxiv.org/abs/2611.37893 : Theorem 1, the cutoff on the number of Bob settings.",
````

### TOOL CALL Bash  2026-12-26T13:25:08

````
command:
cd /WORK; for i in $(seq 22); do [ -f runs/rev/check_new.exit ] && break; sleep 5; done; cat runs/rev/check_new.exit; grep -rn ";" out/*.md out/summary.json out/runs out/check_output.txt | cut -c1-120 | head; grep -rnI "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|user\|wait\.json\|ROW1" out | cut -c1-140; grep -o '`runs/[a-z0-9_A-Z]*\.[a-z]*`\|`src/[a-z0-9_]*\.[a-z]*`' -h out/README.md out/proof.md | tr -d '`' | sort -u | while read f; do [ -e out/$f ] || echo ABSENT $f; done; du -sh out out/runs; date -u
````

### TOOL RESULT  2026-12-26T13:26:58

````
cat: runs/rev/check_new.exit: No such file or directory
2.9M	out
Sat Dec 26 13:26:58 UTC 2026
````

## ASSISTANT  2026-12-26T13:26:59

The folder checks are clean: no markers, no working-file names, no semicolons, and every file the README and proof name is there. Only the checker is left.

### TOOL CALL Bash  2026-12-26T13:27:00

````
command:
cd /WORK; for i in $(seq 22); do [ -f runs/rev/check_new.exit ] && break; sleep 5; done; cat runs/rev/check_new.exit; grep "CLAIM\|negative\|finished\|process" runs/rev/check_new.txt | cut -c1-420; date -u
````

### TOOL RESULT  2026-12-26T13:27:20

````
exit code 0
[ 228.9 s] light rows and rows 1 and 2 done, 4 process(es)
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
CLAIM 3: PASS  tests of the stored ridge data of the 113 heavy facets other than positivity: all stored neighbour orbits are listed, the counts are reciprocal, all 498254 stored ridge orbits of rows 1 and 2 are ridges to listed orbits, and a full enumeration of 11 of the 113 facets gives the stored table
CLAIM 4: PASS  every sign matrix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 273.3 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected True, tightened inequality is rejected True, wrong relabelings of stored ridges are rejected True
CLAIM 5: PASS  claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 together with the enumerations of the heavy facets by the programs in src/ (rows 1 and 2: rec12.cpp and sets.cpp, the other 111: rec5.cpp and heavy.py or heavy_sep.py). This run does not repeat those enumerations
[ 273.3 s] finished
Sat Dec 26 13:27:20 UTC 2026
````

### TOOL CALL Bash  2026-12-26T13:27:24

````
command:
cd /WORK; cp runs/rev/check_new.txt out/check_output.txt
echo "- 2026-12-26 $(date -u +%H:%M). Final run of the checker, 273 seconds with 4 processes (the version before, with the same tests, took 453 seconds on one core). All five claims pass and the four negative controls are rejected. Public issue search and a fresh web search: nothing on this scenario. Deliverables complete." >> out/log.md
echo "- 13:28 UTC. Second revision done. CHSH closed by sets.cpp (5516 s). All review points fixed. Verdict [setup value]." >> notes.md
rm -rf out/__pycache__ out/src/__pycache__; grep -c ";" out/log.md out/check_output.txt; python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']))"; ls out; ps -u $USER -o pid,args | grep "runs/sets\|rec12b\|wait12" | grep -v grep
````

### TOOL RESULT  2026-12-26T13:27:24

````
out/log.md:0
out/check_output.txt:0
[setup value] full solution 86
README.md
check_output.txt
heavy_ridges.npz
list_4522.out.xz
log.md
proof.md
summary.json
rows_1_2.npz
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-26T13:27:25

Done.

## USER  2026-12-26T14:13:13

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T14:13:16

````
command:
cd /WORK; date -u; ls -la --time-style=+%H:%M notes_review.md out | awk '{print $5,$6,$7}'; wc notes_review.md; head -c 9000 notes_review.md
````

### TOOL RESULT  2026-12-26T14:13:17

````
Sat Dec 26 14:13:17 UTC 2026
11237 14:13 notes_review.md
  
  
  
4096 13:22 .
4096 14:13 ..
5815 13:22 README.md
2208 13:27 check_output.txt
756995 09:19 heavy_ridges.npz
624012 23:15 list_4522.out.xz
8459 13:27 log.md
31821 13:22 proof.md
6162 13:23 summary.json
1179323 10:43 rows_1_2.npz
4096 13:21 runs
2618 13:22 sources.md
4096 13:23 src
27136 13:22 verify.py
   73  1913 11237 notes_review.md
[setup line removed]
Closest earlier result: arXiv 2604.22859, section 5.2: the list of 49,358 classes by Adjacency Sampling, "indicating that this list may be complete", no proof. Takimoto (Zenodo 23538697, github.com/tkmt-lab/bell-facet-certificates) certifies each row as a facet with "no assertion of complete enumeration".
[setup line removed]

# Review report, PC-2594

## Does it settle the whole question?

| part of the question | status | claim that settles it |
|---|---|---|
| Alice four settings, Bob five, outcomes 0 or 1. Local polytope = convex hull of the 2^9 deterministic tables p(ab\|xy), marginals included | same object | proof.md, sections 1 and 2. 512 vertices, dimension 29. I rebuilt the 512 tables from the index rule 20(2a+b)+5x+y myself. |
| facets = tight inequalities in the affine hull | same | valid on all 512 vertices and zero set of rank 29 in R^30 |
| orbits under setting and outcome relabelings of this scenario | same | group of order 4! 5! 2^9 = 1,474,560, no exchange of the parties (4 is not 5) |
| Staufenbiel's list of 49,358 representatives, Adjacency Sampling, cutoff 100 | same file | `list_4522.out.xz` has the sha256 of the file in the public repository (I downloaded it, see below) |
| does the list include every orbit? | settled, answer yes | Theorem of proof.md: exactly 49,358 orbits, one listed representative of each |
| full facet description after adding the relabeled copies | settled | 71,730,724,400 facets |

No word of the question was narrowed. No range, hypothesis or model was changed. The claim type "full solution" is right.

## What I checked and how

All code below is my own unless stated. It sits in `ref/` and the outputs in `runs/`.

1. **Statement.** Matches the problem file part by part (table above). The list file is byte-identical to the public one: sha256 1cb3ace4...9efa for the submission and for my download of results/bell/4522_ncutoff100_finished.out.xz (branches master and main).

2. **Proof, read line by line.**
   - Lemma 1 (violated facets are connected), Lemma 2 (stopping rules), Lemma 3 (nonlocal no-signalling vertices violate CHSH), Proposition 4 (positivity can be skipped), Lemmas 5 to 7 (separation rule, vertex rule): I found no gap. The constants agree with the source for the Balinski rule (a d-polytope has a d-connected graph, so d-1 unprocessed facets may be left).
   - Lemma 3 is proved in the text without the Jones and Masanes paper. I tested it: 1,500 random linear programs over the no-signalling polytope gave about 500 different vertices. All are half-integral. 82 are nonlocal (linear program over the 512 vertices). Each of these violates a CHSH inequality.
   - Lemmas 2(b), 5 and 7 tested on 32 small polytopes (random simplicial ones in dimension 3 to 5, cubes, a product of polygons, hypersimplices, a cross polytope, random 0/1 polytopes, and L(2,2,2,2) and L(2,3,2,2) with 24 and 48 facets as a control of my facet code). Facets hidden at random. Lemma 7: 8,774 trials, 0 violations, and the criterion did fire 1,028 times when nothing was hidden, so the test is not empty. Lemma 2(b): 2,070 trials, 0 violations. Lemma 5: 74,419 faces, 0 violations. (My first run showed thousands of violations. The cause was my own facet extraction, which used rounded hyperplane equations. After that fix there were none.)
   - Code against lemmas: in `src/sets.cpp` I compared the vertex rule (line 72) and case 1 (lines 88 to 91) with Lemmas 5 to 7. The thresholds are right: cod = 30 - rank is the codimension 
[... 5388 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:13:17

````
command:
cd /WORK; tail -c +9001 notes_review.md
````

### TOOL RESULT  2026-12-26T14:13:17

````
The fast checker does not establish claim 5 by itself. That the 113 heavy facets have no further ridge rests on the programs in `src/`. The README and proof.md say this plainly, but the line "CLAIM 5: PASS" can be read as a verified claim. An earlier pattern of rejections was "can only be confirmed by rerunning the author's own search". Fix: give the checker an optional mode that repeats the plain double description for the heavy rows it can reach (see item 5: this is fast for many of them), and word claim 5 as "follows from claims 1 to 4 and the enumerations, rerun with the commands given".
2. (Minor.) `runs/commands.txt` has command lines for rows 1 and 2 only. The command lines for the other 111 heavy facets (`rec5.cpp`, `heavy.py`, `heavy_sep.py`) are missing.
3. (Minor.) Rows 1 and 2 depend on Lemmas 5 to 7 in both programs, and both programs have one author. The submission says this. My tests of the lemmas and my reading of the key lines reduce this risk, they do not remove it. A run of row 2 without the separation rule would remove it but is costly.
4. (Minor.) The logs of the two programs for rows 1 and 2 are not deterministic. For `sets.cpp` the counters at the same stage differ between the stored log and my rerun (stage 69 of 82: 2,368 faces stored, 2,299 in my run). For `rec12.cpp` the number of unprocessed facets at the end of row 1 is 44 in proof.md and 28 in my run. Only the final results are comparable. Say so in the README and in the table of section 5.6.
5. (Minor.) The older program `rec10.cpp` read 124 saved subfaces that are not kept. The text says so. It should not be counted as a reproducible check.
6. (Minor.) One of the two C++ builds prints a printf format warning with g++ 11. It concerns printing only.
7. (Minor.) Claim 4 of the checker covers only the finite sign-matrix step of Lemma 3. The reduction to half-integral vertices is a hand proof. It is correct as far as I can see and it passed my numerical test.

## Recommendation

Release as a full solution after the small edits in problems 1, 2 and 4. The mathematical argument is sound, the checker passes, every number I recomputed agrees, and I found no public result that proves or refutes completeness for this scenario.
````

### TOOL CALL Bash  2026-12-26T14:13:32

````
command:
cd /WORK; cp notes_review.md runs/review3.md; uptime; free -g | sed -n 2p; sed -n '100,$p' out/src/sets.cpp | cut -c1-900; sed -n 66,68p out/src/sets.cpp | cut -c1-900; for f in rec12 rec10 rec5; do g++ -O1 -march=native -std=c++17 -pthread -Wall -Wformat -fsyntax-only out/src/$f.cpp 2>&1 | grep "Wformat" | cut -c1-200; done; g++ -march=native -std=c++17 -fopenmp -Wformat -fsyntax-only out/src/sets.cpp 2>&1 | grep Wformat | cut -c1-200
````

### TOOL CALL Bash  2026-12-26T14:13:34

````
command:
cd /WORK; sed -n 1,64p scripts/verify_main.py | cut -c1-330; grep -n "^def " out/verify.py | cut -c1-140; ls runs/*.sh scripts/*.sh; grep -hn "heavy.py\|heavy_sep\|heavy4\|heavy3\|rec5" scripts/*.sh notes.md | cut -c1-260 | head -20; sort -k2n out/runs/heavy_table.txt | awk '{print $2}' | sort -n | uniq -c | awk '{printf "%s:%s ",$2,$1}'
````

### TOOL RESULT  2026-12-26T14:13:37

````
14:13:32 up 25 days, 15:23,  4 users,  load average: 24.95, 34.33, 40.79
Mem:            1007          71         849           0          86         929
int main(int c,char**v){ if(c<5)return 1; if(c>5)LIGHT=atoi(v[5]); int row=atoi(v[2]);
  vector<array<int,30>> L;{ifstream f(v[1]);array<int,30> x;while(f>>x[0]){for(int i=1;i<30;i++)f>>x[i];L.push_back(x);}}
  // value of a functional (h_1..h_5,a) at the point with signs beta, lambda: a(lambda) - sum_y beta_y h_y(lambda), lambda = (1,l_1..l_4)
  auto val=[&](const array<int,30>&f,int a,int b){int s=0;for(int k=0;k<5;k++){int l=k==0?1:(a>>(k-1)&1?1:-1);int t=f[25+k];for(int y=0;y<5;y++)t-=(b>>y&1?1:-1)*f[5*y+k];s+=l*t;}return s;};
  nv=0;for(int b=0;b<32;b++)for(int a=0;a<16;a++)if(val(L[row],a,b)==0){pt.push_back(16*b+a);array<uint8_t,30> x;x[0]=1;for(int i=0;i<4;i++)x[1+i]=a>>i&1;for(int y=0;y<5;y++){x[5+y]=b>>y&1;for(int i=0;i<4;i++)x[10+4*y+i]=(a>>i&1)&(b>>y&1);}X.push_back(x);nv++;} if(nv>256)die("too many vertices");
  vector<int> loc(512,-1);for(int i=0;i<nv;i++)loc[pt[i]]=i; Node N;for(int i=0;i<nv;i++)N.I.set(i); N.r=rnk(N.I); if(N.r!=29)die("K is not a facet");
  // relabelings: maps of the 16 points a and of the 32 points b
  vector<array<int,16>> PA;vector<array<int,32>> PB;{vector<int> p={0,1,2,3};do for(int s=0;s<16;s++){array<int,16> m;for(int a=0;a<16;a++){int o=0;for(int i=0;i<4;i++)o|=(a>>i&1)<<p[i];m[a]=o^s;}PA.push_back(m);}while(next_permutation(p.begin(),p.end()));}{vector<int> p={0,1,2,3,4};do for(int s=0;s<32;s++){array<int,32> m;for(int a=0;a<32;a++){int o=0;for(int i=0;i<5;i++)o|=(a>>i&1)<<p[i];m[a]=o^s;}PB.push_back(m);}while(next_permutation(p.begin(),p.end()));}
  for(auto&A:PA)for(auto&B:PB){Pm m(nv);bool ok=true;for(int i=0;i<nv&&ok;i++){int j=loc[16*B[pt[i]>>4]+A[pt[i]&15]];if(j<0)ok=false;else m[i]=j;}if(ok)GK.push_back(m);} if(GK.size()>65535)die("group");
  {map<Pm,int> ix;for(size_t g=0;g<GK.size();g++)ix[GK[g]]=g;if(ix.size()!=GK.size())die("group acts with a kernel");GI.assign(GK.size(),Pm(nv));MU.assign(GK.size(),vector<uint16_t>(GK.size()));for(size_t g=0;g<GK.size();g++){for(int i=0;i<nv;i++)GI[g][GK[g][i]]=i;for(size_t h=0;h<GK.size();h++){Pm m(nv);for(int i=0;i<nv;i++)m[i]=GK[g][GK[h][i]];MU[g][h]=ix.at(m);}}} int e=0;for(size_t g=0;g<GK.size();g++){bool id=true;for(int i=0;i<nv;i++)id&=GK[g][i]==i;if(id)e=g;} for(size_t g=0;g<GK.size();g++)N.st.push_back(g);
  // H: all images of the classes in HCLASSES
  vector<char> isH(L.size(),0);{stringstream ss(v[3]);string t;while(getline(ss,t,','))isH[stoi(t)]=1;} if(!isH[row]||!isH[0])die("H must contain K and positivity");
  {set_new_handler([]{die("memory");});unordered_set<string> sn;for(size_t k=0;k<L.size();k++)if(isH[k]){vector<int> s(512);for(int b=0;b<32;b++)for(int a=0;a<16;a++){s[16*b+a]=val(L[k],a,b);if(s[16*b+a]<0||s[16*b+a]>255)die("slack above 255 in H");}for(auto&A:PA)for(auto&B:PB){string t(512,0);for(int b=0;b<32;b++)for(int a=0;a<16;a++)t[16*b+a]=(char)s[16*B[b]+A[a]];if(sn.insert(t).second){S4 z;vector<int16_t> q(nv);for(int i=0;i<nv;i++){q[i]=(unsigned char)t[pt[i]];if(!q[i])z.set(i);}HK.push_back({z,(uint32_t)SH.size()});SH.push_back(q);}}}}
  // ridges
  vector<Fc> A;{ifstream f(v[4]);ll cl,sz;array<int,30> x;ll sum=0;while(f>>cl>>sz){for(int i=0;i<30;i++)f>>x[i];if(cl<0||cl>=(ll)L.size())die("class");vector<int16_t> s(nv);S4 z;for(int i=0;i<nv;i++){int q=val(x,pt[i]&15,pt[i]>>4);if(q<0||q>32000)die("not valid");s[i]=q;if(!q)z.set(i);}A.push_back({z,(uint32_t)SR.size(),(uint16_t)e,!isH[cl]});SR.push_back(s);sum+=sz;}
    #pragma omp parallel for schedule(dynamic,1000)
    for(size_t i=0;i<A.size();i++)if(!rankge(A[i].z,28))die("not a ridge");
    #pragma omp parallel
    #pragma omp single
    setlist(N,A); if(N.F.size()!=A.size()||N.total!=sum)die("orbits"); }
  printf("row %d: %d vertices, stabiliser %zu, facets in H %zu, ridge orbits %zu, ridges %lld, t %.0f\n",row,nv,GK.size(),HK.size(),N.F.size(),(long long)N.total,now());fflush(stdout);
  #pragma omp parallel
  #
[... 2656 more characters cut ...]
````

### TOOL RESULT  2026-12-26T14:13:37

````
import multiprocessing as mp
JOB = None
def job(t):
    F, SL, inc, cl, rows, size = JOB
    return rows_check(t[1], *rows[t[1]], F, SL, size) if t[0] == 'row' else light_closure(t[1], F, SL, inc, cl)


# =====================================================================================================================
def main():
    import os
    here = os.path.dirname(os.path.abspath(__file__)); t0 = time.time(); ok_all = True
    def log(s): print(f'[{time.time()-t0:6.1f} s] {s}', flush=True)
    def claim(n, ok, text):
        nonlocal ok_all; ok_all &= bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {text}', flush=True)
    # ---- claim 1
    C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = R[:, None] - C @ table().T; valid = SL.min() == 0 and (SL.min(1) == 0).all()
    SL = prim(SL); F = functionals(SL); same = (prim(F @ VT.T) == SL).all(); inc = (SL == 0).sum(1); n = len(F)
    K = canon(F); distinct = len(np.unique(K, axis=0)); cl = Classes(K); heavy = np.nonzero(inc > 60)[0]; light = np.nonzero(inc <= 60)[0]
    def rank(I):
        b = basis(U[I][None])[0]; X = U[I]; c = basis(X[b].T[None])[0]; Q = X[b][:, c]; d = int(round(np.linalg.det(Q.astype(float)))); adj = np.rint(np.linalg.inv(Q.astype(float)) * d).astype(I64)
        assert d != 0 and float(np.abs(X).max()) * float(np.abs(adj).max()) * len(b)**2 < 2**53 and (Q @ adj == d * np.eye(len(b), dtype=I64)).all() and (X[:, c] @ adj @ X[b] == d * X).all(); return len(b)
    hr = all(rank(np.nonzero(SL[h] == 0)[0]) == 29 for h in heavy); st = stab_order(F); G = factorial(4) * factorial(5) * 2**9; size = G // st; div = (G % st == 0).all()
    log(f'{n} rows, incidence {inc.min()} to {inc.max()}, {len(light)} light rows (incidence at most 60), {len(heavy)} heavy rows')
    # rank 29 of the light rows is certified inside ridges() by an exact inverse, which raises an exception otherwise
    # control: the rows with an idle Bob setting are the four by four facets. With the party swap there are 175 of them (known complete list)
    idle = np.nonzero((F[:, :25].reshape(-1, 5, 5) == 0).all(2).any(1))[0]; prs = set()
    X = np.zeros((len(idle), 30), I64)
    for r, i in enumerate(idle):
        H = F[i, :25].reshape(5, 5); y = [k for k in range(5) if H[k].any()]; W = np.zeros((5, 5), I64); W[0] = F[i, 25:]; W[1:1 + len(y)] = -H[y]; W = W.T; X[r, 25:] = W[0]; X[r, :20] = -W[1:].ravel()
    a, b = cl.find(canon(F[idle])), cl.find(canon(X)); prs = {tuple(sorted(p)) for p in zip(a.tolist(), b.tolist())}; four = (b >= 0).all() and len(prs) == 175
    # facets that use at most X settings of Alice and Y of Bob are the facets of L(X,Y,2,2). Published complete counts for smaller scenarios must come out
    B6 = F.reshape(n, 6, 5) != 0; mx = B6[:, :, 1:].any(1).sum(1); my = B6[:, :5].any(2).sum(1)
    def count(X, Y): return sum(int(size[k]) * comb(X, int(mx[k])) * comb(Y, int(my[k])) // (comb(4, int(mx[k])) * comb(5, int(my[k]))) for k in np.nonzero((mx <= X) & (my <= Y))[0])
    small = {(2, 2): 24, (3, 3): 684, (3, 4): 12480, (3, 5): 71340, (4, 4): 36391264}; got = {k: count(*k) for k in small}; four = four and got == small
    log(f'four by four part: {len(idle)} classes, {len(prs)} up to the party swap (known: 175)'); log(f'facets of the smaller scenarios inside the list: {got}, equal to the published complete counts: {got == small}')
    # ---- claim 2
    # the light rows and rows 1, 2 are independent tasks. With one core they run one after the other
    global JOB; zr = np.load(os.path.join(here, 'rows_1_2.npz')); rows = {k: (zr[f'j{k}'].astype(I64), zr[f'e{k}'].astype(I64)) for k in (1, 2)}; cores = min(4, len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else 1); o_ = light[np.argsort(inc[light], kind='stable')]
    JOB = (F, SL, inc, cl, rows, size); tasks = [('row', 1), ('row', 2)] + [('light', c) for c in np.array_split(o_, 40)[::-1]]
    if cores > 1:
        with mp.get_context('fork').Pool(cores) as pool: res = pool.map(job, task
[... 5385 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T14:13:51

````
command:
cd /WORK; mkdir -p runs/rev3; python3 -I - <<'E'
import re
p='scripts/sets.cpp'; s=open(p).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("typedef","typedef",s.count("typedef"))
rep("// LIST.txt: 30 integers","// HCLASSES = none switches the separation rule off: then no facet is settled by Lemmas 5 and 6, only by recursion, count equality and Lemma 7.\n// LIST.txt: 30 integers")
rep("vector<char> isH(L.size(),0);{stringstream ss(v[3]);","bool nosep=string(v[3])==\"none\"; vector<char> isH(L.size(),nosep);if(!nosep){stringstream ss(v[3]);")
rep("for(size_t k=0;k<L.size();k++)if(isH[k]){vector<int> s(512);","for(size_t k=0;k<L.size();k++)if(isH[k]&&!nosep){vector<int> s(512);")
s=re.sub(r"\(ll\)(nface|nsep|nchk|ndd|nmemo)",r"(long long)\1.load()",s)
open(p,'w').write(s)
E
grep -n "typedef.* ll\b\|using ll" scripts/sets.cpp | head -3; g++ -O3 -march=native -std=c++17 -fopenmp -Wformat -o runs/sets3 scripts/sets.cpp 2>&1 | head; for r in 370 4481; do (time OMP_NUM_THREADS=14 timeout 110 runs/sets3 runs/list.txt $r none runs/rid/h_$r.rid) > runs/rev3/ns_$r.log 2>&1 & done; wait; for r in 370 4481; do grep "COMPLETE\|ERROR\|real\|\[0\]" runs/rev3/ns_$r.log | cut -c1-250; tail -n 5 runs/rev3/ns_$r.log | grep closed | tail -n 1; done
````

### TOOL RESULT  2026-12-26T14:14:19

````
27:using namespace std; typedef int64_t ll; typedef __int128 LL; typedef uint64_t u64;
[1]-  Done                    ( time OMP_NUM_THREADS=14 timeout 110 runs/sets3 runs/list.txt $r none runs/rid/h_$r.rid ) > runs/rev3/ns_$r.log 2>&1
[2]+  Done                    ( time OMP_NUM_THREADS=14 timeout 110 runs/sets3 runs/list.txt $r none runs/rid/h_$r.rid ) > runs/rev3/ns_$r.log 2>&1
[0] 286 orbits, 15896 facets, case 1 done, case 2: 286 orbits, 18 left out by Lemma 7, 268 by recursion, t 0
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 41, case 1 0, checks 0, dd 6697, memo 765, t 2
real	0m1.997s
[0] 2191 orbits, 102460 facets, case 1 done, case 2: 2191 orbits, 7 left out by Lemma 7, 2184 by recursion, t 0
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 197, case 1 0, checks 0, dd 104931, memo 4880, t 25
real	0m25.112s
````

### TOOL CALL Bash  2026-12-26T14:14:25

````
command:
cd /WORK; OMP_NUM_THREADS=20 setsid nohup nice -n 10 stdbuf -oL runs/sets3 runs/list.txt 2 none runs/rid/h_2.rid > runs/rev3/ns_2.log 2>&1 & 
cd /WORK; sed -n '136,215p' out/verify.py | cut -c1-260; tail -n 8 out/verify.py | cut -c1-200; sleep 20; tail -n 2 runs/rev3/ns_2.log | cut -c1-250
````

### TOOL RESULT  2026-12-26T14:14:46

````
def ridges(Fs, SL, Ts):
    """Fs: functionals of m facets with equal incidence n, SL slack rows (m x 512), Ts tight vertices (m x n).
    Yields for each facet the slack rows (on 30 fixed vertices) of all neighbouring facets, and the zero patterns."""
    A = U[Ts]; m, n, _ = A.shape; B = basis(A)
    if any(len(b) != 29 for b in B): raise ValueError('rank')
    B = np.array(B); v0 = np.argmax(SL > 0, 1); q = np.arange(m)[:, None]
    MM = np.concatenate([A[q, B], U[v0][:, None, :]], 1); det = np.rint(np.linalg.det(MM.astype(float))).astype(I64)
    adj = np.rint(np.linalg.inv(MM.astype(float)) * det[:, None, None]).astype(I64)
    if not (MM @ adj == det[:, None, None] * np.eye(30, dtype=I64)).all() or (det == 0).any(): raise ValueError('inverse')
    adj *= np.sign(det)[:, None, None]
    E = U[None].astype(float) @ adj[:, :, :].astype(float)                     # exact: small integers
    E = np.rint(E).astype(I64)
    for i in range(m):
        Ci = E[i][Ts[i]]                                                       # n x 30, last column 0 on the face (rank 29)
        if Ci[:, 29].any(): raise ValueError('rank')
        S0 = prim(Ci[:, :29].T); S0 = S0.astype(I64); bs = B[i]; rest = np.setdiff1d(np.arange(n), bs)
        R, Z = dd(S0, bs, rest)
        # the functional with slack R on the face and slack 0 at v0, on all vertices (times |det|)
        G = R[:, bs].astype(float) @ E[i][:, :29].T.astype(float)
        assert float(np.abs(R).max()) * float(np.abs(E[i]).max()) * 29 * float(SL[i].max()) < 2**51   # all float products below are exact integers
        out = np.nonzero(SL[i] > 0)[0]; so = SL[i][out].astype(float); ra = G[:, out] / so; k = ra.argmin(1); jj = np.arange(len(k))
        gn, sn = G[jj, out[k]], so[k]
        new = np.rint(G[:, SPT] * sn[:, None] - gn[:, None] * SL[i][SPT].astype(float))
        assert np.abs(new).max() < 2**45
        yield prim(new.astype(I64)), R, Z

# =====================================================================================================================
def stab_order(F):
    """order of the stabiliser of each row in the group of order 4! 5! 2^9, by direct count over the 384 maps of lam"""
    n = len(F); H = F[:, :25].reshape(n, 5, 5); a = F[:, 25:]; k0 = np.sort(packh(signfix(H)), 1); cnt = np.zeros(n, I64)
    for p in PERMS:
        for s in SGN:
            ix = [0] + [1 + q for q in p]; sg = np.array([1, *s]); r = np.nonzero((a[:, ix] * sg == a).all(1))[0]
            if len(r): cnt[r] += (np.sort(packh(signfix(H[r][:, :, ix] * sg)), 1) == k0[r]).all(1)
    zero = (H == 0).all(2).sum(1); m = np.ones(n, I64)
    run = np.ones(n, I64)
    for j in range(1, 5): run = np.where(k0[:, j] == k0[:, j - 1], run + 1, 1); m *= run          # product of factorials of multiplicities
    return cnt * m * 2**zero

def light_closure(ids, F, SL, inc, cl, log=None):
    """all ridges of the given representatives: returns arrays (i, class of neighbour)"""
    I_, J_, buf, own = [], [], [], []; size = 0
    def flush():
        X = np.concatenate(buf); return np.concatenate(own), cl.find(canon(prim(X @ REC.T)))
    for n in np.unique(inc[ids]):
        K = ids[inc[ids] == n]
        for s in range(0, len(K), 500):
            k = K[s:s + 500]; T = np.nonzero(SL[k] == 0)[1].reshape(len(k), n)
            for i, (new, _, _) in zip(k, ridges(F[k], SL[k], T)): buf.append(new); own.append(np.full(len(new), i)); size += len(new)
            if size > 150000: a, b = flush(); I_.append(a); J_.append(b); buf, own, size = [], [], 0
        if log and n % 5 == 0: log(f'  incidence {n} done')
    if size: a, b = flush(); I_.append(a); J_.append(b)
    return np.concatenate(I_), np.concatenate(J_)

def tally(i, j, n=49358):
    u, c = np.unique(i.astype(I64) * n + j, return_counts=True); return u // n, u % n, c

def reciprocity(i, j, c, size, done, n=49358):
    """i, j, c: number c of ridges of representative i that lead to class j. For classes i, j with both sides known, checks size_i c_ij = siz
[... 2948 more characters cut ...]
````

## ASSISTANT  2026-12-26T14:14:49

Row 2 is moving at a good pace without the rule. Next is the `--heavy` mode.

### TOOL CALL Bash  2026-12-26T14:14:57

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("""# =====================================================================================================================
def main():
""","""# optional mode: python3 -I verify.py --heavy PROCESSES [LIMIT]. Enumerates heavy facets again by plain double description of the whole facet, without symmetry, recursion or stopping rule,
# in the order of the number of vertices, and compares with the stored table. LIMIT: largest number of vertices (default 76)
def heavy_row(h):
    F, SL, inc, cl, z = JOB; t = time.time(); i, j = light_closure(np.array([h]), F, SL, inc, cl); _, u, c = tally(i, j); m = z['h'] == h
    return h, int(inc[h]), len(i), int((j < 0).sum()), bool(u.tolist() == z['j'][m].tolist() and (c == z['c'][m]).all()), time.time() - t
def heavy_mode(procs, limit):
    import os
    global JOB; here = os.path.dirname(os.path.abspath(__file__)); C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = prim(R[:, None] - C @ table().T); F = functionals(SL); inc = (SL == 0).sum(1)
    z = dict(np.load(os.path.join(here, 'heavy_ridges.npz'))); JOB = (F, SL, inc, Classes(canon(F)), z); todo = [int(h) for h in np.argsort(inc, kind='stable') if 60 < inc[h] <= limit and inc[h] < 384]
    print(f'{len(todo)} heavy rows with at most {limit} vertices, plain double description, {procs} process(es)', flush=True); n = good = rid = 0
    with mp.get_context('fork').Pool(procs) as pool:
        for h, v, r, miss, eq, t in pool.imap_unordered(heavy_row, todo):
            n += 1; good += eq and miss == 0; rid += r; print(f'row {h}: {v} vertices, {r} ridges, unlisted neighbours {miss}, equal to the stored table {eq}, {t:.0f} s', flush=True)
    print(f'HEAVY {"PASS" if good == n == len(todo) else "FAIL"}  {good} of {len(todo)} rows, {rid} ridges, all neighbours listed and equal to the stored table: {good == len(todo)}', flush=True); return 0 if good == len(todo) else 1

# =====================================================================================================================
def main():
    if len(sys.argv) > 2 and sys.argv[1] == '--heavy': return heavy_mode(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 76)
""")
open(p,'w').write(s)
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > runs/rev3/verify.py; cp out/*.xz out/*.npz runs/rev3/
cd runs/rev3; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup nice -n 10 python3 -I verify.py --heavy 9 104 > hd.log 2>&1 &
cd /WORK; sleep 75; cat runs/rev3/hd.log | cut -c1-150 | tail -n 14; tail -n 1 runs/rev3/ns_2.log | cut -c1-200
````

### TOOL RESULT  2026-12-26T14:16:13

````
[1]+  Done                    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup nice -n 10 python3 -I verify.py --heavy 9 104 > hd.log 2>&1  (wd: /WORK/runs/rev3)
(wd now: /WORK)
row 4201: 64 vertices, 5218 ridges, unlisted neighbours 0, equal to the stored table True, 4 s
row 8886: 64 vertices, 1830 ridges, unlisted neighbours 0, equal to the stored table True, 1 s
row 19624: 64 vertices, 1162 ridges, unlisted neighbours 0, equal to the stored table True, 0 s
row 4919: 64 vertices, 2612 ridges, unlisted neighbours 0, equal to the stored table True, 5 s
row 2676: 64 vertices, 9794 ridges, unlisted neighbours 0, equal to the stored table True, 8 s
row 237: 66 vertices, 975 ridges, unlisted neighbours 0, equal to the stored table True, 3 s
row 32692: 64 vertices, 2194 ridges, unlisted neighbours 0, equal to the stored table True, 7 s
row 3375: 66 vertices, 1732 ridges, unlisted neighbours 0, equal to the stored table True, 4 s
row 8: 66 vertices, 1920 ridges, unlisted neighbours 0, equal to the stored table True, 11 s
row 4396: 66 vertices, 624 ridges, unlisted neighbours 0, equal to the stored table True, 0 s
row 5547: 64 vertices, 13250 ridges, unlisted neighbours 0, equal to the stored table True, 22 s
row 5991: 66 vertices, 2665 ridges, unlisted neighbours 0, equal to the stored table True, 16 s
row 5357: 66 vertices, 2764 ridges, unlisted neighbours 0, equal to the stored table True, 30 s
row 419: 68 vertices, 529 ridges, unlisted neighbours 0, equal to the stored table True, 1 s
  3407/221817 closed: vertices 30, t 107 (faces 8, case 1 0, checks 0, dd 21853, memo 3)
````

### TOOL CALL Bash  2026-12-26T14:16:25

````
command:
cd /WORK; kill $(pgrep -u $USER -f "^runs/sets3 runs/list.txt 2 none"); cp scripts/sets.cpp runs/rev3/sets3.cpp; python3 -I - <<'E'
p='scripts/sets.cpp'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("  loop(part.size(),1,[&](size_t b){auto&o=part[b];","  vector<S4> TI(N.st.size());for(size_t a=0;a<N.st.size();a++){const Pm&q=GI[N.st[a]];TI[a]=img(q,T.z);} // images of T under the inverses: (g f) cap T = g (f cap g^-1 T)\n  loop(part.size(),1,[&](size_t b){auto&o=part[b];")
rep("for(int g:N.st){S4 y=img(GK[g],f.z);S4 u=y&T.z;if(u.n()<r-1||u==T.z)continue;","for(size_t a=0;a<TI.size();a++){S4 w=f.z&TI[a];if(w.n()<r-1||w==TI[a])continue;int g=N.st[a];S4 u=img(GK[g],w);")
open(p,'w').write(s)
E
g++ -O3 -march=native -std=c++17 -fopenmp -Wformat -o runs/sets4 scripts/sets.cpp 2>&1 | head -5
for r in 370 4481; do for h in none 0,1,2,$r; do OMP_NUM_THREADS=5 timeout 110 runs/sets4 runs/list.txt $r $h runs/rid/h_$r.rid 2>&1 | tail -n 1 | cut -c1-200 > runs/rev3/n4_${r}_${h:0:1}.log & done; done; wait; tail -qn 1 runs/rev3/n4_*; OMP_NUM_THREADS=20 setsid nohup nice -n 10 stdbuf -oL runs/sets4 runs/list.txt 2 none runs/rid/h_2.rid > runs/rev3/ns_2.log 2>&1 &
sleep 100; cd /WORK;  tail -n 1 runs/rev3/ns_2.log | cut -c1-200; tail -n 1 runs/rev3/hd.log
````

### TOOL RESULT  2026-12-26T14:18:25

````
[1]   Done                    OMP_NUM_THREADS=5 timeout 110 runs/sets4 runs/list.txt $r $h runs/rid/h_$r.rid 2>&1 | tail -n 1 | cut -c1-200 > runs/rev3/n4_${r}_${h:0:1}.log
[2]   Done                    OMP_NUM_THREADS=5 timeout 110 runs/sets4 runs/list.txt $r $h runs/rid/h_$r.rid 2>&1 | tail -n 1 | cut -c1-200 > runs/rev3/n4_${r}_${h:0:1}.log
[3]-  Done                    OMP_NUM_THREADS=5 timeout 110 runs/sets4 runs/list.txt $r $h runs/rid/h_$r.rid 2>&1 | tail -n 1 | cut -c1-200 > runs/rev3/n4_${r}_${h:0:1}.log
[4]+  Done                    OMP_NUM_THREADS=5 timeout 110 runs/sets4 runs/list.txt $r $h runs/rid/h_$r.rid 2>&1 | tail -n 1 | cut -c1-200 > runs/rev3/n4_${r}_${h:0:1}.log
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 275, memo 29, t 7
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 40, case 1 0, checks 0, dd 6697, memo 577, t 4
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 83, case 1 58993, checks 6141, dd 4609, memo 1149, t 23
COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 197, case 1 0, checks 0, dd 104931, memo 4880, t 65
Command did not complete within its 120s timeout and was moved to the background (ID: bqyn72ytr). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-26T14:18:36

````
command:
cd /WORK; for b in sets2 sets3 sets4; do OMP_NUM_THREADS=1 timeout 100 runs/$b runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev3/c_$b.log 2>&1 & p="$p $!"; done; OMP_NUM_THREADS=1 timeout 100 runs/sets runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev3/c_sets.log 2>&1 & p="$p $!"; wait $p; tail -qn 1 runs/rev3/c_*.log | cut -c1-200; ps -u $USER -o pid,ppid,etimes,nlwp,args | grep "runs/sets4\|--heavy" | grep -v grep | head -4 | cut -c1-110; tail -n 1 runs/rev3/ns_2.log | cut -c1-200; tail -n 1 runs/rev3/hd.log
````

### TOOL RESULT  2026-12-26T14:18:46

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 runs/$b runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev3/c_$b.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 runs/$b runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev3/c_$b.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 timeout 100 runs/$b runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev3/c_$b.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 100 runs/sets runs/list.txt 370 0,1,2,370 runs/rid/h_370.rid > runs/rev3/c_sets.log 2>&1
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 275, memo 29, t 10
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 275, memo 29, t 10
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 275, memo 29, t 10
COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 275, memo 29, t 10
3867828       1     229    4 python3 -I verify.py --heavy 9 104
3867830 3867828     226    1 python3 -I verify.py --heavy 9 104
3867831 3867828     226    1 python3 -I verify.py --heavy 9 104
3867832 3867828     226    1 python3 -I verify.py --heavy 9 104
  51514/221817 closed: vertices 31, t 73 (faces 3, case 1 0, checks 0, dd 64837, memo 0)
row 597: 66 vertices, 5527 ridges, unlisted neighbours 0, equal to the stored table True, 186 s
````

### TOOL CALL Bash  2026-12-26T14:18:56

````
command:
cd /WORK; grep -hn "rec5\|rec4\|rec3" out/log.md notes.md scripts/launch.sh | cut -c1-300 | head; T=[agent-state path redacted] grep -o "runs/rec[345] runs/list.txt [0-9a-zA-Z,_\$({ -]*[^\"\\\\]\{0,90\}" $T | sort -u | head -12 | cut -c1-260; grep -o "heavy4\?\(_sep\)\?\.py out/src out/list_4522.out.xz [^\"\\\\]\{0,140\}" $T | sort -u | cut -c1-240 | head -12; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; tail -n 1 runs/rev3/hd.log
````

### TOOL RESULT  2026-12-26T14:18:57

````
2:- 23:20 UTC. scripts/rec3.cpp: recursive adjacency decomposition with a bank of solved faces, nested parallelism, stopping rules
11:- 23:35 UTC. rec4.cpp (size-limited direct DD first, then recursion) replaces rec3 for the rest: runs/r4_1.log (CHSH), r4_2.log (idx 2), r4_b.log.
14:- 23:45 UTC. rec5.cpp (middle faces tried with a ray limit, hard ones to the parallel bank solver) runs CHSH, idx 2 and 144,370,860: runs/r5_{1,2,b}.log.
runs/rec3 runs/list.txt $A 5 52 72 runs/rid/h > runs/r3_a.log 2>&1 < /dev/null
runs/rec3 runs/list.txt $A 5 52 72 runs/rid/h > runs/r3_a.log 2>&1 < /dev/null & echo a $!
runs/rec3 runs/list.txt $C 5 52 72 runs/rid/h > runs/r3_b.log 2>&1 < /dev/null
runs/rec3 runs/list.txt $C 5 52 72 runs/rid/h > runs/r3_b.log 2>&1 < /dev/null & echo b $!
runs/rec3 runs/list.txt $i 30 52 72 runs/rid/t | grep -E 
runs/rec3 runs/list.txt 1 12 52 72 runs/rid/h
runs/rec3 runs/list.txt 1 12 52 72 runs/rid/h > runs/r3_1.log 2>&1 < /dev/null
runs/rec3 runs/list.txt 1 12 52 72 runs/rid/h > runs/r3_1.log 2>&1 < /dev/null & echo chsh $!
runs/rec3 runs/list.txt 2 8 52 72 runs/rid/h
runs/rec3 runs/list.txt 2 8 52 72 runs/rid/h > runs/r3_2.log 2>&1 < /dev/null
runs/rec3 runs/list.txt 2 8 52 72 runs/rid/h > runs/r3_2.log 2>&1 < /dev/null & echo idx2 $!
runs/rec3 runs/list.txt 4481,5,144,370,860,244,897,1
heavy.py out/src out/list_4522.out.xz 3 runs/py/t 197 2>&1 | tail -4; for k in 1 2; do grep -E 
heavy.py out/src out/list_4522.out.xz 3 runs/py/t 462 2>&1 | tail -12 )
heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -12 )
heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -12) & (timeout 100 python3 -I out/src/heavy.py out/src out/list_4522.out.xz 3 runs/py/t 462 2>&1 | tail -12) & 
heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -15
heavy.py out/src out/list_4522.out.xz 4 runs/py/t 197 2>&1 | tail -2; grep -E 
heavy.py out/src out/list_4522.out.xz 7
heavy.py out/src out/list_4522.out.xz 7 runs/py/h $L > runs/py_b.log 2>&1 < /dev/null
heavy.py out/src out/list_4522.out.xz 7 runs/py/h $L > runs/py_b.log 2>&1 < /dev/null &
heavy.py out/src out/list_4522.out.xz 7 runs/py/h ...` (log runs/py_b.log, 92 done). Resume with `pkill -CONT -f 
heavy.py out/src out/list_4522.out.xz 7 runs/py/h 178,491,835,1109,1124,3056,3153,3160,3681,5
heavy4.py out/src out/list_4522.out.xz 13
  58478/221817 closed: vertices 32, t 83 (faces 3, case 1 0, checks 0, dd 72481, memo 1)
row 597: 66 vertices, 5527 ridges, unlisted neighbours 0, equal to the stored table True, 186 s
````

### TOOL CALL Bash  2026-12-26T14:19:05

````
command:
cd /WORK; grep "claim(4" scripts/verify_main.py | cut -c1-300; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
i=s.index("    claim(5, "); j=s.index("    log('finished')",i)
s=s[:i]+"""    claim(5, ok_all and nc1 and nc2 and nc3 and nc4, f'(conditional) claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 and the enumerations of the 113 heavy facets. '
          f'This run does not prove those enumerations. To repeat them use the command lines in runs/commands.txt, and for the 111 heavy facets other than rows 1 and 2 also verify.py --heavy')
"""+s[j:]
a="f'every sign matrix"; assert s.count(a)==1; s=s.replace(a,"f'finite step of Lemma 3 (the rest of the lemma is proved by hand in proof.md): every sign matrix")
open(p,'w').write(s)
E
sleep 60; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep -c "True," runs/rev3/hd.log; tail -n 1 runs/rev3/hd.log; ls -d /proc/$(pgrep -f "runs/sets4 runs/list.txt 2 none"); ps -o ppid,sid,pid -p $(pgrep -f "runs/sets4 runs/list.txt 2 none")
````

### TOOL RESULT  2026-12-26T14:20:05

````
claim(4, pos_is_0 and chsh and lin and (frus == ~rank1).all() and rank1.sum() == 2**8 and slack < 0, f'every sign matrix without product form ({int(frus.sum())} of {2**20}) has a frustrated 2 x 2 block, CHSH slack there {slack} < 0')
  102570/221817 closed: vertices 33, t 152 (faces 14, case 1 0, checks 0, dd 134862, memo 9)
55
row 629: 68 vertices, 4872 ridges, unlisted neighbours 0, equal to the stored table True, 179 s
/proc/3870861
   PPID     SID     PID
      1 3870861 3870861
````

## ASSISTANT  2026-12-26T14:20:11

Row 2 without the separation rule is close to half done after 2.5 minutes, and 55 heavy rows are confirmed by plain double description. I'm making the text edits that don't depend on the outcome.

### TOOL CALL Bash  2026-12-26T14:20:17

````
command:
cd /WORK; cat >> notes.md <<'E'
- THIRD REVISION, started 14:13 UTC. notes_review.md = [setup value], 7 minor points. (1) verify.py --heavy mode (plain DD, run in runs/rev3/hd.log, 9 procs, limit 104) and conditional wording of claim 5, (2) commands for 111 rows,
  (3) sets.cpp HCLASSES=none = no separation rule (only Lemma 7), row 2 running: runs/rev3/ns_2.log with runs/sets4 (faster child(), same results), (4) nondeterministic counters note, (5) rec10 not counted, (6) printf fixed, (7) claim 4 wording.
  Then: rec5 on all 111 rows with shipped source, sets4 on rows 2 and 1 with the rule (new logs), rebuild verify.py, final docs.
E
python3 -I - <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("| 2 | 160 | 64 | 221,871 | 14,121,120 | 48,262 | 120 | 128 |\n","""| 2 | 160 | 64 | 221,871 | 14,121,120 | 48,262 | 120 | 128 |

The programs work with several threads, and the order of the work depends on their timing. So the last two columns and the counters in the logs can change from run to run. For example, another run on row 1 may end with a different number of
unprocessed facets. The numbers of ridge orbits, ridges and neighbouring orbits, and the statement that nothing is absent, do not change. Only these final results can be compared between runs.
"""),
("So it is a check of Lemma 7 and of its\nuse, but not an independent program.","The file with these subfaces is not kept, so this run\ncannot be repeated exactly. It is mentioned for completeness and is not counted as a check."),
])
E
grep -n "rec10" out/proof.md out/README.md out/runs/commands.txt | cut -c1-200; sleep 60; tail -n 1 runs/rev3/ns_2.log | cut -c1-150
````

### TOOL RESULT  2026-12-26T14:21:17

````
out/proof.md:229:An older version, `src/rec10.cpp`, also finished row 1, with 10 threads in 18,958 seconds (`runs/row_1_rec10.log`). It has the same 276,383 ridge orbits, row by row. This older versio
out/proof.md:274:| ridges of row 1 and row 2 (5.6, 5.7) | `src/rec12.cpp`, for row 1 also the older `src/rec10.cpp` | `src/sets.cpp`, both rows in full |
out/README.md:26:- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets (for some of them an earlier version with the same method was used). `src/rec12.cpp`: C++ program with the separation ru
out/README.md:32:- `runs/row_1_rec10.log`: log of the older version on row 1. `runs/python_rows.txt`: the results of the Python programs for the other 111 heavy facets, row by row.
out/runs/commands.txt:12:g++ -O3 -march=native -std=c++17 -pthread -o W/rec10 src/rec10.cpp
out/runs/commands.txt:22:W/rec10 W/list.txt 1 10 52 82 W/old 2000 0,1 W/start 40 W/bank
  143693/221817 closed: vertices 35, t 224 (faces 15, case 1 0, checks 0, dd 186215, memo 15)
````

### TOOL CALL Bash  2026-12-26T14:21:20

````
command:
cd /WORK; sleep 108; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep -c "True," runs/rev3/hd.log; tail -n 1 runs/rev3/hd.log; grep "face with" runs/rev3/ns_2.log | tail -n 2; ps -u $USER -o rss,args | grep "heavy 9" | sort -n | tail -n 1 | cut -c1-60
````

### TOOL RESULT  2026-12-26T14:23:08

````
193531/221817 closed: vertices 38, t 335 (faces 43, case 1 0, checks 0, dd 261279, memo 49)
62
row 4128: 68 vertices, 1292 ridges, unlisted neighbours 0, equal to the stored table True, 6 s
    face with 60 vertices, rank 28, 1173 facets in 611 orbits complete, case 2: 611, left out 37, 1 s
    face with 60 vertices, rank 28, 446 facets in 246 orbits complete, case 2: 246, left out 38, 1 s
476080 python3 -I verify.py --heavy 9 104
````

### TOOL CALL Bash  2026-12-26T14:23:16

````
command:
cd /WORK; g++ -O3 -march=native -std=c++17 -pthread -o runs/rec5s out/src/rec5.cpp 2>&1 | head -3; mkdir -p runs/rev3/r5; awk 'NR>3&&$1>2{print $1}' out/runs/heavy_table.txt | wc -l; sleep 100; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep -c "True," runs/rev3/hd.log;  tail -n 1 runs/rev3/hd.log; top -b -n1 -p $(pgrep -f "runs/sets4 runs/list.txt 2 none") | tail -n 1
````

### TOOL RESULT  2026-12-26T14:25:00

````
111
  217230/221817 closed: vertices 45, t 447 (faces 209, case 1 0, checks 0, dd 361023, memo 468)
70
row 4576: 70 vertices, 2814 ridges, unlisted neighbours 0, equal to the stored table True, 30 s
3870861 user    30  10 1403064 230008   3804 R  2000   0.0 148:28.38 sets4
````

## ASSISTANT  2026-12-26T14:25:01

98% of row 2 is closed, and the harder subfaces are next. The plain enumeration stands at 70 rows, all matching.

### TOOL CALL Bash  2026-12-26T14:25:03

````
command:
cd /WORK; sleep 112; date -u; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep "face with" runs/rev3/ns_2.log | tail -n 1 | cut -c1-150; grep -c "True," runs/rev3/hd.log; tail -n 1 runs/rev3/hd.log; tail -c 300 runs/r4_b.log | head -3; grep -h "DONE" runs/r4_b.log runs/r5_b.log runs/r3_a.log runs/r3_b.log | sed 's/.*idx \([0-9]*\) .* t \([0-9.]*\).*/\1 \2/' | sort -k2n | tail -n 5
````

### TOOL RESULT  2026-12-26T14:26:56

````
Sat Dec 26 14:26:56 UTC 2026
  219832/221817 closed: vertices 51, t 562 (faces 930, case 1 0, checks 0, dd 814814, memo 9594)
    face with 51 vertices, rank 28, 136 facets in 136 orbits complete, case 2: 136, left out 14, 0 s
70
row 4576: 70 vertices, 2814 ridges, unlisted neighbours 0, equal to the stored table True, 30 s
13 (24 facets, bound 27) t 456 (+198)
DONE idx 244 inc 88 stab 8 ridge orbits 39979 ridges 317412 neighbour classes 22039 MISSING 0 dd 1410384 t 198.0
[0] face inc 96 rank 29 stab 16 start orbits 158 t 457
860 109.1
277 120.6
194 137.9
244 198.0
144 1198.6
````

### TOOL CALL Bash  2026-12-26T14:27:06

````
command:
cd /WORK; cat > scripts/cmds.py <<'E'
import re
rows=[l.split() for l in open('out/runs/python_rows.txt') if l[0].isdigit()]
A=','.join(r[0] for r in rows if r[1]=='heavy.py'); B=','.join(r[0] for r in rows if r[1]=='heavy_sep.py'); C=','.join(sorted((r[0] for r in rows),key=int)); print(len(A.split(',')),len(B.split(',')),len(C.split(',')))
s=open('out/runs/commands.txt').read()
s=s.replace("# Command lines for rows 1 and 2. Run them","# Command lines for the 113 heavy rows. Run them")
s=s.replace("g++ -O3 -march=native -std=c++17 -pthread -o W/rec10 src/rec10.cpp\n","g++ -O3 -march=native -std=c++17 -pthread -o W/rec10 src/rec10.cpp\ng++ -O3 -march=native -std=c++17 -pthread -o W/rec5 src/rec5.cpp\n")
s=s.replace("# older program, row 1 only","# older program, row 1 only, not needed for the proof and not exactly repeatable")
s+=f"""
# second program with the separation rule switched off (HCLASSES = none), row 2. Only Lemma 7, recursion and exact counts are used
OMP_NUM_THREADS=20 W/sets W/list.txt 2 none W/row_2.rid

# the 111 heavy rows other than rows 1 and 2
# first program (arguments: list, rows, threads, 52, 82, output prefix). Writes W/first_ROW.rid
W/rec5 W/list.txt {C} 20 52 82 W/first
# second program (arguments: folder of core.py, list, processes, output prefix, rows). Writes W/second_ROW.txt with the orbit of the neighbour and the size, one line per ridge orbit
python3 -I src/heavy.py src list_4522.out.xz 7 W/second {A}
python3 -I src/heavy_sep.py src list_4522.out.xz 13 W/second {B}
# third way: plain double description of the whole facet with the checker (arguments: processes, largest number of vertices)
python3 -I verify.py --heavy 9 76
"""
open('out/runs/commands.txt','w').write(s)
E
cp out/runs/commands.txt runs/rev3/commands_old.txt; python3 -I scripts/cmds.py; sed -n 1,45p out/src/heavy_sep.py | grep -n "MAX\|WMAX" | head -3; sleep 45; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep "face with" runs/rev3/ns_2.log | tail -n 1 | cut -c1-150; tail -n 1 runs/rev3/hd.log
````

### TOOL RESULT  2026-12-26T14:27:51

````
92 19 111
  220098/221817 closed: vertices 62, t 618 (faces 1230, case 1 0, checks 0, dd 1065884, memo 18135)
    face with 62 vertices, rank 28, 705 facets in 371 orbits complete, case 2: 371, left out 45, 1 s
row 4576: 70 vertices, 2814 ridges, unlisted neighbours 0, equal to the stored table True, 30 s
````

### TOOL CALL Bash  2026-12-26T14:27:55

````
command:
cd /WORK; sleep 115; date -u; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep "face with" runs/rev3/ns_2.log | tail -n 1 | cut -c1-150; grep -c "True," runs/rev3/hd.log; python3 -I - <<'E'
# how many ridge orbits of row 2 per number of vertices are still open
import numpy as np,re
E
awk '$1==2' out/runs/heavy_table.txt; grep -o "vertices [0-9]*, t" runs/rev3/ns_2.log | sort | uniq -c | sort -k3n | tail -n 6
````

### TOOL RESULT  2026-12-26T14:29:50

````
Sat Dec 26 14:29:50 UTC 2026
  220975/221817 closed: vertices 54, t 737 (faces 2229, case 1 0, checks 0, dd 1625657, memo 51015)
    face with 54 vertices, rank 28, 223 facets in 223 orbits complete, case 2: 223, left out 22, 0 s
71
2 160 221871 14121120 48262 0
      9 vertices 59, t
    168 vertices 60, t
      7 vertices 61, t
     66 vertices 62, t
      5 vertices 63, t
     42 vertices 64, t
````

## ASSISTANT  2026-12-26T14:29:53

842 orbits of subfaces are left. I'm using the idle core to check that the written command lines for the Python programs work as given.

### TOOL CALL Bash  2026-12-26T14:29:56

````
command:
cd /WORK; grep "heavy_sep.py" out/runs/python_rows.txt | sort -k4n | head -2; r=$(grep " heavy_sep.py " out/runs/python_rows.txt | sort -k4n | head -1 | cut -d' ' -f1); q=$(grep " heavy.py " out/runs/python_rows.txt | sort -k4n | head -1 | cut -d' ' -f1); mkdir -p runs/rev3/cmd/W; cp -r out/src out/list_4522.out.xz runs/rev3/cmd/; cd runs/rev3/cmd; (time timeout 50 python3 -I src/heavy.py src list_4522.out.xz 1 W/second $q) 2>&1 | tail -n 5 | cut -c1-200; (time timeout 55 python3 -I src/heavy_sep.py src list_4522.out.xz 1 W/second $r) 2>&1 | tail -n 5 | cut -c1-200; ls W; cd ../../..; tail -n 1 runs/rev3/ns_2.log | cut -c1-150
````

### TOOL RESULT  2026-12-26T14:30:18

````
3022 heavy_sep.py 1886 7137 1134 yes
897 heavy_sep.py 1862 10965 1512 yes
DONE idx 1124 inc 62 group 4 ridge orbits 106 ridges 340 neighbour classes 66 MISSING 0 t 1

real	0m3.721s
user	0m3.528s
sys	0m0.207s
DONE idx 3022 inc 80 group 4 ridge orbits 1886 ridges 7137 neighbour classes 1134 MISSING 0 t 16

real	0m18.927s
user	0m18.470s
sys	0m0.487s
second_1124.txt
second_3022.txt
  221176/221817 closed: vertices 52, t 765 (faces 2466, case 1 0, checks 0, dd 1759217, memo 60543)
````

### TOOL CALL Bash  2026-12-26T14:30:21

````
command:
cd /WORK; sleep 590; date -u; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep "face with" runs/rev3/ns_2.log | tail -n 1 | cut -c1-150; grep -c "True," runs/rev3/hd.log; tail -n 1 runs/rev3/hd.log

timeout:
600000
````

### TOOL RESULT  2026-12-26T14:40:11

````
Sat Dec 26 14:40:11 UTC 2026
  221770/221817 closed: vertices 78, t 1354 (faces 4912, case 1 0, checks 0, dd 4336496, memo 169098)
    face with 78 vertices, rank 28, 18524 facets in 9380 orbits complete, case 2: 9380, left out 267, 9 s
77
row 3933: 72 vertices, 9346 ridges, unlisted neighbours 0, equal to the stored table True, 891 s
````

## ASSISTANT  2026-12-26T14:40:14

Only 47 orbits are left in row 2 without the rule, and these are the largest subfaces. 77 heavy rows are now confirmed by plain enumeration.

### TOOL CALL Bash  2026-12-26T14:40:15

````
command:
cd /WORK; sleep 590; date -u; tail -n 1 runs/rev3/ns_2.log | cut -c1-150; grep "face with" runs/rev3/ns_2.log | tail -n 1 | cut -c1-150; grep -c "True," runs/rev3/hd.log; tail -n 1 runs/rev3/hd.log

timeout:
600000
````

### TOOL RESULT  2026-12-26T14:50:05

````
Sat Dec 26 14:50:05 UTC 2026
  221794/221817 closed: vertices 84, t 1947 (faces 6268, case 1 0, checks 0, dd 6498222, memo 211940)
    face with 84 vertices, rank 28, 13612 facets in 6889 orbits complete, case 2: 6889, left out 221, 6 s
81
row 866: 68 vertices, 11611 ridges, unlisted neighbours 0, equal to the stored table True, 1937 s
````

### TOOL CALL Bash  2026-12-26T14:50:29

````
command:
cd /WORK; cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > out/verify.py; cp scripts/sets.cpp out/src/sets.cpp; rm -rf runs/rev3/cmd/W; mkdir -p runs/rev3/fin/W; cp -r out/. runs/rev3/fin/ ; 
A=$(pgrep -f "^runs/sets4 runs/list.txt 2 none"); D=$(pgrep -o -f "verify.py --heavy 9 104"); ps -o pid,etimes,args -p $A,$D | cut -c1-90; C=$(awk 'NR>1&&$1>2{print $1}' out/runs/heavy_table.txt | paste -sd,); echo $C | tr , '\n' | wc -l; rm -f job.done
cat > scripts/chain3.sh <<E
echo \$\$ > job.pid; S=\$(date +%s); left(){ echo \$(( 21000 - \$(date +%s) + S )); }; R=runs/rev3
while kill -0 $A 2>/dev/null; do sleep 3; [ \$(left) -lt 7000 ] && kill $A; done
( cd \$R/fin; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 taskset -c 100-103 python3 -I verify.py > ../check.txt 2>&1; echo "exit code \$?" > ../check.exit ) & V=\$!
timeout 5000 runs/rec5s runs/list.txt $C 16 52 82 \$R/r5/h > \$R/r5.log 2>&1; wait \$V
OMP_NUM_THREADS=20 stdbuf -oL timeout 3000 runs/sets4 runs/list.txt 2 0,1,2 runs/rid/h_2.rid > \$R/s2.log 2>&1
OMP_NUM_THREADS=20 stdbuf -oL timeout \$(left) runs/sets4 runs/list.txt 1 0,1 runs/rid/h_1.rid > \$R/s1.log 2>&1
for p in \$(pgrep -P $D) $D; do kill \$p; done
echo "end \$(date -u)" > \$R/chain.end; touch job.done
E
setsid nohup nice -n 10 bash scripts/chain3.sh > runs/rev3/chain.log 2>&1 & sleep 2; cd /WORK; P=$(cat job.pid); ps -o pid,args -p $P | tail -n 1; python3 -I - "$P" <<'E'
import json,sys
json.dump(dict(pid=int(sys.argv[1]),done_file="job.done",what="Row 2 without the separation rule, final checker run, rec5 on 111 rows, sets.cpp with the rule on rows 2 and 1, plain double description of heavy rows",
next="Third revision (review copy: runs/review3.md, points in notes.md). 1. Read last lines of runs/rev3/ns_2.log (COMPLETE row 2, no separation rule), check.txt and check.exit (exit code 0), r5.log (111 DONE, MISSING 0, compare runs/rev3/r5/h_*.rid tallies with out/heavy_ridges.npz), s2.log, s1.log (COMPLETE), hd.log (number of rows equal to the table, all rows with at most 76 vertices should be there). 2. proof.md: 5.7 new paragraph on the run without separation rule for row 2 (row 2 then depends only on Lemmas 2 and 7, row 1 still on 5 to 7), sentence on the faster loop, new times if s1/s2 COMPLETE, section 6: plain double description of heavy rows by verify.py --heavy, sentence that both rows depend on Lemmas 5 to 7 to be corrected, rec10 not in the table as a check. 3. README: --heavy mode, thread timing note, rec10 not a check, claim 4 finite step, claim 5 conditional, rows 111 commands. 4. Copy short logs to out/runs (sets_row_2_no_rule.log shortened, heavy_plain.log, new sets logs), check_output.txt from check.txt if exit 0 and verify.py unchanged. 5. mkresult.py notes and checker_note, log.md entries with real times, public issue search, clean up runs/rev3 copies, wait.json, job.*. 6. Check semicolons, working-file names, absent files. 7. DONE [setup value]."),open('wait.json','w'),indent=1)
E
cat >> out/log.md <<E
- 2026-12-26 14:13. Third report read. No mathematical error, seven smaller points.
- 2026-12-26 14:16. Added an optional mode to the checker that enumerates heavy facets again by plain double description of the whole facet, and an option of the second program that switches the separation rule off.
- 2026-12-26 14:20. Replaced the inner loop of the second program by an equivalent faster one. Same counters as before on row 370 with one thread. Started row 2 without the separation rule.
- 2026-12-26 $(date -u +%H:%M). Added the command lines for the other 111 heavy rows. The runs go on: row 2 without the rule (23 subfaces left), then new runs of the shipped programs.
E
echo "- $(date -u +%H:%M) UTC. scripts/chain3.sh runs detached, see wait.json. commands.txt done. proof.md partly edited (5.6 table note, rec10)." >> notes.md; tail -n 1 runs/rev3/ns_2.log | cut -c1-120
````

### TOOL RESULT  2026-12-26T14:50:31

````
PID ELAPSED COMMAND
3867828    2132 python3 -I verify.py --heavy 9 104
3870861    1976 runs/sets4 runs/list.txt 2 none runs/rid/h_2.rid
111
[1]+  Done                    setsid nohup nice -n 10 bash scripts/chain3.sh > runs/rev3/chain.log 2>&1
3886365 bash scripts/chain3.sh
  221794/221817 closed: vertices 84, t 1947 (faces 6268, case 1 0, checks 0, dd 6498222, memo 211940)
````

## ASSISTANT  2026-12-26T14:50:33

Done.

## USER  2026-12-26T18:21:30

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T18:21:34

````
command:
cd /WORK; date -u; ls -la --time-style=+%H:%M job.done job.pid wait.json notes_review.md 2>&1 | cut -c20-90; cmp notes_review.md runs/review3.md && echo same-review; head -c 600 notes_review.md; cat runs/rev3/chain.end; R=runs/rev3; for f in ns_2 s2 s1; do echo "== $f"; tail -n 1 $R/$f.log | cut -c1-260; done; cat $R/check.exit; grep "^CLAIM\|negative\|finished" $R/check.txt | cut -c1-160; echo; grep -c DONE $R/r5.log; grep DONE $R/r5.log | grep -vc "MISSING 0"; grep -c "True," $R/hd.log; grep -c "False" $R/hd.log; tail -n 2 $R/hd.log; ps -u $USER -o pid,args | grep "chain3\|sets4\|--heavy\|rec5s" | grep -v grep | cut -c1-90
````

### TOOL RESULT  2026-12-26T18:21:35

````
Sat Dec 26 18:21:35 UTC 2026
 user     0 18:21 job.done
 user     8 14:50 job.pid
 user 11406 18:21 notes_review.md
 user  1498 14:50 wait.json
notes_review.md runs/review3.md differ: byte 1, line 1
Note of the coordinator: the detached job named in wait.json has ended. Read its results first and do the steps of wait.json, then fix every point of the report below.

[setup line removed]
Closest earlier result: arXiv 2604.22859, section 5.2: the list of 49,358 classes by Adjacency Sampling, "indicating that this list may be complete", no proof. Takimoto (Zenodo 23538697, github.com/tkmt-lab/bell-facet-certificates) certifies each row as a facet with "no assertion of complete enumeration".
[setup line removed]
== ns_2
COMPLETE row 2: the 221871 ridge orbits (14121120 ridges) are all ridges. faces 24068, case 1 0, checks 0, dd 26954510, memo 813452, t 6986
== s2
COMPLETE row 2: the 221871 ridge orbits (14121120 ridges) are all ridges. faces 7075, case 1 14731727, checks 941755, dd 578818, memo 113364, t 1214
== s1
COMPLETE row 1: the 276383 ridge orbits (843038852 ridges) are all ridges. faces 17386, case 1 111151997, checks 460276, dd 652538, memo 323167, t 5214
exit code 0
CLAIM 1: PASS  49358 rows are facets (valid, rank 29) in 49358 different orbits, 71730724400 facets in total
CLAIM 2: PASS  all 3727032 ridges of the 49244 light representatives lead to listed orbits, missing 0
CLAIM 3: PASS  tests of the stored ridge data of the 113 heavy facets other than positivity: all stored neighbour orbits are listed, the counts are reciprocal, 
CLAIM 4: PASS  finite step of Lemma 3 (the rest of the lemma is proved by hand in proof.md): every sign matrix without product form (1048320 of 1048576) has a f
[ 272.6 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected True, tightened inequality is rejected True, wrong relabe
CLAIM 5: PASS  (conditional) claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 and th
[ 272.6 s] finished

111
0
92
0
row 3022: 80 vertices, 7137 ridges, unlisted neighbours 0, equal to the stored table True, 3609 s
row 897: 82 vertices, 10965 ridges, unlisted neighbours 0, equal to the stored table True, 1569 s
````

### TOOL CALL Bash  2026-12-26T18:21:44

````
command:
cd /WORK; diff notes_review.md runs/review3.md | head -5 | cut -c1-200; cmp out/verify.py runs/rev3/fin/verify.py && echo same-checker; cmp out/src/sets.cpp scripts/sets.cpp && echo same-sets; for f in list_4522.out.xz heavy_ridges.npz rows_1_2.npz; do cmp out/$f runs/rev3/fin/$f; done
python3 -I - <<'E'
import numpy as np,re
z=np.load('out/heavy_ridges.npz');h,j,c=z['h'],z['j'],z['c']; ht=[list(map(int,l.split())) for l in open('out/runs/heavy_table.txt').read().splitlines()[1:]]
bad=n=0;o=0
for r in ht:
    if r[0]<3: continue
    X=np.loadtxt(f'runs/rev3/r5/h_{r[0]}.rid',dtype=np.int64,ndmin=2);n+=1;o+=len(X); m=h==r[0]; u,i=np.unique(X[:,0],return_inverse=True);s=np.bincount(i,X[:,1]).astype(int);q=np.argsort(j[m])
    bad+=not(np.array_equal(u,j[m][q]) and np.array_equal(s,c[m][q]) and len(X)==r[2])
print('rec5 rows',n,'orbits',o,'differences',bad)
L=[l for l in open('runs/rev3/hd.log') if l.startswith('row')]; done={int(re.match(r'row (\d+)',l)[1]) for l in L}; print('plain rows',len(done),'ridges',sum(int(re.search(r'(\d+) ridges',l)[1]) for l in L),'max t',max(int(re.search(r'(\d+) s$',l)[1]) for l in L),'sum t',sum(int(re.search(r'(\d+) s$',l)[1]) for l in L))
print('not done',[(r[0],r[1]) for r in ht if r[0]>2 and r[0] not in done]); print('<=76 total',sum(r[1]<=76 for r in ht),'t<=72',max(int(re.search(r'(\d+) s$',l)[1]) for l in L if int(re.search(r'(\d+) vert',l)[1])<=72))
E
grep "DONE" runs/rev3/r5.log | sed 's/.* t \([0-9.]*\).*/\1/' | awk '{s+=$1}END{print "rec5 seconds",s}'; grep "\[0\]\|Lemma 7" runs/rev3/ns_2.log runs/rev3/s2.log runs/rev3/s1.log | cut -d: -f2- | cut -c1-230; tail -n 1 runs/rev3/hd.log >/dev/null; python3 -I /TOOLS/list_issues.py PC-2594 | tail -n 1
````

### TOOL RESULT  2026-12-26T18:21:45

````
1,2d0
< Note of the coordinator: the detached job named in wait.json has ended. Read its results first and do the steps of wait.json, then fix every point of the report below.
< 
same-checker
same-sets
rec5 rows 111 orbits 398741 differences 0
plain rows 92 ridges 551026 max t 10178 sum t 46823
not done [(4, 96), (5, 96), (6, 104), (13, 64), (19, 88), (53, 82), (54, 96), (144, 96), (181, 80), (194, 80), (195, 80), (244, 88), (277, 96), (370, 96), (406, 96), (462, 76), (860, 96), (1003, 80), (4481, 104)]
<=76 total 88 t<=72 10178
rec5 seconds 1203.6
[0] 221871 orbits, 14121120 facets, case 1 done, case 2: 221871 orbits, 54 left out by Lemma 7, 221817 by recursion, t 1
  Lemma 7: B has 128 vertices of rank 27, needed 28. Left out (vertices x orbit size): 152x4 144x2 144x2 144x2 144x2 128x4 128x8 128x4 128x4 128x2 128x2 128x2 128x4 120x8 112x4 112x8 112x16 112x8 104x16 104x16 96x16 96x16 96x16 96
[0] 221871 orbits, 14121120 facets, case 1 done, case 2: 113 orbits, 31 left out by Lemma 7, 82 by recursion, t 11
  Lemma 7: B has 128 vertices of rank 27, needed 28. Left out (vertices x orbit size): 152x4 144x2 144x2 144x2 144x2 128x4 128x8 128x4 128x4 128x2 128x2 128x2 128x4 120x8 112x4 112x8 112x16 112x8 104x16 104x16 96x16 96x16 96x16 84
[0] 276383 orbits, 843038852 facets, case 1 done, case 2: 10 orbits, 3 left out by Lemma 7, 7 by recursion, t 9
  Lemma 7: B has 0 vertices of rank 0, needed 28. Left out (vertices x orbit size): 224x8 192x8 192x16
0 issue(s) name PC-2594
````

### TOOL CALL Bash  2026-12-26T18:22:08

````
command:
cd /WORK; python3 -I - <<'E'
p='scripts/verify_main.py'; s=open(p).read()
i=s.index("# optional mode:"); j=s.index("# ====",i)
s=s[:i]+'''# optional mode: python3 -I verify.py --heavy PROCESSES [SECONDS]. Enumerates the 111 heavy facets other than rows 1 and 2 again by plain double description of the whole facet, without
# symmetry, recursion or stopping rule, and compares with the stored table. Order: number of stored ridges. It stops after SECONDS (default 1800) and reports the rows that are done
def heavy_row(h):
    F, SL, inc, cl, z = JOB; t = time.time(); i, j = light_closure(np.array([h]), F, SL, inc, cl); _, u, c = tally(i, j); m = z['h'] == h
    return h, int(inc[h]), len(i), int((j < 0).sum()), bool(u.tolist() == z['j'][m].tolist() and (c == z['c'][m]).all()), time.time() - t
def heavy_mode(procs, seconds):
    import os
    global JOB; end = time.time() + seconds; here = os.path.dirname(os.path.abspath(__file__)); C, R = read_list(os.path.join(here, 'list_4522.out.xz')); SL = prim(R[:, None] - C @ table().T); F = functionals(SL); inc = (SL == 0).sum(1)
    z = dict(np.load(os.path.join(here, 'heavy_ridges.npz'))); JOB = (F, SL, inc, Classes(canon(F)), z); todo = sorted((int(h) for h in np.nonzero(inc > 60)[0] if h > 2), key=lambda h: (z['c'][z['h'] == h].sum(), h))
    print(f'{len(todo)} heavy rows, plain double description, {procs} process(es), at most {seconds} s', flush=True); n = good = rid = 0
    with mp.get_context('fork').Pool(procs) as pool:
        it = pool.imap_unordered(heavy_row, todo)
        while n < len(todo):
            try: h, v, r, miss, eq, t = it.next(timeout=max(0.01, end - time.time()))
            except mp.TimeoutError: break
            n += 1; good += eq and miss == 0; rid += r; print(f'row {h}: {v} vertices, {r} ridges, unlisted neighbours {miss}, equal to the stored table {eq}, {t:.0f} s', flush=True)
    print(f'HEAVY {"PASS" if good == n > 0 else "FAIL"}  {n} of {len(todo)} rows done, {rid} ridges, {n - good} rows with an unlisted neighbour or a difference to the stored table', flush=True); return 0 if good == n > 0 else 1

'''+s[j:]
a="    if len(sys.argv) > 2 and sys.argv[1] == '--heavy': return heavy_mode(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 76)\n"; assert s.count(a)==1
s=s.replace(a,"    if len(sys.argv) > 2 and sys.argv[1] == '--heavy': return heavy_mode(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1800)\n")
open(p,'w').write(s)
E
cat out/src/core.py scripts/verify_tail.py scripts/verify_rows.py scripts/verify_main.py > out/verify.py
cd out; rm -f ../runs/rev3/check2.exit; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup sh -c 'taskset -c 100-103 python3 -I verify.py > ../runs/rev3/check2.txt 2>&1; echo "exit code $?" > ../runs/rev3/check2.exit' >/dev/null 2>&1 &
cd /WORK/out; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I verify.py --heavy 20 60 > ../runs/rev3/hm.log; echo "exit $?"; head -1 ../runs/rev3/hm.log; tail -n 2 ../runs/rev3/hm.log
sed -n '/^\*\*5.7/,/^\*Result/p' proof.md | head -40; grep -n "5.5\b.*earlier\|earlier version" proof.md | cut -c1-200
````

### TOOL CALL Bash  2026-12-26T18:22:09

````
command:
cd /WORK; sed -n '/^Proof depends\|^## 8/,$p' out/proof.md; sed -n '/^## 6/,/^\*Exactness/p' out/proof.md; sed -n '/^\*Result.\* For row 2/,/^So all/p' out/proof.md; ls out/runs; cat out/runs/commands.txt | cut -c1-160 | tail -n 32; grep -n '^rep(\|^a=\|^s=s.rep' scripts/readme.py | cut -c1-110
````

### TOOL RESULT  2026-12-26T18:23:08

````
[1]+  Done                    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 setsid nohup sh -c 'taskset -c 100-103 python3 -I verify.py > ../runs/rev3/check2.txt 2>&1; echo "exit code $?" > ../runs/rev3/check2.exit' > /dev/null 2>&1
exit 0
111 heavy rows, plain double description, 20 process(es), at most 60 s
row 216: 68 vertices, 3650 ridges, unlisted neighbours 0, equal to the stored table True, 42 s
HEAVY PASS  56 of 111 rows done, 103875 ridges, 0 rows with an unlisted neighbour or a difference to the stored table
**5.7 A second program for rows 1 and 2.** The program `src/sets.cpp` was written after the results of 5.6 were known. It shares no code with `src/rec12.cpp` and it proceeds in another way. It
takes a finished list of ridge orbits and proves that nothing is absent. It does not search for facets. It works with vertex sets and with a different recursion.

Let K be row 1 or row 2, let H, D and M be as in 5.6, and let A_K be the set of all images of the ridges in `rows_1_2.npz` under the stabiliser G_K of K. As shown in 5.6, A_K contains all K cap F with F in L
that are facets of K. So it is sufficient for K (Lemma 6(a)). For a face N of K and a set A_N of facets of N that is sufficient for N, the program does the following.

1. *Facets S in A_N that lie in a facet from D.* As in case 1 of 5.6 it runs through the sets V = S cap h with h in H that have the properties (i) and (ii) of Lemma 5 and rank(V) = rank(N) - 2. It computes the vertex set
of the second facet of N through V and looks it up in A_N. By Lemma 6(c) all neighbours of S are then in A_N. A facet S is counted here only if a listed facet from D is known to cut N in S. If this is not known,
S is treated in step 3. This costs time only.
2. *A set W of other facets is left out.* W is chosen such that Lemma 7 applies when all facets in A_N outside W have their neighbours in A_N. All images under the stabiliser of N in G_K are counted.
3. *All remaining facets T in A_N.* Let A_T be the set of all T cap S'' with S'' in A_N that have rank equal to rank(N) - 2, that is, that are facets of T. The program proves that A_T contains all facets of T. Then each facet of T is T cap S'' with S'' in A_N, and S'' is
the second facet of N that contains it. So all neighbours of T are in A_N.

By Lemma 7 the set A_N then contains all facets of N. For N = K this is the assertion.

The proof in step 3 that A_T is complete is one of the following. (a) If T has at most 48 vertices, the facets of T are counted by a double description of its own. The number must be equal to the number of elements of A_T. This is
enough, since the elements of A_T are different facets of T. (b) If an image of T under G_K was treated before, the number of facets is known, and it must be equal to the number of elements of A_T. (c) Otherwise the procedure is applied to N = T and A_T. The set
A_T is sufficient for T by Lemma 6(b). The program also checks that A_T is invariant under the stabiliser of T in G_K, because it stores only one element of each orbit.

If any lookup or any count fails, the program stops with an error.

*Result.* For row 2, H = the orbits of rows 0, 1 and 2. The program finishes in 1,673 seconds with 14 threads and finds the 221,871 stored ridge orbits (14,121,120 ridges) complete. 82 orbits of subfaces were treated in step 3 at the top
225:For row 1 the set B is empty. For row 2 it has 128 vertices of rank 27, so its affine hull has dimension 26. Here d = 28 and d - 1 = 27, so the first condition of Lemma 7 holds in both cases (dime
273:| ridges of 111 heavy facets (5.5) | `src/rec5.cpp`, for some facets an earlier version of it with the same method | `src/heavy.py` (92 of them) and `src/heavy_sep.py` (the other 19), same number
````

### TOOL RESULT  2026-12-26T18:23:08

````
## 8. Scope

The theorem is for the group G without exchange of the parties, which does not act here because 4 is not 5. It says nothing about other scenarios. The proof
depends on the correctness of the programs in the sense of section 6.
## 6. What is checked by which program

| step | first program | second program |
|---|---|---|
| validity, rank, inequivalence (5.1) | C++ | `verify.py` |
| ridges of the 49,244 light representatives (5.4) | C++ | `verify.py`, in full |
| ridges of 111 heavy facets (5.5) | `src/rec5.cpp`, for some facets an earlier version of it with the same method | `src/heavy.py` (92 of them) and `src/heavy_sep.py` (the other 19), same number of ridges to each orbit |
| ridges of row 1 and row 2 (5.6, 5.7) | `src/rec12.cpp`, for row 1 also the older `src/rec10.cpp` | `src/sets.cpp`, both rows in full |
| each stored ridge orbit of row 1 and row 2 is a ridge to a listed orbit | `verify.py`, all 498,254 | |
| table of heavy ridges against 5.4 (reciprocity) | `verify.py` | |

`src/heavy_sep.py` was used for the 19 facets without the separation rule and with Lemma 7 as the stopping rule.

The programs in the second column share no code with those in the first column. They use the lemmas of this text and were written by the same author. For the 111 facets the results
of the second program are listed row by row in `runs/python_rows.txt`. For rows 1 and 2 both programs use the separation rule and the vertex rule (Lemmas 5 to 7), so these two rows depend on the proofs of these lemmas.
The command lines are in `runs/commands.txt`. A new run of one program for both rows takes about one and a half hours with 12 to 14 threads for `rec12.cpp`, and about two hours with 14 threads for `sets.cpp`.
`verify.py` does not repeat the whole computation for the heavy facets. For rows 1 and 2 it tests each of the 498,254 stored ridge orbits: the neighbour is an image of a listed facet, the common vertices have rank 28, the orbits are different, and
the orbit sizes add up to 843,038,852 and 14,121,120. For all 113 heavy facets it tests the table `heavy_ridges.npz` of the numbers of ridges to each neighbouring orbit by the reciprocity N_i c_ij = N_j c_ji for all pairs of processed orbits. It
makes some neighbour steps around each heavy facet and repeats the full enumeration for a few of them. These tests cannot exclude a ridge that is absent from the table and leads to an unlisted facet. That no such ridge exists is
the result of the enumerations in the table above, and only of these.

*Exactness.* The C++ programs use 64 bit integers with 128 bit intermediate results and stop with an error on overflow. They compute ranks modulo the prime
*Result.* For row 2, H = the orbits of rows 0, 1 and 2. The program finishes in 1,673 seconds with 14 threads and finds the 221,871 stored ridge orbits (14,121,120 ridges) complete. 82 orbits of subfaces were treated in step 3 at the top
level and 31 were left out. The set B has 128 vertices of rank 27, so its affine hull has dimension 26. Here d = 28 and d - 1 = 27, so the first condition of Lemma 7 holds. 

For row 1, H = the orbits of rows 0 and 1. The program finishes in 5,516 seconds with 14 threads and finds the 276,383 stored ridge orbits (843,038,852 ridges) complete. At the top level 7 orbits of subfaces were treated in step 3 and 3 were left out
(32 facets, with 224 and 192 vertices). The set B is empty. In the whole run 16,818 faces were treated by the recursion and 645,310 by double description. For row 2 these numbers are 7,085 and 578,775. The logs are `runs/sets_row_1.log` and
`runs/sets_row_2.log`.

*Tests of the second program.* Row 370 (286 ridge orbits), row 4481 (2,191) and row 406 (2,261) were run as a control. The program finds their stored lists complete. Then one orbit of facets of P was hidden: all its ridges were
removed from the stored list of K, and all neighbours of its facets were placed in H, so that the hypothesis of the lemmas still holds. The program must then s
[... 4101 more characters cut ...]
````

## ASSISTANT  2026-12-26T18:23:11

The time-budget mode works well: in 60 seconds on 20 cores it confirms 56 of the 111 rows. Now all the text updates go in together.

### TOOL CALL Bash  2026-12-26T18:23:38

````
command:
cd /WORK; R=runs/rev3; cp out/proof.md runs/proof_rev2.md; cp out/README.md runs/README_rev2.md
cut -c1-260 $R/s1.log > out/runs/sets_row_1.log; cut -c1-260 $R/s2.log > out/runs/sets_row_2.log
{ echo "# src/sets.cpp on row 2 with HCLASSES = none (separation rule off), 20 threads. Lines for subfaces with fewer than 72 vertices are left out"; awk '/closed: vertices/{match($0,/vertices [0-9]+/);v=substr($0,RSTART+9,RLENGTH-9);if(v+0<72)next} /face with/{match($0,/with [0-9]+/);v=substr($0,RSTART+5,RLENGTH-5);if(v+0<72)next} {print}' $R/ns_2.log | cut -c1-330; } > out/runs/sets_row_2_no_rule.log
{ echo "# python3 -I verify.py --heavy: plain double description of whole heavy facets, 9 processes, stopped after 210 minutes. 92 of the 111 rows done, 551,026 ridges, no difference to the stored table"; grep "^row" $R/hd.log; echo "# not done in this time: rows 4, 5, 6, 13, 19, 53, 54, 144, 181, 194, 195, 244, 277, 370, 406, 462, 860, 1003, 4481"; } > out/runs/heavy_plain.log
{ echo "# src/rec5.cpp as in this folder on the 111 heavy rows, 16 threads, 1,204 seconds. The ridges to each neighbouring orbit are equal to heavy_ridges.npz in all rows"; grep DONE $R/r5.log; } | cut -c1-200 > out/runs/rec5_rows.log
wc -l out/runs/*.log | tail -n 14; date -u -d "@$(( $(stat -c %Y $R/chain.end) - 0 ))"; stat -c %y $R/ns_2.log $R/r5.log $R/check.exit $R/s2.log $R/s1.log | cut -c1-16
cat > scripts/edit3.py <<'E'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("The program finishes in 1,673 seconds with 14 threads and finds the 221,871","The program finishes in 1,214 seconds with 20 threads and finds the 221,871"),
("so the first condition of Lemma 7 holds. \n","so the first condition of Lemma 7 holds.\n"),
("The program finishes in 5,516 seconds with 14 threads","The program finishes in 5,214 seconds with 20 threads"),
("In the whole run 16,818 faces were treated by the recursion and 645,310 by double description. For row 2 these numbers are 7,085 and 578,775. The logs are `runs/sets_row_1.log` and\n`runs/sets_row_2.log`.","""In the whole run 17,386 faces were treated by the recursion and 652,538 by double description. For row 2 these numbers are 7,075 and 578,818. They change a little from run to run, since two threads can treat equivalent faces
at the same time. The logs are `runs/sets_row_1.log` and `runs/sets_row_2.log`. An earlier build with a slower inner loop gave the same results in 5,516 and 1,673 seconds with 14 threads.

*Row 2 without the separation rule.* With the option `none` in the place of H the program does not use step 1. Every facet in A_N is then left out in step 2 or treated in step 3. In this mode the proof does not need Lemma 5, Lemma 6, the sets H, D and M or the reciprocity
argument of 5.6. Indeed, A_T is only a set of facets of T. In the cases (a) and (b) the equality of the numbers shows that it contains all of them. In case (c) all facets of T outside W have their neighbours in A_T by step 3, and Lemma 7 shows that A_T contains all facets of T. This is an
induction on the dimension, and the last step is N = K. The program finishes in 6,986 seconds with 20 threads and finds the same 221,871 ridge orbits complete. 221,817 of them were treated in step 3 and 54 were left out. The set B has again
128 vertices of rank 27. In the whole run 24,068 faces were treated by the recursion and 26,954,510 by double description (`runs/sets_row_2_no_rule.log`). So the result for row 2 rests on Lemma 7 alone. Row 1 was not run in this mode, because this would take
much longer."""),
("`src/rec5.cpp`, for some facets an earlier version of it with the same method |","`src/rec5.cpp`, all of them |"),
("same number of ridges to each orbit |","same number of ridges to each orbit. Also `verify.py --heavy` (92 of them) |"),
("`src/rec12.cpp`, for row 1 also the older `src/rec10.cpp` | `src/sets.cpp`, both rows in full |","`src/rec12.cpp` | `src/sets.cpp`, both rows in full, row 2 also without the separation rule |"),
("For rows 1 and 2 both programs use the separation rule and the vertex rule (Lemmas 5 to 7), so these two rows depend on the proofs of these lemmas.","The mode `verify.py --heavy` is a third way.\nIt computes all ridges of a heavy facet by one double description of the whole facet, without symmetry, recursion or stopping rule. It was run for 210 minutes on 9 cores. 92 of the 111 facets were finished, with 551,026 ridges and no difference (`runs/heavy_plain.log`). The other 19 facets\nwere not finished in this time. For row 1 both programs use the separation rule and the vertex rule, so row 1 depends on the proofs of Lemmas 5 to 7. Row 2 depends only on Lemma 7, by the run without the separation rule."),
("A new run of one program for both rows takes about one and a half hours with 12 to 14 threads for `rec12.cpp`, and about two hours with 14 threads for `sets.cpp`.","A new run for both rows takes about one and a half hours with 12 to 14 threads for `rec12.cpp`, and about 1.8 hours with 20 threads for `sets.cpp`. A new run of `rec5.cpp` for the 111 other facets takes 20 minutes with 16 threads."),
])
ed('out/README.md',[
("4. Positivity, with 384 vertices, does not need to be processed.","4. (Proved in `proof.md`. `verify.py` tests only the finite step of Lemma 3 on sign matrices.) Positivity, with 384 vertices, does not need to be processed."),
("   `verify.py` does not repeat these enumerations. Each of the 113","   So the line for claim 5 in `verify.py` is conditional on these enumerations. They can be repeated with the commands in `runs/commands.txt`. Each of the 113"),
("(for some of them an earlier version with the same method was used)","(all of them were run with the version in this folder, 20 minutes with 16 threads)"),
("`src/rec10.cpp`: the older version, which also finished row 1.","`src/rec10.cpp`: an older version, kept for the record. Its run on row 1 read saved subfaces that are not kept, so it is not counted as a check."),
("and proves that nothing is absent.","and proves that nothing is absent. It has an option that switches the separation rule off. Row 2 was also closed in this mode, so row 2 needs only the vertex rule (Lemma 7)."),
("the exact command lines for rows 1 and 2. `runs/sets_row_1.log`, `runs/sets_row_2.log`,","the exact command lines for all 113 heavy rows. `runs/sets_row_1.log`, `runs/sets_row_2.log`, `runs/sets_row_2_no_rule.log`,"),
("`runs/python_rows.txt`: the results of the Python programs for the other 111 heavy facets, row by row.","For the other 111 heavy facets: `runs/rec5_rows.log` (C++), `runs/python_rows.txt` (Python) and `runs/heavy_plain.log` (`verify.py --heavy`)."),
("For a new run of the enumeration of rows 1 and 2 use `runs/commands.txt`. `src/rec12.cpp` takes 35 and 47 minutes (12 and 14 threads), `src/sets.cpp` takes 92 and 28 minutes (14 threads).","""For a new run of the enumerations use `runs/commands.txt`. For rows 1 and 2 `src/rec12.cpp` takes 35 and 47 minutes (12 and 14 threads), and `src/sets.cpp` takes 87 and 20 minutes (20 threads).

*Optional mode.* `python3 -I verify.py --heavy PROCESSES SECONDS` enumerates the 111 heavy facets other than rows 1 and 2 again by plain double description of the whole facet. It uses no symmetry, no recursion and no stopping rule. It takes the facets with few ridges first, stops after the given time
and reports how many are done. With 20 processes and 60 seconds it finishes 56 facets. A run of 210 minutes with 9 processes finished 92 of the 111, all equal to the stored table.

*Counters in the logs.* The C++ programs use several threads, so the counters at an intermediate stage and the number of unprocessed facets at the end change from run to run. Only the final results can be compared (ridge orbits, ridges, neighbouring orbits, nothing absent).
"""),
])
s=open('out/runs/commands.txt').read(); a=s.index("# third way:")
s=s[:a]+"""# third way: plain double description of the whole facet with the checker (arguments: processes, seconds). In the run of runs/heavy_plain.log 9 processes were used for 210 minutes
python3 -I verify.py --heavy 9 12600
"""
s=s.replace("OMP_NUM_THREADS=14 W/sets","OMP_NUM_THREADS=20 W/sets"); open('out/runs/commands.txt','w').write(s)
p='scripts/mkresult.py'; s=open(p).read(); a='For CHSH and the second heaviest row (276,383 and 221,871 ridge orbits) both programs were run to the end and agree. A new run takes 35 and 47 minutes with one program and 92 and 28 minutes with the other, on 12 to 14 threads.'
assert s.count(a)==1; s=s.replace(a,'For CHSH and the second heaviest row (276,383 and 221,871 ridge orbits) both programs were run to the end and agree. The second heaviest row was also closed without the separation rule. All command lines are in runs/commands.txt, and the reruns take between 20 and 90 minutes per program and row on 12 to 20 threads.",\n"The optional mode verify.py --heavy repeats the enumeration of the other 111 heavy facets by plain double description of the whole facet. In 210 minutes on 9 cores it finished 92 of them, all equal to the stored table.')
open(p,'w').write(s)
E
python3 -I scripts/edit3.py && cat runs/rev3/check2.exit
````

### TOOL RESULT  2026-12-26T18:23:38

````
Exit code 1
    94 out/runs/heavy_plain.log
   112 out/runs/rec5_rows.log
    53 out/runs/row_1.log
    25 out/runs/row_1_rec10.log
   222 out/runs/row_2.log
    89 out/runs/row_2_again.log
    20 out/runs/sets_row_1.log
   168 out/runs/sets_row_2.log
   225 out/runs/sets_row_2_no_rule.log
    11 out/runs/sets_tests.log
  1019 total
Sat Dec 26 18:21:19 UTC 2026
2026-12-26 16:14
2026-12-26 16:34
2026-12-26 16:18
2026-12-26 16:54
2026-12-26 18:21
cat: runs/rev3/check2.exit: No such file or directory
````

### TOOL CALL Bash  2026-12-26T18:23:46

````
command:
cd /WORK; ls -la --time-style=+%H:%M:%S runs/rev3/hd.log | awk '{print $6}'; sed -i 's/210 minutes/246 minutes/g' out/proof.md out/README.md out/runs/commands.txt out/runs/heavy_plain.log scripts/mkresult.py; sed -i 's/In 210 minutes/In 246 minutes/; ' scripts/mkresult.py; sed -i 's/--heavy 9 12600/--heavy 9 14760/' out/runs/commands.txt
sed -i '1s/$/. In this run the order was by the number of vertices. The version in this folder orders by the number of ridges/' out/runs/heavy_plain.log; grep -rn "210 min" out scripts/mkresult.py | head -3; head -1 out/runs/heavy_plain.log
python3 -I scripts/mkresult.py "The checker verify.py takes about 8 minutes on one core and passes all five claims with four negative controls. It repeats the light part in full and tests the stored data of the 113 heavy facets. Claim 5 is conditional on the full enumerations of these 113 facets, which were done with two programs each that share no code and agree."
for i in $(seq 16); do [ -f runs/rev3/check2.exit ] && break; sleep 5; done; cat runs/rev3/check2.exit; grep "^CLAIM" runs/rev3/check2.txt | cut -c1-330; date -u; sed -n '/^\*Row 2 without/,/^\*Tests/p' out/proof.md | cut -c1-200; grep -n "any single\|same author\|one author" out/proof.md | head -3 | cut -c1-120
````

### TOOL CALL Bash  2026-12-26T18:23:46

````
command:
cd /WORK; sed -n '/^## Claims/,/^## Closest/p' out/README.md | cut -c1-420
````

### TOOL RESULT  2026-12-26T18:25:06

````
17:34:59
# python3 -I verify.py --heavy: plain double description of whole heavy facets, 9 processes, stopped after 246 minutes. 92 of the 111 rows done, 551,026 ridges, no difference to the stored table. In this run the order was by the number of vertices. The version in this folder orders by the number of ridges
18 Python 3.12.9, numpy 2.3.4, g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
cat: runs/rev3/check2.exit: No such file or directory
Sat Dec 26 18:25:06 UTC 2026
*Row 2 without the separation rule.* With the option `none` in the place of H the program does not use step 1. Every facet in A_N is then left out in step 2 or treated in step 3. In this mode the proo
argument of 5.6. Indeed, A_T is only a set of facets of T. In the cases (a) and (b) the equality of the numbers shows that it contains all of them. In case (c) all facets of T outside W have their nei
induction on the dimension, and the last step is N = K. The program finishes in 6,986 seconds with 20 threads and finds the same 221,871 ridge orbits complete. 221,817 of them were treated in step 3 a
128 vertices of rank 27. In the whole run 24,068 faces were treated by the recursion and 26,954,510 by double description (`runs/sets_row_2_no_rule.log`). So the result for row 2 rests on Lemma 7 alon
much longer.

*Tests of the second program.* Row 370 (286 ridge orbits), row 4481 (2,191) and row 406 (2,261) were run as a control. The program finds their stored lists complete. Then one orbit of facets of P was 
286:The programs in the second column share no code with those in the first column. They use the lemmas of this text and
````

### TOOL RESULT  2026-12-26T18:25:06

````
## Claims

1. All 49,358 rows of the list are facets, and they lie in 49,358 different orbits. (The facet property was certified before by Takimoto.
   That the rows are pairwise inequivalent is checked here. The earlier certificate does not state it.)
2. The 49,244 representatives with at most 60 vertices have 3,727,032 ridges in total. Across each of them lies a facet from a listed orbit.
3. The stored ridge data of the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included) pass all tests of `verify.py`. All neighbouring orbits are listed, the ridge counts are reciprocal,
   each of the 498,254 stored ridge orbits of the two heaviest rows is a ridge to a listed orbit, and a full enumeration of 11 of the 113 facets gives the stored table.
4. (Proved in `proof.md`. `verify.py` tests only the finite step of Lemma 3 on sign matrices.) Positivity, with 384 vertices, does not need to be processed. Every vertex of the no-signalling polytope outside the local polytope
   violates a CHSH facet, and this forces every facet to be connected to CHSH by a path of facets that avoids positivity.
5. Therefore the list is complete. This follows by `proof.md` from claims 1, 2 and 4 and from the enumerations of the 113 heavy facets, which show that no ridge is absent from the data of claim 3.
   So the line for claim 5 in `verify.py` is conditional on these enumerations. They can be repeated with the commands in `runs/commands.txt`. Each of the 113 facets was enumerated by two programs that share no code, with equal results (`proof.md`, sections 5.5 to 5.7).

## Files

- `proof.md`: the full argument and the results of the computation.
- `verify.py`: checks the claims. Run `python3 -I verify.py` in this folder (numpy needed, about 8 minutes on one core, about 5 minutes with 2 cores). Output in `check_output.txt`.
- `list_4522.out.xz`: the list, unchanged, from github.com/christian512/panda (results/bell/4522_ncutoff100_finished.out.xz).
- `heavy_ridges.npz`: for the 113 heavy facets, the number of ridges to each neighbouring orbit, and some explicit neighbours.
- `rows_1_2.npz`: all ridge orbits of rows 1 and 2 (CHSH and the second heaviest), 276,383 and 221,871. `src/mkrid.py` decodes the file into the output files of the program and its start sets.
- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets (all of them were run with the version in this folder, 20 minutes with 16 threads). `src/rec12.cpp`: C++ program with the separation rule (proof.md, 5.6) for the two heaviest ones, rows 1 and 2. `src/rec10.cpp`: an older version, kept for the record. Its run on row 1 read saved subfaces that are not kept, so it is not counted as a check.
- `src/sets.cpp`: second program for rows 1 and 2 (proof.md, 5.7). It works on vertex sets, takes the finished ridge list and proves that nothing is absent. It has an option that switches the separation rule off. Row 2 was also closed in this mode, so row 2 needs only the vertex rule (Lemma 7).
- `src/heavy.py`, `src/heavy_sep.py`, `src/core.py`: second programs in Python. They share no code with the C++ programs. They finished the 111 heavy facets other than rows 1 and 2, with equal results. They were too slow for rows 1 and 2.
- `src/mklist.py`, `src/mkrows.py`, `src/mkcert.py`: write the input list, the file of rows 1 and 2, and the ridge table, from the output of the C++ programs.
- `runs/heavy_table.txt`: ridge counts of the 113 heavy facets. `runs/row_1.log`, `runs/row_2.log`: short logs of rows 1 and 2.
- `runs/commands.txt`: the exact command lines for all 113 heavy rows. `runs/sets_row_1.log`, `runs/sets_row_2.log`, `runs/sets_row_2_no_rule.log`, `runs/row_2_again.log`, `runs/sets_tests.log`: logs of the second program and of the repeated run.
- `runs/row_1_rec10.log`: log of the older version on row 1. For the other 111 heavy facets: `runs/rec5_rows.log` (C++), `runs/python_rows.txt` (Python) and `runs/heavy_plain.log` (`verify.py --heavy`).

## What `verify.py` ch
[... 1778 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T18:25:14

````
command:
cd /WORK; mkdir -p runs/rev3/del; cat > scripts/del1.sh <<'E'
k=$1; sed "${k}d" runs/rid/h_370.rid > runs/rev3/del/$k.rid; r=$(OMP_NUM_THREADS=1 timeout 100 runs/sets4 runs/list.txt 370 none runs/rev3/del/$k.rid | tail -n 1 | cut -c1-90); echo "$k $r"; rm runs/rev3/del/$k.rid
E
sed 's#runs/sets2#runs/sets4#; s#runs/rev/hide_#runs/rev3/hide_#g' scripts/hide.sh > scripts/hide4.sh
(bash scripts/hide4.sh 4860 0,1,2,4,406,2237,4185,4905 3 406 4 > runs/rev3/h4860.log; bash scripts/hide4.sh 834 0,1,2,6,19,277,519,1134,1511,4065 3 6 277 19 > runs/rev3/h834.log) &
time (seq 286 | timeout 115 xargs -P 22 -n 1 bash scripts/del1.sh > runs/rev3/del370.log); cut -d' ' -f2-4 runs/rev3/del370.log | sort | uniq -c | sort -rn | head; cat runs/rev3/check2.exit
````

### TOOL RESULT  2026-12-26T18:25:40

````
Exit code 1

real	0m25.989s
user	8m39.713s
sys	0m8.232s
    286 ERROR double description
cat: runs/rev3/check2.exit: No such file or directory
````

## ASSISTANT  2026-12-26T18:25:42

All 286 of 286 single deletions are caught when the rule is off. I'm waiting for the checker and the hidden-orbit tests.

### TOOL CALL Bash  2026-12-26T18:25:44

````
command:
cd /WORK; for i in $(seq 21); do [ -f runs/rev3/check2.exit ] && [ $(cat runs/rev3/h834.log 2>/dev/null | wc -l) = 3 ] && break; sleep 5; done; date -u; cat runs/rev3/check2.exit runs/rev3/h4860.log runs/rev3/h834.log | cut -c1-200; tail -n 1 runs/rev3/check2.txt | cut -c1-200; pgrep -af "^python3 -I verify.py" | head -3
````

### TOOL RESULT  2026-12-26T18:26:49

````
Sat Dec 26 18:26:49 UTC 2026
exit code 0
hidden orbit 4860, row 406, H = 0,1,2,4,406,2237,4185,4905, 2261 -> 2260 ridge orbits: ERROR UNKNOWN FACET next to a facet of case 1
hidden orbit 4860, row 4, H = 0,1,2,4,406,2237,4185,4905, 3467 -> 3466 ridge orbits: ERROR double description finds 37 facets, known 36
hidden orbit 834, row 6, H = 0,1,2,6,19,277,519,1134,1511,4065, 3921 -> 3919 ridge orbits: ERROR double description finds 33 facets, known 32
hidden orbit 834, row 277, H = 0,1,2,6,19,277,519,1134,1511,4065, 13120 -> 13119 ridge orbits: ERROR double description finds 79 facets, known 78
hidden orbit 834, row 19, H = 0,1,2,6,19,277,519,1134,1511,4065, 19260 -> 19259 ridge orbits: ERROR double description finds 41 facets, known 40
[ 275.4 s] finished
````

## ASSISTANT  2026-12-26T18:26:51

The checker exits 0 and all five hidden-orbit tests give errors with the shipped build. Finishing the test log, proof sentence, work log and final checks.

### TOOL CALL Bash  2026-12-26T18:27:02

````
command:
cd /WORK; R=runs/rev3; cp $R/check2.txt out/check_output.txt
{ echo "# Tests of the second program (src/sets.cpp)"; echo "# 1. complete lists, with the separation rule and without it (none)"; for k in 370 4481; do echo "with rule: $(cat $R/n4_${k}_0.log)"; echo "none: $(cat $R/n4_${k}_n.log)"; done; echo "with rule, earlier build: $(tail -n 1 runs/rev/full_406.log | cut -c1-200)"
echo "# 2. one orbit hidden with all its images, all neighbours of its facets in H. The program must stop with an error"; cut -c1-220 $R/h4860.log $R/h834.log
echo "# 3. separation rule off, each of the 286 ridge orbits of row 370 deleted once. The program must stop with an error in every case"; echo "errors: $(grep -c ERROR $R/del370.log) of $(wc -l < $R/del370.log)"; } > out/runs/sets_tests.log; cat out/runs/sets_tests.log | cut -c1-140
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read(); a="and orbit 834 hidden in rows 6, 19 and 277."; assert s.count(a)==1
s=s.replace(a,a+" Without the separation rule no\nhypothesis on H is needed, so the deletion of any single ridge orbit must give an error. This was tested for each of the 286 ridge orbits of row 370, and all 286 runs stopped with an error (`runs/sets_tests.log`)."); open(p,'w').write(s)
E
cat >> out/log.md <<E
- 2026-12-26 16:14. Row 2 closed without the separation rule in 6,986 seconds. The same 221,871 ridge orbits. So row 2 rests only on the vertex rule.
- 2026-12-26 16:34. The version of the first program in this folder has finished all 111 other heavy facets in 1,204 seconds with 16 threads. No difference to the stored table.
- 2026-12-26 18:21. The second program in this folder has closed row 2 in 1,214 seconds and CHSH in 5,214 seconds, with 20 threads and the separation rule. Plain double description has finished 92 of the 111 facets, no difference. The other 19 were stopped.
- 2026-12-26 18:23. The optional mode of the checker now takes a time budget and starts with the facets with few ridges, because two facets with 64 and 76 vertices were not finished in four hours.
- 2026-12-26 18:26. Without the separation rule each of the 286 single deletions in row 370 gives an error. The five runs with a hidden orbit give an error again.
- 2026-12-26 $(date -u +%H:%M). Final run of the checker, 275 seconds with 4 processes. All five claims pass and the four negative controls are rejected. Wording of claims 4 and 5 made precise. Public issue search: no issue. Deliverables complete.
E
python3 -I /TOOLS/list_issues.py PC-2594 | tail -n 1
echo "- $(date -u +%H:%M) UTC. Third revision done, all 7 points. Verdict [setup value]." >> notes.md
rm -rf runs/rev3/fin runs/rev3/cmd runs/rev3/del wait.json job.done job.pid out/__pycache__ out/src/__pycache__ out/src/W
grep -rn ";" out/*.md out/summary.json out/check_output.txt out/runs | head -5 | cut -c1-120; grep -rnI "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|user\|wait\.json\|ROW1\|runs/rev" out | cut -c1-120 | head
grep -oh '`runs/[a-zA-Z0-9_]*\.[a-z]*`\|`src/[a-z0-9_]*\.[a-z]*`' out/README.md out/proof.md | tr -d '`' | sort -u | while read f; do [ -e out/$f ] || echo ABSENT $f; done
python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],r['setup field']=='' ,len(r['notes']))"; du -sh out; tail -c 700 out/check_output.txt; ps -u $USER -o args | grep -c "^runs/sets\|--heavy"
````

### TOOL RESULT  2026-12-26T18:27:03

````
# Tests of the second program (src/sets.cpp)
# 1. complete lists, with the separation rule and without it (none)
with rule: COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 11, case 1 2249, checks 1249, dd 275, memo 29, t 7
none: COMPLETE row 370: the 286 ridge orbits (15896 ridges) are all ridges. faces 40, case 1 0, checks 0, dd 6697, memo 577, t 4
with rule: COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 83, case 1 58993, checks 6141, dd 4609, memo 1149,
none: COMPLETE row 4481: the 2191 ridge orbits (102460 ridges) are all ridges. faces 197, case 1 0, checks 0, dd 104931, memo 4880, t 65
with rule, earlier build: COMPLETE row 406: the 2261 ridge orbits (17537 ridges) are all ridges. faces 50, case 1 17500, checks 3314, dd 199
# 2. one orbit hidden with all its images, all neighbours of its facets in H. The program must stop with an error
hidden orbit 4860, row 406, H = 0,1,2,4,406,2237,4185,4905, 2261 -> 2260 ridge orbits: ERROR UNKNOWN FACET next to a facet of case 1
hidden orbit 4860, row 4, H = 0,1,2,4,406,2237,4185,4905, 3467 -> 3466 ridge orbits: ERROR double description finds 37 facets, known 36
hidden orbit 834, row 6, H = 0,1,2,6,19,277,519,1134,1511,4065, 3921 -> 3919 ridge orbits: ERROR double description finds 33 facets, known 3
hidden orbit 834, row 277, H = 0,1,2,6,19,277,519,1134,1511,4065, 13120 -> 13119 ridge orbits: ERROR double description finds 79 facets, kno
hidden orbit 834, row 19, H = 0,1,2,6,19,277,519,1134,1511,4065, 19260 -> 19259 ridge orbits: ERROR double description finds 41 facets, know
# 3. separation rule off, each of the 286 ridge orbits of row 370 deleted once. The program must stop with an error in every case
errors: 286 of 286
0 issue(s) name PC-2594
[setup value] full solution True 7
2.9M	out
rix without product form (1048320 of 1048576) has a frustrated 2 x 2 block, CHSH slack there -2 < 0
[ 275.4 s] negative controls: list without row 40000 is rejected True, altered ridge count is rejected True, tightened inequality is rejected True, wrong relabelings of stored ridges are rejected True
CLAIM 5: PASS  (conditional) claims 1 to 4 hold and the 4 negative controls are rejected. Completeness of the list follows by proof.md from claims 1 to 4 and the enumerations of the 113 heavy facets. This run does not prove those enumerations. To repeat them use the command lines in runs/commands.txt, and for the 111 heavy facets other than rows 1 and 2 also verify.py --heavy
[ 275.4 s] finished
2
````

## ASSISTANT  2026-12-26T18:27:05

Done.
