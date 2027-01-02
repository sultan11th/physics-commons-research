# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91741. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-02T06:05:25 to 2027-01-02T06:26:09.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-02T06:05:25

[Instruction text removed. It starts the work on PC-91741 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-02T06:05:27

````
command:
cd /WORK/PC-9019572; date -u; ls -la . input; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-9019572 | head -40
````

### TOOL RESULT  2027-01-02T06:05:28

````
Sat Jan  2 06:05:27 UTC 2027
.:
total 236
drwxrwxr-x    6 user user  4096 Jan  2 06:05 .
drwxrwxr-x 2219 user user 73728 Jan  2 06:05 ..
-rw-rw-r--    1 user user  6277 Jan  2 06:05 notes_statement.md
drwxrwxr-x    3 user user  4096 Jan  2 05:57 dl
drwxrwxr-x    2 user user  4096 Jan  2 05:53 input
drwxrwxr-x    2 user user  4096 Jan  2 06:05 out
-rw-rw-r--    1 user user  4460 Jan  2 06:05 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  2 06:05 notes_literature.md
-rw-rw-r--    1 user user  3883 Jan  2 05:57 probe_cone.py
-rw-rw-r--    1 user user   816 Jan  2 06:01 probe_moves.py
-rw-rw-r--    1 user user   906 Jan  2 06:02 probe_moves2.py
-rwxrwxr-x    1 user user 17136 Jan  2 06:01 probe_split
-rw-rw-r--    1 user user  2106 Jan  2 06:01 probe_split.cpp
-rwxrwxr-x    1 user user 21232 Jan  2 06:01 probe_split2
-rw-rw-r--    1 user user  2497 Jan  2 06:01 probe_split2.cpp
-rwxrwxr-x    1 user user 21488 Jan  2 06:02 probe_split3
-rw-rw-r--    1 user user  2544 Jan  2 06:02 probe_split3.cpp
drwxrwxr-x    2 user user  4096 Jan  2 06:02 runs
-rw-rw-r--    1 user user     0 Jan  2 06:05 setup_record.json.lock

input:
total 40
drwxrwxr-x 2 user user 4096 Jan  2 05:53 .
drwxrwxr-x 6 user user 4096 Jan  2 06:05 ..
-rw-rw-r-- 1 user user    2 Jan  2 05:53 accepted_results.json
-rw-rw-r-- 1 user user 6455 Jan  2 05:53 problem.json
-rw-rw-r-- 1 user user 1028 Jan  2 05:53 proposal_comments.md
-rw-rw-r-- 1 user user 6476 Jan  2 05:53 proposal_issue.md
-rw-rw-r-- 1 user user   70 Jan  2 05:53 related_index.md
-rw-rw-r-- 1 user user    2 Jan  2 05:53 related_issues.json
   56   789  4460 notes_plan.md
   64  1123  6277 notes_statement.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
    8   977  6455 input/problem.json
   16   173  1028 input/proposal_comments.md
   78  1044  6476 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  228  4225 25317 total
0 issue(s) name PC-9019572
````

### TOOL CALL Bash  2027-01-02T06:05:28

````
command:
cd /WORK/PC-9019572; cat notes_plan.md; head -c 14000 notes_statement.md
````

### TOOL RESULT  2027-01-02T06:05:28

````
[setup line removed]

# Main target
Part (a), answer YES. Theorem to prove: on the octahedral sphere with 4n^2+2 vertices, for the three-class majority rule started from 0, there are
explicit p_0, c > 0 such that for all p <= p_0, n, adversaries with P(A in E) <= p^|A|, vertices and t <= e^{cn}, P(value 1) <= 1/4.
The issue says "An answer to either part counts", so (a) alone is a whole answer. Part (b) is not needed (no work done on it).

# What counts as settled
A complete proof with explicit p_0 and c (the issue asks for them), true e^{cn} (not e^{c n^beta}), all n including small n, the degree-four
vertices included, only the stated noise condition used (no independence).

# Routes
Route 1 (best): Toom/Gacs explanation tree with a size functional that lives on the 240 degree cone around a degree-four vertex.
1. Error at a non-noise vertex gives errors at 2 of its 3 voters (at a degree-four vertex: at 1 of its 2 neighbour voters at least). Routine.
2. Four global functions L1, L2, M_A, M_B on the cone and G = L1(x1)+L2(x2)+min(0,M_A(yA),M_B(yB)). G = 0 at every point. Routine, checked.
3. Going one step back in time G grows by at least 1, except 0 in one apex case that cannot repeat at once. Routine, checked.
4. Backward shadows of fork-connected clusters are fork-connected, also at the apex. Routine, checked.
5. Splitting lemma (replaces Gacs Lemma 3.26). Finite case analysis of linear inequalities. OPEN in writing, checked numerically.
6. Entropy: O(1) per tree edge, plus O(log size) when a mark is dropped on the smaller side of a split at the apex. Sum of log min over binary
   merges is O(number of noise points). Plausible, to be written. OPEN in writing.
7. From cone to sphere: first time a cluster of size >= delta n appears, union bound over space-time. Change of cone chart needs care
   (log n entropy, at most once per about n/10 steps). OPEN in writing, idea in notes_statement.md.
Route 2: sparse-set renormalisation with linear erosion on the cone (the two-sided region {max(L1,L2) <= r} shrinks at speed 1/2). Every step is
   routine, but it gives only e^{c n^beta} with beta < 1. NOT enough for the question. Use only as a sanity check.
Route 3: lift clusters to the universal cover of the punctured cone. There the three linear functions survive and the flat proof is verbatim. Open
   step: clusters that pass through the apex. Route 1 was found as the way round this. Keep it as an alternative for the region far from the apex.

# Probe
- probe_cone.py, 4 runs of 60,000 random clusters: subadditivity of the max version of G never fails, backward gain is never negative, no backward
  shadow is disconnected, a fork pair has size at most 3/2.
- probe_moves.py: G = 0 at all 1105 points. Two move failures, both for M_A or M_B at the apex neighbour on the opposite ray (loss 1/2, gain of L1+L2 is 1).
- probe_split.cpp: FIRST form of the splitting lemma (every mark labelled on both sides) is FALSE. It fails when the junction is at or near the apex.
- probe_split3.cpp: CORRECTED form (drop marks on the side of smaller size, label all marks on the other) has 0 failures, exhaustive for radius 3
  (68 million splits) and random for radius 6, 12, 30 (56 million each).
- No counterexample mechanism was seen. A whole wrong face survives, but it has size of order n, which costs e^{-cn}.

# The bar
- Flat lattice: Toom's theorem. Proofs in arXiv:2105.05968 (Gacs) and arXiv:2202.10999 (Swart, Szabo, Toninelli).
- arXiv:2501.09660 treats countable groups. The sphere is not a group and has no translation invariance.
- arXiv:1809.10145: Sweep Rule on locally Euclidean lattices, needs a sweep direction.
- Two searches found nothing on Toom-type rules on a sphere or near a curvature defect.

# Open statement
Issue text: "We know no proof that it protects the bit on the sphere, and no rule for (b)." The question is newly posed there. None found in a paper.

# Risks
- Steps 5 to 7 are not proved yet. Numerical
[... 6736 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T06:05:29

````
command:
cd /WORK/PC-9019572; head -c 14000 notes_literature.md; ls [agent-state path redacted]
````

### TOOL RESULT  2027-01-02T06:05:29

````
The search for earlier work is still running (started 2027-01-02 06:05 UTC).
````

### TOOL CALL Bash  2027-01-02T06:05:32

````
command:
cd /WORK/PC-9019572; cat input/proposal_issue.md input/proposal_comments.md; ls -la dl dl/* | head; ls /PAPERS | grep -E "2105|2202.10999|2501.09660"
````

### TOOL RESULT  2027-01-02T06:05:32

````
# [Newly posed problem] Can cells on a sphere protect one bit against one-sided noise without a built-in direction?

### Origin

Newly posed from my own research

### Field

Statistical physics, nonequilibrium memories and cellular automata

### Statement

Divide each face of an octahedron into $n^2$ triangles. The result is a triangulated sphere with $4n^2+2$ vertices, six of degree four and the others of degree six. Up to naming, its vertices have a unique division into three classes $C_0,C_1,C_2$ such that neighbours lie in different classes. Each vertex holds 0 or 1.

At step $t$ all vertices of $C_{t \bmod 3}$ are updated together. Each takes the majority value among its neighbours in the class updated before. A vertex of degree six has three of them. A vertex of degree four has two, and its own old value is the third vote. Then noise acts. The set $E$ of pairs (vertex, step) where it acts is random, with $P(A\subseteq E)\le p^{|A|}$ for every finite set $A$ of pairs. At those pairs an adversary who knows the whole history chooses the value.

**(a)** Start with 0 everywhere. Are there constants $p_0,c>0$ such that for all $p\le p_0$, all $n$, all adversaries, all vertices and all $t\le e^{cn}$ the value 1 has probability at most $1/4$? The rule is monotone, so the worst adversary always writes 1.

**(b)** Replace the octahedron by the icosahedron. It has twelve vertices of degree five, and the three classes no longer exist. Is there a finite set $S$ of cell states, a reading map from $S$ to the two bits, one start state for each bit and one synchronous update rule with the following property? The rule is the same for all $n$, vertices and times. It depends only on a vertex's own state, the multiset of its neighbours' states and fresh private coin flips. There are constants $p_0,c>0$ such that for both bits, all $n$, all $p\le p_0$ and all $t\le e^{cn}$ each vertex reads the wrong bit with probability at most $1/4$. The noise is as above. The adversary may write any state and knows past coin flips but no future ones.

An answer to either part counts.

### Best known result

On a flat periodic grid Toom's rule, the majority of a cell and its northern and eastern neighbours, protects a bit against this noise for a time exponential in $n$. Accepted results on [PC-90643](https://openrsi.foundation/openrsi-physics/commons/p/PC-090643/) bound its critical noise. Toom's rule needs a direction that is the same everywhere, and a sphere has no such direction field. If north and east are taken from latitude and longitude, a polar cap of errors never shrinks, and one-sided noise makes it grow.

The rule in (a) needs no direction. On a flat patch the three voters always form the same triangle around the updated vertex. We know no proof that it protects the bit on the sphere, and no rule for (b).

### What has been tried

* One whole face of errors never disappears without noise, because two of the three voters of a vertex on an edge of the face lie in the face. So large errors can survive.
* Smaller errors do disappear. Without noise every error set inside a ball of radius 3, 5, 7 and 11 dies out at $n=6,9,12$ and $18$, for every centre and every phase.
* With noise that writes 1 at rate 0.05, the share of wrong cells after 30,000 steps was 0.08 at $n=12$ and 0.07 at $n=24$. At rate 0.06 the wrong value took over. One run each.
* Starting from one wrong face, noise at rate 0.01 spread the error over the whole sphere at $n=6,12$ and $24$.
* Toom's contour argument uses linear functions defined on the whole grid. The six special vertices destroy them. Contours have been extended to general countable sets (Swart, Szabó and Toninelli), which may help. We did not find a proof or an adversary that defeats the rule at every $p$.

### Why it matters

Any memory kept on a closed surface by local repair meets this obstruction. The question is whether the topology of the sphere costs reliability. It came up in our work on [Observer Patch Holograp
[... 4106 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T06:05:32

````
command:
cd /WORK/; sed -n 340,740p /PAPERS/2105.05968.txt | cut -c1-900
````

### TOOL RESULT  2027-01-02T06:05:32

````
If $\varepsilon$ is small enough to make $16r^{8}\varepsilon<1/2$ then this is $<4r\varepsilon$.

In the case $\mathbb{C}\not=\mathbb{C}^{\prime}$ this estimate bounds only the probability
of $\xi^{\prime}(u)=1,\ |\mathrm{Expl}(u,\xi^{\prime})|\leq m$, since otherwise the events
$w\in\mathrm{Noise}^{\prime}$ are not necessarily independent for $w\in F$.
Let us estimate the probability that an explanation $\mathrm{Expl}(u,\xi^{\prime})$
has $m$ or more nodes.
It follows from the Tree Separator Theorem that $\mathrm{Expl}$ has a
subtree $T$ with weight $n^{\prime}$ where $m/12\leq n^{\prime}\leq m/4$, and at most
$m$ nodes.
Since $T$ is connected, no two of its nodes can have the same
projection.
Therefore for a fixed tree of this kind, for each node of weight 1
the events that they belong to $\mathrm{Noise}^{\prime}$ are independent.
Hence for each tree $T$ of these sizes, the probability that $T$ is
such a subtree of $\mathrm{Expl}$ is at most $\varepsilon^{m/12}$.
To get the probability that there is such a subtree we multiply by
the number of such subtrees.
An upper bound on the number of places for the root is $tm^{2}N$.
An upper bound on the number of trees from a given root is obtained
from the Tree Counting Lemma.
Hence

$\Prob\mathopen{\{}\mskip 1.0mu|\mathrm{Expl}(u,\xi^{\prime})|>m\mskip 1.0mu\mathclose{\}}\leq 2rtm^{2}N\cdot(2r^{2}\varepsilon^{1/12})^{m}.$

## 3 The existence of small explanation trees

### 3.1 Some geometrical facts

Let us introduce some geometrical concepts.

###### Definition 3.19 .

Three linear functionals are defined as follows for $v=(x,y,z,t)$.

$L_{1}(v)=-x-t/3,\qquad L_{2}(v)=-y-t/3,\qquad L_{3}(v)=x+y+2t/3.$

Notice $L_{1}(v)+L_{2}(v)+L_{3}(v)=0$.

###### Definition 3.20 .

For a set $S$, we write

$\mathrm{Size}(S)=\sum_{i=1}^{3}\max_{v\in S}L_{i}(v).$

Notice that for a point $v$ we have $\mathrm{Size}(\mathopen{\{}v\mathclose{\}})=0$.

###### Definition 3.21 .

A set $\mathcal{S}=\mathopen{\{}S_{1},\ldots,S_{n}\mathclose{\}}$ of sets is connected by
intersection if the graph $G(\mathcal{S})$ is connected which we obtain by
introducing an edge between $S_{i}$ and $S_{j}$ whenever
$S_{i}\cap S_{j}\not=\emptyset$.

###### Definition 3.22 .

A spanned set is an object $\mathbb{P}=(P,v_{1},v_{2},v_{3})$ where $P$ is
a space-time set and $v_{i}\in P$.
The points $v_{i}$ are the poles of $\mathbb{P}$, and $P$ is its base set .
We define $\mathrm{Span}(\mathbb{P})$ as $\sum_{i=1}^{3}L_{i}(v_{i})$.

###### Remark 3.23 .

As said in the introduction, this paper is an exposition of Toom’s more general proof in [ 3 ] ,
specialized to the case of the construction in [ 2 ] .
Some of the terminology is taken from [ 1 ] , and differs from the one in [ 3 ] .
What is called a spanned set here is called a “polar” in [ 3 ] , and its span is called its “extent” there.
In our definition of $L_{i}$ the terms depending on $t$ play no role, they just make
the exposition compatible with [ 3 ] .

###### Lemma 3.24 (Spanned Set Creation) .

If $P$ is a set then there is a spanned set $(P,v_{1},v_{2},v_{3})$ on $P$
with $\mathrm{Span}(\mathbb{P})=\mathrm{Size}(P)$.

###### Proof 3.25 .

Assign $v_{i}$ to a point of the set $P$ in which $L_{i}$ is maximal.

The following lemma is our main tool.

###### Lemma 3.26 (Spanning) .

Let $\mathbb{L}=(L,u_{1},u_{2},u_{3})$ be a spanned set and $\mathcal{M}$ be a set of
subsets of $L$ connected by intersection, whose union covers the poles of $\mathbb{L}$.
Then there is a set $\mathopen{\{}\mathbb{M}_{1},\dots,\mathbb{M}_{n}\mathclose{\}}$ of spanned sets whose
base sets $M_{i}$ are elements of $\mathcal{M}$, such that the following holds.
Let $M^{\prime}_{i}$ be the set of poles of $\mathbb{M}_{i}$.

a)

$\mathrm{Span}(\mathbb{L})=\sum_{i}\mathrm{Span}(\mathbb{M}_{i})$.

b)

The union of the sets $M^{\prime}_{j}$ covers the set of poles of $\mathbb{L}$.

c)

The system $\mathopen{\{}M^{\prime}_{1},\ldots,M^{\prime}_{n}\mathclose{\}}$ is a minimal system
connected by inters
[... 12188 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T06:09:24

````
command:
cd /WORK/PC-9019572; mkdir -p out/src out/runs
cat > notes.md <<'E'
# notes (2027-01-02)
KEY IDEA (replaces plan steps 5-7): S=octahedral sphere. Edge class i -> i+1 = plus edge. Triangle = directed cycle of 3 plus edges. Labels Z_3 on plus edges,
phi, phi+eps, phi+2eps (eps=orientation). X = labelled triangles glued along equal labels: 3-fold branched cover, deg 6 -> 3 x deg 6, deg 4 -> one vertex deg 12.
X~ = universal cover. L_i changes by 2 on plus edge of label i, -1 otherwise. Closed on triangles, so global on X~, sum L_i = 0.
Voter y->x label l: L_i(y)=L_i(x)+1 for i != l. Deg 6: 2 wrong voters, different labels, ok. Apex: ONE wrong base voter lifts to voters of all 3 labels. ok.
So Gacs explanation tree verbatim on X~ x time: N noise (distinct in X~), forks F=N-1, arrows <= 3F. Gain 3 per refinement, fork span <= 3.
Spanning lemma: tree tau of clusters and forks, pole_i(R)=exit point toward R_i, pole_i(fork)=endpoint nearer R_i. Each edge contributes sum_i L_i(y)+L_i(y')=0.
Sphere: cut spanning tree into pieces with k..3k-2 edges, one has noise > edges/4. Piece with 2M < n/3 lies over the open star {x>0} of one apex, lift there
is a disc of 3 sheets, so noise/3 distinct. Count 2*96^M. q=96 p^(1/12). Union over (4n^2+2)(t+1). p0=1e-30, c=1/50. n<=1000: no noise at all w.h.p.
Off-phase noise (pair where vertex is not updated) matters only for the last reading: +2p.
E
date -u; head -60 notes_literature.md | cut -c1-1500; python3 -c "import numpy,mpmath,sys;print(sys.version,numpy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2027-01-02T06:09:24

````
Sat Jan  2 06:09:24 UTC 2027
The search for earlier work is still running (started 2027-01-02 06:05 UTC).
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.4.1
````

### TOOL CALL Write  2027-01-02T06:10:39

````
file_path:
/WORK/PC-9019572/out/verify.py

content:
#!/usr/bin/env python3
"""Checks for proof.md. Standard library only, exact integer and rational arithmetic.
Run:  python3 -I verify.py      (from inside out/)

What the program tests is finite. The theorem for all n rests on the written proof.
"""
import random
import sys
import time
from collections import deque
from fractions import Fraction as Fr

T0 = time.time()
OK = {}


def need(cond, msg):
    if not cond:
        raise AssertionError(msg)


# ------------------------------------------------------------------ the sphere
class Sphere:
    """Vertices: integer points with |x|+|y|+|z| = n. Class = |x|-|y| mod 3."""

    def __init__(self, n):
        self.n = n
        ids = {}
        pts = []

        def vid(p):
            if p not in ids:
                ids[p] = len(pts)
                pts.append(p)
            return ids[p]

        tris = []
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    def P(a, b, c):
                        return vid((sx * a, sy * b, sz * c))
                    for a in range(n):
                        for b in range(n - a):
                            c = n - 1 - a - b
                            tris.append((P(a + 1, b, c), P(a, b + 1, c), P(a, b, c + 1)))
                    for a in range(n - 1):
                        for b in range(n - 1 - a):
                            c = n - 2 - a - b
                            tris.append((P(a, b + 1, c + 1), P(a + 1, b, c + 1), P(a + 1, b + 1, c)))
        self.pts = pts
        self.cls = [(abs(p[0]) - abs(p[1])) % 3 for p in pts]
        self.tris = []
        self.eps = []
        for t in tris:
            t = tuple(sorted(t, key=lambda v: self.cls[v]))
            need([self.cls[v] for v in t] == [0, 1, 2], "classes not proper")
            a, b, c = (pts[v] for v in t)
            det = (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                   + a[2] * (b[0] * c[1] - b[1] * c[0]))
            need(det != 0, "degenerate")
            self.tris.append(t)
            self.eps.append(1 if det > 0 else -1)
        nb = [set() for _ in pts]
        for t in self.tris:
            for i in range(3):
                nb[t[i]].add(t[(i + 1) % 3])
                nb[t[(i + 1) % 3]].add(t[i])
        self.nb = nb
        # voters: neighbours of the class updated before
        self.vot = [[w for w in sorted(nb[v]) if self.cls[w] == (self.cls[v] - 1) % 3]
                    for v in range(len(pts))]


# ------------------------------------------------- the 3-fold branched cover X
class Cover:
    """Triangles (T,phi). The plus edge class i -> i+1 of T has label phi + i*eps(T).
    Two labelled triangles are glued along a base edge when its labels agree.
    star[v] = counterclockwise list of (other end, label, sign, base edge),
    sign +1 if the plus edge leaves v, -1 if it enters v (then the other end is a voter)."""

    def __init__(self, S):
        self.S = S
        side = {}
        for T, t in enumerate(S.tris):
            for phi in range(3):
                for i in range(3):
                    lab = (phi + i * S.eps[T]) % 3
                    side.setdefault((t[i], t[(i + 1) % 3], lab), []).append((T, phi))
        need(all(len(v) == 2 for v in side.values()), "not a closed surface")
        self.nedges = len(side)
        self.ntris = 3 * len(S.tris)
        corner = {}
        self.base = []
        raw = []
        for T, t in enumerate(S.tris):
            for phi in range(3):
                for i in range(3):
                    if (T, phi, i) in corner:
                        continue
                    me = len(raw)
                    st = []
                    cur = (T, phi)
                    while (cur[0], cur[1], i) not in corner:
                        corner[(cur[0], cur[1], i)] = me
                        TT, ph = cur
                        tt, ep = S.tris[TT], S.eps[TT]
                        out = (tt[i], tt[(i + 1) % 3], (ph + i * ep) % 3)
                        inn = (tt[(i + 2) % 3], tt[i], (ph + (i + 2) * ep) % 3)
                        first, second = (out, inn) if ep == 1 else (inn, out)
                        st.append(first)          # first edge of the corner, counterclockwise
                        a, b = side[second]
                        cur = b if a == cur else a
                    need(cur == (T, phi), "star does not close")
                    raw.append(st)
                    self.base.append(t[i])
        self.nverts = len(raw)
        where = {}
        for v, st in enumerate(raw):
            for j, e in enumerate(st):
                where.setdefault(e, []).append((v, j))
        self.star, self.rev = [], []
        for v, st in enumerate(raw):
            s, r = [], []
            for j, e in enumerate(st):
                a, b = where[e]
                o = b if a == (v, j) else a
                need({self.base[v], self.base[o[0]]} == {e[0], e[1]}, "edge ends")
                s.append((o[0], e[2], 1 if e[0] == self.base[v] else -1, (e[0], e[1])))
                r.append(o[1])
            self.star.append(s)
            self.rev.append(r)


def dL(i, label, sign):
    """Change of L_i when one walks along the edge away from the centre of a star."""
    return sign * (2 if i == label else -1)


def check_cover(n):
    S = Sphere(n)
    X = Cover(S)
    need(len(S.pts) == 4 * n * n + 2, "vertex count")
    deg = [len(a) for a in S.nb]
    need(deg.count(4) == 6 and deg.count(6) == 4 * n * n - 4, "degrees of S")
    need(X.nverts - X.nedges + X.ntris == -6, "Euler characteristic of X")
    for v in range(X.nverts):
        b = X.base[v]
        st = X.star[v]
        need(len(st) == (12 if deg[b] == 4 else 6), "degree in X")
        voters = {}
        for (w, lab, sg, e) in st:
            if sg == -1:
                voters.setdefault(X.base[w], []).append(lab)
        need(sorted(voters) == S.vot[b], "voters lift to voters")
        if deg[b] == 4:
            need(len(voters) == 2 and all(sorted(l) == [0, 1, 2] for l in voters.values()),
                 "apex: each voter must lift to all three labels")
        else:
            need(len(voters) == 3 and sorted(l[0] for l in voters.values()) == [0, 1, 2],
                 "regular: one voter for each label")
    for e in range(3):       # the cochain is closed on a triangle with labels 0,1,2, and has sum 0
        need(sum(dL(e, lab, 1) for lab in range(3)) == 0, "closed")
        need(sum(dL(i, e, 1) for i in range(3)) == 0, "sum zero")
    return S, X


def check_disc(S, X):
    """The part of X over {x >= 1} is connected with Euler characteristic 1."""
    inside = [S.pts[X.base[v]][0] >= 1 for v in range(X.nverts)]
    V = [v for v in range(X.nverts) if inside[v]]
    E = sum(1 for v in V for s in X.star[v] if inside[s[0]])
    F = 0
    for v in V:
        st = X.star[v]
        for j in range(len(st)):
            if inside[st[j][0]] and inside[st[(j + 1) % len(st)][0]]:
                F += 1
    need(E % 2 == 0 and F % 3 == 0, "count")
    need(len(V) - E // 2 + F // 3 == 1, "Euler characteristic of the lifted star")
    seen = {V[0]}
    q = deque(seen)
    while q:
        v = q.popleft()
        for s in X.star[v]:
            if inside[s[0]] and s[0] not in seen:
                seen.add(s[0])
                q.append(s[0])
    need(len(seen) == len(V), "lifted star not connected")
    cnt = {}
    for v in V:
        cnt[X.base[v]] = cnt.get(X.base[v], 0) + 1
    need(max(cnt.values()) <= 3, "fibre")
    for v, p in enumerate(S.pts):   # one coordinate moves by at most 1 per edge, and one is >= n/3
        need(3 * max(map(abs, p)) >= S.n, "largest coordinate")
        need(all(abs(S.pts[w][c] - p[c]) <= 1 for w in S.nb[v] for c in range(3)), "Lipschitz")


# --------------------------------------------- a ball in the universal cover
class Patch:
    """Ball of radius R around a lift of the X-vertex x0 in the universal cover of X.
    All vertices at distance < R have a complete star."""

    def __init__(self, X, x0, R, cap=10 ** 7):
        self.X = X
        self.xv = [x0]
        self.nbr = [[-1] * len(X.star[x0])]
        self.dist = [0]
        q = deque([0])
        while q:
            v = q.popleft()
            if self.dist[v] >= R:
                break
            self.complete(v, q)
            need(len(self.xv) < cap, "patch too large")
        # the three functions, with a consistency test on every edge
        self.L = [None] * len(self.xv)
        self.L[0] = (0, 0, 0)
        q = deque([0])
        while q:
            v = q.popleft()
            st = X.star[self.xv[v]]
            for j, w in enumerate(self.nbr[v]):
                if w < 0:
                    continue
                val = tuple(self.L[v][i] + dL(i, st[j][1], st[j][2]) for i in range(3))
                if self.L[w] is None:
                    self.L[w] = val
                    q.append(w)
                need(self.L[w] == val, "L_i is not single valued")
        need(all(sum(l) == 0 for l in self.L), "sum of L_i")

    def link(self, a, j, b):
        """b is the neighbour of a at position j, and back."""
        r = self.X.rev[self.xv[a]][j]
        need(self.X.star[self.xv[a]][j][0] == self.xv[b], "wrong type")
        need(self.nbr[a][j] in (-1, b) and self.nbr[b][r] in (-1, a), "coincidence in the patch")
        self.nbr[a][j] = b
        self.nbr[b][r] = a

    def complete(self, v, q):
        X = self.X
        x = self.xv[v]
        d = len(X.star[x])
        nb = self.nbr[v]
        rev = X.rev[x]
        for _ in range(2):         # what the finished triangles already determine
            for j in list(range(d)) + list(range(d - 1, -1, -1)):
                w = nb[j]
                if w >= 0:
                    dw = len(self.nbr[w])
                    up = self.nbr[w][(rev[j] - 1) % dw]
                    dn = self.nbr[w][(rev[j] + 1) % dw]
                    if up >= 0:
                        self.link(v, (j + 1) % d, up)
                    if dn >= 0:
                        self.link(v, (j - 1) % d, dn)
        for j in range(d):
            if nb[j] < 0:
                y = X.star[x][j][0]
                self.xv.append(y)
                self.nbr.append([-1] * len(X.star[y]))
                self.dist.append(self.dist[v] + 1)
                w = len(self.xv) - 1
                self.link(v, j, w)
                q.append(w)
        for j in range(d):         # third sides of the triangles at v
            w, w2 = nb[j], nb[(j + 1) % d]
            self.link(w, (rev[j] - 1) % len(self.nbr[w]), w2)


# ---------------------------------------------------- histories on the sphere
def history(S, steps, p, rng, mode):
    """Returns noise set and wrong[s] = set of wrong vertices of class s mod 3 after step s.
    mode 0: the adversary writes 1.  mode 1: it writes a random value.  Noise hits all pairs,
    also those whose vertex is not updated."""
    N = len(S.pts)
    val = [0] * N
    E = set()
    wrong = []
    for s in range(steps):
        new = list(val)
        for v in range(N):
            if S.cls[v] == s % 3:
                votes = [val[w] for w in S.vot[v]]
                if len(votes) == 2:
                    votes.append(val[v])
                new[v] = 1 if sum(votes) >= 2 else 0
        for v in range(N):
            if rng.random() < p:
                E.add((v, s))
                new[v] = 1 if mode == 0 else rng.randint(0, 1)
        val = new
        wrong.append({v for v in range(N) if S.cls[v] == s % 3 and val[v]})
    return E, wrong


# --------------------------------------------------- explanation graphs (Lemma 5)
class Explain:
    def __init__(self, P, E, wrong, s0, need_two=True):
        self.P, self.E, self.wrong = P, E, wrong
        self.s0 = s0
        X = P.X
        self.exc = {}
        levels = [set() for _ in range(s0 + 1)]
        levels[s0].add(0)
        for s in range(s0, -1, -1):
            for x in levels[s]:
                b = X.base[P.xv[x]]
                need(b in wrong[s], "event is not wrong")
                if (b, s) in E:
                    continue
                need(s > 0, "error at the first step without noise")
                e = self.excuses(x, s, need_two)
                self.exc[(x, s)] = e
                levels[s - 1].update(e)
        # clusters, from the bottom up
        self.cl = [dict() for _ in range(s0 + 1)]
        for s in range(s0 + 1):
            par = {x: x for x in levels[s]}

            def find(a):
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                return a
            rep = {}
            for x in levels[s]:
                if (x, s) in self.exc:
                    for y in self.exc[(x, s)]:
                        c = self.cl[s - 1][y]
                        if c in rep:
                            par[find(x)] = find(rep[c])
                        else:
                            rep[c] = x
            self.cl[s] = {x: find(x) for x in levels[s]}
        self.members = [dict() for _ in range(s0 + 1)]
        for s in range(s0 + 1):
            for x, c in self.cl[s].items():
                self.members[s].setdefault(c, []).append(x)

    def excuses(self, x, s, need_two):
        P, X = self.P, self.P.X
        st = X.star[P.xv[x]]
        wr = []
        for j, (w, lab, sg, e) in enumerate(st):
            if sg == -1 and X.base[w] in self.wrong[s - 1]:
                need(P.nbr[x][j] >= 0, "outside the patch")
                wr.append((lab, P.nbr[x][j], X.base[w]))
        if len(st) == 12:            # use the three lifts of one wrong voter
            need(wr, "apex without a wrong voter")
            b = min(a[2] for a in wr)
            wr = [a for a in wr if a[2] == b][:]
            by = {}
            for lab, y, _ in wr:
                by.setdefault(lab, y)
            need(sorted(by) == [0, 1, 2], "labels at the apex")
            out = [by[(i + 1) % 3] for i in range(3)]
        else:
            by = {lab: y for lab, y, _ in wr}
            if need_two:
                need(len(by) >= 2, "regular vertex with fewer than two wrong voters")
            out = []
            for i in range(3):
                c = [l for l in sorted(by) if l != i]
                need(c, "no excuse for L_%d" % i)
                out.append(by[c[0]])
        for i in range(3):
            need(P.L[out[i]][i] == P.L[x][i] + 1, "gain of L_i")
        return tuple(out)

    def build(self, s, c, poles):
        """Explanation graph of the cluster c at step s with the given poles.
        Returns (vertices, arrows, forks, refinements)."""
        L = self.P.L
        span = sum(L[poles[i]][i] for i in range(3))
        if (poles[0], s) not in self.exc:
            need(self.members[s][c] == [poles[0]] and len(set(poles)) == 1, "noise cluster not single")
            return {(poles[0], s)}, set(), set(), 0
        u = [self.exc[(poles[i], s)][i] for i in range(3)]
        need(sum(L[u[i]][i] for i in range(3)) == span + 3, "one step back gains 3")
        low = self.cl[s - 1]
        adj = {}
        for x in self.members[s][c]:
            e = self.exc[(x, s)]
            for a in range(3):
                adj.setdefault(low[e[a]], {})
                for b in range(a):
                    y, z = e[a], e[b]
                    if y != z:
                        sp = sum(max(L[y][i], L[z][i]) for i in range(3))
                        need(sp <= 3, "span of a fork")
                    if low[y] != low[z]:
                        adj.setdefault(low[y], {})[low[z]] = (y, z)
                        adj.setdefault(low[z], {})[low[y]] = (z, y)
        R = [low[a] for a in u]
        # spanning tree from R[0], all cause clusters must be reached, then prune leaves
        par = {R[0]: None}
        order = [R[0]]
        for a in order:
            for b in adj[a]:
                if b not in par:
                    par[b] = a
                    order.append(b)
        need(len(par) == len(adj), "cause graph not connected")
        keep = set()
        for r in R:
            while r is not None and r not in keep:
                keep.add(r)
                r = par[r]
        tadj = {a: [] for a in keep}
        for a in keep:
            if par[a] is not None:
                need(par[a] in keep, "prune")
                tadj[a].append(par[a])
                tadj[par[a]].append(a)
        # prune the branch above, if R[0] is not needed it still is a terminal, so nothing to do
        pol = {a: [None] * 3 for a in keep}
        fspan = 0
        fpol = {}
        for i in range(3):
            pol[R[i]][i] = u[i]
            seen = {R[i]}
            q = [R[i]]
            for a in q:
                for b in tadj[a]:
                    if b not in seen:
                        seen.add(b)
                        q.append(b)
                        yb, ya = adj[b][a]        # yb in b, ya in a, a is nearer to R_i
                        pol[b][i] = yb
                        fpol.setdefault(frozenset((a, b)), [None] * 3)[i] = ya
        forks = set()
        for f, ps in fpol.items():
            a, b = tuple(f)
            y, z = adj[a][b]
            sp = sum(L[ps[i]][i] for i in range(3))
            need(sp <= 3, "span of a fork with poles")
            fspan += sp
            need(y in pol[a] and z in pol[b], "fork end is not a pole")
            forks.add(frozenset(((y, s - 1), (z, s - 1))))
        need(len(forks) == len(keep) - 1, "number of forks in the tree")
        need(fspan + sum(L[pol[a][i]][i] for a in keep for i in range(3)) == span + 3,
             "telescoping identity")
        V, A, ref = set(), set(), 1
        F = set(forks)
        for a in keep:
            v1, a1, f1, r1 = self.build(s - 1, a, pol[a])
            need(not (V & v1), "branches not disjoint")
            V |= v1
            A |= a1
            F |= f1
            ref += r1
        for i in range(3):
            need((u[i], s - 1) in V, "arrow target missing")
            V.add((poles[i], s))
            A.add(((poles[i], s), (u[i], s - 1)))
        need(span + 3 * ref <= 3 * len(F), "induction inequality")
        return V, A, F, ref

    def run(self):
        V, A, F, ref = self.build(self.s0, self.cl[self.s0][0], (0, 0, 0))
        base = self.P.X.base
        noise = {(x, s) for (x, s) in V if (base[self.P.xv[x]], s) in self.E}
        need(len(F) == len(noise) - 1, "forks = noise - 1")
        need(len(A) <= 3 * ref and len(A) <= 3 * len(F), "arrows <= 3 forks")
        adj = {v: [] for v in V}
        for e in list(A) + [tuple(f) for f in F]:
            adj[e[0]].append(e[1])
            adj[e[1]].append(e[0])
        seen = {(0, self.s0)}
        st = [(0, self.s0)]
        while st:
            a = st.pop()
            for b in adj[a]:
                if b not in seen:
                    seen.add(b)
                    st.append(b)
        need(len(seen) == len(V), "explanation graph not connected")
        return len(noise), len(A), len(F)


def explanation_trials(n, steps, p, runs, rng, per_run=12, **kw):
    S = Sphere(n)
    X = Cover(S)
    patches = {}
    lifts = {}
    for v in range(X.nverts):
        lifts.setdefault(X.base[v], v)
    tot = big = apex = arrows = 0
    size = 0
    for r in range(runs):
        E, wrong = history(S, steps, p, rng, r % 2)
        cand = [(v, s) for s in range(steps) for v in wrong[s] if (v, s) not in E]
        late = [c for c in cand if c[1] >= steps - 3]
        rng.shuffle(cand)
        rng.shuffle(late)
        for (v, s) in late[:per_run] + cand[:per_run // 2]:
            if v not in patches:
                if len(patches) >= 6:
                    continue
                patches[v] = Patch(X, lifts[v], steps)
                size = max(size, len(patches[v].xv))
            ex = Explain(patches[v], E, wrong, s, **kw)
            m, a, f = ex.run()
            tot += 1
            big = max(big, m)
            arrows = max(arrows, a)
            apex += any(len(X.star[patches[v].xv[x]]) == 12 for (x, _) in ex.exc)
    return tot, apex, big, arrows, size


# ------------------------------------------------------- cutting a tree (Lemma 7)
def cut_tree(par, k):
    """par[v] < v is the parent, vertex 0 the root. Edge v = (v, par[v]).
    Returns a partition of the edges into connected pieces with k to 3k-2 edges."""
    m = len(par)
    pend = [[] for _ in range(m)]      # edges of the not yet removed branch below v
    pieces = []
    for v in range(m - 1, -1, -1):
        # pend[v] is a list of branches, each with at most k edges
        cur = []
        for br in pend[v]:
            cur = cur + br
            if len(cur) >= k:
                pieces.append((v, cur))
                cur = []
        if v:
            pend[par[v]].append(cur + [v])
        else:
            rest = cur
    if rest:
        v, last = pieces[-1]
        pieces[-1] = (v, last + rest)
    return [p for _, p in pieces]


def connected_edges(par, edges):
    adj = {}
    for v in edges:
        adj.setdefault(v, []).append(par[v])
        adj.setdefault(par[v], []).append(v)
    s = next(iter(adj))
    seen = {s}
    st = [s]
    while st:
        a = st.pop()
        for b in adj[a]:
            if b not in seen:
                seen.add(b)
                st.append(b)
    return len(seen) == len(adj) == len(edges) + 1


# --------------------------------------------------------------------- claims
def claim(k, text, fn):
    try:
        info = fn()
        OK[k] = True
        print("CLAIM %d: PASS  %s  [%s]" % (k, text, info))
    except AssertionError as e:
        OK[k] = False
        print("CLAIM %d: FAIL  %s  [%s]" % (k, text, e))
    sys.stdout.flush()


def c1():
    for n in range(1, 13):
        S, X = check_cover(n)
    return "n = 1..12, every vertex of the cover"


def c2():
    rng = random.Random(20270102)
    out = []
    for n, steps, p, runs in ((1, 5, 0.15, 60), (2, 8, 0.10, 60), (3, 10, 0.08, 50),
                              (4, 13, 0.07, 40), (6, 18, 0.06, 25), (12, 24, 0.05, 6)):
        t, a, b, ar, sz = explanation_trials(n, steps, p, runs, rng)
        need(t > 20 and b > 3 and a > 0, "too few cases at n=%d" % n)
        out.append("n=%d: %d graphs, %d through a lifted apex, up to %d noise events" % (n, t, a, b))
    return ". ".join(out)


def c3():
    for n in range(2, 16):
        S = Sphere(n)
        check_disc(S, Cover(S))
    # at most 12 projected steps from any event: arrows down, arrows up, forks
    for n in range(2, 10):
        S = Sphere(n)
        read = [[] for _ in S.pts]
        for v in range(len(S.pts)):
            for w in S.vot[v]:
                read[w].append(v)
        for v in range(len(S.pts)):
            f = sum(1 if len(S.nb[x]) == 4 else len(S.vot[x]) - 1 for x in read[v])
            need(len(S.vot[v]) + len(read[v]) + f <= 12, "more than 12 steps")
    rng = random.Random(7)
    for _ in range(4000):
        m = rng.randint(2, 200)
        w = rng.choice((1, 2, 5, 1000))
        par = [0] + [rng.randint(max(0, v - w), v - 1) for v in range(1, m)]
        k = rng.randint(1, m - 1)
        ps = cut_tree(par, k)
        need(sorted(e for p in ps for e in p) == list(range(1, m)), "not a partition")
        need(all(k <= len(p) <= max(k, 3 * k - 2) for p in ps), "piece size")
        need(all(connected_edges(par, p) for p in ps), "piece not connected")
    return "lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees"


def c4():
    """p0 = 10^-30, c = 1/50, q = 96 p0^(1/12). Exact rational arithmetic."""
    p0 = Fr(1, 10 ** 30)
    q = Fr(304, 1000)
    need(q ** 12 >= Fr(96) ** 12 * p0, "q <= 0.304")                  # upper bound for q
    # e < 2.7182818285 (upper bound), tested by the series with its tail bound 2/20!
    s, f = Fr(0), 1
    for j in range(20):
        s += Fr(1, f)
        f *= j + 1
    eup = Fr(27182818285, 10 ** 10)
    need(s + Fr(2, f) < eup, "upper bound for e")
    e20 = eup ** 20                                                   # >= e^(1000/50)
    # n <= 1000: some noise pair exists
    small = (4 * 1000 ** 2 + 2) * (e20 + 1) * p0
    need(small <= Fr(1, 10 ** 14), "n <= 1000")
    # n >= 1000: r^18 >= q, so q^(n/18-1) <= r^n/q
    r = Fr(937, 1000)
    need(r ** 18 >= q, "r")
    g = Fr(10203, 10000)
    need(g ** 50 >= eup, "g >= e^(1/50)")
    need(Fr(1001, 1000) ** 2 * g * r < 1, "the bound decreases in n")
    large = (4 * 1000 ** 2 + 2) * (e20 + 1) * 2 * r ** 1000 / q / (1 - Fr(304, 1000))
    need(large <= Fr(1, 10 ** 11), "n >= 1000, large pieces")
    near = 2 * Fr(1, 10 ** 10) / (1 - Fr(304, 1000)) + 2 * p0
    need(near <= Fr(3, 10 ** 10), "n >= 1000, small graphs")
    need(near + large <= Fr(1, 10 ** 9), "total")
    return "total error probability <= 1e-9 <= 1/4"


def c5():
    """Negative controls. Each wrong input must be rejected."""
    bad = 0
    # 1. without the cover the labels do not close up around a vertex of degree four
    S = Sphere(3)
    for v in range(len(S.pts)):
        m = len(S.nb[v]) // 2
        closes = m % 3 == 0
        need(closes == (len(S.nb[v]) == 6), "holonomy")
    # 2. a history in which a regular vertex is wrong with one wrong voter only
    rng = random.Random(5)
    X = Cover(S)
    for v in range(X.nverts):
        b = X.base[v]
        if len(S.nb[b]) == 6 and bad < 20:
            s = 3 + S.cls[b]
            wrong = [set() for _ in range(s + 1)]
            wrong[s] = {b}
            w = rng.choice(S.vot[b])
            wrong[s - 1] = {w}
            E = {(w, s - 1)}
            try:
                Explain(Patch(X, v, 2), E, wrong, s, need_two=False).run()
            except AssertionError:
                bad += 1
            else:
                need(False, "wrong history accepted")
    need(bad == 20, "controls")
    # 3. p0 = 10^-23 is too large for the count
    need(Fr(96) ** 12 * Fr(1, 10 ** 23) > 1, "control for p0")
    return "labels on the sphere itself, 20 impossible histories, p0 = 1e-23"


if __name__ == "__main__":
    claim(1, "cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0", c1)
    claim(2, "explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact", c2)
    claim(3, "fibres of size <= 3 over a star, at most 12 steps, cutting of trees", c3)
    claim(4, "constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)", c4)
    claim(5, "negative controls are rejected", c5)
    print("time %.0f s" % (time.time() - T0))
    sys.exit(0 if all(OK.values()) and len(OK) == 5 else 1)

````

### TOOL RESULT  2027-01-02T06:10:39

````
File created successfully at: /WORK/PC-9019572/out/verify.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2027-01-02T06:10:39

````
command:
cd /WORK/PC-9019572/out; date -u; timeout 580 python3 -I verify.py 2>&1 | tail -20

timeout:
600000
````

### TOOL RESULT  2027-01-02T06:10:45

````
Sat Jan  2 06:10:39 UTC 2027
CLAIM 1: PASS  cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0  [n = 1..12, every vertex of the cover]
CLAIM 2: FAIL  explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact  [too few cases at n=4]
CLAIM 3: PASS  fibres of size <= 3 over a star, at most 12 steps, cutting of trees  [lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees]
CLAIM 4: PASS  constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)  [total error probability <= 1e-9 <= 1/4]
CLAIM 5: PASS  negative controls are rejected  [labels on the sphere itself, 20 impossible histories, p0 = 1e-23]
time 5 s
````

### TOOL CALL Bash  2027-01-02T06:10:53

````
command:
cd /WORK/PC-9019572/out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace("""        for (v, s) in late[:per_run] + cand[:per_run // 2]:
            if v not in patches:
                if len(patches) >= 6:
                    continue
""","""        # half of the roots lie next to a vertex of degree four, where the rule is special
        near = [c for c in late if len(S.nb[c[0]]) == 4 or any(len(S.nb[w]) == 4 for w in S.nb[c[0]])]
        for (v, s) in near[:per_run] + late[:per_run] + cand[:per_run // 2]:
            if v not in patches:
                if len(patches) >= 12:
                    continue
""")
open('verify.py','w').write(s)
E
cat > ../t2.py <<'E'
import sys,time,random
sys.path.insert(0,sys.argv[1]); import verify as V
rng=random.Random(3)
for a in ((1,5,.15,60),(1,5,.3,60),(2,8,.12,60),(3,10,.1,50),(4,13,.1,40),(6,16,.1,25),(6,20,.08,20),(12,24,.08,6),(12,24,.1,6)):
    t=time.time(); print(a,V.explanation_trials(*a,rng),round(time.time()-t,1),flush=True)
E
timeout 590 python3 -I ../t2.py "$PWD" 2>&1 | tail; date -u; head -50 ../notes_literature.md | cut -c1-1800

timeout:
600000
````

### TOOL RESULT  2027-01-02T06:11:14

````
(1, 5, 0.15, 60) (95, 95, 39, 57, 53677) 1.9
(1, 5, 0.3, 60) (365, 365, 81, 120, 53677) 1.9
(2, 8, 0.12, 60) (215, 174, 28, 50, 21313) 2.2
(3, 10, 0.1, 50) (136, 81, 15, 29, 12973) 1.3
(4, 13, 0.1, 40) (79, 43, 23, 42, 12697) 1.9
(6, 16, 0.1, 25) (87, 64, 35, 86, 11353) 1.8
(6, 20, 0.08, 20) (28, 18, 30, 68, 44425) 6.4
(12, 24, 0.08, 6) (18, 4, 9, 19, 9217) 1.7
(12, 24, 0.1, 6) (20, 9, 61, 152, 9217) 1.9
Sat Jan  2 06:11:14 UTC 2027
The search for earlier work is still running (started 2027-01-02 06:05 UTC).
````

### TOOL CALL Bash  2027-01-02T06:11:21

````
command:
cd /WORK/PC-9019572/out; python3 - <<'E'
s=open('verify.py').read()
a=s.index("    for n, steps, p, runs in ((1, 5"); b=s.index("        t, a, b, ar, sz =")
s=s[:a]+"""    for n, steps, p, runs in ((1, 5, 0.15, 100), (1, 5, 0.30, 60), (2, 8, 0.12, 100), (3, 10, 0.10, 80),
                              (4, 13, 0.10, 60), (6, 16, 0.10, 40), (12, 24, 0.08, 12), (12, 24, 0.10, 12)):
"""+s[b:]
open('verify.py','w').write(s)
E
(time python3 -I verify.py) > check_output.txt 2> ../runs/time.log; echo exit $?; cut -c1-900 check_output.txt; cat ../runs/time.log
````

### TOOL CALL Bash  2027-01-02T06:11:23

````
command:
cd /WORK/PC-9019572; T=/TOOLS; for i in 2105.05968 2202.10999 2501.09660; do (timeout 110 python3 -I $T/list_citing.py $i --grep sphere,Toom,curvature,surface,hyperbolic 2>&1 | head -25 | cut -c1-220 > runs/cit_$i.log) & done; python3 -I $T/list_issues.py PC-9019572; wait; tail -n 30 runs/cit_*.log; cat notes_literature.md | head -50 | cut -c1-1500
````

### TOOL CALL WebSearch  2027-01-02T06:11:23

````
query:
Toom's rule majority cellular automaton on sphere or closed surface with conical singularities, proof of stability, branched cover translation surface

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T06:11:24

````
query:
Toom contours Peierls argument monotone cellular automata on general graphs triangulated surface disclination fault-tolerant memory thesis

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T06:11:25

````
query:
github.io OR zenodo cellular automaton memory one bit octahedral sphere triangulation three-class majority rule noise exponential lifetime Toom

mode:
standard
````

### TOOL RESULT  2027-01-02T06:11:34

````
exit 1
CLAIM 1: PASS  cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0  [n = 1..12, every vertex of the cover]
CLAIM 2: FAIL  explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact  [too few cases at n=12]
CLAIM 3: PASS  fibres of size <= 3 over a star, at most 12 steps, cutting of trees  [lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees]
CLAIM 4: PASS  constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)  [total error probability <= 1e-9 <= 1/4]
CLAIM 5: PASS  negative controls are rejected  [labels on the sphere itself, 20 impossible histories, p0 = 1e-23]
time 14 s

real	0m13.605s
user	0m13.488s
sys	0m0.100s
````

### TOOL RESULT  2027-01-02T06:11:40

````
0 issue(s) name PC-9019572
[1]   Done                    ( timeout 110 python3 -I $T/list_citing.py $i --grep sphere,Toom,curvature,surface,hyperbolic 2>&1 | head -25 | cut -c1-220 > runs/cit_$i.log )
[2]-  Done                    ( timeout 110 python3 -I $T/list_citing.py $i --grep sphere,Toom,curvature,surface,hyperbolic 2>&1 | head -25 | cut -c1-220 > runs/cit_$i.log )
[3]+  Done                    ( timeout 110 python3 -I $T/list_citing.py $i --grep sphere,Toom,curvature,surface,hyperbolic 2>&1 | head -25 | cut -c1-220 > runs/cit_$i.log )
==> runs/cit_2105.05968.log <==
== public issues that name 2105.05968: 1
  #5406 2026-12-23  [PC-90643] Solution: p_c ≥ 1/98 for the critical noise of Toom's North-East-Centre rule  type:solution,no-checker,needs-credit-info,accepted
== papers that cite 2105.05968: 15, 3 with sphere/toom/curvature/surface/hyperbolic
  2023-06-22  Probabilistic cellular automata with Andrei Toom  2306.13226
  2022-02-22  Peierls Bounds from Toom Contours  2202.10999
  2022-01-01  Subcritical bootstrap percolation via Toom contours  2203.16366

==> runs/cit_2202.10999.log <==
== public issues that name 2202.10999: 2
  #5406 2026-12-23  [PC-90643] Solution: p_c ≥ 1/98 for the critical noise of Toom's North-East-Centre rule  type:solution,no-checker,needs-credit-info,accepted
  #4990 2026-12-22  [New problem] Raise the rigorous lower bound on the critical noise of Toom's rule from 1/12000 to 1/100  type:problem,accepted
== papers that cite 2202.10999: 12, 2 with sphere/toom/curvature/surface/hyperbolic
  2026  An upper bound for the critical noise of Toom's rule  10.5281/zenodo.25692486
  2025-01-16  Peierls bounds from random Toom contours  2501.09660

==> runs/cit_2501.09660.log <==
== public issues that name 2501.09660: 3
  #18928 2027-01-01  [Solution review] #5406 — PC-90643: Confirmed correct (exact rational and 256-bit dyadic verifier passes p_c >= 1/98)  type:solution-review
  #5406 2026-12-23  [PC-90643] Solution: p_c ≥ 1/98 for the critical noise of Toom's North-East-Centre rule  type:solution,no-checker,needs-credit-info,accepted
  #4990 2026-12-22  [New problem] Raise the rigorous lower bound on the critical noise of Toom's rule from 1/12000 to 1/100  type:problem,accepted
== papers that cite 2501.09660: 5, 2 with sphere/toom/curvature/surface/hyperbolic
  2026  An upper bound for the critical noise of Toom's rule  10.5281/zenodo.25692486
  2022-02-22  Peierls Bounds from Toom Contours  2202.10999
The search for earlier work is still running (started 2027-01-02 06:05 UTC).
````

### TOOL RESULT  2027-01-02T06:11:45

````
Web search results for query: "Toom contours Peierls argument monotone cellular automata on general graphs triangulated surface disclination fault-tolerant memory thesis"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2202.10999v2"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2202.10999"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2202.10999"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2501.09660"},{"title":"# Peierls bounds from Toom contours","url":"https://staff.utia.cas.cz/swart/papers/Toom1.pdf"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2202.10999"},{"title":"Mathematics > Probability","url":"https://pdf.arxiv.org/abs/2501.09660"},{"title":"Peierls bounds from Toom contours","url":"https://arxiv.org/pdf/2202.10999"},{"title":"Peierls bounds from random Toom contours","url":"https://arxiv.org/pdf/2501.09660"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1110.1540"}]

The search turned up the core Toom contour literature but nothing on triangulated surfaces, disclinations, or fault-tolerant memory theses.

- **Swart, Szabó & Toninelli, "Peierls bounds from Toom contours" (arXiv:2202.10999):** This paper gives a simplified reformulation of Toom's Peierls argument. The v2 revision extends it from the d-dimensional lattice to cellular automata on any countable set. The revision also covers a first stability theorem for cellular automata with intrinsic randomness (Theorem 9). It also discusses cellular automata on other lattices than Z^d, such as trees.
- **Swart, Szabó & Toninelli, "Peierls bounds from random Toom contours" (arXiv:2501.09660):** This companion paper assumes the underlying lattice is an arbitrary countable group for more general graph structure. It develops a method based on random contours to estimate the Peierls sum and applies it to prove new stability results for monotone cellular automata with intrinsic randomness.
- **Toom's theorem background:** For deterministic monotone cellular automata, Toom has completely solved the problem of determining whether a given cellular automaton is stable or not. The stability criterion is stated in terms of eroders.

Gaps: no results covered triangulated surfaces with disclinations, fault-tolerant memory, or a specific thesis. The nearest hits are the general-graph extensions above and a 2011 paper on Toom probabilistic cellular automata (arXiv:1110.1540). If the target is a particular thesis, a search on its author or title would be needed.


````

### TOOL RESULT  2027-01-02T06:11:45

````
Web search results for query: "Toom's rule majority cellular automaton on sphere or closed surface with conical singularities, proof of stability, branched cover translation surface"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2501.09660"},{"title":"arxiv.org","url":"https://arxiv.org/html/2202.10999v2"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2202.10999"},{"title":"# Peierls bounds from Toom contours","url":"https://staff.utia.cas.cz/swart/papers/Toom1.pdf"},{"title":"Self-stabilisation of cellular automata on tilings","url":"https://arxiv.org/pdf/2101.12682"},{"title":"Toom's rule","url":"https://www.wikipedia.org/wiki/Toom%27s_rule"},{"title":"Peierls bounds from Toom contours","url":"https://arxiv.org/pdf/2202.10999"},{"title":"Peierls bounds from random Toom contours","url":"https://arxiv.org/pdf/2501.09660"},{"title":"Probabilistic cellular automata with Andrei Toom","url":"https://arxiv.org/pdf/2306.13226"},{"title":"A new version of Toom's proof","url":"https://arxiv.org/pdf/2105.05968"}]

The search didn't turn up anything on Toom's rule on a sphere, a closed surface with conical singularities, or branched covers of translation surfaces. The results cover Toom's rule on flat lattices, so the question is unanswered here.

What the results do cover:

- **Basic definition:** Toom's rule is a 2-dimensional cellular automaton model created by Andrei Toom in 1978. It is sometimes called the NEC rule since it involves the North, East, and Center sites.
- **Stability theory:** The deterministic monotone cellular automaton defined by a monotone local nonconstant map φ is stable if φ is an eroder and completely unstable if the map fails that condition. Toom's stability proof is a Peierls contour argument. One source notes that a somewhat simplified version of this proof of just the stability of Toom's rule, following Berman and Simon (1988), can be found in Gács (1995).
- **Simplified proof:** Gács's exposition is a simplified exposition of their proof of Simon and Berman's simplified and strengthened version of Toom's original argument.
- **Recent work:** A 2025 preprint on the cellular automaton Φ^p of the form (1.8) with Λ := Z^3 treats a three-dimensional version of the rule. It gives p_c ≥ 1/12000 as a lower bound on the critical parameter.

I did not find any source on curved or singular surfaces. A follow-up search could target "cellular automata on Riemann surfaces" or "Toom rule on graphs with cone points" to check whether the sphere case has been studied.


````

### TOOL RESULT  2027-01-02T06:11:46

````
Web search results for query: "github.io OR zenodo cellular automaton memory one bit octahedral sphere triangulation three-class majority rule noise exponential lifetime Toom"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2508.15726v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1311.4388v1"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1311.4388"},{"title":"Exploring the Landscape of Non-Equilibrium Memories with Neural Cellular Automata","url":"https://arxiv.org/html/2508.15726v2"},{"title":"Transfer matrix analysis of one-dimensional majority cellular automata with thermal noise","url":"https://arxiv.org/pdf/1311.4388"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2509.20730v2"},{"title":"Transfer matrix analysis of one-dimensional majority cellular automata with thermal noise","url":"https://ar5iv.arxiv.org/html/1311.4388"},{"title":"www.cs.princeton.edu","url":"https://www.cs.princeton.edu/techreports/2007/786.pdf"},{"title":"Toom's rule","url":"https://www.wikipedia.org/wiki/Toom%27s_rule"},{"title":"Toom%27s rule","url":"https://en.wikipedia.org/wiki/Toom%27s_rule"}]

The search didn't turn up a source matching the full description (an octahedral sphere triangulation, three-class majority rule, and exponential lifetime). I dropped the "github.io OR zenodo" operators from the query, so that part wasn't searched directly.

The closest hits are about related memory CAs on planar lattices:

- **Neural CA memory study (arXiv 2508.15726):** This work looks beyond Toom's rule, which it calls the only well-studied 2D memory. It reports memories that correct errors in ways qualitatively distinct from Toom's rule. Its dynamics are built to hold a single bit of information, which they encode in the sign of the system's magnetization. It also notes that a domain of size R is corrected only in time ~R², which leads to the memory being destroyed in the presence of biased noise.
- **Toom's rule (Wikipedia):** This is a cellular automaton that acts on a 2-dimensional square lattice, with a spin with the value +1 or -1 at each site.
- **1D majority-3 CA with thermal noise (arXiv 1311.4388):** This is the one-dimensional case, where the automaton always reaches a state in which every cell is in one of its two states with probability 1/2 and thus cannot remember even one bit of information.
- **Princeton tech report (2007):** This paper addresses majority-voting CAs on hyperbolic tessellations and trees, and it shows that no monotone binary transition rule in two dimensions can remember a bit when both manufacturing faults and transient faults are present.

For the specific sphere-triangulation model, a follow-up search on the octahedral geometry or on "three-state majority CA lifetime" would be the next step.


````

### TOOL CALL Bash  2027-01-02T06:11:54

````
command:
cd /WORK/PC-9019572; cat > ../PC-9019572/t3.py <<'E'
import sys,time,random
sys.path.insert(0,sys.argv[1]); import verify as V
rng=random.Random(int(sys.argv[6]))
a=(int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]))
t=time.time(); print(a,V.explanation_trials(*a,rng),round(time.time()-t,1),flush=True)
E
for s in 1 2; do for c in "12 24 0.08 30" "12 24 0.1 30" "12 24 0.12 20" "6 16 0.1 40" "4 13 0.1 60"; do timeout 100 python3 -I t3.py $PWD/out $c $s & done; done; wait
rm -rf out/__pycache__; cat notes_literature.md | head -40 | cut -c1-1500
````

### TOOL CALL Bash  2027-01-02T06:11:55

````
command:
cd /WORK/PC-9019572; T=/TOOLS; python3 -I $T/read_paper.py 2202.10999 | head -70 | cut -c1-200; F=$(ls /PAPERS/2202.10999*.txt | head -1); grep -n -i "countable set\|polar function\|edge speed" $F | head -40 | cut -c1-300
````

### TOOL RESULT  2027-01-02T06:11:56

````
(6, 16, 0.1, 40) (57, 12, 30, 69, 7891) 1.4
(6, 16, 0.1, 40) (84, 60, 42, 88, 11353) 1.6
(12, 24, 0.08, 30) (38, 22, 40, 77, 9217) 1.9
(12, 24, 0.08, 30) (48, 36, 64, 153, 9217) 2.0
[1]   Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[4]   Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[6]   Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[9]-  Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
(4, 13, 0.1, 60) (112, 48, 30, 66, 17509) 2.0
(4, 13, 0.1, 60) (137, 62, 28, 51, 17509) 2.0
(12, 24, 0.12, 20) (69, 47, 63, 148, 9217) 2.1
(12, 24, 0.12, 20) (58, 40, 89, 191, 9217) 2.1
(12, 24, 0.1, 30) (73, 48, 69, 142, 9217) 2.1
[2]   Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[3]   Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[5]   Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[8]-  Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[10]+  Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
(12, 24, 0.1, 30) (89, 63, 63, 151, 9217) 2.1
[7]+  Done                    timeout 100 python3 -I t3.py $PWD/out $c $s
[setup line removed]
Closest earlier result: FTQCLean (GitHub, LionSR/FTQCLean, commit a0dbc0d3), SweepRule/Explanation.lean, theorem `System.reg_cluster`: Gacs's explanation lemma for any point set and any non-linear functions with sum <= 0. Same role in papers: arXiv:2202.10999, Theorem 26 (Peierls bound on any countable set). Neither treats a cone or a sphere.

- Papers: 10 web searches on the sphere, curvature, sweep-rule, non-lattice and triangular forms. No Toom-type rule on a sphere, a cone or near a curvature defect. Flat case fully known.
- Citing papers: lists for 2105.05968, 2202.10999, 2501.09660 (failed once, second try gave 5), 1809.10145, 2004.07247, 2508.15726, 2509.20730. Nothing on the target.
- Public issues: none names PC-9019572. Proposal #19572 has one automatic comment and no proof or sketch. Issues on PC-90643 and PC-90645 (flat Toom rule, 3D sweep decoder) were judged by title only.
- Theses: 5 wordings of the thesis search (one gave 0 hits) and 2 web searches. Gong (Minnesota 2024) is the only close one, and it does not give the target.
- GitHub: code_search.md list, FTQCLean, SauersML/group-approximation, the proposer's repository, 2 web searches. Strong tools, not the target.
- Zenodo and personal pages: 2 Zenodo API queries, 3 web searches with Zenodo, github.io or the project name. Several Toom records from Dec 2026, all on Z^d or tori by their abstracts.

# Target 1 (main): part (a), answer yes

Abstract statement: a monotone two-out-of-three vote on a closed triangulated surface that is flat except for six cone points of angle 240 degrees
and size n. Under noise with P(A in E) <= p^|A|, the all-zero start stays good at every vertex up to time e^{cn}, for p <= p_0 with p_0, c independent of n.
Local form: the same rule on one infinite cone of angle 240 degrees is stable.

## What is public
1. Flat patch. Three voters in a triangle, not symmetric under a half turn.
   - arXiv:2508.15726, Theorem 1 (cache lines 57-75): synchronous majority votes are robust iff the voting set is not invariant under a half turn. Flat lattice, uses Toom.
   - arXiv:2105.05968, Theorem 1.6 (lines 134-175): explicit bounds on the infinite plane and the m-torus, with a failure term exponentially small in m. So e^{cn} on a torus is known.
   - arXiv:2501.09660, Theorem 4 (lines 192-222, proof from 1641): random majority rules on the triangular lattice, p_c >= 7.7e-13. Another rule, flat.
   - arXiv:2612.41110 (24 Dec 2026, lines 27-50): triangular-lattice Toom analogue with 120 degree symmetry. Physics study of the flat lattice, no proof for us.
2. General space. This is the part closest to the plan.
   - arXiv:2202.10999, Theorems 22 and 26 (lines 629-745): a wrong point forces a Toom contour, on any countable set, with rules that vary from point to point.
     The 
[... 1986 more characters cut ...]
````

### TOOL RESULT  2027-01-02T06:11:56

````
cache file: /PAPERS/2202.10999.txt (1956 lines)
# Peierls bounds from Toom contours

arXiv:2202.10999 (fetched 2026-12-22)

## Abstract

For deterministic monotone cellular automata on the $d$-dimensional integer lattice, Toom has given necessary and sufficient conditions for the all-one fixed point to be stable against small random pe

Full text source: arxiv html

section headings:
   13: # Peierls bounds from Toom contours
   29: ###### Abstract
   36: ## Part I Results
   38: ### 1 Introduction and main results
   40: #### 1.1 Introduction
   48: #### 1.2 Set-up and background
  111: ###### Definition 1 (Eroders)
  120: ###### Theorem 2 (Toom’s stability theorem)
  133: ###### Proposition 3 (Erosion criterion)
  143: ###### Remark 4
  165: ###### Remark 5
  193: ##### Outline
  203: #### 1.3 Stability of monotone cellular automata
  207: ###### Definition 6 (Edge speed)
  226: ###### Lemma 7 (Edge speeds)
  236: ###### Definition 8 (Polar functions)
  255: ###### Theorem 9 (Stability of monotone cellular automata with intrinsic randomness)
  273: ###### Lemma 10 (Alternative erosion criterion)
  302: #### 1.4 Bounds on the critical noise parameter
  352: ###### Conjecture 11 (Random direction NEC voting)
  358: ###### Proposition 12 (Explicit bounds)
  364: #### 1.5 History of the problem and motivation
  402: ### 2 Toom contours
  404: #### 2.1 Monotone cellular automata
  442: ###### Lemma 13 (Minimal and maximal trajectories)
  446: ###### Lemma 14 (Lower and upper invariant laws)
  458: #### 2.2 Toom contours
  505: ###### Definition 15
  527: ###### Definition 16
  537: ###### Definition 17
  551: ###### Lemma 18 (No double incoming edges)
  561: ###### Definition 19
  569: #### 2.3 Presence of Toom contours
  573: ###### Definition 20
  596: ###### Definition 21
  629: ###### Theorem 22 (Presence of a Toom contour)
  639: #### 2.4 Toom cycles
  670: ###### Definition 23
  697: ###### Definition 24
  719: ###### Theorem 25 (Presence of a Toom cycle)
  723: #### 2.5 A Peierls bound
  727: ###### Theorem 26 (Peierls bound)
  763: ## Part II Proofs
  765: ### 3 Preliminaries
  767: #### 3.1 Eroders
  806: #### 3.2 The maximal trajectory
  830: ###### Lemma 27 (Comparison of maximal trajectories)
  842: #### 3.3 Complete instability
  846: ###### Lemma 28 (Complete instability)
  870: ### 4 Construction of Toom contours
  872: #### 4.1 Minimal explanations
  890: ###### Definition 29
  902: ###### Lemma 30 (Minimal explanations)
  912: ###### Proposition 31 (Explanation graphs)
  952: ###### Proposition 32 (Typed explanation graphs)
 1012: #### 4.2 Toom contours
 1018: ###### Theorem 33 (Toom graph embedded in explanation graph)
 1042: ###### Lemma 34 (Time-ordering)
197:In Section 2 we present our reformulation of Toom’s Peierls argument. We work in a more general setting than in Section 1 , which also allows for cellular automata that can look back more than one time step as in Remark 5 and cellular automata on other lattices than ${\mathbb{Z}}^{d}$, such as
205:In this subsection we state a theorem giving sufficient conditions for the stability of monotone cellular automata with intrinsic randomness. The statement of the theorem involves edge speeds and gives additional insight into Toom’s stability theorem, which it generalises.
207:###### Definition 6 (Edge speed)
215:the edge speed of $\mathchar 0\relax$ in the direction $\ell$.
217:The name “edge speed” already suggests its interpretation. For any linear form $\ell:{\mathbb{R}}^{d}\to{\mathbb{R}}$, let $H^{\ell}_{r}\in\{0,1\}^{{\mathbb{Z}}^{d}}$ denote the half-space configuration defined by
224:The following lemma explains the name “edge speed”.
226:###### Lemma 7 (Edge speeds)
236:###### Definition 8 (Polar functions)
239:a polar function of dimension $\sigma$ is a linear function
251:Note that a polar function can be regarded as a collection of $\sigma$ points in $\mathbb{R}^{d}$ whose sum is zero.
257:Fix $m\geq 1$ and let $\Phi^{0}$ be a monot
[... 7075 more characters cut ...]
````

## ASSISTANT  2027-01-02T06:11:59

Prior-work verdict: CLEAR, and nothing public covers a cone or a sphere. I'll read the rest of that report, since it names the closest general lemmas I have to cite.

### TOOL CALL Bash  2027-01-02T06:12:00

````
command:
cd /WORK/PC-9019572; sed -n '40,200p' notes_literature.md | cut -c1-1300; ls ..|grep -i ftqc; ls -R dl | grep -i -E "lean|ftqc" | head
````

### TOOL RESULT  2027-01-02T06:12:01

````
on a finite set that contains it. A cut-off at size delta*n, as in step 7 of the plan, is needed.
- On the cone the natural choice L1, L2, M = -(L1+L2) fails along all of ray 0, far from the apex too. There L1 = a, L2 = max(b,c), M = min(b,c). If only the
  voters 2 and 3 are wrong, the gains are 1/2, 1/2 and -1, so the sum does not grow.
This does not show that every choice of functions fails. The plan's G has a min of two functions and a dropped mark, which reg_cluster does not allow.

## What would be new
The cone functional and its splitting lemma, the passage from cone to sphere, and the theorem on the sphere. Not new, and to be cited: the explanation tree, its
form for general sets and non-linear functions, the flat theorem, and the torus bound.

## Advice for the next stage
- Before writing steps 5 and 6, spend a short time on the question: are there finitely many functions on the cone that satisfy the reg_cluster conditions, perhaps different for
  different steps or phases? If yes, the splitting lemma and the log entropy term are not needed. This is an idea, not a result.
- Name reg_cluster and Theorem 26 as the closest earlier results. The proposal itself points to contours on countable sets, so a reader will ask about them.
- The proposer works with an AI tool on the same question since 2 Jan 2027. Search again just before release.

# Target 2 (weaker, route 2): lifetime e^{c n^beta} with beta < 1
Same statement with a stretched exponential. Sparse-noise renormalisation is a standard method (arXiv:1809.10145 uses it in its Appendix D for the sweep decoder). Not found for the sphere.
It does not answer the question, so it is not worth separate work.

# Target 3 (optional, part (b)): a finite-state rule on the icosahedral sphere
Abstract statement: one isotropic local rule that keeps a bit on a triangulated sphere with twelve cone points of angle 300 degrees, where no three-colouring exists.
Covered only by the sphere searches above and by one web search with "icosahedral OR fullerene". Nothing found. The plan does not work on it. Not searched deeply.

# Which target is worth the work
Target 1. No public source gives it directly or as a short corollary that I could see.

# Limits of this search
- The Zenodo records 25692487, 24877729 and 25783727 were read as abstracts only. 25021354 and 24822341 were also searched by keyword (sphere, octahedron, curvature, closed surface), with no hit.
- Old Toom-school papers (1980, 1990) and Bramson-Gray were not opened.
- Gong's thesis and the two Observer Patch Holography papers were searched by keyword, not read. The latter have no word on Toom or majority rules.
- FTQCLean: 24 of the 37 listed sweep-rule files were fetched, and only Explanation.lean was read.
- Web search is weak on pages a few days old.
````

### TOOL CALL Bash  2027-01-02T06:12:03

````
command:
cd /WORK/PC-9019572; mkdir -p dl/ftqc; cd dl/ftqc; A="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -m 60 -A "$A" "https://api.github.com/repos/LionSR/FTQCLean/git/trees/a0dbc0d3?recursive=1" | grep -o '"path": *"[^"]*Explanation[^"]*"'; for P in FTQCLean/SweepRule/Explanation.lean SweepRule/Explanation.lean; do curl -s -m 60 -A "$A" -o E_$(echo $P|tr / _) -w "%{http_code} $P\n" "https://raw.githubusercontent.com/LionSR/FTQCLean/a0dbc0d3/$P"; done; wc -l E_*; F=$(ls -S E_* | head -1); sed -n '10,40p;170,182p;274,290p;458,470p' $F | cut -c1-220
````

### TOOL CALL Bash  2027-01-02T06:12:04

````
command:
cd /PAPERS; sed -n 134,175p 2105.05968.txt | cut -c1-500; echo =====; sed -n 727,750p 2202.10999.txt | cut -c1-900; echo ====; sed -n 1339,1362p 2202.10999.txt | cut -c1-700
````

### TOOL RESULT  2027-01-02T06:12:35

````
"path":"FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean"
404 FTQCLean/SweepRule/Explanation.lean
404 SweepRule/Explanation.lean
 0 E_FTQCLean_SweepRule_Explanation.lean
 0 E_SweepRule_Explanation.lean
 0 total
````

### TOOL RESULT  2027-01-02T06:12:35

````
###### Theorem 1.6 .

Let $r=24$, and suppose $\varepsilon<\frac{1}{32\cdot r^{8}}$.
If $m=\infty$ then we have

$\Prob\mathopen{\{}\mskip 1.0mu\eta(w,t)\not=\zeta^{\prime}(w,t)\mskip 1.0mu\mathclose{\}}\leq 4r\varepsilon.$

If $m$ is finite then we have

$\Prob\mathopen{\{}\mskip 1.0mu\eta(w,t)\not=\zeta^{\prime}(w,t)\mskip 1.0mu\mathclose{\}}\leq 4r\varepsilon+(tN)\cdot 2rm^{2}(2r^{2}\varepsilon^{1/12})^{m}.$

The proof we give here is a further simplification of the simplified
proof of [ 1 ] .

###### Definition 1.7 .

Let $\mathrm{Noise}$ be the set of space-time points $v$ where $\eta$ does
not obey the transition rule $\mathrm{Trans}^{\prime}$.
Let us define a new process $\xi$ such that $\xi(w,t)=0$ if
$\eta(w,t)=\zeta^{\prime}(w,t)$, and 1 otherwise.
Let

$\mathrm{Corr}(a,b,u,t)=\mathop{\operator@font Maj}\nolimits(\xi(a,b,u,t),\xi(a+1,b,u,t),\xi(a,b+1,u,t)).$

For all points $(a,b,u,t+1)\not\in\mathrm{Noise}(\eta)$, we have

$\xi(a,b,u,t+1)\leq\max(\mathrm{Corr}(a,b,u-1,t),\mathrm{Corr}(a,b,u,t),\mathrm{Corr}(a,b,u+1,t)).$

Now, Theorem 1.6 can be restated as follows:

Suppose $\varepsilon<\frac{1}{32\cdot r^{8}}$.
If $m=\infty$ then

$\Prob\mathopen{\{}\mskip 1.0mu\xi(w,t)=1\mskip 1.0mu\mathclose{\}}\leq 4r\varepsilon.$

If $m$ is finite then

$\Prob\mathopen{\{}\mskip 1.0mu\xi(w,t)=1\mskip 1.0mu\mathclose{\}}\leq 4r\varepsilon+(tN)\cdot 2rm^{2}(2r^{2}\varepsilon^{1/12})^{m}.$

## 2 Proof using small explanation trees

###### Definition 2.8 (Covering process) .
=====
###### Theorem 26 (Peierls bound)

Let $\Phi=(\Phi_{i})_{i\in\Lambda}$ be a random monotone cellular automaton and let $\overline{X}$ be its maximal trajectory. Let

$\Lambda_{r}:=\big\{i\in\Lambda:\Phi_{i}=\mathchar 0\relax^{r}\big\}\quad(r=0,1)\quad\mbox{and}\quad\Lambda_{\bullet}:=\Lambda\backslash(\Lambda_{0}\cup\Lambda_{1}).$

(2.20)

Let $\sigma\geq 1$ be an integer and for each $i\in\Lambda_{\bullet}$ and $1\leq s\leq\sigma$, let ${\rm A}_{s,i}\in{\cal O}(\Phi_{i})$. Define ${\cal H}=(\vec{H}_{1},\ldots,\vec{H}_{\sigma})$ by

$\vec{H}_{s}:=\big\{(i,j):i\in\Lambda_{\bullet},\ j\in{\rm A}_{s,i}\big\}\qquad(1\leq s\leq\sigma).$

(2.21)

Fix $i\in\Lambda$ and let ${\cal T}_{i}$ denote the set of Toom contours rooted at $i$ (up to equivalence). Then

${\mathbb{P}}\big[\overline{X}(i)=0\big]\leq\sum_{T\in{\cal T}_{i}}{\mathbb{P}}\big[T\mbox{ is present in }(\Lambda,{\cal H})\big].$

(2.22)

If $\sigma=2$, then ( 2.22 ) remains true if we restrict the sum to Toom cycles rooted at $i$.

Proof Let $\Psi$ be the random monotone cellular automaton associated with the random typed dependence graph $(\Lambda,{\cal H})$. Then in view of ( 2.14 ) we have $\Psi_{i}=\Phi_{i}$ for $i\in\Lambda_{0}\cup\Lambda_{1}$ while

====
We now make these ideas precise and prove Lemma 40 . We start with a general observation. On any set $\Lambda$, we define a polar function of dimension $\sigma\geq 2$ to be a function ${\rm L}:\Lambda\to{\mathbb{R}}^{\sigma}$ such that

$\sum_{s=1}^{\sigma}{\rm L}_{s}(i)=0\qquad(i\in\Lambda).$

(5.18)

The following lemma makes a connection between Toom contours and polar functions.

###### Lemma 41 (Zero sum property)

Let $(v_{\circ},{\cal V},{\cal E},\psi)$ be a Toom contour with $\sigma\geq 2$ charges and let ${\rm L}:\Lambda\to{\mathbb{R}}^{\sigma}$ be a polar function of dimension $\sigma$. Then

$\sum_{s=1}^{\sigma}\sum_{(v,w)\in\vec{E}_{s}}\big({\rm L}_{s}(\psi(w))-{\rm L}_{s}(\psi(v))\big)=0.$

(5.19)

Proof We can rewrite the sum in ( 5.19 ) as

$\sum_{v\in V}\Big\{\sum_{s=1}^{\sigma}\sum_{(v,w)\in\vec{E}_{s,{\rm out}}(v)}{\rm L}_{s}(\psi(v))-\sum_{s=1}^{\sigma}\sum_{(u,v)\in\vec{E}_{s,{\rm in}}(v)}{\rm L}_{s}(\psi(v))\Big\}.$

(5.20)

At internal vertices, the term inside the brackets is zero because the number of incoming edges of each charge equals the number of outgoing edges of that charge. At the sources and sinks, the term inside the brackets is zero by the defining property ( 5.18 ) of a polar function, since there is precisel
[... 103 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T06:13:13

````
command:
cd /WORK/PC-9019572/dl/ftqc; A="Mozilla/5.0 (compatible; generic-research-client)"; rm -f E_*; curl -s -m 40 -A "$A" -o Explanation.lean.txt -w "%{http_code}\n" "https://raw.githubusercontent.com/LionSR/FTQCLean/a0dbc0d3/FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean"; wc Explanation.lean.txt; sed -n '12,34p;276,288p;460,469p' Explanation.lean.txt | cut -c1-200
````

### TOOL RESULT  2027-01-02T06:13:13

````
200
  472  4812 23565 Explanation.lean.txt
import Mathlib.Tactic.Ring

/-!
# Explanations of errors in an eroding dynamics

A combinatorial form of the proof of Toom's theorem by P. Berman, J. Simon and P. Gács (P. Gács,
arXiv:2105.05968, Sections 2 and 3). A set of points of space changes in time. Every point at the
time `s + 1` that is not a noise point has *excuses* at the time `s`, one for each of finitely many
functions `ℓ i`, and the sum of the values of the functions improves by at least one unit.

* `Reg.glue`: two regions with explanations, no common noise point and a link have an explanation.
* `System.reg_cluster`: **every cluster of points has an explanation**: a closed walk in space-time
  through given points `u i` of the cluster that visits `n` different noise points, such that
  `lam * length + β ∑ ℓ i (u i) ≤ α (n - 1)`.

## Differences to the source

Trees and spanned sets are replaced by closed walks that are glued one after the other, and the
number and the kind of the functions are arbitrary: they need not be linear, and their sum only has
to be at most zero. So the statement can be used for lattices with different types of vertices.
-/

open Finset
structure Explains (Y : System V ι) (G : SimpleGraph (ℕ × V)) (ℓ : ι → V → ℤ) (φ : ℤ) (s : ℕ) :
    Prop where
  sum_nonpos : ∀ x, ∑ i, ℓ i x ≤ 0
  arrow : ∀ x i, Y.Alive (s + 1) x → G.Adj (s, Y.exc s x i) (s + 1, x)
  fork : ∀ x i j, Y.Alive (s + 1) x → Y.exc s x i ≠ Y.exc s x j →
    G.Adj (s, Y.exc s x i) (s, Y.exc s x j)
  cost : ∀ x i j, Y.Alive (s + 1) x →
    LinkCost (fun k z => ℓ k z.2) φ (s, Y.exc s x i) (s, Y.exc s x j)
  progress : ∀ (u : ι → V), (∀ i, Y.Alive (s + 1) (u i)) →
    ∑ i, ℓ i (u i) + 1 ≤ ∑ i, ℓ i (Y.exc s (u i) i)

/-- A union of clusters with explanations. -/
def Cover (Y : System V ι) (G : SimpleGraph (ℕ × V)) (ℓ : ι → V → ℤ) (lam α β : ℤ) (s : ℕ)
`lam * length + β ∑ ℓ i (u i) ≤ α (n - 1)`. -/
theorem reg_cluster [Nonempty ι] (hE : ∀ s, Y.Explains G ℓ φ s)
    (hlam : 0 ≤ lam)
    (hβ : 2 * lam * (Fintype.card ι : ℤ) ≤ β) (hα : 2 * lam + β * φ ≤ α) (s : ℕ) :
    ∀ x ∈ Y.occ s, Reg G (fun k z => ℓ k z.2) lam α β (Y.cluster s x) (Y.noiseBelow s x) := by
  induction s with
  | zero => exact fun x hx =>
      reg_noise (le_trans (by positivity) hβ) (hE 0).sum_nonpos (Y.occ_zero hx)
  | succ s ih => exact fun x hx => reg_succ (hE s) hlam hβ hα ih hx
````

### TOOL CALL Bash  2027-01-02T06:13:14

````
command:
cd /WORK/PC-9019572/out; sed -i 's/(12, 24, 0.08, 12), (12, 24, 0.10, 12)/(12, 24, 0.08, 40), (12, 24, 0.10, 30)/' verify.py
sed -i 's/%d graphs, %d through a lifted apex, up to %d noise events" % (n, t, a, b)/%d graphs, %d through a lifted apex, up to %d noise events and %d arrows" % (n, t, a, b, ar)/' verify.py
python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt
````

### TOOL CALL Bash  2027-01-02T06:13:21

````
command:
cd /WORK/PC-9019572/out; cat > src/simulate.py <<'E'
"""Direct simulation of the rule on the sphere (numpy). Shares no code with verify.py. It is an illustration, not part of the proof.
usage: python3 -I simulate.py n p steps seed.  Noise writes 1 at random pairs."""
import sys
import numpy as np
n, p, steps, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
g = np.arange(-n, n + 1)
P = np.array([(x, y, z) for x in g for y in g for z in {n - abs(x) - abs(y), abs(x) + abs(y) - n} if abs(x) + abs(y) <= n])
idx = {tuple(q): i for i, q in enumerate(P)}
# two vertices are neighbours if they differ by 1 in two coordinates, or around an edge of the octahedron, in the sense |d|_1 = 2, |d|_inf = 1
mv = [d for d in np.ndindex(3, 3, 3) if sorted(abs(np.array(d) - 1)) == [0, 1, 1]]
nb = [[idx[tuple(q + np.array(d) - 1)] for d in mv if tuple(q + np.array(d) - 1) in idx] for q in P]
col = (abs(P[:, 0]) - abs(P[:, 1])) % 3
deg = np.array([len(a) for a in nb])
assert len(P) == 4 * n * n + 2 and sorted(set(deg)) == ([4, 6] if n > 1 else [4]) and (deg == 4).sum() == 6
V = np.array([([w for w in nb[i] if col[w] == (col[i] - 1) % 3] + [i])[:3] for i in range(len(P))])
rng = np.random.default_rng(seed)
v = np.zeros(len(P), int)
tot = np.zeros(len(P))
for s in range(steps):
    c = col == s % 3
    new = np.where(c, v[V].sum(1) >= 2, v)
    v = np.where(rng.random(len(P)) < p, 1, new).astype(int)
    tot += v
print("n=%d p=%g steps=%d seed=%d mean=%.4f worst vertex=%.4f degree-4 vertices=%.4f" % (n, p, steps, seed, tot.mean() / steps, tot.max() / steps, tot[deg == 4].mean() / steps))
E
rm -f runs/simulate.log; for a in "6 0.01" "12 0.01" "12 0.02" "24 0.02" "24 0.03" "12 0.05"; do timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1 & done; wait; cat runs/simulate.log
````

### TOOL RESULT  2027-01-02T06:13:30

````
exit 0
CLAIM 1: PASS  cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0  [n = 1..12, every vertex of the cover]
CLAIM 2: PASS  explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact  [n=1: 206 graphs, 206 through a lifted apex, up to 39 noise events and 57 arrows. n=1: 296 graphs, 296 through a lifted apex, up to 39 noise events and 57 arrows. n=2: 423 graphs, 358 through a lifted apex, up to 39 noise events and 72 arrows. n=3: 217 graphs, 159 through a lifted apex, up to 41 noise events and 79 arrows. n=4: 142 graphs, 66 through a lifted apex, up to 20 noise events and 40 arrows. n=6: 102 graphs, 76 through a lifted apex, up to 67 noise events and 148 arrows. n=12: 30 graphs, 4 through a lifted apex, up to 56 noise events and 127 arrows. n=12: 87 graphs, 63 through a lifted apex, up to 76 noise events and 173 arrows]
CLAIM 3: PASS  fibres of size <= 3 over a star, at most 12 steps, cutting of trees  [lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees]
CLAIM 4: PASS  constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)  [total error probability <= 1e-9 <= 1/4]
CLAIM 5: PASS  negative controls are rejected  [labels on the sphere itself, 20 impossible histories, p0 = 1e-23]
time 16 s
[This command modified 1 file you've previously read: verify.py. Call Read before editing.]
````

### TOOL RESULT  2027-01-02T06:13:32

````
[1]   Done                    timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1
[2]   Done                    timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1
[3]   Done                    timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1
[6]+  Done                    timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1
[4]-  Done                    timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1
[5]+  Done                    timeout 90 python3 -I src/simulate.py $a 20000 1 >> runs/simulate.log 2>&1
n=6 p=0.01 steps=20000 seed=1 mean=0.0203 worst vertex=0.0249 degree-4 vertices=0.0201
n=12 p=0.01 steps=20000 seed=1 mean=0.0204 worst vertex=0.0250 degree-4 vertices=0.0210
n=12 p=0.02 steps=20000 seed=1 mean=0.0412 worst vertex=0.0469 degree-4 vertices=0.0442
n=12 p=0.05 steps=20000 seed=1 mean=0.1114 worst vertex=0.1368 degree-4 vertices=0.1304
n=24 p=0.02 steps=20000 seed=1 mean=0.0409 worst vertex=0.0481 degree-4 vertices=0.0439
n=24 p=0.03 steps=20000 seed=1 mean=0.0624 worst vertex=0.0706 degree-4 vertices=0.0688
````

### TOOL CALL Bash  2027-01-02T06:14:49

````
command:
cd /WORK/PC-9019572/out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace('''def claim(k, text, fn):
    try:''','''def claim(k, text, fn):
    name = "CLAIM %d" % k if k < 5 else "CONTROL"
    try:''')
s=s.replace('print("CLAIM %d: PASS  %s  [%s]" % (k, text, info))','print("%s: PASS  %s  [%s]" % (name, text, info))')
s=s.replace('print("CLAIM %d: FAIL  %s  [%s]" % (k, text, e))','print("%s: FAIL  %s  [%s]" % (name, text, e))')
open('verify.py','w').write(s)
E
cat > proof.md <<'E'
# The three-class majority rule protects a bit on the octahedral sphere

## 0. Setting and theorem

**Sphere.** Fix n >= 1. The vertices of S are the integer points v = (v_1, v_2, v_3) with |v_1| + |v_2| + |v_3| = n. The surface |S| is the set of real
points with |x_1| + |x_2| + |x_3| = n. Each of its eight faces is cut into n^2 triangles in the usual way. So neighbours lie in a common face, and along an
edge two coordinates change by 1 in absolute value and the third stays. There are 4n^2 + 2 vertices. The six points (±n,0,0), (0,±n,0), (0,0,±n) have
degree 4 and are called apexes. All other vertices have degree 6.

**Classes.** The class of v is |v_1| - |v_2| mod 3. Inside the face with x_i >= 0 the three edge moves (-1,+1,0), (0,-1,+1), (+1,0,-1) change v_1 - v_2 by
-2, +1, +1, that is by +1 mod 3. So neighbours have different classes, each triangle has one vertex of each class, and the other faces follow by reflection.
This is the unique division of the problem, up to names. (If the names are permuted so that the cyclic order is reversed, the argument below is the same
with the classes renamed, because it uses only that class i reads class i - 1.)

**Rule.** Steps are t = 0, 1, 2, ... At step t the vertices of class t mod 3 are updated together. Each takes the majority of the values of its neighbours of
class t - 1 mod 3, called its *voters*. A vertex of degree 6 has three voters. An apex has two voters, and its old value is the third vote. Around a vertex the
classes of the neighbours alternate, so exactly every second neighbour is a voter. Then noise acts. E is a random set of pairs (vertex, step) with
P(A ⊂ E) <= p^|A| for every finite set A of pairs. At the pairs in E an adversary who knows the whole history chooses the value. A pair in E may also
have a vertex that is not updated at this step. All values are 0 before step 0. (If the first step has another number, shift time. This changes nothing.)

**Theorem.** Let p_0 = 10^-30 and c = 1/50. For all p <= p_0, all n >= 1, all such noise sets and adversaries, all vertices v and all integers t with
0 <= t <= e^{cn}, the probability that v has the value 1 after step t is at most 10^-9. In particular it is at most 1/4.

So the answer to question (a) is yes. No independence, no monotonicity argument and no property of the adversary is used. The constants are not optimised.

**Idea.** In the flat lattice the proof of Toom's theorem uses three linear functions with sum 0. Around an apex the total angle is 240 degrees, and a walk
around it permutes the three functions cyclically. On the 3-fold cover of the sphere that is branched at the six apexes the three functions are single valued
near every point, *including the lifted apexes*. And a single wrong voter of an apex lifts to three wrong voters, one in each of the three directions.
So the flat argument holds word for word on the universal cover of this surface. Small explanations there come down to the sphere with a loss of a factor of at most 3.

## 1. The branched cover

An edge of S between class i and class i+1 (mod 3) is directed from i to i+1. Then w is a voter of v exactly if there is a directed edge w -> v. The edges of
a triangle T form a directed cycle 0 -> 1 -> 2 -> 0. Orient |S|. Put eps(T) = +1 if this cycle runs counterclockwise and eps(T) = -1 otherwise. Two triangles with a common edge
have opposite signs, because both contain this edge with the same direction and lie on different sides of it.

**Definition of X.** Take three copies (T, f), f in Z_3, of every triangle T. In (T, f) the edge from class i to class i+1 gets the *label* f + i eps(T) in Z_3, i = 0, 1, 2. This is well defined on
the cycle because 3 eps = 0 mod 3. The three labels of a triangle are all different, and along the cycle they change by eps(T) at each edge. Glue (T, f) to (T', f') along a common
edge of T and T' if this edge has the same label in both. For each label there is exactly one copy of T and one of T', so X is a closed surface made of
triangles with labelled directed edges. Let pi: X -> S be the projection.

**Lemma 1.**
(a) A vertex v of degree 6 has three preimages of degree 6, and pi is a bijection near each of them. The three voters of such a preimage (sources of its incoming edges) have incoming
edges with the three different labels 0, 1, 2.
(b) An apex v with voters a and b has one preimage, of degree 12. It has six incoming edges. Three of them come from lifts of a and carry the three different labels 0, 1, 2. The same holds for b.

*Proof.* Go counterclockwise around a preimage of v. Edges that leave v and edges that enter v alternate. Let e and e' be consecutive edges, in the triangle (T, f). If eps(T) = +1, the
counterclockwise triangle is v -> w -> w' -> v, so e leaves v and e' enters v. On the cycle, e' comes two places after e, so its label is label(e) + 2 = label(e) - 1. If eps(T) = -1,
then e enters v and e' leaves v, and e' follows e on the cycle, so its label is label(e) + eps(T) = label(e) - 1. So each counterclockwise step
lowers the label by 1. After one turn around v, which has d steps, the label has changed by -d. For d = 6 this is 0 mod 3, so the walk closes after one turn. There are
18 labelled edges at v, hence three preimages of degree 6. Incoming edges are two steps apart, so the labels of the three incoming edges are m, m - 2, m - 4, which are all different mod 3.
For d = 4 one turn changes the label by -4 = -1 mod 3. So the walk closes only after three turns, and there is one preimage of degree 12. The edges over a fixed
voter a are 4 steps apart. Their labels are m, m - 4, m - 8, which are all different mod 3. ∎

**Universal cover.** Let Y be the universal cover of a connected component of X, with the lifted triangles, directions and labels. Y is simply connected. The map Y -> X is a bijection near every vertex, so Lemma 1 also describes the
vertices of Y. We also write pi for the map Y -> S.

**Lemma 2.** There are functions L_0, L_1, L_2 from the vertices of Y to the integers such that for every directed edge y -> x with label l
L_i(x) - L_i(y) = 2 if i = l, and = -1 if i ≠ l, and such that L_0 + L_1 + L_2 = 0 at every vertex.

*Proof.* Fix i. Prescribe the increments 2 and -1 as stated. The sum over the directed boundary cycle of a triangle is 2 - 1 - 1 = 0, because the three labels are different. So the increments form a closed
1-cochain. Y is simply connected, so it is the coboundary of a function L_i, unique up to a constant. Along each edge the sum of the three increments is 2 - 1 - 1 = 0, so L_0 + L_1 + L_2 is constant on the connected Y. Choose the
constants so that all three functions are 0 at one vertex. ∎

Consequence. If y is a voter of x in Y and the edge y -> x has label l, then
(1) L_i(y) = L_i(x) + 1 for i ≠ l, and L_l(y) = L_l(x) - 2. In all cases L_i(y) <= L_i(x) + 1.

## 2. Errors and excuses

Fix one realisation of the noise set and of all values. An *event* is a pair (x, s) with x a vertex of Y, s >= 0 and pi(x) of class s mod 3. It is *wrong* if pi(x) has the value 1 after step s. A wrong event is
a *noise event* if (pi(x), s) is in E.

**Lemma 3.** Let (x, s) be a wrong event that is not a noise event. Then s >= 1, and there are voters x_0, x_1, x_2 of x in Y, not necessarily different, such that (x_i, s-1) is wrong and L_i(x_i) = L_i(x) + 1 for i = 0, 1, 2.
If x_i ≠ x_j, then the edges from x_i and x_j to x have different labels or x_i, x_j are lifts of different or equal voters of pi(x). If pi(x) is an apex, we can take x_0, x_1, x_2 to be three lifts of one voter.

*Proof.* The value of pi(x) after step s is the majority at step s. The voters were updated at step s - 1, and their values are read after step s - 1. For s = 0 all voters have the value 0. Then a vertex of degree 6 gets 0, and an apex gets
0 too because at most one of its three votes is 1. So s >= 1. If pi(x) has degree 6, at least two voters are wrong. By Lemma 1(a) their lifts next to x have different labels, so for each i one of them has a label different from i. By (1) this one can serve as x_i. If pi(x) is an
apex, at least two of the three votes are 1, and only one of them is the old value. So at least one voter a is wrong. By Lemma 1(b) x has three voters over a, with labels 0, 1, 2, and all three are wrong. Take
for x_i the one with label i + 1 mod 3. ∎

(The second sentence of the lemma is only a description and is not used. What is used is the last sentence, in Lemma 7.)

For each wrong event that is not a noise event fix such a choice, the *excuses* of the event. Draw an *arrow* from (x, s) to each of its excuses (x_i, s-1). Noise events have no arrows to step s - 1. If (x_i, s-1) ≠ (x_j, s-1), call the pair a *fork*.
Both ends of a fork are voters of the same x, so by (1), for any choice of z_0, z_1, z_2 among the two ends,
(2) L_0(z_0) + L_1(z_1) + L_2(z_2) <= L_0(x) + L_1(x) + L_2(x) + 3 = 3.

**Clusters.** Let G_s be the graph of all wrong events at steps <= s with the arrows as undirected edges. A *cluster* at step s is the set K of all step-s events in one component C(K) of G_s that contains an event of step s.
Different clusters at the same step have disjoint components. If a cluster contains a noise event, it consists of this event alone, because a noise event of step s is isolated in G_s.

**Lemma 4.** Let K be a cluster at step s without noise events. Let V_K be the set of clusters at step s - 1 that contain an excuse of an event of K. Join two different clusters in V_K if a fork made of two excuses of one event of K has one end in each. Then this graph H_K is connected, and
C(R) ⊂ C(K) for each R in V_K.

*Proof.* The inclusion holds because an arrow joins K and R. Let R, R' be in V_K with arrows from k and k' in K into R and R'. There is a path in G_s from k to k'. Start with the arrow from k into R and then follow the path, first going back to k, and end with the
arrow from k' into R'. We get a walk in G_s from R to R'. Cut it at its visits to step s. Arrows only join consecutive steps, so each part between two consecutive visits, and the first and last part, stays at steps <= s - 1, and
begins and ends at step s - 1. So it lies in one component of G_{s-1}, and its two ends are in one cluster of V_K. At a visit to an event k'' of step s, the walk comes from one excuse of k'' and goes to an excuse of k''. These two are equal or form a fork. So consecutive parts belong to the same cluster or
to clusters joined in H_K. ∎

## 3. Small explanations

**Lemma 5 (telescoping).** Let H be a finite tree. Its nodes R are pairwise disjoint sets of vertices of Y. Each edge e of H between R and R' carries a pair {y, y'} with y in R and y' in R'. Let u_i be in a node R_i for i = 0, 1, 2, and let each leaf of H be one of the R_i. (If H has one node, this is R_0 = R_1 = R_2.)
For a node R let w_i(R) = u_i if R = R_i, and otherwise let w_i(R) be the end in R of the first edge on the path in H from R to R_i. For an edge e let w_i(e) be the end of e that is nearer to R_i. Then
sum over nodes R and i of L_i(w_i(R)) + sum over edges e and i of L_i(w_i(e)) = L_0(u_0) + L_1(u_1) + L_2(u_2).
Moreover, each end in R of an edge at R is one of w_0(R), w_1(R), w_2(R).

*Proof.* Fix i. Each node R ≠ R_i has exactly one first edge toward R_i, and each edge e is the first edge for exactly one node, namely for its node farther from R_i. So e contributes L_i at its far end (through the node) and L_i at its near end (through w_i(e)). Together these are L_i(y) + L_i(y'), and this does not depend on
which end is near. So the left side is the sum of all L_i(u_i) plus the sum over edges of [sum over i of L_i(y)] + [sum over i of L_i(y')] = 0 + 0. For the last statement, let e be an edge at R. If e is removed, the part of H without R contains a leaf of H, or it is a single node, which is then a leaf of H. This leaf is some R_i. So w_i(R) is the end of e in R. ∎

**Lemma 6 (explanation).** Let K be a cluster at step s and v_0, v_1, v_2 in K, not necessarily different. There is a finite connected graph Gamma with these properties. Its vertices are events in C(K), and (v_i, s) are among them. Its edges are
arrows and forks. If N is the number of its noise events, F the number of its forks and A the number of its arrows, then there is an integer m >= 0 with
N = F + 1, A <= 3m, and L_0(v_0) + L_1(v_1) + L_2(v_2) + 3m <= 3F.

*Proof.* Induction on s. If K contains a noise event, then K is this one event, v_0 = v_1 = v_2, the sum of the L_i is 0, and Gamma is this single vertex with N = 1, F = A = m = 0. By Lemma 3 this covers s = 0.
Otherwise let u_i be the excuse number i of (v_i, s), so L_i(u_i) = L_i(v_i) + 1. Let R_i be the cluster that contains u_i. By Lemma 4 the graph H_K is connected. Let H be a smallest (finite) subtree of H_K that contains R_0, R_1, R_2. Then each leaf of H is one of the R_i. Each edge of H carries a fork.
Apply Lemma 5. For each node R of H apply the induction hypothesis to R with the events w_i(R), and get Gamma_R with N_R, F_R, A_R, m_R. The sets C(R) are disjoint for different R, so the graphs Gamma_R are disjoint. Let Gamma be the union of all Gamma_R, the forks on the edges of H, the events (v_i, s) and the
arrows from (v_i, s) to (u_i, s-1). By Lemma 5 the ends of the forks are vertices of the graphs Gamma_R, and so are the u_i. So Gamma is connected, and its vertices lie in C(K). Let h be the number of edges of H. The forks on H join different clusters, so they are not in any Gamma_R. Hence F = h + sum F_R. The events (v_i, s) are not noise events, so N = sum N_R = sum F_R + (h + 1) = F + 1.
Put m = 1 + sum m_R. Then A <= 3 + sum 3 m_R = 3m. By (2) each edge e of H has sum_i L_i(w_i(e)) <= 3. So by Lemma 5
sum_i L_i(v_i) + 3m = sum_i L_i(u_i) + 3 sum m_R = sum_R [ sum_i L_i(w_i(R)) + 3 m_R ] + sum_e sum_i L_i(w_i(e)) <= sum_R 3 F_R + 3h = 3F. ∎

Take v_0 = v_1 = v_2 = x for a wrong event (x, s). The sum of the L_i is 0, so m <= F and A + F <= 4F. This gives

**Corollary.** Every wrong event (x, s) lies in a connected graph Gamma of arrows and forks with N >= 1 different noise events and at most 4(N - 1) edges.

(This is the explanation tree of Gács, arXiv:2105.05968, Section 3, after Toom, Berman and Simon. The proof is given in full because the points live on Y and because the tree lemma is arranged differently.)

## 4. Back to the sphere

The noise events of Gamma are different in Y x time. Their projections to S x time may coincide.

**Lemma 7.** (a) Let T be a connected graph of arrows and forks with M edges and 2M < n/3. Then each pair (v, s) is the projection of at most three vertices of T.
(b) Let g(M) be the number of pairs (projection of a tree T, set of projected noise events of T) that can occur for a tree T of arrows and forks with M edges and with a vertex that projects to a given pair (v, s), n >= 2. Here only the sets Q = pi(noise events of T) are counted. Then the number of possible sets Q is at most 2 · 96^M.

*Proof.* (a) Let x be the first coordinate (in Y) of a vertex of T. Some coordinate of pi(x) has absolute value >= n/3. By symmetry let it be the first one, and positive. An arrow corresponds to one edge of Y, and a fork to a path of two edges of Y through the common reader of its two ends. So every vertex of T is joined to x by a path in Y with at most 2M < n/3 edges.
Along an edge of S a coordinate changes by at most 1, and linearly in between. So the projections of all these paths stay in O = {points of |S| with first coordinate > 0}. O is an open disc and contains one apex, a = (n, 0, 0). (For n >= 1 the other apexes have first coordinate 0 or -n.) The preimage O' of O in X is a 3-fold cover of O branched only at a, where by Lemma 1 all three sheets meet.
So O' without the point over a is a connected 3-fold cover of a punctured disc, hence a punctured disc, and O' is a disc. It is simply connected. So each component of the preimage of O' in Y is mapped bijectively to O', and contains at most three points over each point of O. All vertices of T have their first coordinate in one such component.
(b) Let (y, r) be an event with y in Y, v = pi(y). The projection of a neighbour of (y, r) by an arrow or a fork is one of at most 12 pairs. Arrows to step r - 1 lead to a voter of v, at most 3 choices. Arrows from step r + 1 come from a vertex with voter v, at most 3 choices. A fork goes through a common reader z of its two ends, and pi(z) is one of at most 3 vertices. If pi(z) has degree 6,
the other end projects to one of the two other voters of pi(z). If pi(z) is an apex, both ends are lifts of one voter by Lemma 3, so the other end projects to v itself. This gives at most 6 choices.
Walk around T by depth first search from the given vertex. The walk has 2M moves, each forward or back, so there are at most 4^M patterns. Each of the M forward moves has at most 12 projections, so there are at most 12^M choices. Finally mark which of the M + 1 vertices are noise events, 2^(M+1) choices. These data determine the projections of all vertices of T and the set Q. The product is 2 · 96^M. ∎

(In (b) the function g is not needed further. We use only the bound on the number of sets Q.)

**Lemma 8 (cutting).** Let T be a finite tree with at least k >= 1 edges. Its edges can be divided into connected parts with at least k and at most 3k - 2 edges each, or exactly k = 1 edge each when k = 1.

*Proof.* Choose a root. Let v be a vertex farthest from the root among those with at least k edges below them. For each child w of v the branch, made of the edge vw and all edges below w, has at most k edges, because w has at most k - 1 edges below it. Collect branches at v one after the other until there are at least k edges. The collection is connected and has at most (k - 1) + k = 2k - 1 edges. Remove it. The rest is a tree
that contains the root and v. Repeat while the rest has at least k edges. At the end at most k - 1 edges are left. Add them to the part removed last. This part contains its vertex v, which belongs to the rest, so the union is connected. It has at most 3k - 2 edges. At least one part was removed, because T has at least k edges. For k = 1 we have 3k - 2 = 1. ∎

## 5. Proof of the theorem

Let p <= p_0 = 10^-30, c = 1/50, t <= e^{n/50}, and q = 96 p^{1/12}. Let Q = 0.304. Then q <= Q because 96^12 · 10^-30 <= 0.304^12.

**Case n <= 1000.** If v has the value 1 after step t, then E contains a pair with step <= t, since without noise all values stay 0. There are at most (4n^2 + 2)(t + 1) such pairs, each with probability at most p. So the probability is at most (4 · 1000^2 + 2)(e^20 + 1) 10^-30 <= 10^-14.

**Case n >= 1000.** Let s be the last step <= t at which v is updated. Then s >= t - 2. If v has the value 1 after step t, then one of the (at most two) pairs (v, r) with s < r <= t is in E, or v has the value 1 after step s. The first has probability at most 2p. If v was never updated up to step t, only the first can happen, with at most two pairs.
In the second case choose a vertex x of Y over v. (x, s) is a wrong event. Let Gamma be its graph from the corollary and let T be a spanning tree of Gamma. T contains all N noise events and has M <= 4(N - 1) edges. Let k = ceil(n/18) - 1. Then k >= n/18 - 1 > 54 and 6k < n/3.

*(A) M < k.* By Lemma 7(a), which applies because 2M < 6k < n/3, the set Q_T of projected noise events has at least N/3 >= (M/4 + 1)/3 elements. All of them are in E. By Lemma 7(b), applied at (v, s), and the condition on E, the probability that this happens for some T is at most
sum over M >= 0 of 2 · 96^M p^{(M/4 + 1)/3} = 2 p^{1/3} sum q^M <= 2 p^{1/3} / (1 - Q).

*(B) M >= k.* Cut T by Lemma 8 into parts T_j with M_j edges, k <= M_j <= 3k - 2. Let N_j be the number of noise events in T_j. Each vertex of T is in some part, so sum N_j >= N >= M/4 + 1 > sum M_j/4. So some part has N_j > M_j/4. Since 2 M_j < 6k < n/3, Lemma 7(a) gives more than M_j/12 different projected noise events, all in E.
The part has a vertex that projects to one of the at most (4n^2 + 2)(t + 1) pairs (vertex, step <= t). By Lemma 7(b) the probability of (B) is at most
(4n^2 + 2)(t + 1) sum over M >= k of 2 · 96^M p^{M/12} <= (4n^2 + 2)(e^{n/50} + 1) · 2 Q^k / (1 - Q) <= B(n), where B(n) = (4n^2 + 2)(e^{n/50} + 1) · 2 Q^{n/18 - 1} / (1 - Q).

*Numbers.* Let r = 0.937. Then r^18 >= Q, so Q^{1/18} <= r. Also e^{1/50} <= 1.0203. For n >= 1000 we have (4(n+1)^2 + 2)/(4n^2 + 2) <= ((n+1)/n)^2 <= 1.001^2 and (e^{(n+1)/50} + 1)/(e^{n/50} + 1) <= e^{1/50}. So B(n+1)/B(n) <= 1.001^2 · 1.0203 · 0.937 < 1, and B(n) <= B(1000) <= (4 · 1000^2 + 2)(e^20 + 1) · 2 · r^1000 / (Q (1 - Q)) <= 10^-11.
In (A), 2 · 10^-10 / (1 - 0.304) + 2p <= 3 · 10^-10. The total is at most 3 · 10^-10 + 10^-11 <= 10^-9. The program checks these inequalities with exact fractions (claim 4). ∎

## 6. Remarks

1. *Both bits.* The majority rule commutes with the exchange of 0 and 1. So the theorem also holds for the start with 1 everywhere and noise that writes 0.
2. *What is used at an apex.* Only this: without noise an apex becomes 1 only if at least one of its two voters is 1. So the same proof covers, for example, the rule in which an apex becomes 1 as soon as one voter is 1.
3. *A wrong face.* A whole wrong face of the sphere persists without noise. This is no contradiction. Its lift to Y is an infinite set, because the lifts of the face are joined at the lifted apexes. An explanation of it in Y uses the same noise events of S x time again and again through different lifts. Lemma 7(a) excludes this below size n/3, and this is where the restriction t <= e^{cn} enters.
4. *Not settled here.* Question (b), the icosahedron, is not treated. There the angle at a special vertex is 300 degrees, a walk around it turns directions by 60 degrees, and the classes do not exist. The true threshold of the rule is far above 10^-30, and no attempt is made to find it.
E
date -u
````

### TOOL RESULT  2027-01-02T06:14:49

````
Sat Jan  2 06:14:49 UTC 2027
````

## ASSISTANT  2027-01-02T06:15:11

I'm tightening a few sentences in the proof: a superfluous statement in Lemma 3, the wording of Lemma 7(b) and the remark on class names. I'm also opening two nearby papers the search turned up.

### TOOL CALL Bash  2027-01-02T06:15:18

````
command:
cd /WORK/PC-9019572/out; python3 - <<'E'
s=open('proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
i=s.index("This is the unique division of the problem"); j=s.index("**Rule.**")
s=s[:i]+"""This is the unique division of the problem, up to names.
Other names change nothing below. Exchanging coordinates 1 and 2 reverses the cyclic order of the classes, and a cyclic shift of the names only changes which class is updated at step 0, which is not used.

"""+s[j:]
r("""If x_i ≠ x_j, then the edges from x_i and x_j to x have different labels or x_i, x_j are lifts of different or equal voters of pi(x). If pi(x) is an apex, we can take""","""If pi(x) is an apex, we can take""")
r("""(The second sentence of the lemma is only a description and is not used. What is used is the last sentence, in Lemma 7.)

""","")
i=s.index("(b) Let g(M) be"); j=s.index("*Proof.* (a) Let x be the first")
s=s[:i]+"""(b) Let n >= 2 and fix a pair (v, s). Consider all trees T of arrows and forks with M edges that have a vertex over (v, s), for all realisations of noise and values. Let Q_T be the set of the projections of the noise events of T. Then at most 2 · 96^M different sets Q_T occur.

"""+s[j:]
r("Let x be the first coordinate (in Y) of a vertex of T.","Let x be the space part (in Y) of one vertex of T.")
r("All vertices of T have their first coordinate in one such component.","The space parts of all vertices of T lie in one such component.")
r("""(In (b) the function g is not needed further. We use only the bound on the number of sets Q.)

""","")
r("the projections of all vertices of T and the set Q. The","the projections of all vertices of T and the set Q_T. The")
r(" edges each, or exactly k = 1 edge each when k = 1."," edges each.")
r(" For k = 1 we have 3k - 2 = 1. ∎"," ∎")
r("If e is removed, the part of H without R contains a leaf of H, or it is a single node, which is then a leaf of H. This leaf is some R_i. So w_i(R)","If e is removed, the part of H without R contains a leaf of H. This leaf is some R_i, and e is the first edge on the path from R to it. So w_i(R)")
open('proof.md','w').write(s)
E
grep -n ";" proof.md | head; cd ..; T=/TOOLS
python3 -I $T/read_paper.py 2101.12682 | sed -n 1,14p | cut -c1-900 & python3 -I $T/read_paper.py 2501.09660 --lines 192-222 | cut -c1-500 & wait; python3 -I $T/list_issues.py PC-9019572; python3 -I $T/list_issues.py PC-9019572 --comments 19572 | tail -5 | cut -c1-300; date -u
````

### TOOL CALL WebSearch  2027-01-02T06:15:19

````
query:
noisy majority cellular automaton cone point curvature defect lattice "Toom" three linear functions branched cover exponential relaxation time sphere doctoral thesis

mode:
standard
````

### TOOL RESULT  2027-01-02T06:15:20

````
192: ### 1.4 A cellular automaton on the triangular lattice
  193: 
  194: Figure 1: A monotone cellular automaton with intrinsic randomness on the triangular lattice. The value of the point in the middle is replaced by the value that holds the majority in a set chosen uniformly at random from the three sets drawn in the picture.
  195: 
  196: In this subsection we consider the cellular automaton $\Phi^{p}$ with intrinsic randomness of the form ( 1.8 ) with $\Lambda:={\mathbb{Z}}^{3}$, $m:=3$, $\mathbf{r}$ the uniform distribution on $\{1,2,3\}$, and the local maps $\mathchar 0\relax_{1},\mathchar 0\relax_{2},\mathchar 0\relax_{3}$ given by
  197: 
  198: $\begin{array}[]{r@{\,}c@{\,}l}\displaystyle\mathchar 0\relax^{\rm SWC}(x)&:=&\displaystyle{\tt round}\big([x(0,0,-1)+x(0,-1,-1)+x(-1,0,-1)]/3\big),\\[5.0pt]
  199: \displaystyle\mathchar 0\relax^{\rm SUC}(x)&:=&\displaystyle{\tt round}\big([x(0,0,-1)+x(0,-1,-1)+x(1,1,-1)]/3\big),\\[5.0pt]
  200: \displaystyle\mathchar 0\relax^{\rm WUC}(x)&:=&\displaystyle{\tt round}\big([x(0,0,-1)+x(-1,0,-1)+x(1,1,-1)]/3\big).\end{array}$
  201: 
  202: (1.19)
  203: 
  204: We call $\mathchar 0\relax^{\rm SWC}$ the South-West-Center voting rule , $\mathchar 0\relax^{\rm SUC}$ the South-Up-Center voting rule , and $\mathchar 0\relax^{\rm WUC}$ the West-Up-Center voting rule . These maps satisfy ( 1.6 ) for the height function $h(i_{1},i_{2},i_{3}):=-i_{3}$ and hence fit in the scheme ( 1.3 ), which means that space-time has the form $\Lambda={\mathbb{Z}}^{2}\times{\mathbb{Z}}$ where ${\mathbb{Z}}^{2}$ is space and ${\mathbb{Z}}$ is time.
  205: 
  206: The cellular automaton $\Phi^{p}$ we have just defined has a nice symmetry that becomes more apparent when we view the space ${\mathbb{Z}}^{2}$ as a graph in which each each point $(i_{1},i_{2})$ is adjacent to six other points, which are $(i_{1}\pm 1,i_{2})$, $(i_{1},i_{2}\pm 1)$, as well as $(i_{1}-1,i_{2}-1)$ and $(i_{1}+1,i_{2}+1)$. As illustrated in Figure 1 , ${\mathbb{Z}}^{2}$ equipped with this graph structure is the triangular lattice. As an application of our methods, in Subsect
  207: 
  208: ###### Theorem 4 (Majority rules on the triangular lattice)
  209: 
  210: The random monotone cellular automaton that applies the maps $\mathchar 0\relax^{\rm SWC},\mathchar 0\relax^{\rm WUC}$, and $\mathchar 0\relax^{\rm SUC}$ with equal probabilities is stable. Moreover, for this cellular automaton, $p_{\rm c}\geq 7.7\cdot 10^{-13}$.
  211: 
  212: Numerical simulations suggest that for this model the true value of the critical noise parameter is $p_{\rm c}\approx 0.031$. This cellular automaton does not satisfy the conditions of [ SST24 , Thm 9] and as far as we know its stability does not follow from any previously known results.
  213: 
  214: ### 1.5 Cooperative branching and the identity map
  215: 
  216: We finally consider the cellular automaton on $\Lambda={\mathbb{Z}}^{3}$ that applies the maps
  217: 
  218: $\begin{array}[]{r@{\,}c@{\,}l}\displaystyle\mathchar 0\relax^{\rm coop}(x)&:=&\displaystyle x(0,0,-1)\vee[x(0,1,-1)\wedge x(1,0,-1)],\\[5.0pt]
  219: \displaystyle\mathchar 0\relax^{\rm id}(x)&:=&\displaystyle x(0,0,-1),\end{array}$
  220: 
  221: (1.20)
  222: 
cache file: /PAPERS/2101.12682.txt (2582 lines)
# Self-stabilisation of cellular automata on tilings

arXiv:2101.12682 (fetched 2027-01-02)

## Abstract

Given a finite set of local constraints, we seek a cellular automaton (i.e., a local and uniform algorithm) that self-stabilises on the configurations that satisfy these constraints. More precisely, starting from a finite perturbation of a valid configuration, the cellular automaton must eventually fall back into the space of valid configurations where it remains still. We allow the cellular automaton to use extra symbols, but in that case, the extra symbols can also appear in the initial finite perturbation. For several classes of local constraints (e.g., $k$-colourings with $k\neq 3$, and North-Ea
[... 696 more characters cut ...]
````

### TOOL RESULT  2027-01-02T06:15:26

````
Web search results for query: "noisy majority cellular automaton cone point curvature defect lattice "Toom" three linear functions branched cover exponential relaxation time sphere doctoral thesis"

Links: [{"title":"1996 015 park phdthesis","url":"https://cs-web.bu.edu/faculty/gacs/toomandre-com-backup/techreports/pdf/1996-015-park-phdthesis.pdf"},{"title":"research.dial.uclouvain.be","url":"https://research.dial.uclouvain.be/bitstreams/[id]/download"},{"title":"Coarsening and Bifurcations in Wide-Range Two-Dimensional Totalistic Cellular Automata","url":"https://arxiv.org/pdf/2604.10082"},{"title":"An Intrinsically Active Ordered Phase on a Tree","url":"https://arxiv.org/pdf/2612.15477"},{"title":"Probabilistic cellular automata with Andrei Toom","url":"https://arxiv.org/pdf/2306.13226"},{"title":"Fredrickson Andersen Model and Noisy Majority Vote Process on Nonamenable Graphs","url":"https://arxiv.org/pdf/2508.06935"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2501.09660"},{"title":"arxiv.org","url":"https://arxiv.org/html/2202.10999v2"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.10082"},{"title":"Colloquium: Quantum and Classical Discrete Time Crystals","url":"https://arxiv.org/pdf/2305.08904"}]

The search didn't turn up the specific thesis you described (cone points, curvature defects, a branched cover of the sphere, or three linear functions). It did surface related material on noisy majority automata and relaxation times:

- **Park's PhD thesis (1996)** is the closest match. It studies relaxation time, a measure of how long a noisy mixing system keeps its information. Relaxation time is known to grow as (1/ε)^c for noisy local voting. It also discusses the "soldiers rule" and the GKL rule, but the excerpt doesn't mention cones, branched covers, or spheres. The tail of the excerpt is the table of contents, which lists a "Relaxation time" chapter and a "Relaxation upper bound" section.
- **Toom's work on noisy cellular automata**: a commentary on Toom's work says his best-known result is a refutation of the conjecture that noisy probabilistic cellular automata are always ergodic. It describes non-ergodic noisy automata as a form of error correction.
- **Toom contours and stability**: a 2022 paper by Swart and coauthors on Peierls bounds from Toom contours covers Toom's necessary and sufficient conditions for the all-one fixed point to be stable against small random perturbations.
- **Curvature and majority voting**: a 2026 arXiv paper on majority-vote automata with variable interaction range reports that its dynamics stops when clusters with a definite curvature radius are established. This relates to curvature, but it is not about cone points or spheres.

For the sphere/cone-point/branched-cover framing, a more targeted search on the geometric setup (for example, "Toom rule Riemann surface" or "noisy majority automaton orbifold") might find the source.


````

## ASSISTANT  2027-01-02T06:15:30

Nothing new turned up, and no competing post has appeared. Writing the remaining deliverables and doing the final run.

### TOOL CALL Bash  2027-01-02T06:16:03

````
command:
cd /WORK/PC-9019572/out; cat > README.md <<'E'
# Yes: the three-class majority rule protects one bit on the octahedral sphere for a time e^{n/50}

**Result.** Take the rule of part (a) on the octahedral sphere with 4n^2 + 2 vertices, started from 0 everywhere. Let p_0 = 10^-30 and c = 1/50. For all p <= p_0, all n >= 1, all noise sets with
P(A ⊂ E) <= p^|A|, all adversaries, all vertices and all t <= e^{cn}, the value 1 has probability at most 10^-9, which is below 1/4. This answers part (a) with explicit constants. By the symmetry of the majority rule the other bit is protected too.

**Method.** A walk around a vertex of degree four permutes the three linear functions of Toom's argument cyclically. So they become single valued on the 3-fold cover of the sphere branched at the six special vertices. There a special vertex has degree 12, and each of
its two voters lifts to three voters, one for each direction. This makes Toom's argument in the form of Berman, Simon and Gács valid at the special vertices too. It runs on the universal cover of this surface and produces a connected explanation with N noise events and at most 4(N - 1) edges.
An explanation with fewer than about n/18 edges lies over the neighbourhood of one special vertex, so its noise events project to the sphere at most 3 to 1. Longer explanations contain a part of about n/18 to n/6 edges with many noise events, which costs e^{-const n}.

## Claims

1. On the branched cover every vertex has degree 6 or 12, a regular vertex has voters in the three different directions, each voter of a special vertex lifts to all three directions, and the three functions are locally defined with sum 0. Proved in `proof.md`, Lemmas 1 and 2. `CLAIM 1` tests it for n = 1 to 12.
2. Every wrong value that is not noise has a connected explanation on the universal cover with N different noise events, N - 1 forks and at most 3(N - 1) arrows. Proved in `proof.md`, Lemmas 3 to 6. `CLAIM 2` builds the explanations of the proof on random histories for n = 1, 2, 3, 4, 6, 12 and tests every identity exactly.
3. Explanations with M edges and 2M < n/3 project at most 3 to 1, at most 2 · 96^M sets of noise events occur for one starting point, and large explanations can be cut into parts. Proved in `proof.md`, Lemmas 7 and 8. `CLAIM 3` tests the ingredients for small n and random trees.
4. The theorem holds with p_0 = 10^-30 and c = 1/50, with error probability at most 10^-9. The reduction to four inequalities is in `proof.md`, Section 5. `CLAIM 4` checks the inequalities with exact fractions.

For all n the theorem rests on the written proof. A PASS for claims 1 to 3 is a test in the stated finite range.

## Reproduce

`python3 -I verify.py` from inside this folder (standard library only, under one minute). The line `CONTROL` reports wrong inputs that must be rejected. `src/simulate.py` is a separate simulation (numpy) with results in `runs/simulate.log`. It is an illustration only.

## Closest earlier results, and what is new

- P. Gács, arXiv:2105.05968 (after Toom, Berman and Simon): the explanation tree and the bound on a flat torus, with a failure term exponentially small in its size. The proof here follows this scheme.
- J. Swart, R. Szabó, C. Toninelli, arXiv:2202.10999: Toom contours on any countable set (Theorem 26). The sum over contours is then bounded with linear functions on Z^d.
- FTQCLean, `SweepRule/Explanation.lean`, theorem `System.reg_cluster` (commit a0dbc0d3): a formal version of the explanation lemma for any point set and any functions whose sum is at most 0. It takes the functions as given.
- New here: the functions for the sphere (branched cover, with the lifted voters at the special vertices), the descent from the cover to the sphere, and the theorem. We found no earlier proof for a sphere or for a lattice with a cone point.

## What stays open

Part (b), the icosahedron, is not treated. The constants are far from the true ones, and no attempt was made to improve them.
E
cat > sources.md <<'E'
# Sources opened

- Problem proposal, Physics Commons issue 19572 (text and comments). The statement, the observations on wrong faces and on small errors.
- P. Gács, A new version of Toom's proof, https://arxiv.org/abs/2105.05968. Theorem 1.6 (plane and torus), Section 2 (cutting a large tree) and Section 3 (explanation tree, spanning lemma). The scheme of the proof.
- J. Swart, R. Szabó, C. Toninelli, Peierls bounds from Toom contours, https://arxiv.org/abs/2202.10999. Theorem 26 (Peierls bound on a countable set), polar functions and the zero sum property (5.18, Lemma 41). Comparison.
- J. Swart, R. Szabó, C. Toninelli, Peierls bounds from random Toom contours, https://arxiv.org/abs/2501.09660. Section 1.4, Theorem 4 (random majority rules on the flat triangular lattice). Comparison.
- FTQCLean, FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean, commit a0dbc0d3, https://github.com/LionSR/FTQCLean. Header, structure Explains, theorem System.reg_cluster. Comparison, not compiled and not used in the proof.
- N. Fatès, I. Marcovici, S. Taati and others were met in a search as arXiv:2101.12682 (self-stabilisation on tilings, abstract only). Not related to noise on a sphere.

Searches without a result on a sphere or a cone point: web searches on Toom's rule on closed surfaces, curvature defects, branched covers, theses, github.io and Zenodo pages, the lists of papers citing the three arXiv papers, and the public issue list of the problem.
E
python3 - <<'E'
s=open('sources.md').read()
s=s.replace("- N. Fatès, I. Marcovici, S. Taati and others were met in a search as arXiv:2101.12682 (self-stabilisation on tilings, abstract only). Not related to noise on a sphere.","- Self-stabilisation of cellular automata on tilings, https://arxiv.org/abs/2101.12682. Abstract only. It is about finite perturbations on flat tilings and is not used.")
open('sources.md','w').write(s)
E
cat > log.md <<'E'
# Log (UTC)

- 2027-01-02 06:05 Start. Public issue search: no submission on this problem. Read the plan and the proof of Gács.
- 2027-01-02 06:09 The planned route used a non-linear size function on the cone around a special vertex and needed a splitting lemma. Replaced by the 3-fold branched cover, where the three linear functions exist at the special vertices too.
- 2027-01-02 06:10 First version of verify.py. All identities held. Claim 2 reported FAIL because the sample at n = 4 had too few graphs of the wanted kind. Roots near special vertices and more noise were added.
- 2027-01-02 06:11 Second run: the same coverage condition failed at n = 12. More histories were sampled there. The condition itself was not changed.
- 2027-01-02 06:12 Web searches, citing papers and public issue search: nothing on a sphere or a cone point. Closest general lemmas noted and cited.
- 2027-01-02 06:13 All claims pass. Separate simulation in src/simulate.py for n = 6, 12, 24 (illustration).
- 2027-01-02 06:15 proof.md written and revised. Last public issue search and web search: no change.
E
python3 - <<'E'
import json,sys,numpy
t="Yes: the majority rule on the octahedral sphere keeps the bit up to time e^{n/50} for all p <= 10^-30"
assert len(t)<=110
d=dict([setup field],claim="full solution",title=t,
open_part="Part (a): whether the three-class majority rule on the octahedral sphere protects the all-zero start against adversarial noise for a time exponential in n. The issue states that an answer to either part counts.",
builds_on="None",
result="The answer to part (a) is yes. With $p_0=10^{-30}$ and $c=1/50$, for all $p\\le p_0$, all $n\\ge 1$, all noise sets with $P(A\\subseteq E)\\le p^{|A|}$, all adversaries, all vertices and all $t\\le e^{cn}$, the value 1 has probability at most $10^{-9}$, which is below $1/4$. The obstacle was that the three linear functions of Toom's argument do not exist around a vertex of degree four, because a walk around it permutes them cyclically. They do exist on the 3-fold cover of the sphere branched at the six special vertices. There each of the two voters of a special vertex lifts to three voters, one in each direction, so Toom's argument also works at the special vertices. On the universal cover every error then has a connected explanation with $N$ noise events and at most $4(N-1)$ edges. Explanations shorter than about $n/18$ project to the sphere at most 3 to 1, and longer ones have probability exponentially small in $n$. By symmetry the bit 1 is protected in the same way.",
checker_note="The theorem is proved in full in proof.md. verify.py builds the cover and the explanations of the proof on random histories with exact integers, checks the final inequalities with exact fractions, and rejects wrong inputs.",
sources=["P. Gács, A new version of Toom's proof, https://arxiv.org/abs/2105.05968, Theorem 1.6 and Sections 2 and 3, scheme of the proof",
"J. Swart, R. Szabó, C. Toninelli, Peierls bounds from Toom contours, https://arxiv.org/abs/2202.10999, Theorem 26 and Lemma 41, comparison",
"J. Swart, R. Szabó, C. Toninelli, Peierls bounds from random Toom contours, https://arxiv.org/abs/2501.09660, Theorem 4, comparison",
"FTQCLean, FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean at commit a0dbc0d3, https://github.com/LionSR/FTQCLean, theorem System.reg_cluster, comparison",
"Problem proposal, Physics Commons issue 19572, statement"],
software="Python %s (standard library) for verify.py, numpy %s for the illustrative simulation"%(sys.version.split()[0],numpy.__version__),
notes=["Method: Toom's argument in the form of Berman, Simon and Gács on the universal cover of the 3-fold branched cover, then descent to the sphere",
"Hypotheses: only the noise condition of the problem. No independence is used",
"Open: part (b), the icosahedron, is not treated. The constants are not optimised",
"Closest earlier results: Gács arXiv:2105.05968 for the flat torus, Theorem 26 of arXiv:2202.10999 for contours on countable sets, and System.reg_cluster in FTQCLean for general functions",
"New beyond them: the three functions for a sphere with cone points, the descent from the cover to the sphere, and the theorem on the sphere"],
[setup field])
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-130 check_output.txt; grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt | head; grep -n -i -E "notes_plan\.md|brief|notes_literature\.md|list_issues\.py" *.md *.py src/* | head; rm -rf __pycache__; ls -R . | head -20; sed -n '/Lemma 7\./,/Lemma 8/p' proof.md | cut -c1-700
cat >> ../notes.md <<'E'
DONE 06:16: verify.py passes. Checklist: bounds direction (q<=0.304, e, 1.0203, 0.937 all upper bounds, exact fractions, used only as upper bounds) ok.
Printed numbers 1e-9, 1e-14, 1e-11, 3e-10 tested as printed. PASS only for finite tests, said in README. Edge cases: n=1 (all apexes) in claims 1,2, n<=1000 by trivial bound, M=0, k=1 ok.
Model: off-phase noise, apex old value, first step ok. Claim type: part (a) full, (b) open, issue accepts either. Closest results named.
E
````

### TOOL RESULT  2027-01-02T06:16:18

````
exit 0
CLAIM 1: PASS  cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0  [n = 1..12, every vert
CLAIM 2: PASS  explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact  [n=1: 206
CLAIM 3: PASS  fibres of size <= 3 over a star, at most 12 steps, cutting of trees  [lifted star is a disc with fibres <= 3 for n 
CLAIM 4: PASS  constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)  [total error probability <=
CONTROL: PASS  negative controls are rejected  [labels on the sphere itself, 20 impossible histories, p0 = 1e-23]
time 16 s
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
simulate.log

./src:
simulate.py
**Lemma 7.** (a) Let T be a connected graph of arrows and forks with M edges and 2M < n/3. Then each pair (v, s) is the projection of at most three vertices of T.
(b) Let n >= 2 and fix a pair (v, s). Consider all trees T of arrows and forks with M edges that have a vertex over (v, s), for all realisations of noise and values. Let Q_T be the set of the projections of the noise events of T. Then at most 2 · 96^M different sets Q_T occur.

*Proof.* (a) Let x be the space part (in Y) of one vertex of T. Some coordinate of pi(x) has absolute value >= n/3. By symmetry let it be the first one, and positive. An arrow corresponds to one edge of Y, and a fork to a path of two edges of Y through the common reader of its two ends. So every vertex of T is joined to x by a path in Y with at most 2M < n/3 edges.
Along an edge of S a coordinate changes by at most 1, and linearly in between. So the projections of all these paths stay in O = {points of |S| with first coordinate > 0}. O is an open disc and contains one apex, a = (n, 0, 0). (For n >= 1 the other apexes have first coordinate 0 or -n.) The preimage O' of O in X is a 3-fold cover of O branched only at a, where by Lemma 1 all three sheets meet.
So O' without the point over a is a connected 3-fold cover of a punctured disc, hence a punctured disc, and O' is a disc. It is simply connected. So each component of the preimage of O' in Y is mapped bijectively to O', and contains at most three points over each point of O. The space parts of all vertices of T lie in one such component.
(b) Let (y, r) be an event with y in Y, v = pi(y). The projection of a neighbour of (y, r) by an arrow or a fork is one of at most 12 pairs. Arrows to step r - 1 lead to a voter of v, at most 3 choices. Arrows from step r + 1 come from a vertex with voter v, at most 3 choices. A fork goes through a common reader z of its two ends, and pi(z) is one of at most 3 vertices. If pi(z) has degree 6,
the other end projects to one of the two other voters of pi(z). If pi(z) is an apex, both ends are lifts of one voter by Lemma 3, so the other end projects to v itself. This gives at most 6 choices.
Walk around T by depth first search from the given vertex. The walk has 2M moves, each forward or back, so there are at most 4^M patterns. Each of the M forward moves has at most 12 projections, so there are at most 12^M choices. Finally mark which of the M + 1 vertices are noise events, 2^(M+1) choices. These data determine the projections of all vertices of T and the set Q_T. The product is 2 · 96^M. ∎

**Lemma 8 (cutting).** Let T be a finite tree with at least k >= 1 edges. Its edges can be divided into connected parts with at least k and at most 3k - 2 edges each.
````

## ASSISTANT  2027-01-02T06:16:22

Done.

## USER  2027-01-02T06:25:15

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-02T06:25:17

````
command:
cd /WORK/PC-9019572; date -u; wc notes_review.md; cat notes_review.md | cut -c1-3000; ls -la . out | tail -45; python3 -I /TOOLS/list_issues.py PC-9019572
````

### TOOL RESULT  2027-01-02T06:25:18

````
Sat Jan  2 06:25:17 UTC 2027
  83 1358 7896 notes_review.md
[setup line removed]
Closest earlier result: P. Gács, arXiv:2105.05968, Theorem 1.6 with Lemma 2.10 and Definition 2.8: Toom's rule on the flat m-torus, failure term (tN) 2r m^2 (2r^2 eps^{1/12})^m, by explanation trees on the covering plane. Nothing public for a sphere or a cone point.
[setup line removed]

# Does it settle the whole question?

- Part (a): "Start with 0 everywhere. Are there constants p_0, c > 0 such that for all p <= p_0, all n, all adversaries, all vertices and all
  t <= e^{cn} the value 1 has probability at most 1/4?" SETTLED, answer yes. Theorem of proof.md section 0: p_0 = 1e-30, c = 1/50, all n >= 1,
  all noise sets with P(A in E) <= p^|A|, all adversaries, all vertices, all t <= e^{n/50}, probability <= 1e-9. Same rule (majority of the
  voters of the class updated before, own old value as third vote at degree four, noise after the update, noise also at vertices not updated).
  Nothing narrowed: true e^{cn}, all n (n <= 1000 by a union bound over all noise pairs), no independence, no monotonicity used.
- Part (b): icosahedron, existence of a finite-state rule. NOT TOUCHED. README and summary.json say so.
- The statement says "An answer to either part counts". So the proposer's own condition is met by (a). By our rule a missing part still makes
  the claim type "partial result". summary.json has "claim": "full solution". Change it (or label it "full answer to part (a)") before release.
  The title "Yes: the majority rule on the octahedral sphere keeps the bit up to time e^{n/50} for all p <= 10^-30" is accurate as it stands.

# What I checked

1. Statement. Compared rule, noise model, start, quantifiers and constants with input/problem.json. They agree. The two possible cyclic orders of
   the classes are exchanged by the reflection x_1 <-> x_2, and a cyclic renaming is a time shift, as the proof says.

2. Proof, line by line.
   - Lemma 1 (labels drop by 1 per counterclockwise step, so degree 6 closes after one turn and degree 4 after three). Correct. Own code
     (ref/check.py, cover built from the definition by union-find): n = 1..8, every degree-6 vertex has 3 preimages with incoming labels {0,1,2},
     every apex has 1 preimage of degree 12 with labels {0,1,2} over each voter. X is connected with Euler characteristic -6 (genus 4), as
     Riemann-Hurwitz gives (3*2 - 6*2).
   - Lemma 2. Correct (closed cochain on a simply connected complex). Own code: L_i is single valued with sum 0 on the preimage of a ball of
     radius 26 around an apex at n = 30, which is connected, has Euler characteristic 1 and fibres of size 3 (1 at the apex).
   - Lemma 3. Correct. An apex that is wrong without noise has a wrong voter, and its three lifts carry labels 0,1,2. 51,990 gains
     L_i(x_i) = L_i(x) + 1 checked on my own histories, 524 apex events among them.
   - Lemmas 4, 5, 6. Read in full. The walk argument, the telescoping identity and the induction (N = F + 1, A <= 3m, sum L_i(v_i) + 3m <= 3F)
     are correct. Independent test that does not build the graph: Lemma 6 implies span(K) + 3 [K not noise] <= 3 (N(C(K)) - 1) for every cluster,
     with span = sum_i max_K L_i and N the number of lifted noise events in the component. 240 random histories near an apex (n = 30, noise
     within radius 1, 2, 3, 5): 18,265 clusters, 0 violations, 1,347 with equality. If noise events are counted on the sphere instead of on the
     cover the inequality fails in 362 clusters. So the test has teeth and the factor 3 of Lemma 7(a) is really needed.
   - Lemma 7(a). Correct. 2M < n/3 keeps the graph in an open hemisphere, whose preimage in X is a disc. (b): 4^M * 12^M * 2^(M+1) is right. The
     co
[... 6458 more characters cut ...]
````

## ASSISTANT  2027-01-02T06:25:24

The review found nothing fatal, just six minor points. The commit hash (point 2) needs checking against GitHub, so I'll do that first and look at the places to edit.

### TOOL CALL Bash  2027-01-02T06:25:27

````
command:
cd /WORK/PC-9019572; mkdir -p dl/ftqc2; cd dl/ftqc2; A="Mozilla/5.0 (compatible; generic-research-client)"; P=FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean
curl -s -m 40 -A "$A" https://api.github.com/repos/LionSR/FTQCLean/commits/a0dbc0d3 | grep -m3 -E '"sha"|"date"|"message"' | cut -c1-160
curl -s -m 40 -A "$A" "https://api.github.com/repos/LionSR/FTQCLean/commits?path=$P&per_page=5" | grep -E '^    "sha"|"date"' | cut -c1-120
curl -s -m 40 -A "$A" -o main.txt -w "main %{http_code}\n" https://raw.githubusercontent.com/LionSR/FTQCLean/main/$P; sha256sum main.txt ../ftqc/Explanation.lean.txt | cut -c1-90
cd ../../out; grep -n "Lemma" verify.py; grep -n "def c2" -A 14 verify.py; cat check_output.txt | cut -c1-1000; grep -n "We know no proof" ../input/proposal_issue.md; grep -n "a0dbc0d3" *
````

### TOOL RESULT  2027-01-02T06:25:29

````
Exit code 2
{"sha":"a0dbc0d3fdc68e1d83d11368295ddc992b387a0a","node_id":"C_kwDOWGVEp9oAKGEwZGJjMGQzZmRjNjhlMWQ4M2QxMTM2ODI5NWRkYzk5MmIzODdhMGE","commit":{"author":{"name":"
[{"sha":"1c29d6a283e1a1785471050d536108b5eb1fae14","node_id":"C_kwDOWGVEp9oAKDFjMjlkNmEyODNlMWExNzg1NDcxMDUwZDUzNjEwOGI1
main 200
65c5db53c33cb7a700540b4a5adfa9be7fc75916008b439026edfd67c900301d  main.txt
65c5db53c33cb7a700540b4a5adfa9be7fc75916008b439026edfd67c900301d  ../ftqc/Explanation.lean
298:# --------------------------------------------------- explanation graphs (Lemma 5)
515:# ------------------------------------------------------- cutting a tree (Lemma 7)
576:def c2():
577-    rng = random.Random(20270102)
578-    out = []
579-    for n, steps, p, runs in ((1, 5, 0.15, 100), (1, 5, 0.30, 60), (2, 8, 0.12, 100), (3, 10, 0.10, 80),
580-                              (4, 13, 0.10, 60), (6, 16, 0.10, 40), (12, 24, 0.08, 40), (12, 24, 0.10, 30)):
581-        t, a, b, ar, sz = explanation_trials(n, steps, p, runs, rng)
582-        need(t > 20 and b > 3 and a > 0, "too few cases at n=%d" % n)
583-        out.append("n=%d: %d graphs, %d through a lifted apex, up to %d noise events and %d arrows" % (n, t, a, b, ar))
584-    return ". ".join(out)
585-
586-
587-def c3():
588-    for n in range(2, 16):
589-        S = Sphere(n)
590-        check_disc(S, Cover(S))
CLAIM 1: PASS  cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0  [n = 1..12, every vertex of the cover]
CLAIM 2: PASS  explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact  [n=1: 206 graphs, 206 through a lifted apex, up to 39 noise events and 57 arrows. n=1: 296 graphs, 296 through a lifted apex, up to 39 noise events and 57 arrows. n=2: 423 graphs, 358 through a lifted apex, up to 39 noise events and 72 arrows. n=3: 217 graphs, 159 through a lifted apex, up to 41 noise events and 79 arrows. n=4: 142 graphs, 66 through a lifted apex, up to 20 noise events and 40 arrows. n=6: 102 graphs, 76 through a lifted apex, up to 67 noise events and 148 arrows. n=12: 30 graphs, 4 through a lifted apex, up to 56 noise events and 127 arrows. n=12: 87 graphs, 63 through a lifted apex, up to 76 noise events and 173 arrows]
CLAIM 3: PASS  fibres of size <= 3 over a star, at most 12 steps, cutting of trees  [lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees]
CLAIM 4: PASS  constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)  [total error probability <= 1e-9 <= 1/4]
CONTROL: PASS  negative controls are rejected  [labels on the sphere itself, 20 impossible histories, p0 = 1e-23]
time 16 s
27:The rule in (a) needs no direction. On a flat patch the three voters always form the same triangle around the updated vertex. We know no proof that it protects the bit on the sphere, and no rule for (b).
README.md:27:- FTQCLean, `SweepRule/Explanation.lean`, theorem `System.reg_cluster` (commit a0dbc0d3): a formal version of the explanation lemma for any point set and any functions whose sum is at most 0. It takes the functions as given.
summary.json:13:  "FTQCLean, FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean at commit a0dbc0d3, https://github.com/LionSR/FTQCLean, theorem System.reg_cluster, comparison",
grep: runs: Is a directory
sources.md:7:- FTQCLean, FTQCLean/FT/LocalDecoder/SweepRule/Explanation.lean, commit a0dbc0d3, https://github.com/LionSR/FTQCLean. Header, structure Explains, theorem System.reg_cluster. Comparison, not compiled and not used in the proof.
grep: src: Is a directory
````

## ASSISTANT  2027-01-02T06:25:33

The commit is real (full hash `a0dbc0d3fdc6…`) and the file is byte-identical to the one on main. Applying all six fixes now.

### TOOL CALL Bash  2027-01-02T06:25:49

````
command:
cd /WORK/PC-9019572; sed -n 175,191p /PAPERS/2105.05968.txt | cut -c1-600; cd out; python3 -I - <<'E'
import json
H="a0dbc0d3fdc68e1d83d11368295ddc992b387a0a"
def ed(f,rs):
    s=open(f).read()
    for a,b in rs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
ed('verify.py',[("explanation graphs (Lemma 5)","explanation graphs (Lemmas 3 to 6)"),("cutting a tree (Lemma 7)","cutting a tree (Lemma 8)"),
("""        out.append("n=%d: %d graphs, %d through a lifted apex, up to %d noise events and %d arrows" % (n, t, a, b, ar))
    return ". ".join(out)
""","""        o = out.setdefault(n, [0, 0, 0, 0])      # one entry for each n, also with two noise rates
        out[n] = [o[0] + t, o[1] + a, max(o[2], b), max(o[3], ar)]
    return ". ".join("n=%d: %d graphs, %d through a lifted apex, up to %d noise events and %d arrows" % ((n,) + tuple(o))
                     for n, o in out.items())
"""),("""    rng = random.Random(20270102)
    out = []
""","""    rng = random.Random(20270102)
    out = {}
""")])
ed('README.md',[("# Yes: the three-class majority rule protects one bit on the octahedral sphere for a time e^{n/50}\n","""# Yes: the three-class majority rule protects one bit on the octahedral sphere for a time e^{n/50}

**Scope.** This is a full answer to part (a) of the problem. Part (b), the icosahedron, is not treated, so for the problem as a whole it is labelled a partial result. The problem says "An answer to either part counts."
On the state of the question it says: "We know no proof that it protects the bit on the sphere, and no rule for (b)." The first half of that sentence is what is settled here.
"""),("**Method.** A walk","**Method.** The method follows the covering argument of Gács for the flat torus (explanation trees on the covering plane). The new step is the branched cover. A walk"),
("(commit a0dbc0d3)","(commit "+H+")"),
("The constants are far from the true ones, and no attempt was made to improve them.","The value p_0 = 10^-30 is only what the simple count in the proof gives, and no attempt was made to improve it. It is far below what simulations suggest. The proposer reports single runs in which the bit survived 30,000 steps at noise rate 0.05 and was lost at rate 0.06. The problem sets no minimum for p_0. A proof with a realistic p_0 stays open.")])
ed('sources.md',[("commit a0dbc0d3, https://github.com/LionSR/FTQCLean.","commit "+H+", https://github.com/LionSR/FTQCLean. The commit was confirmed through the GitHub interface, and the file is identical to the one on the main branch on 2027-01-02."),
("Theorem 1.6 (plane and torus), Section 2 (cutting a large tree)","Theorem 1.6 (plane and torus), Definition 2.8 (covering process), Section 2 (cutting a large tree)")])
ed('proof.md',[("**Idea.** In the flat lattice","**Idea.** The scheme is that of Gács for the flat torus, where explanation trees are built on the covering plane (arXiv:2105.05968, Definition 2.8 and Section 3). The new step is the cover used here. In the flat lattice"),
("The true threshold of the rule is far above 10^-30, and no attempt is made to find it.","Simulations suggest that the true threshold of the rule is far above 10^-30. No attempt is made to find it.")])
d=json.load(open('summary.json'))
d['claim']="partial result"
d['title']="Yes to part (a): the majority rule on the octahedral sphere keeps the bit up to time e^{n/50}, p <= 10^-30"
assert len(d['title'])<=110
d['open_part']="Part (a), answered in full: the three-class majority rule on the octahedral sphere protects the all-zero start for a time exponential in n. Part (b), the icosahedron, is not treated. The problem states that an answer to either part counts."
d['sources']=[x.replace("commit a0dbc0d3","commit "+H).replace("Theorem 1.6 and Sections 2 and 3","Theorem 1.6, Definition 2.8 and Sections 2 and 3") for x in d['sources']]
n=d['notes']
n[0]="Method: the covering argument of Gács for the torus, with the universal cover of the 3-fold branched cover of the sphere as the new step, then descent to the sphere"
n[2]="Claim type: full answer to part (a), partial result for the problem as a whole because part (b) stays open"
n.insert(3,"The constants are not optimised. p_0 = 10^-30 is far below the noise rates near 0.05 at which the bit survives in simulations. A realistic p_0 stays open")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-800
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') Revision after the report. Claim type changed to partial result (part (a) in full, part (b) open). Lemma numbers in verify.py aligned with proof.md. Claim 2 now prints one entry for each n, with the same tests and thresholds. Commit of FTQCLean confirmed and given in full. README quotes the open statement of the problem, names the covering argument of Gács, and compares p_0 with simulations. Checker rerun, all claims and the control pass. Public issue search: no change.
E
grep -n ";" *.md summary.json check_output.txt; grep -n -iE "notes_review\.md|notes_plan\.md|notes_literature\.md|brief" *.md *.py summary.json; python3 -c "import json;d=json.load(open('summary.json'));print(d['claim'],len(d['title']),len(d['notes']))"; tail -2 log.md | cut -c1-200; rm -rf __pycache__
echo "REVISION 2027-01-02: all 6 points of notes_review.md done, claim type partial result." >> ../notes.md
````

### TOOL RESULT  2027-01-02T06:26:05

````
###### Definition 2.8 (Covering process) .

If $m<\infty$ let $\mathbb{C}^{\prime}=\mathbb{Z}^{3}$ be our covering space , and
$\mathbf{V}^{\prime}=\mathbb{C}^{\prime}\times\mathbb{Z}$ our covering space-time.
There is a projection $\mathrm{proj}(u)$ from $\mathbb{C}^{\prime}$ to $\mathbb{C}$ defined by

$\mathrm{proj}(u)_{i}=u_{i}\bmod m\qquad(i=1,2).$

This rule can be extended to $\mathbb{C}^{\prime}$ identically.
We define a random process $\xi^{\prime}$ over $\mathbb{C}^{\prime}$ by

$\xi^{\prime}(w,t)=\xi(\mathrm{proj}(w),t).$

The set $\mathrm{Noise}$ is extended similarly to $\mathrm{Noise}^{\prime}$.
Now, if $\mathrm{proj}(w_{1})=\mathrm{proj}(w_{2})$ then $\xi^{\prime}(w_{1},t)=\xi^{\prime}(w_{2},t)$ and
therefore the failures at time $t$ in $w_{1}$ and $w_{2}$ are not
independent.
exit 0
CLAIM 1: PASS  cover: degrees 6 and 12, voters lift with the labels the proof needs, L_i closed with sum 0  [n = 1..12, every vertex of the cover]
CLAIM 2: PASS  explanation graphs on random histories: forks = noise-1, arrows <= 3 forks, connected, telescoping exact  [n=1: 502 graphs, 502 through a lifted apex, up to 39 noise events and 57 arrows. n=2: 423 graphs, 358 through a lifted apex, up to 39 noise events and 72 arrows. n=3: 217 graphs, 159 through a lifted apex, up to 41 noise events and 79 arrows. n=4: 142 graphs, 66 through a lifted apex, up to 20 noise events and 40 arrows. n=6: 102 graphs, 76 through a lifted apex, up to 67 noise events and 148 arrows. n=12: 117 graphs, 67 through a lifted apex, up to 76 noise events and 173 arrows]
CLAIM 3: PASS  fibres of size <= 3 over a star, at most 12 steps, cutting of trees  [lifted star is a disc with fibres <= 3 for n = 2..15, step count for n = 2..9, 4000 random trees]
CLAIM 4: PASS  constants p0 = 1e-30 and c = 1/50 (the reduction to these inequalities is in proof.md)  [total error probability <= 1e-9 <= 1/4]
CONTROL: PASS  negative controls are rejected  [labels on the sphere itself, 20 impossible histories, p0 = 1e-23]
time 16 s
partial result 106 6
- 2027-01-02 06:15 proof.md written and revised. Last public issue search and web search: no change.
- 2027-01-02 06:26 Revision after the report. Claim type changed to partial result (part (a) in full, part (b) open). Lemma numbers in verify.py aligned with proof.md. Claim 2 now prints one entry for
````

## ASSISTANT  2027-01-02T06:26:06

Done.
