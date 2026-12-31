# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91359. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:16:11 to 2026-12-31T12:28:51.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:16:11

[Instruction text removed. It starts the work on PC-91359 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:16:14

````
command:
cd /WORK; date -u; ls -la . input out; wc -c *.md; python3 -I /TOOLS/list_issues.py PC-91359 | head -40; cat notes_plan.md | head -120

description:
List folder, check public issues, read the plan
````

### TOOL CALL Bash  2026-12-31T09:16:15

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md

description:
Read the brief and the prior-work notes
````

### TOOL RESULT  2026-12-31T09:16:15

````
Thu Dec 31 09:16:14 UTC 2026
.:
total 196
drwxrwxr-x    7 user user  4096 Dec 31 09:16 .
drwxrwxr-x 1791 user user 69632 Dec 31 09:15 ..
drwxrwxr-x    2 user user  4096 Dec 29 22:38 __pycache__
-rw-rw-r--    1 user user  6560 Dec 31 09:06 notes_statement.md
-rw-rw-r--    1 user user  1699 Dec 29 22:43 circ.py
-rw-rw-r--    1 user user  1894 Dec 29 22:43 classes.py
-rw-rw-r--    1 user user 11303 Dec 31 09:11 code_search.md
drwxrwxr-x   13 user user  4096 Dec 31 09:15 dl
drwxrwxr-x    2 user user  4096 Dec 29 22:36 input
-rw-rw-r--    1 user user  2013 Dec 29 22:38 iso.py
-rw-rw-r--    1 user user  3718 Dec 29 22:42 margin.py
drwxrwxr-x    2 user user  4096 Dec 29 22:44 out
-rw-rw-r--    1 user user  4384 Dec 29 22:44 notes_plan.md
-rw-rw-r--    1 user user  5528 Dec 31 09:16 notes_literature.md
-rw-rw-r--    1 user user  1700 Dec 29 22:37 quadlp.py
drwxrwxr-x    2 user user  4096 Dec 31 09:15 runs
-rw-rw-r--    1 user user  1578 Dec 29 22:38 simple.py

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 29 22:36 .
drwxrwxr-x 7 user user 4096 Dec 31 09:16 ..
-rw-rw-r-- 1 user user    2 Dec 29 22:36 accepted_results.json
-rw-rw-r-- 1 user user 3787 Dec 29 22:36 problem.json
-rw-rw-r-- 1 user user 1195 Dec 29 22:36 proposal_comments.md
-rw-rw-r-- 1 user user 5792 Dec 29 22:36 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 29 22:36 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 22:36 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 22:44 .
drwxrwxr-x 7 user user 4096 Dec 31 09:16 ..
-rw-rw-r-- 1 user user  756 Dec 31 09:16 log.md
-rw-rw-r-- 1 user user 2276 Dec 31 09:16 sources.md
15278 [setup file]
 6560 notes_statement.md
11303 code_search.md
 4384 notes_plan.md
 5528 notes_literature.md
43053 total
#14906 by misterjac, 2026-12-30T09:43:00Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Planar Bell locality with four settings versus any finite list
  Result: For every $c^2+s^2\le1$ the stated correlations are local when one list has at most four entries. Thus a counterexample needs at least five settings on **both** sides. We split Bell columns in the sign arrangement in dimension four. We retain all split forms for which some compatible recombination passes the full rank test on tight sign products. This yields CHSH and five further norm bounds. Orthogonal frames and rational interval checks prove two. For the other three, tangent intersections bound a global optimizer at 81 axis ratios, with convex interpolation and an analytic estimate covering

#14888 by ing-mattioni, 2026-12-30T09:04:39Z, labels solution,type:solution,no-checker,accepted
  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) and a closed-form region of radi
  Result: For reals c, s and finite lists of angles, E_ij = c cos α_i cos β_j + s sin α_i sin β_j. Loc is the set of pairs (c, s) for which E is local for all lists; it lies in the unit disc. Known before (Wu): Loc contains an octagon whose inscribed circle
[... 5350 more characters cut ...]
````

### TOOL RESULT  2026-12-31T09:16:15

````
# Brief for PC-91359

## Exact statement
Observables X cos(t) + Z sin(t). p(a,b|i,j) = (1/4)(1 + a b E_ij), E_ij = c cos(alpha_i)cos(beta_j) + s sin(alpha_i)sin(beta_j), c,s in [-1,1].
Assume c^2+s^2 <= 1. For every finite pair of angle lists, must E lie in conv{u v^T : u in {+-1}^m, v in {+-1}^n}?
(The maximum CHSH value over all planar directions is 2 sqrt(c^2+s^2). The premise is about this optimum, even for fixed lists.)
Equivalent target from the proposal: P = sum M_ij cos cos, Q = sum M_ij sin sin, P^2+Q^2 <= (max_u sum_j |sum_i M_ij u_i|)^2.
Success: proof for all sizes and the whole disk, or one certified strict violation (rational data is enough). Verification field: expert.

## Bar
- Wu arXiv:2611.24604 (cache /PAPERS/2611.24604.txt). Prop. 2 at lines 1165-1215, proof of (v) near 2014-2022, open remark 1645-1653.
  (iii) min(n,m)<=3. (ii) constant sqrt(pi/2). LP tests: eight equally spaced directions, Nelder-Mead at 4x4.
- quant-ph/0606138 Theorem 2 (line 307 of its cache file): c=s=1/sqrt2.
- Octagon by convexity: c+(sqrt2-1)s <= 1 for c>=s>=0. The point (4/5,3/5) is outside.
- Zenodo 25685719 and 25685454 (dl/m1/a.pdf, dl/m2/a.pdf, NOT read, only the record descriptions). Read with gs -sDEVICE=txtwrite.
- Proposal has an exact check on one 6x6 grid (input/proposal_issue.md). No other issue names the problem.

## Setup I derived (c^2+s^2=1, c>=s>0, T=diag(c,s)). Rederive before use.
Unit u at angle x, w = u rotated by +90deg. P=|Tu|, Q=|Tw|, P^2+Q^2=1.
Quadruple Q_x: a(x)=Tu/P, a'(x)=Tw/Q, b(x)=Pu+Qw, b'(x)=Pu-Qw. CHSH: a(b+b')+a'(b-b') = 2 exactly.
Then a(x+90)=a'(x), b(x+90)=-b'(x). a and b are increasing in x (checked numerically). Each direction lies in exactly one Q_x.
Order around the circle: a(x), b(x), a'(x), -b'(x), -a(x), ... A strategy saturates Q_x iff this cyclic sequence of 8 has one sign change
from - to +. Its place is j(x) in Z_8 (8 strategies). A flip of one setting moves j by +-1.
So saturating strategies = nearest-neighbour paths j on [0,90deg] with j(90)=j(0)-2 mod 8.
Classes: 2down = one flip per party per half circle. 6up = winding the other way, three flips each. 4down2up = three flips each, mixed.

Signed flip-pair density: G(alpha,beta) = (1/4) d_alpha d_beta E = (1/4)(c sin sin + s cos cos), up to orientation signs.
An odd kernel E is determined by it. For an a-flip at time x and a b-flip at time x+u, 0<u<90:
- g-class (element distance -1 or 3, angle -45+u when c=s): target g>0.
- h-class (element distance +1 or 5, angle 45+u when c=s): target h, positive for small u and negative for large u.
  For fixed a-flip or fixed b-flip, h integrates to 0 (stationarity of CHSH at its maximum).
Pair contribution: product of step signs, with sign reversal when the element distance changes by 4.
Contributions: 2down gives +g only. 6up gives three - in g-class, and +(a->next b), -(b->next a) in h-class.
Needed: measure mu on (6up, 4down2up) with h-part = h and positive g-part <= g + its negative g-part. Then 2down fills g exactly and the total
probability is 1 automatically, because every saturating strategy and E both have CHSH value 2.

c=s case, u in units of 90deg: g(u) = K cos(pi u/2 - pi/4), h(u) = K cos(pi u/2 + pi/4), K = pi^2/(8 sqrt2) (then g has mass pi/4 and the positive part of h has mass 0.1627).
6up = six cyclic gaps summing to 1. With average gap law w (mean 1/6): 3q(w(u)-w(1-u)) = h(u).
The positive part of h has mean gap 0.17024 > 1/6, so 6up alone is not enough. A small amount of 4down2up fixes it.
Typical 6up: a flips about 60deg apart, b flips opposite in sign at nearly the same places. LP weight of three-flip strategies tends to
(pi sqrt2/4 - 1)/2 = 0.0554 (N=8..24: .0412 .0490 .0518 .0531 .0538).
Exchange pattern from path ++---- at a1<b1<b2<(a2<b3)<a3: h gets +(a1,b1) -(a1,b2) -(a3,b1') +(a3,b2'), primes = next turn.
Zero-marginal measures are combinations of such 2x2 patterns. This is the tool for route B.

For c>s nothing is translation invariant. Useful: G dalpha d
[... 8096 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:22

````
command:
cd /WORK; ls -R dl runs | head -80; cat out/log.md; cat out/sources.md | head -40; tail -c +9000 notes_literature.md | head -c 1500; grep -n "14638\|gitchw" code_search.md | head

description:
List downloaded sources, logs and prior-search pointers
````

### TOOL RESULT  2026-12-31T09:16:22

````
dl:
code
gh
iss
l4h
m1
m2
th
z25638209
z25638210
z25791096
z25826672

dl/code:
1.txt
10.txt
11.txt
12.txt
13.txt
14.txt
15.txt
16.txt
17.txt
18.txt
19.txt
2.txt
20.txt
21.txt
22.txt
23.txt
24.txt
25.txt
26.txt
27.txt
28.txt
29.txt
3.txt
30.txt
31.txt
32.txt
33.txt
34.txt
35.txt
36.txt
37.txt
38.txt
39.txt
4.txt
40.txt
41.txt
42.txt
43.txt
44.txt
45.txt
46.txt
47.txt
48.txt
49.txt
5.txt
50.txt
51.txt
52.txt
53.txt
54.txt
55.txt
56.txt
57.txt
58.txt
59.txt
6.txt
60.txt
7.txt
8.txt
9.txt

dl/gh:
gitchw.md
l4h.txt
mattioni.md
mattioni_log.md
# Log
- 2026-12-29 22:36 UTC. Started. Read the problem entry, the proposal and the source passages.
- 2026-12-29 22:43 UTC. Linear programs over CHSH-saturating strategies done (up to five quadruples per party). No counterexample. Found the walk description of these strategies. First isotropic run was wrong (one sign class missing) and was fixed.
- 2026-12-29 22:44 UTC. Wrote the plan.

## 2026-12-31 09:16 UTC Prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and the web. No public proof of the full disk for all lists was found. Partial results are public: an arc near c=s, the disc of radius 0.99931, and all cases with one list of at most four entries. Three theses (Hirsch, Bowles, Toner) could not be read.
# Sources opened
- https://arxiv.org/abs/2611.24604 (S. Wu). Proposition 2, its proof of part (v), and the open questions. Took the statement, the proved cases and the open remark.
- https://arxiv.org/abs/quant-ph/0606138 (Acín, Gisin, Toner). Abstract and section outline, location of Theorem 2.
- https://zenodo.org/records/25685719 (A. J. Maley). Record description only. Region for anisotropic states.
- https://zenodo.org/records/25685454 (A. J. Maley). Record description only. Fixed-plane threshold 1/sqrt(2).

## Added by the prior-work search, 2026-12-31
- https://arxiv.org/abs/2611.24604 : Proposition 2 and its proof, and the open-question remarks.
- https://arxiv.org/abs/quant-ph/0606138 : Theorem 2, the planar isotropic threshold.
- https://arxiv.org/abs/1405.7321 : review text on planar measurements of Werner states.
- https://zenodo.org/records/25638210 : S. Putumbaka, abstract, introduction and Section 11. Wu's inequality with constant one when one party has at most four settings.
- https://zenodo.org/records/25685454 and https://zenodo.org/records/25685719 : A. J. Maley, abstracts and passages on rank-two and planar correlations.
- https://zenodo.org/records/25791096 : A. J. Maley, abstract and Theorem 1. It concerns rank-two states and is a different question.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14638 with https://github.com/gitchw/physics-commons-contributions/tree/471dde2307271f7aed245b8fd0c3cb9e469147d2/pc91359 : near-isotropic arc for all finite lists. README and parts of the proof read, proof not checked.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14888 with https://github.com/ing-mattioni/planar-chsh-locality : disc of radius 0.99931. Statement read, proof not checked.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14906 : one list with at most four entries. Statement read, proof not checked.
- https://github.com/lean4human/L4H-20261212-013705-86AE-HilbertSchmidtGrothendieckInequalityWithConstantOne/issues/2 : constant 1.092, and constant one under an operator norm condition. Beginning of the text read.
- https://github.com/lean4human/L4H-20261212-013636-692A-BilinearBoundForCorrelationBellFunctionals/pull/2 : counterexample to a separate conjecture of Wu.
````

### TOOL CALL Bash  2026-12-31T09:16:23

````
command:
cd /WORK; cat input/proposal_comments.md | head -c 1300; cat classes.py margin.py | head -120; nproc; uptime

description:
Show earlier LP scripts and machine load
````

### TOOL RESULT  2026-12-31T09:16:23

````
# Comments on proposal #13201 (2)

## Schuture, 2026-12-29T05:01:32Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>

## Schuture, 2026-12-29T21:08:55Z

Thank you for proposing this problem. It has been accepted as PC-91359 and will be listed in Physics Commons with proposer credit.
# which walk classes suffice? quads in time order x_1<..<x_k, state j in Z_8 = position of the sign change in (a,b,a',-b',-a,...)
import numpy as np,sys
sys.path.insert(0,sys.argv[1]); from quadlp import *
def seq(st): a,a2,b,b2=st; v=[a,b,a2,-b2]; return np.array(v+[-t for t in v])
def jof(v): # j = index m with v[m]=+, v[m-1]=-
    return next(m for m in range(8) if v[m]==1 and v[m-1]==-1)
Jq=np.array([jof(seq(st)) for st in S])
def go(phi,k,xs):
    c,s=np.cos(phi),np.sin(phi); A,B,E=quads(c,s,xs)
    J=np.array(list(itertools.product(range(8),repeat=k))); J=J[S[J[:,0],0]==1]
    U=S[J][:,:,:2].reshape(len(J),-1);V=S[J][:,:,2:].reshape(len(J),-1)
    M=(U[:,:,None]*V[:,None,:]).reshape(len(J),-1).T.astype(float)
    j=Jq[J]; ext=np.c_[j,(j[:,:1]-2)%8]          # at x+90deg the sequence is read two places later
    d=(np.diff(ext,axis=1)+3)%8-3                # step in -3..4, |d|=flips needed (4 = ambiguous)
    n=np.abs(d).sum(1); tot=d.sum(1); amb=(d==4).any(1)
    down2=(tot==-2)&(n==2); up6=(tot==6)&(n==6); mix=(tot==-2)&(n==6); d3u1=(tot==-2)&(n==4)
    res={}
    for name,ok in (('2down',down2),('2down+6up',down2|up6),('2down+4d2u',down2|mix),('2down+6up+3d1u',down2|up6|d3u1),('2down+6up+4d2u',down2|up6|mix),('2down+6up+3d1u+4d2u',down2|up6|d3u1|mix)):
        m=M.shape[0]; q=ok.sum()
        r=linprog(np.r_[np.zeros(q),np.ones(2*m)],A_eq=np.vstack([np.hstack([M[:,ok],np.eye(m),-np.eye(m)]),np.r_[np.ones(q),np.zeros(2*m)]]),b_eq=np.r_[E.ravel(),1],method='highs')
        res[name]=round(r.fun,5)
    print('phi',round(phi,3),'k',k,'sizes',down2.sum(),up6.sum(),mix.sum(),d3u1.sum(),res,flush=True)
rng=np.random.default_rng(1)
for phi in (np.pi/4,np.arctan(.75),.3,.1):
    for k in (3,4): go(phi,k,(np.arange(k)+.3)*np.pi/2/k)
    go(phi,4,np.sort(rng.uniform(0,np.pi/2,4)))
go(np.arctan(.75),5,(np.arange(5)+.3)*np.pi/10); go(.2,5,(np.arange(5)+.3)*np.pi/10)
# (A) continuum facts for g,h with general (c,s); (B) LP margin: maximise t with P(1,1)-cell >= t*g-cell, all quads exact
import numpy as np,sys
sys.path.insert(0,sys.argv[1]); from quadlp import *
def ang(c,s,x):
    u=np.array([np.cos(x),np.sin(x)]);w=np.array([-u[1],u[0]]);T=np.diag([c,s])
    P,Q=np.linalg.norm(T@u,axis=0) if u.ndim>1 else np.linalg.norm(T@u),None
    P=np.hypot(c*np.cos(x),s*np.sin(x));Q=np.hypot(c*np.sin(x),s*np.cos(x))
    al=np.arctan2(s*np.sin(x),c*np.cos(x))         # a
    # order a(x), b(x)=P u+Q w, a'(x), b'~ -(P u-Q w)
    be=x+np.arctan2(Q,P)
    return np.unwrap(al),np.unwrap(be)
def cont(phi,n=1200):
    c,s=np.cos(phi),np.sin(phi); e=np.linspace(0,np.pi/2,n+1); al,be=ang(c,s,e)
    F=lambda a,b:c*np.cos(a)*np.cos(b)+s*np.sin(a)*np.sin(b)
    mono=min(np.diff(al).min(),np.diff(be).min())
    # for a-time i, b-time j (forward gap): j>=i -> be[j], else be[j]+next tur
[... 2882 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:25

````
command:
cd /WORK; wc dl/gh/*; nproc --all; taskset -p $$; sed -n 1,140p dl/gh/gitchw.md

description:
Read the proof behind issue 14638
````

### TOOL RESULT  2026-12-31T09:16:25

````
0     3    14 dl/gh/gitchw.md
   33   298  2605 dl/gh/l4h.txt
   54   629  4595 dl/gh/mattioni.md
   38   931  5499 dl/gh/mattioni_log.md
  125  1861 12713 total
192
pid 2668747's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
404: Not Found
````

### TOOL CALL Bash  2026-12-31T09:16:26

````
command:
cd /WORK; sed -n 140,420p dl/gh/gitchw.md | cut -c1-1200

description:
Read the rest of that proof
````

### TOOL RESULT  2026-12-31T09:16:26

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-31T09:16:29

````
command:
cd /WORK; ls -R dl/iss dl/l4h | head -40; mkdir -p dl/g14638; B=https://raw.githubusercontent.com/gitchw/physics-commons-contributions/471dde2307271f7aed245b8fd0c3cb9e469147d2/pc91359; for f in README.md proof.md; do curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" $B/$f -o dl/g14638/$f; done; wc dl/g14638/*; sed -n 1,200p dl/g14638/proof.md | cut -c1-1500

description:
Download and read the public proof of issue 14638
````

### TOOL RESULT  2026-12-31T09:16:30

````
dl/iss:
14811.md
branches.txt
divianszky.txt
gitchw.md
inc.txt
lhs.txt
rev.txt
th.txt
th1.txt
xxz.txt

dl/l4h:
README.md
comments.json
commits.json
forks.json
gitchw_proof.md
issues.json
s1.json
s2.json
s3.json
s4.json
   33   509  3867 dl/g14638/README.md
  269  2534 18277 dl/g14638/proof.md
  302  3043 22144 total
# A boundary arc of local planar correlations

## 1. Statement and construction plan

Write $C=\max(|c|,|s|)$ and $S=\min(|c|,|s|)$.

**Theorem.** For
$$
 C^2+S^2\le 1,\qquad C-S\le 10^{-4}(C+S),
$$
the kernel $c\cos\alpha\cos\beta+s\sin\alpha\sin\beta$ is local on every finite pair of lists, with unbiased binary outcomes. In this sector the disk condition is also necessary for locality on *all* lists.

This gives a closed arc on the unit circle, including unequal singular values. It answers part of [PC-91359](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91359), the planar problem of [Wu, Proposition 2(v)](https://arxiv.org/pdf/2611.24604v2). No bound on either list size enters the proof.

Reflections of one party's directions and simultaneous interchange of axes reduce to $c=C$, $s=S$. Scaling towards the origin is a mixture with independent fair signs. We may therefore work on $c^2+s^2=1$ with
$$
 z=(c-s)/(c+s)\in[0,10^{-4}].
$$
For necessity, the sum and difference of Bob's unit directions are orthogonal with lengths $2\cos\delta,2\sin\delta$ for $0\le\delta\le\pi/2$. Aligning Alice's two directions with their images under $D=\operatorname{diag}(c,s)$ and optimizing $\delta$ gives $2\sqrt{c^2+s^2}$ by the sum of squared lengths of the images of an orthonormal basis. The classical CHSH bound is 2. This test need not occur in any particular prescribed lists.

We will represent the **negative first derivative** of the kernel. A sign function on Alice's side with one jump per half-turn can supply this derivative if the pointwise cost integrates to at most one after dividing by two. We first use three and nine jumps to bring the cost within that budget. A small part of the three-jump distribution allows Bob's response to vary with the absolute position of the jumps. This is what accommodates unequal strengths.

## 2. Coordinates for the CHSH extrema

Put $r=\pi/4$, $n(t)=(\cos rt,\sin rt)^T$, $L(t)=|Dn(t)|$ and let $J$ rotate by $\pi/2$. Use the following unit directions, with a half-turn corresponding to translation by 4.
$$
 A(t)=Dn(t)/L(t),\qquad
 B(t+1)=L(t)n(t)+L(t+2)Jn(t).
$$
Indeed $L(t)^2+L(t+2)^2=1$. Both parametrizations cover the circle. For Bob a continuous angle is
$$
 b(v)=rv-\tfrac12\arcsin(d\sin(2rv)),\qquad
 d=c^2-s^2=2z/(1+z^2).
$$
This follows by taking twice the angle from $n(t)$ to $B(t+1)$ and using its cosine $d\cos(2rt)$. In particular $b$ is strictly increasing. Write
$$
 F(t,v)=A(t)^T D B(v),\qquad H(t,v)=-\partial_t F(t,v).
$$
These functions change sign on adding 4 to either argument. Differentiating $A$ and using $DJD=csJ$ gives
$$
 H(t,v)=\frac{r c^2s^2}{L(t)^3}\sin(rt-b(v)),\qquad
 e(t)=H(t,t-1)=H(t,t-3)=\frac{r c^2s^2 L(t+2)}{L(t)^3}.
 \tag{1}
$$
In fact $B(t-1)=L(t)n(t)-L(t+2)Jn(t)$ and $B(t-3)=-B(t+1)$.

Call $1\le t-v\le3$ the outer interval and $-1\le t-v\le1$ the inner interval, extending by a sign change every 4. The integral
$$
 R=\int_{v+1}^{v+3}(H(t,v)-e(t))\,dt
 =1-\tfrac12\int_0^4 e(t)\,dt
 \tag{2}
$$
is independent of $v$. To see this, put $P(v)=F(v+1,v)-F(v+3,v)$. For $a=v-1$, this is $(A(a)+A(a+2))^T D B(v)$. The vector $D(A(a)+A(a+2))$ is parallel to $B(v)$, as seen in the basis $n(a),Jn(a)$ where its components are $L(a)+h/L(a+2), L(a+2)+h/L(a)$ with $h=n(a)^T D^2 Jn(a)$. Thus the terms with $B'(v)$ in $P'(v)$ vanish. The other terms are $e(v+3)-e(v+1)$ by (1), giving constancy. Finally $P(v)+P(v+2)=2$ by substitution of $B(v)$ and $B(v+2)$, which gives (2).

At $z=0$ the derivative is $H_0(t-v)$ with $H_0(u)=r\sin(ru)/\sqrt2$. Put
$$
 R_0=1-r,\quad k=R/R_0,\quad
 T(x)=H_0(1+x)-r/2\quad(0\le x\le2).
$$
Here $T(2-x)=T(x)$, $T(0)=0$, and $\int_0^2 T=R_0$. For 
[... 9329 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:25:05

````
command:
cd /WORK; sed -n 200,269p dl/g14638/proof.md | cut -c1-900; PY=/TOOLS/python3; $PY -c "
import scipy,numpy,sympy,mpmath;print(scipy.__version__,numpy.__version__,sympy.__version__,mpmath.__version__)
try:
  import highspy;print('highspy')
except Exception as e:print(e)
try:
  import cvxpy;print('cvxpy')
except Exception as e:print(e)"; cat dl/gh/mattioni.md | cut -c1-900 | head -60

description:
Finish reading the public proof and check software
````

### TOOL RESULT  2026-12-31T09:25:05

````
y l^3+\tfrac58 j^3+10y j^3 l^3\le \tfrac58(j+l)^3.
$$
For the last inequality, $10(1-l)l^2\le40/27$ and $j^2\le j+l$ give $10y j^3l^3\le(40/27)jl(j+l)$. Also $3l^3/8\le(3/16)jl(j+l)$ and $40/27+3/16<15/8$. Interchanging the arguments gives the same bound for $x\ge y$ since both profiles have identical absolute bounds. Zero factors are immediate. This proves (10).

### Realizing the two integrals by one response

In the uniform simplex branch average Bob's original sign over the splits $p_i$ conditional on the jump positions and $q_i$. Alice's sign is independent of the splits given these data. For $v\in[t_{i+1}-3,t_i-1]$ put
$$
 x=t_i-v-1,\qquad y=v-t_{i+1}+3,\qquad x+y=q_i .
$$
These intervals for successive labels have disjoint interiors, the gap being $q_{i+2}$. The original signed conditional mean $\sigma_i B_*(v)$ is $2x/q_i-1$, since the switch occurs at $p_i=x$. Whenever $0<x,y<1$, add to that **signed** mean
$$
 \eta_v(x,y)=\frac{Q_v(x,y)}{(3/2)k\epsilon f(x+y)} .
 \tag{11}
$$
Make no change elsewhere. We use all translated labels on the line. Since $Q_{v+4}=Q_v$ and $\sigma_{i+3}=-\sigma_i$, the actual new Bob mean is antiperiodic. It uses only Bob's coordinate $v$ and the shared pattern, with no access to Alice's selected setting.

The response stays in range. In fact
$$
 \tfrac{25}{2}L_0\le 1/800<\tfrac{15}{8}k\epsilon,
 \qquad |\eta_v(x,y)|\le\frac{2\min(x,y)}{x+y}
 \tag{12}
$$
by (4), (10) and the formula for $f$. The latter quantity is the distance of the original signed mean to the nearer end of $[-1,1]$.

To check the resulting derivative, the relevant pair of jumps is at $v+1+x$ and $v+3-y$. At the first, (5) sums over three possible labels with common gap variable density $f(q)$, $q=x+y$. For fixed $x$, integration over $q$ is integration over $y$ with unit Jacobian. The change there is
$$
 \tfrac32 k\epsilon\int_0^1 f(x+y)\eta_v(x,y)\,dy
 =\int_0^1 Q_v(x,y)\,dy=\phi_v(x).
$$
The second jump has the opposite sign, and for fixed $y$ the change is the negative column integral, $\phi_v(2-y)$. These cover the two halves of the outer interval up to null sets.

The remaining jump, translated by $-4$, is at
$$
 t_{i+2}-4=v+1-y-q_{i+1}.
$$
It lies in the inner interval, at distance at least $\min(x,y)$ from its ends since $2-y-q_{i+1}=x+q_{i+2}$. Thus for a fixed inner $u=t-v$ the absolute change $|E(t,v)|$ in the derivative satisfies
$$
 |E(t,v)|\le \tfrac32 k\epsilon\cdot 2(1-|u|)
 \int_0^2 \frac{f(q)}q\,dq
 =\tfrac{15}{2} k\epsilon(1-|u|).
 \tag{13}
$$
Here the conditioning in (5) places the third jump at the indicated location, leaving the shape law unchanged. The bound integrates over all shapes even when no change is made.

## 6. Completing the law with one jump

Let $N(t,v)$ be the derivative produced so far. On the outer interval (3), (8) and (11) give exactly
$$
 H(t,v)-N(t,v)=e(t)-km=:P_1(t)>0 .
$$
On the inner interval we claim $|H-N|\le P_1(t)$. First omit the change (13). At fixed $t$, as $u$ goes from $-1$ to 1, the function
$$
 H(t,t-u)-kM(u)
$$
goes from $-P_1(t)$ to $P_1(t)$ and increases by at least $0.27$ times each increment in $u$. Indeed $H_0'(u)\ge r^2/2$ there, so (4) gives the lower rate $r^2/2-2.8z$. The two three-jump derivatives are nonincreasing and the nine-jump term costs at most $81ka$. The resulting rate exceeds $0.27$. This leaves a margin of $0.27(1-|u|)$, more than (13). Antiperiodicity proves the claimed bound on the entire line.

Use one further branch with an Alice jump at $t$ of mass density $P_1(t)/2$ over $[0,4)$, repeated in alternating orientation. Its total mass is
$$
 \tfrac12\int_0^4 P_1(t)\,dt=1-R-2km=1-k(a+\epsilon+b_*),
$$
by (2) and (8). This is precisely the probability left over. With the representative jump going from $+1$ to $-1$, Bob uses conditional mean $(H(t,v)-N(t,v))/P_1(t)$. In this prescription $t$ is the **sampled jump position**, independent of the input settings. This realizes the missing derivative by the jump size 2. Bounded measurable versions of th
[... 6025 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:25:57

````
command:
cd /WORK; mkdir -p work; cat > notes.md <<'E'
# Notes (session 2026-12-31 09:16 start)
Reduction (one party): find law Pi of odd sign functions f (Alice) s.t. for each b exists g_b in [-1,1] with E f(a)g_b = F(a,b).
-dF/dalpha = H_b(a)=<Ta,b^>, T=diag(s,c), b^=Jb ; e(a)=|T^2 a| ; outer arc O_b = {H_b>=e}; int_O(H_b-e)=R=1-1/2 int_0^pi e for all b.
Single jumps density e1=e+m, triples nu(t1,t2,t3). Need on outer: 2*nu-flow = H_b-e-m ; inner |H_b-M_b|<=e+m. Budget automatic: int_O m = R-2nu(=_b).
s->0: layer a=(-y,1), b=e1+s*zeta: W=1/2(1+y^2)^-3/2(1+2 zeta y - zeta^2)+ ; bulk a=(1,s tau): W=s^2(cosb+tau sinb-|tau|)+ (tent on [-1/K,K]).
E
cat > work/iso_lp.py <<'E'
# isotropic, half turn = n cells (n mult of 4?), jumps in cells; b fixed; nu(gap class) ; xi(T)
import numpy as np, sys, itertools, scipy.sparse as sp
from scipy.optimize import linprog
n=int(sys.argv[1]); obj=sys.argv[2]; fixN=float(sys.argv[3]) if len(sys.argv)>3 else None
h=np.pi/n; L=n//2
# half turn domain: cells 0..L-1 outer, L..n-1 inner. H integrated over cells: F difference
ed=-np.pi/4+h*np.arange(n+1)       # theta measured from outer centre
F=lambda x: np.sin(x)/np.sqrt(2)   # int of cos/sqrt2
Hc=np.diff(F(ed)); e=np.full(n,(1.0/L)*0.5)  # e so that outer single jump saturates? use exact CHSH-saturating discrete value below
# discrete list a_k at cell edges, conj pairs L apart: P(flip in outer L cells)=1/2
# single-jump cell density e1 (common), unknown
T=np.array(list(itertools.combinations(range(n),3)))
gap=np.stack([T[:,1]-T[:,0],T[:,2]-T[:,1],n-T[:,2]+T[:,0]],1)
key=np.sort(gap,1); cls,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel()  # also symmetrise under reflection
nT=len(T); nc=len(cls)
# vars: nu_c (nc), xi (nT), e1, r (inner responses, n-L), margin t
sg=np.array([1,-1,1.])
A=sp.csr_matrix((np.tile(sg*2,nT),(T.ravel(),np.repeat(np.arange(nT),3))),shape=(n,nT))
N=nc+nT+1+(n-L)+1
ie=nc+nT
Aeq=sp.lil_matrix((n+1,N)); beq=np.zeros(n+1)
Aeq[:,:]=0
Aeq=sp.vstack([sp.hstack([sp.csr_matrix((n,nc)),A,sp.csr_matrix(np.r_[np.ones(L),np.zeros(n-L)][:,None]),sp.vstack([sp.csr_matrix((L,n-L)),sp.eye(n-L)]),sp.csr_matrix((n,1))]),
  sp.hstack([sp.csr_matrix(np.bincount(inv,minlength=nc)[None,:]*1.0),sp.csr_matrix((1,nT)),sp.csr_matrix([[n/2.]]),sp.csr_matrix((1,n-L)),sp.csr_matrix((1,1))])]).tocsr()
beq=np.r_[Hc,1.0]
# |xi|<=nu*(1-t?) ; |r|<=e1 - t*edge
I=sp.eye(nT); C=sp.csr_matrix((np.ones(nT),(np.arange(nT),inv)),shape=(nT,nc))
Z=lambda a,b: sp.csr_matrix((a,b))
k=np.arange(n-L)+.5; edge=np.minimum(k,(n-L)-k)/((n-L)/2)*h
rows=[sp.hstack([-C,I,Z(nT,1),Z(nT,n-L),Z(nT,1)]),sp.hstack([-C,-I,Z(nT,1),Z(nT,n-L),Z(nT,1)]),
 sp.hstack([Z(n-L,nc),Z(n-L,nT),-np.ones((n-L,1)),sp.eye(n-L),sp.csr_matrix(edge[:,None])]),
 sp.hstack([Z(n-L,nc),Z(n-L,nT),-np.ones((n-L,1)),-sp.eye(n-L),sp.csr_matrix(edge[:,None])])]
Aub=sp.vstack(rows).tocsr(); bub=np.zeros(Aub.shape[0])
mult=np.bincount(inv,minlength=nc)*1.0
c=np.zeros(N)
if obj=='min': c[:nc]=mult
elif obj=='max': c[:nc]=-mult
else: c[-1]=-1
bounds=[(0,None)]*nc+[(None,None)]*nT+[(0,None)]+[(None,None)]*(n-L)+[(0 if obj!='marg' else None,None if obj=='marg' else 0)]
if fixN is not None:
    Aeq=sp.vstack([Aeq,sp.csr_matrix(np.r_[mult,np.zeros(N-nc)][None,:])]).tocsr(); beq=np.r_[beq,fixN]
r=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=bounds,method='highs')
if r.status: print(n,obj,fixN,'status',r.status,r.message[:80]); sys.exit()
x=r.x; print(n,obj,'nu_tot',round(mult@x[:nc],5),'e1*n/2',round(x[ie]*n/2,5),'margin t',round(x[-1],5))
o=np.argsort(-mult*x[:nc])[:12]
print([(tuple(int(v) for v in cls[i]),round(float(mult[i]*x[i]),4)) for i in o if mult[i]*x[i]>1e-6])
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for a in "16 min" "24 min" "16 max" "24 max" "24 marg" "24 marg .08" "24 marg .12" "24 marg .16" "24 marg .2146"; do timeout 300 $PY work/iso_lp.py $a & done; wait

description:
Set up notes and run a small isotropic linear program
````

### TOOL RESULT  2026-12-31T09:25:58

````
16 min nu_tot 0.0518 e1*n/2 0.9482 margin t 0.0
[((4, 4, 8), 0.0322), ((4, 6, 6), 0.0196)]
[1]   Done                    timeout 300 $PY work/iso_lp.py $a
16 max nu_tot 1.0 e1*n/2 0.0 margin t 0.0
[((1, 1, 14), 0.6564), ((2, 2, 12), 0.2918), ((4, 4, 8), 0.0322), ((4, 6, 6), 0.0196)]
24 min nu_tot 0.05378 e1*n/2 0.94622 margin t 0.0
[((6, 8, 10), 0.0475), ((3, 10, 11), 0.0063)]
[2]   Done                    timeout 300 $PY work/iso_lp.py $a
[3]   Done                    timeout 300 $PY work/iso_lp.py $a
24 max nu_tot 1.0 e1*n/2 0.0 margin t 0.0
[((1, 2, 21), 0.6543), ((2, 6, 16), 0.2552), ((1, 3, 20), 0.0367), ((6, 8, 10), 0.029), ((3, 10, 11), 0.019), ((4, 8, 12), 0.0058)]
[4]   Done                    timeout 300 $PY work/iso_lp.py $a
24 marg nu_tot 0.2146 e1*n/2 0.7854 margin t 0.5018
[((1, 1, 22), 0.1536), ((6, 9, 9), 0.0248), ((6, 8, 10), 0.0128), ((1, 2, 21), 0.0073), ((4, 9, 11), 0.0072), ((3, 7, 14), 0.003), ((2, 7, 15), 0.0028), ((2, 11, 11), 0.0022), ((4, 8, 12), 0.001)]
24 marg nu_tot 0.12 e1*n/2 0.88 margin t 0.50717
[((1, 1, 22), 0.0424), ((1, 3, 20), 0.0238), ((6, 9, 9), 0.0134), ((7, 8, 9), 0.0119), ((6, 8, 10), 0.0071), ((2, 11, 11), 0.0068), ((4, 8, 12), 0.0054), ((8, 8, 8), 0.004), ((2, 9, 13), 0.0027), ((4, 10, 10), 0.0026)]
24 marg nu_tot 0.16 e1*n/2 0.84 margin t 0.50708
[((1, 1, 22), 0.1062), ((7, 8, 9), 0.0192), ((6, 8, 10), 0.0122), ((6, 9, 9), 0.0077), ((2, 11, 11), 0.0067), ((4, 8, 12), 0.0054), ((2, 9, 13), 0.0025), ((2, 7, 15), 0.0002)]
24 marg nu_tot 0.08 e1*n/2 0.92 margin t 0.50717
[((7, 8, 9), 0.0232), ((1, 2, 21), 0.0228), ((6, 8, 10), 0.0131), ((2, 11, 11), 0.0068), ((4, 8, 12), 0.0054), ((2, 3, 19), 0.0033), ((2, 9, 13), 0.0027), ((5, 9, 10), 0.0026), ((1, 3, 20), 0.0001)]
24 marg nu_tot 0.05378 e1*n/2 0.94622 margin t 0.50717
[((8, 8, 8), 0.0267), ((6, 8, 10), 0.0071), ((2, 11, 11), 0.0068), ((4, 8, 12), 0.0054), ((5, 9, 10), 0.0052), ((2, 9, 13), 0.0027)]
[5]   Done                    timeout 300 $PY work/iso_lp.py $a
[6]   Done                    timeout 300 $PY work/iso_lp.py $a
[7]   Done                    timeout 300 $PY work/iso_lp.py $a
[8]-  Done                    timeout 300 $PY work/iso_lp.py $a
[9]+  Done                    timeout 300 $PY work/iso_lp.py $a
````

### TOOL CALL Bash  2026-12-31T09:26:27

````
command:
cd /WORK; cat > work/gen_lp.py <<'E'
# general phi: LP over triples nu(T) (n cells in theta in [0,pi)), responses xi_b(T), b=b(theta_k)
import numpy as np, sys, itertools, scipy.sparse as sp, time
from scipy.optimize import linprog
from scipy.integrate import quad
def setup(phi,n,grid='theta'):
    c,s=np.cos(phi),np.sin(phi); L=n//2
    if grid=='theta': th=(np.arange(L)+0.5*0)*(np.pi/2)/L
    else: # symmetric scale grid: equalise mass of g? use beta-angle + alpha-angle average
        x=np.linspace(0,np.pi/2,20001); P=np.hypot(c*np.cos(x),s*np.sin(x));Q=np.hypot(c*np.sin(x),s*np.cos(x))
        al=np.unwrap(np.arctan2(s*np.sin(x),c*np.cos(x)));al2=np.unwrap(np.arctan2(s*np.cos(x),-c*np.sin(x)))
        be=x+np.arctan2(Q,P)
        lg=np.arcsinh(np.tan(x-np.pi/4+1e-12)/1)
        w=al+al2+2*be+ (np.arcsinh(x/s)-np.arcsinh((np.pi/2-x)/s))*0.7
        w=(w-w[0])/(w[-1]-w[0]); th=np.interp(np.arange(L)/L,w,x)
    th=np.r_[th,th+np.pi/2,th+np.pi]
    P=np.hypot(c*np.cos(th),s*np.sin(th));Q=np.hypot(c*np.sin(th),s*np.cos(th))
    u=np.stack([np.cos(th),np.sin(th)],1);w=np.stack([-np.sin(th),np.cos(th)],1)
    a=u*np.array([c,s])/P[:,None]; b=P[:,None]*u+Q[:,None]*w
    e=np.array([quad(lambda t:c*c*s*s*np.hypot(c*np.sin(t),s*np.cos(t))/np.hypot(c*np.cos(t),s*np.sin(t))**3,th[i],th[i+1],epsabs=1e-13,epsrel=1e-11)[0] for i in range(n)])
    return c,s,th,a,b,e
def run(phi,n,grid,obj='marg'):
    c,s,th,a,b,e=setup(phi,n,grid); L=n//2
    T=np.array(list(itertools.combinations(range(n),3))); nT=len(T); sg=np.array([1,-1,1.])
    F=(a*np.array([c,s]))@b.T     # a index 0..3L, b
    # for b_k (k=0..n-1): b(theta_k): inner arc is a(theta_k)->a(theta_k+90), outer a(th_k+90)->a(th_k+180). M in absolute cells: sign conv f=+ on start of domain cell k
    rows=[];rhs=[]
    # vars nu(nT), e1(n), xi_k(nT*n), r_k(L*n), t
    H=-(F[1:n+1]-F[:n]) # cell i (0..n-1), b k  : -dF
    ext=[]
    N=nT+n+n*nT+n*L+1
    A0=sp.csr_matrix((np.tile(sg*2,nT),(T.ravel(),np.repeat(np.arange(nT),3))),shape=(n,nT))
    blocksX=[];blocksE=[];blocksR=[];rh=[];ed=[]
    for k in range(n):
        # B as function relative to f with f=+ at cell-0 left. outer cells: (k+L ... k+2L-1) mod n with sign flips
        o=(np.arange(k+L,k+2*L)); oi=o%n; osg=np.where(o>=n,-1.,1.)
        ii=np.arange(k,k+L); ini=ii%n
        # on outer single jump responds with sgn: H*osg>0 normalised so that B=+1 for outer in orientation
        # eq: H[i,k]= M[i]+ sgn_i*e1[i]
        s0=np.sign(H[oi,k]);
        E=sp.csr_matrix((s0,(oi,oi)),shape=(n,n))
        R=sp.csr_matrix((np.ones(L),(ini,np.arange(L))),shape=(n,L))
        blocksX.append(A0);blocksE.append(E);blocksR.append(R);rh.append(H[:n,k]);ed.append((ini,(e[ini]-np.abs(H[ini,k]))))
    X=sp.block_diag(blocksX);E=sp.vstack(blocksE);R=sp.block_diag(blocksR)
    Aeq=sp.hstack([sp.csr_matrix((n*n,nT)),E,X,R,sp.csr_matrix((n*n,1))])
    Aeq=sp.vstack([Aeq,sp.csr_matrix(np.r_[np.ones(nT),.5*np.ones(n),np.zeros(n*nT+n*L+1)][None,:])]).tocsr()
    beq=np.r_[np.concatenate(rh),1]
    Cn=sp.vstack([sp.eye(nT)]*n)
    Er=sp.vstack([sp.csr_matrix((np.ones(L),(np.arange(L),d[0])),shape=(L,n)) for d in ed]); em=np.concatenate([d[1] for d in ed])
    I=sp.eye(n*nT);J=sp.eye(n*L);Z=lambda p,q:sp.csr_matrix((p,q))
    tm=sp.csr_matrix(np.maximum(em,0)[:,None])
    Aub=sp.vstack([sp.hstack([-Cn,Z(n*nT,n),I,Z(n*nT,n*L),Z(n*nT,1)]),sp.hstack([-Cn,Z(n*nT,n),-I,Z(n*nT,n*L),Z(n*nT,1)]),
      sp.hstack([Z(n*L,nT),-Er,Z(n*L,n*nT),J,tm]),sp.hstack([Z(n*L,nT),-Er,Z(n*L,n*nT),-J,tm])]).tocsr()
    cc=np.zeros(N)
    if obj=='marg': cc[-1]=-1; cc[:nT]=1e-4
    else: cc[:nT]=1
    bd=[(0,None)]*(nT+n)+[(None,None)]*(n*nT+n*L)+[(None,1.0) if obj=='marg' else (0,0)]
    t0=time.time(); r=linprog(cc,A_ub=Aub,b_ub=np.zeros(Aub.shape[0]),A_eq=Aeq,b_eq=beq,bounds=bd,method='highs-ipm' if n>12 else 'highs')
    print('phi',phi,'n',n,grid,'status',r.status,'t',None if r.x is None else round(r.x[-1],4),'nu',None if r.x is None else round(r.x[:nT].sum(),5),'time',round(time.time()-t0,1),flush=True)
    if r.x is None: print(r.message); return
    nu=r.x[:nT]; o=np.argsort(-nu)[:14]; print([(tuple(int(q) for q in T[i]),float('%.3g'%nu[i])) for i in o])
    print('e',np.array2string(e,precision=4,suppress_small=True,max_line_width=200));print('e1',np.array2string(r.x[nT:nT+n],precision=4,suppress_small=True,max_line_width=200))
if __name__=='__main__':
    run(float(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4])
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for a in ".7854 12 theta marg" ".3 12 theta marg" ".3 12 lg marg" ".1 12 lg marg" ".03 12 lg marg" ".3 16 lg marg" ".1 16 lg marg" ".03 16 lg marg" ".01 16 lg marg"; do timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1 & done; wait; for f in work/g_*; do head -c 1400 $f; echo; done

description:
Run general-angle linear programs over three-jump laws

timeout:
600000
````

### TOOL RESULT  2026-12-31T09:27:24

````
[1]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[2]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[3]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[4]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[5]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[6]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[7]   Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[8]-  Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
[9]+  Done                    timeout 550 $PY work/gen_lp.py $a > work/g_$(echo $a|tr ' ' _).log 2>&1
phi 0.01 n 16 lg status 0 t 0.7176 nu 8e-05 time 56.1
[((5, 6, 12), 5.7e-06), ((3, 9, 10), 4.89e-06), ((3, 5, 10), 3.7e-06), ((5, 10, 12), 3.47e-06), ((4, 6, 8), 3.24e-06), ((2, 7, 11), 2.95e-06), ((4, 8, 12), 2.66e-06), ((3, 7, 11), 2.31e-06), ((3, 8, 13), 2.26e-06), ((2, 5, 9), 2.23e-06), ((3, 6, 10), 2.06e-06), ((7, 9, 11), 1.95e-06), ((3, 9, 11), 1.91e-06), ((5, 9, 12), 1.86e-06)]
e [0.     0.     0.     0.     0.0002 0.0026 0.1047 0.8924 0.8924 0.1047 0.0026 0.0002 0.     0.     0.     0.    ]
e1 [0.     0.     0.     0.     0.0002 0.0026 0.1047 0.8924 0.8924 0.1047 0.0026 0.0002 0.     0.     0.     0.    ]

phi 0.03 n 12 lg status 0 t 0.8491 nu 0.00055 time 1.6
[((4, 7, 9), 4.51e-05), ((2, 4, 7), 4.38e-05), ((3, 5, 9), 4.07e-05), ((2, 6, 8), 3.76e-05), ((3, 6, 10), 3.44e-05), ((1, 5, 8), 3.26e-05), ((1, 4, 5), 2.67e-05), ((3, 7, 8), 2.21e-05), ((3, 4, 8), 1.85e-05), ((2, 5, 8), 1.42e-05), ((1, 5, 7), 1.39e-05), ((1, 2, 5), 1.37e-05), ((5, 9, 10), 1.37e-05), ((5, 7, 10), 1.29e-05)]
e [0.     0.0001 0.0004 0.0028 0.0676 0.9282 0.9282 0.0676 0.0028 0.0004 0.0001 0.    ]
e1 [0.     0.0001 0.0004 0.0028 0.0678 0.9283 0.9285 0.0678 0.0028 0.0004 0.0001 0.    ]

phi 0.03 n 16 lg status 0 t 0.7585 nu 0.00059 time 5.9
[((4, 6, 11), 1.75e-05), ((3, 6, 7), 1.71e-05), ((3, 7, 11), 1.7e-05), ((3, 7, 13), 1.66e-05), ((4, 8, 12), 1.65e-05), ((7, 10, 12), 1.64e-05), ((5, 9, 12), 1.64e-05), ((8, 9, 10), 1.58e-05), ((4, 9, 11), 1.49e-05), ((1, 5, 8), 1.25e-05), ((2, 6, 9), 1.25e-05), ((4, 8, 13), 1.19e-05), ((3, 5, 10), 1.13e-05), ((2, 7, 12), 1.08e-05)]
e [0.     0.     0.0001 0.0003 0.0014 0.0107 0.1556 0.831  0.831  0.1556 0.0107 0.0014 0.0003 0.0001 0.     0.    ]
e1 [0.     0.     0.0001 0.0003 0.0014 0.0108 0.1557 0.831  0.8311 0.1557 0.0108 0.0014 0.0003 0.0001 0.     0.    ]

phi 0.1 n 12 lg status 0 t 0.899 nu 0.00421 time 1.1
[((1, 5, 8), 0.000255), ((3, 6, 10), 0.000251), ((3, 5, 9), 0.000227), ((2, 5, 8), 0.000197), ((2, 6, 9), 0.000174), ((0, 4, 6), 0.000152), ((4, 6, 10), 0.000152), ((5, 7, 10), 0.00014), ((2, 6, 7), 0.00014), ((1, 4, 5), 0.000139), ((4, 7, 11), 0.000134), ((2, 6, 8), 0.00013), ((2, 4, 7), 0.000115), ((0, 5, 7), 0.000106)]
e [0.0002 0.0009 0.004  0.019  0.1502 0.816  0.816  0.1502 0.019  0.004  0.0009 0.0002]
e1 [0.0003 0.0015 0.0046 0.0198 0.1516 0.8175 0.8183 0.1513 0.0198 0.0049 0.0014 0.0005]

phi 0.1 n 16 lg status 0 t 0.9023 nu 0.00477 time 4.9
[((2, 7, 11), 0.000136), ((6, 10, 12), 0.000133), ((4, 8, 13), 0.00013), ((6, 7, 13), 0.000122), ((2, 8, 9), 0.000111), ((5, 6, 12), 0.000107), ((4, 8, 12), 0.000105), ((3, 7, 11), 9.41e-05), ((2, 6, 10), 9.37e-05), ((1, 7, 10), 9.1e-05), ((3, 9, 10), 9.07e-05), ((5, 9, 13), 8.82e-05), ((5, 8, 14), 8.82e-05), ((7, 11, 13), 8.66e-05)]
e [0.0001 0.0004 0.0012 0.0034 0.0108 0.0455 0.2312 0.6977 0.6977 0.2312 0.0455 0.0108 0.0034 0.0012 0.0004 0.0001]
e1 [0.0004 0.0008 0.0013 0.0038 0.0114 0.0463 0.232  0.6993 0.6991 0.232  0.0463 0.0115 0.0036 0.0014 0.0008 0.0004]

phi 0.3 n 12 lg status 0 t 0.9742 nu 0.02398 time 1.2
[((3, 6, 10), 0.00169), ((0, 4, 7), 0.00151),
[... 2188 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:32:03

````
command:
cd /WORK; cat >> notes.md <<'E'
## Findings 09:16-10:00
- LP over three-jump triples (work/iso_lp.py, work/gen_lp.py): feasible at all phi tested (.7854,.3,.1,.03,.01), with inner constraint margin t>=.7 (r<=e1-t(e-|H|)). So plenty of room.
- KEY MODEL "base+pair": Alice = base jump t3 with density eps/2 on half turn, times independent local pair flip (x,y) with density kappa. Parity: P(odd in O_b)=Pi_b gives
  (1-2P_O)(1-2S_b)=1-2Pi_b, S_b=straddle prob. If S_b=R/2 for all b then eps=e/(1-R) exactly.
  Works if kappa=k(x1-x2) in any coordinate x with range <= width of every O_b, 2*int u k = R/2. Natural coordinate x=int dtheta/P(theta) (s->0: x=arcsinh tau; min width 2*arcsinh 1=1.763).
  O_b equation (t3 in I, pair in O): need |g|<=1 with local flow; edges are tight (g=1 at l, g=-1 at r).
E
cat > work/iso_bp.py <<'E'
# isotropic base+pair: base uniform, pair kernel k(d) d=1..n/2 cells; feasibility LP for one b
import numpy as np,sys,scipy.sparse as sp
from scipy.optimize import linprog
def test(n,kf,scaleS=None,verbose=True):
    L=n//2; Hc=np.diff(np.sin(-np.pi/4+np.pi/n*np.arange(n+1))/np.sqrt(2))
    d=lambda i,j:min((i-j)%n,(j-i)%n)
    prs=[(i,j) for i in range(n) for j in range(i+1,n)]; K=np.array([kf(d(i,j)*np.pi/n) for i,j in prs])
    # discrete saturating R: P(odd in O)=1/2 automatically. choose total pair mass K0 so that LP feasible: variable K0
    K/=K.sum(); m=len(prs)
    # vars xi(z,pair) , K0 , r_z single response (n) ; z may coincide with pair cell: treat z sorted by tie->(z first) approx: exclude coincidences, renormalise
    rows=[];cols=[];val=[];w=[]
    q=0
    for z in range(n):
        for p,(i,j) in enumerate(prs):
            if z==i or z==j: continue
            t=sorted((z,i,j))
            rows+=t; cols+=[q]*3; val+=[2,-2,2]; w.append(K[p]/n); q+=1
    w=np.array(w); w/=w.sum()
    N=q+1+n+1  # xi,K0,r,t
    A=sp.hstack([sp.csr_matrix((val,(rows,cols)),shape=(n,q)),sp.csr_matrix((n,1)),sp.eye(n)*1.0,sp.csr_matrix((n,1))]).tocsr()
    # single response r_z in [-1,1]*(1-K0)*2/n ; on O equality r=(1-K0)*2/n automatically by saturation
    I=sp.eye(q)
    k=np.arange(L)+.5; edge=np.zeros(n); edge[L:]=np.minimum(k,L-k)/L*2*(np.pi/n)
    Au=sp.vstack([sp.hstack([I,-w[:,None],sp.csr_matrix((q,n+1))]),sp.hstack([-I,-w[:,None],sp.csr_matrix((q,n+1))]),
      sp.hstack([sp.csr_matrix((n,q)),np.full((n,1),2/n),sp.eye(n),edge[:,None]]),sp.hstack([sp.csr_matrix((n,q)),np.full((n,1),2/n),-sp.eye(n),edge[:,None]])]).tocsr()
    bu=np.r_[np.zeros(2*q),np.full(2*n,2/n)]
    out=[]
    for sgn in (1,-1):
        c=np.zeros(N); c[q]=sgn
        r=linprog(c,A_ub=Au,b_ub=bu,A_eq=A,b_eq=Hc,bounds=[(None,None)]*q+[(0,1)]+[(None,None)]*n+[(0,0)],method='highs')
        out.append(round(r.x[q],4) if r.status==0 else 'inf')
    c=np.zeros(N);c[-1]=-1
    r=linprog(c,A_ub=Au,b_ub=bu,A_eq=A,b_eq=Hc,bounds=[(None,None)]*q+[(0,1)]+[(None,None)]*n+[(None,1)],method='highs')
    out+=[(round(r.x[-1],4),round(r.x[q],4)) if r.status==0 else 'inf']
    return out
n=int(sys.argv[1]); print('uniform',test(n,lambda d:1.),flush=True)
for h in (.5,.8,1.2,1.5): print('range',h,test(n,lambda d:float(d<=h)),flush=True)
print('sin2',test(n,lambda d:np.sin(2*d)),'exp.4',test(n,lambda d:np.exp(-d/.4)),flush=True)
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1; (timeout 100 $PY work/iso_bp.py 12 & timeout 110 $PY work/iso_bp.py 20; wait)

description:
Test base-plus-pair laws at the isotropic point
````

### TOOL RESULT  2026-12-31T09:32:13

````
uniform [np.float64(0.1283), np.float64(0.2082), (np.float64(0.2997), np.float64(0.1283))]
range 0.5 ['inf', 'inf', (np.float64(-0.6093), np.float64(0.6066))]
range 0.8 [np.float64(0.2022), np.float64(0.2788), (np.float64(0.2145), np.float64(0.2022))]
range 1.2 [np.float64(0.1517), np.float64(0.2715), (np.float64(0.3465), np.float64(0.1517))]
range 1.5 [np.float64(0.1379), np.float64(0.2262), (np.float64(0.3175), np.float64(0.1379))]
sin2 [np.float64(0.1319), np.float64(0.2283), (np.float64(0.3508), np.float64(0.1319))] exp.4 [np.float64(0.2238), np.float64(0.2785), (np.float64(0.1536), np.float64(0.2238))]
uniform [np.float64(0.1591), np.float64(0.2064), (np.float64(0.1798), np.float64(0.1591))]
range 0.5 ['inf', 'inf', (np.float64(-0.6649), np.float64(0.4688))]
range 0.8 [np.float64(0.2813), np.float64(0.2916), (np.float64(0.0277), np.float64(0.2813))]
range 1.2 [np.float64(0.2009), np.float64(0.2794), (np.float64(0.2356), np.float64(0.2009))]
range 1.5 [np.float64(0.1666), np.float64(0.2219), (np.float64(0.2328), np.float64(0.1669))]
sin2 [np.float64(0.1606), np.float64(0.2256), (np.float64(0.2813), np.float64(0.1606))] exp.4 ['inf', 'inf', (np.float64(-0.0695), np.float64(0.3145))]
````

### TOOL CALL Bash  2026-12-31T09:34:44

````
command:
date -u; cd /WORK; cat >> notes.md <<'E'
## Tube exact solution (10:00)
s->0, tube 1<<tau<<1/s, O=(0,K), W=(2/K)(1-tau/K)dtau (units s^2, R=1). kappa=dt1 dt2/(4 t2^2) on 0<t1<t2, response B(t1,t2)=2(t2/K)^2-1 for t2<K, forced +1 for t1<K<t2.
Exactly solves (1/2)W(z)=int_{y>z}B kappa - int_{x<z}B kappa. Bulk, side-separated: B=(2y^2+1-K^2)/(1+K^2) with same kappa solves tent W, but kappa has log mass at y->0: must be modified near tau=0.
E
cat > work/bulk_lp.py <<'E'
# bulk limit s->0: tau in R, K>0, O=(-1/K,K), W=(2K/(1+K^2))*(1-t/K | 1+tK). kappa given by function on cells; unknown m(cell), xi_K(pair)
import numpy as np,sys,scipy.sparse as sp
from scipy.optimize import linprog
def Hint(K,a,b): # int of H over cell
    be=2*np.arctan(K)-np.pi/2; return np.cos(be)*(b-a)+np.sin(be)*(b*b-a*a)/2
def solve(kfun,nh=10,X=3.2,varK=False,verbose=1):
    x=np.linspace(0,X,nh+1); pos=np.sinh(x)                 # endpoints of cells, symmetric under 1/K? need -1/K also gridpoint
    # grid symmetric with inverses: use K grid = pos[1:], ends -1/K included
    pts=np.unique(np.round(np.r_[pos[1:],1/pos[1:]],12)); pts=np.r_[-pts[::-1],0,pts]
    n=len(pts)-1; lo,hi=pts[:-1],pts[1:]
    prs=[(i,j) for i in range(n) for j in range(i+1,n)]; m=len(prs)
    # infinite tail cells: treat outside pts as I far (-inf / inf) with kappa to tails
    far=1e4
    def mass(i,j): return kfun(lo[i],hi[i],lo[j],hi[j])
    kap=np.array([mass(i,j) for i,j in prs]); tR=np.array([kfun(lo[i],hi[i],hi[-1],np.inf) for i in range(n)]); tL=np.array([kfun(-np.inf,lo[0],lo[i],hi[i]) for i in range(n)])
    Ks=[k for k in pts if k>0 and -np.round(1/k,12) in pts]
    N=n+1; col=n+1 # m, margin
    A=[];b=[];G=[];h=[];nk=len(Ks)
    I=np.array([p[0] for p in prs]);J=np.array([p[1] for p in prs])
    tot=n+1+nk*(m+2*n)
    Ar=[];Ac=[];Av=[];rhs=[];Ur=[];Uc=[];Uv=[];ub=[];r=0;u=0
    lb=np.full(tot,-np.inf);up=np.full(tot,np.inf)
    ecell=(np.abs(hi)*hi-np.abs(lo)*lo)/2
    for q,K in enumerate(Ks):
        base=n+1+q*(m+2*n); inO=(lo>=-1/K-1e-9)&(hi<=K+1e-9)
        forced=inO[I]!=inO[J]
        # xi = coefficient: +xi at left member i, -xi at right j ; |xi|<=kap. forced: + at in-O member
        lb[base:base+m]=np.where(forced,np.where(inO[I],kap,-kap),-kap);up[base:base+m]=np.where(forced,np.where(inO[I],kap,-kap),kap)
        # tails: right tail partner: cell i left member: xi in [-t,t], forced + if inO (tail outside O)
        lb[base+m:base+m+n]=np.where(inO,tR,-tR);up[base+m:base+m+n]=tR
        lb[base+m+n:base+m+2*n]=np.where(inO,tL,-tL);up[base+m+n:base+m+2*n]=tL   # contribution sign at the cell itself
        H=Hint(K,lo,hi)
        for c in range(n):
            idx=np.r_[base+np.where(I==c)[0],base+np.where(J==c)[0],base+m+c,base+m+n+c]; val=np.r_[2*np.ones((I==c).sum()),-2*np.ones((J==c).sum()),2,2]
            if inO[c]:
                Ar+=[r]*(len(idx)+1);Ac+=list(idx)+[c];Av+=list(val)+[1.];rhs.append(H[c]-ecell[c]);r+=1
            else:
                for sg in (1,-1): # |H-M|<=e+m
                    Ur+=[u]*(len(idx)+1);Uc+=list(idx)+[c];Uv+=list(-sg*val)+[-1.];ub.append(ecell[c]*1.0*0+abs(ecell[c])-sg*H[c]);u+=1
    # maximise t with m_c >= t*cell/(1+tau^2) 
    for c in range(n):
        Ur+=[u,u];Uc+=[c,n];Uv+=[-1.,np.arctan(hi[c])-np.arctan(lo[c])];ub.append(0);u+=1
    cst=np.zeros(tot);cst[n]=-1
    res=linprog(cst,A_ub=sp.csr_matrix((Uv,(Ur,Uc)),shape=(u,tot)),b_ub=ub,A_eq=sp.csr_matrix((Av,(Ar,Ac)),shape=(r,tot)),b_eq=rhs,bounds=np.c_[lb,up],method='highs')
    if res.status: return res.status,res.message[:60]
    return round(res.x[n],5),'n',n,'kap',round(kap.sum(),3),'m/w',np.round(res.x[:n]/(np.arctan(hi)-np.arctan(lo)),3)
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(6)
def quadk(k):
    def f(a,b,c,d):
        tr=lambda a,b:(a+(b-a)*(gx+1)/2,gw*(b-a)/2)
        def cell(a,b):
            if np.isinf(b): t,w=tr(0,1/a) ; return 1/t,w/t**2
            if np.isinf(a): t,w=tr(1/b,0); return 1/t,w/t**2
            return tr(a,b)
        X,wx=cell(a,b);Y,wy=cell(c,d); return float(wx@k(X[:,None],Y[None,:])@wy)
    return f
if __name__=='__main__':
    ks={'max q1':lambda x,y:.25/np.maximum(np.maximum(abs(x),abs(y)),1)**2*(x*y>0),
    'max q1 all':lambda x,y:.25/np.maximum(np.maximum(abs(x),abs(y)),1)**2,
    'max1 decays':lambda x,y:.25/np.maximum(1+x*x,1+y*y)*np.where(x*y>0,1,1/(1+np.minimum(abs(x),abs(y))**2)),
    'sum':lambda x,y:.25/(1+x*x+y*y), 'chord':lambda x,y:.25/((1+x*x)*(1+y*y))**.5*((1+x*y)/np.sqrt((1+x*x)*(1+y*y))+1)/2}
    for nm,k in ks.items():
        for c in (.8,1.,1.25,1.6): print(nm,c,solve(quadk(lambda x,y:c*k(x,y)),nh=int(sys.argv[1])),flush=True)
E
OMP_NUM_THREADS=2 timeout 100 /TOOLS/python3 work/bulk_lp.py 7

description:
Test pair kernels in the small-s bulk limit by linear program
````

### TOOL RESULT  2026-12-31T09:34:45

````
Thu Dec 31 09:34:44 UTC 2026
max q1 0.8 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max q1 1.0 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max q1 1.25 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max q1 1.6 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max q1 all 0.8 (np.float64(-7.69634), 'n', 28, 'kap', np.float64(2.166), 'm/w', array([-7.696, -7.696, -7.696, -4.289, -2.049,  0.763, -0.061, -0.201,
       -0.036, -0.084, -0.075, -0.046,  0.028, -0.025,  0.045, -0.032,
       -0.154, -0.266, -0.485, -0.628, -1.455, -0.061, -0.976, -1.51 ,
       -2.052, -3.113, -4.914, -7.696]))
max q1 all 1.0 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max q1 all 1.25 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max q1 all 1.6 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
max1 decays 0.8 (np.float64(-0.54379), 'n', 28, 'kap', np.float64(1.247), 'm/w', array([-0.544, -0.544, -0.544, -0.544, -0.544, -0.494, -0.306, -0.106,
       -0.083, -0.026,  0.039,  0.03 ,  0.022,  0.047,  0.065,  0.019,
       -0.02 , -0.073, -0.129, -0.164, -0.207, -0.306, -0.248, -0.366,
       -0.385, -0.416, -0.495, -0.544]))
max1 decays 1.0 (np.float64(-0.69159), 'n', 28, 'kap', np.float64(1.559), 'm/w', array([-0.692, -0.692, -0.692, -0.692, -0.692, -0.333, -0.359, -0.504,
       -0.166, -0.174, -0.114, -0.036,  0.016,  0.039,  0.041, -0.017,
       -0.099, -0.171, -0.262, -0.361, -0.501, -0.359, -0.681, -0.521,
       -0.623, -0.682, -0.692, -0.692]))
max1 decays 1.25 (np.float64(-0.87634), 'n', 28, 'kap', np.float64(1.948), 'm/w', array([-0.876, -0.876, -0.876, -0.876, -0.876, -0.131, -0.424, -0.56 ,
       -0.19 , -0.18 , -0.111, -0.055,  0.008, -0.196, -0.268, -0.361,
       -0.435, -0.586, -0.81 , -0.876, -0.876, -0.424, -0.781, -0.633,
       -0.741, -0.821, -0.875, -0.876]))
max1 decays 1.6 (np.float64(-1.20609), 'n', 28, 'kap', np.float64(2.494), 'm/w', array([-1.206, -1.206, -1.206, -1.206, -1.206,  0.152, -0.516, -0.565,
       -0.224, -0.189, -0.106, -0.048, -0.023, -1.206, -1.206, -1.206,
       -1.206, -1.206, -1.206, -1.206, -1.206, -0.516, -0.848, -0.791,
       -0.907, -1.015, -1.098, -1.155]))
sum 0.8 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
sum 1.0 (np.float64(-7.51772), 'n', 28, 'kap', np.float64(1.897), 'm/w', array([-7.518, -7.518, -7.518, -4.013, -2.347,  0.275, -0.546, -0.497,
       -0.142, -0.136, -0.084, -0.044,  0.022,  0.04 ,  0.04 , -0.025,
       -0.118, -0.215, -0.35 , -0.442, -0.759, -0.546, -1.082, -1.403,
       -1.916, -2.965, -4.758, -7.518]))
sum 1.25 (np.float64(-9.409), 'n', 28, 'kap', np.float64(2.372), 'm/w', array([-9.409, -9.409, -8.636, -4.651, -1.845,  0.629, -0.659, -0.545,
       -0.16 , -0.132, -0.073, -0.035,  0.016, -0.049, -0.143, -0.252,
       -0.378, -0.598, -0.719, -1.045, -1.441, -0.659, -1.277, -1.736,
       -2.358, -3.674, -5.928, -9.409]))
sum 1.6 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
chord 0.8 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
chord 1.0 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
chord 1.25 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
chord 1.6 (2, 'The problem is infeasible. (HiGHS Status 8: model_status is ')
````

### TOOL CALL Bash  2026-12-31T09:35:03

````
command:
cd /WORK; cat > work/bulk_lp2.py <<'E'
# bulk limit with kappa variable (symmetric). maximise margin t: m>=t*w ; report kappa density * 4 max^2
import numpy as np,sys,scipy.sparse as sp
from scipy.optimize import linprog
from bulk_lp import Hint
def solve(nh,X,mw=lambda x:1/(1+x*x)**1.5,mode='m'):
    x=np.linspace(0,X,nh+1); p=np.sinh(x)[1:]; pts=np.unique(np.round(np.r_[p,1/p],11)); pts=np.r_[-pts[::-1],0,pts]
    n=len(pts)-1; lo,hi=pts[:-1],pts[1:]; prs=[(i,j) for i in range(n) for j in range(i+1,n)]; m=len(prs)
    I=np.array([q[0] for q in prs]);J=np.array([q[1] for q in prs])
    # symmetric classes (i,j)->(n-1-j,n-1-i)
    ide={q:k for k,q in enumerate(prs)}; sym=np.array([min(ide[(i,j)],ide[(n-1-j,n-1-i)]) for i,j in prs])
    Ks=[k for k in pts if k>=1-1e-9 and np.any(abs(pts*k+1)<1e-8)]
    ecell=np.abs(np.abs(hi)*hi-np.abs(lo)*lo)/2; mid=(lo+hi)/2; w=mw(mid)*(hi-lo)
    nk=len(Ks); tot=m+n+n+n+1+nk*(m+2*n) # kap, m, tR, tL, t, then xi,xR,xL
    oK=m;oR=m+n;oL=m+2*n;ot=m+3*n
    A=[[],[],[]];b=[];U=[[],[],[]];ub=[]
    def add(S,idx,val,r): S[0].extend([r]*len(idx));S[1].extend(idx);S[2].extend(val)
    r=u=0
    for k in range(m):
        if sym[k]!=k: add(A,[k,sym[k]],[1,-1],r);b.append(0);r+=1
    for i in range(n//2): add(A,[oK+i,oK+n-1-i],[1,-1],r);b.append(0);r+=1
    for i in range(n): add(A,[oR+i,oL+n-1-i],[1,-1],r);b.append(0);r+=1
    for q,K in enumerate(Ks):
        base=ot+1+q*(m+2*n); inO=(lo>=-1/K-1e-9)&(hi<=K+1e-9)
        for k in range(m):
            i,j=I[k],J[k]
            if inO[i]!=inO[j]: add(A,[base+k,sym[k]],[1,-1 if inO[i] else 1],r);b.append(0);r+=1
            else:
                add(U,[base+k,sym[k]],[1,-1],u);ub.append(0);add(U,[base+k,sym[k]],[-1,-1],u+1);ub.append(0);u+=2
        for o1,o2 in ((base+m,oR),(base+m+n,oL)):
            for i in range(n):
                if inO[i]: add(A,[o1+i,o2+i],[1,-1],r);b.append(0);r+=1
                else: add(U,[o1+i,o2+i],[1,-1],u);ub.append(0);add(U,[o1+i,o2+i],[-1,-1],u+1);ub.append(0);u+=2
        H=Hint(K,lo,hi)
        for c in range(n):
            ii=list(base+np.where(I==c)[0]);jj=list(base+np.where(J==c)[0]); idx=ii+jj+[base+m+c,base+m+n+c];val=[2]*len(ii)+[-2]*len(jj)+[2,2]
            if inO[c]: add(A,idx+[oK+c],val+[1],r);b.append(H[c]-ecell[c]);r+=1
            else:
                for sg in (1,-1): add(U,idx+[oK+c],[-sg*v for v in val]+[-1],u);ub.append(ecell[c]-sg*H[c]);u+=1
    for c in range(n): add(U,[oK+c,ot],[-1,w[c]],u);ub.append(0);u+=1
    cst=np.zeros(tot);cst[ot]=-1;cst[:m]=1e-5
    bd=[(0,None)]*m+[(None,None)]*n+[(0,None)]*(2*n)+[(None,None)]+[(None,None)]*(nk*(m+2*n))
    res=linprog(cst,A_ub=sp.csr_matrix((U[2],(U[0],U[1])),shape=(u,tot)),b_ub=ub,A_eq=sp.csr_matrix((A[2],(A[0],A[1])),shape=(r,tot)),b_eq=b,bounds=bd,method='highs')
    if res.status: print(res.message);return
    kap=res.x[:m]; D=np.zeros((n,n)); D[I,J]=kap/((hi-lo)[I]*(hi-lo)[J])*4*np.maximum(1,np.maximum(abs(mid[I]),abs(mid[J])))**2
    np.set_printoptions(linewidth=220,precision=2,suppress=True)
    print('n',n,'t',res.x[ot],'kap',kap.sum(),'m/dtau',res.x[oK:oK+n]/(hi-lo));print('mid',mid);print('4max^2*dens');print(D[:, n//2-2:]);print('tailR*4K',res.x[oR:oR+n]/(hi-lo)*4*hi[-1])
if __name__=='__main__': solve(int(sys.argv[1]),float(sys.argv[2]))
E
cd work; OMP_NUM_THREADS=2 PYTHONPATH=. timeout 110 /TOOLS/python3 bulk_lp2.py 5 3

description:
Bulk-limit linear program with free pair kernel
````

### TOOL RESULT  2026-12-31T09:35:04

````
n 20 t 0.1453985656234782 kap 0.4489668039030722 m/dtau [0.02 0.06 0.1  0.02 0.22 0.09 0.2  0.13 0.14 0.14 0.14 0.14 0.13 0.2  0.09 0.22 0.02 0.1  0.06 0.02]
mid [-7.74 -4.2  -2.26 -1.54 -1.09 -0.65 -0.49 -0.26 -0.14 -0.05  0.05  0.14  0.26  0.49  0.65  1.09  1.54  2.26  4.2   7.74]
4max^2*dens
[[ 0.    2.03  2.17  0.    0.    0.    0.    0.    0.    0.    0.    0.  ]
 [ 2.7   0.    1.8   1.93  0.    0.    0.    0.    0.    0.    0.   -0.  ]
 [-0.    1.98  0.    1.27  0.78  0.    0.    0.    0.    0.   -0.   -0.  ]
 [-0.    0.   -0.    0.   -0.    0.08  0.    0.    0.   -0.   -0.   -0.  ]
 [ 0.34  0.    0.47  0.04  0.29  0.04  0.    0.   -0.   -0.   -0.   -0.  ]
 [ 0.    0.    0.    0.    0.    1.71  0.   -0.   -0.   -0.   -0.   -0.  ]
 [ 0.    0.01  0.11  0.35  0.69  0.64  1.71  0.04  0.08 -0.   -0.   -0.  ]
 [ 0.    0.    0.    0.    0.    0.69 -0.    0.29 -0.    0.78 -0.   -0.  ]
 [ 0.    0.    0.07  0.   -0.    0.35 -0.    0.04 -0.    1.27  1.93 -0.  ]
 [ 0.    0.    0.    0.07 -0.    0.11 -0.    0.47 -0.   -0.    1.8   2.17]
 [ 0.    0.    0.   -0.   -0.    0.01 -0.    0.   -0.    1.98 -0.    2.03]
 [ 0.    0.    0.    0.   -0.   -0.   -0.    0.34 -0.   -0.    2.7  -0.  ]
 [ 0.    0.    0.    0.    0.   -0.    0.04  0.01 -0.    0.75  2.52  0.94]
 [ 0.    0.    0.    0.    0.    0.   -0.    0.04  2.18  0.92 -0.    1.38]
 [ 0.    0.    0.    0.    0.    0.    0.   -0.   -0.    0.18  1.14  2.18]
 [ 0.    0.    0.    0.    0.    0.    0.    0.   -0.   -0.    0.53  1.74]
 [ 0.    0.    0.    0.    0.    0.    0.    0.    0.    0.1  -0.    1.62]
 [ 0.    0.    0.    0.    0.    0.    0.    0.    0.    0.    0.32 -0.  ]
 [ 0.    0.    0.    0.    0.    0.    0.    0.    0.    0.    0.   -0.  ]
 [ 0.    0.    0.    0.    0.    0.    0.    0.    0.    0.    0.    0.  ]]
tailR*4K [ 0.    0.    0.    1.02  0.    0.    0.    0.    0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.  ]
````

### TOOL CALL Bash  2026-12-31T09:37:19

````
command:
date -u; cd /WORK; cat >> notes.md <<'E'
## Exact bulk solution (09:55). VERY PROMISING
kappa0 (units R): (i) box x in(-1,0),y in(0,1) density 1/4; (ii) 0<x<y, y>1 density 1/(4y^2); mirrored. Constant flux 1/4 (mass of pairs around any point), balanced, no arc contains O_K.
Bulk W (tent) solved exactly with m=0 (K>=1): type (ii) response B=(2y^2+1-K^2)/(1+K^2) (y<K); box response g=1-4k^ 1[y>K x'], k^=K/(1+K^2), x'=|x|<1/K.
[setup value] for all phi: tau=tan(theta) (theta = direction of Ta, a=a(theta)), Lam=s/c, y=1/(Lam tau). kappa = R*[ 1/(4 tau2^2) on 0<t1<t2, t2>1, t1<1/Lam (mirrored) + box |tau|<1 opposite signs 1/4 dtdt + box |y|<1 opposite signs 1/4 dy dy ].
Base law eps = e/(1-R), independent of the pair. R=1-1/2 int_0^pi e.
E
cat > work/cand_lp.py <<'E'
# candidate kappa for finite phi; per-b LP feasibility: free g (t3,pair) ; margin on inner
import numpy as np,sys,scipy.sparse as sp
from scipy.optimize import linprog
from scipy.integrate import quad
np.set_printoptions(linewidth=200,precision=4,suppress=True)
def run(phi,nq,Kset=None,verbose=0,mode='t'):
    c,s=np.cos(phi),np.sin(phi);Lam=s/c
    # tau grid: positive points incl 1, 1/Lam, closed under tau->1/tau (conj -1/tau)
    g=np.linspace(0,1,nq+1)[1:]
    pos=set(np.round(g,10))|set(np.round(1/g,10))
    pos=np.array(sorted(pos)); extra=np.exp(np.linspace(0,np.log(1/Lam),max(1,int(np.log(1/Lam)/.5)+1)+0*1))
    ly=1/(Lam*g); pos=np.r_[pos,extra,1/extra,ly,1/ly]; pos=np.unique(np.round(pos,9))
    pos=pos[np.r_[True,np.diff(np.log(pos))>1e-6]]
    tau=np.r_[-pos[::-1],0,pos,np.inf]; th=np.arctan(tau); n=len(th)-1; th=np.r_[-np.pi/2,th]; tau=np.r_[-np.inf,tau]; n=len(th)-1
    P=lambda t:np.hypot(c*np.cos(t),s*np.sin(t));Q=lambda t:np.hypot(c*np.sin(t),s*np.cos(t))
    e=np.array([quad(lambda t:c*c*s*s*Q(t)/P(t)**3,th[i],th[i+1],epsabs=1e-14,epsrel=1e-11,points=None)[0] for i in range(n)]); 
    R=1-e.sum()/2
    lo,hi=tau[:-1],tau[1:]
    m1=np.where(abs(lo+hi)/2<1,hi-lo,0.) # dtau
    def inv(a,b): return abs((0 if np.isinf(b) else 1/b)-(0 if np.isinf(a) else 1/a))
    dy=np.array([inv(lo[i],hi[i]) for i in range(n)])  # d(1/tau)
    mid=np.where(np.isinf(lo),2*hi,np.where(np.isinf(hi),2*lo,(lo+hi)/2)); L1=1/Lam
    kap={}
    for i in range(n):
        for j in range(i,n):
            a,b=mid[i],mid[j]; v=0
            if a*b>0:
                ii,jj=(i,j) if abs(a)<=abs(b) else (j,i)
                if abs(mid[jj])>1 and abs(mid[ii])<L1: v=.25*(hi[ii]-lo[ii])*dy[jj]*(1 if i!=j else None or 0) if i!=j else .25*0
            else:
                if abs(a)<1 and abs(b)<1: v=.25*(hi[i]-lo[i])*(hi[j]-lo[j])
                if abs(a)>L1*(1-1e-9) and abs(b)>L1*(1-1e-9): v+=.25*dy[i]*dy[j]*L1**2
            if v and i!=j: kap[(i,j)]=v*R
    prs=list(kap); w=np.array([kap[p] for p in prs]); K0=w.sum(); eps=e/(1-R)
    F=lambda ta,tb:np.array([c*np.cos(ta),s*np.sin(ta)])
    a=np.stack([c*np.cos(th),s*np.sin(th)])/P(th)
    res=[]
    ths=[t for t in th[:-1] if np.min(abs((th-(t+np.pi/2))))<1e-9 or np.min(abs(th-(t-np.pi/2)))<1e-9]
    ths=sorted(set(ths)); 
    for t0 in ths if Kset is None else ths[::Kset]:
        # b(t0): inner arc (t0,t0+pi/2), outer (t0+pi/2,t0+pi)==(t0-pi/2,t0) with sign
        u=np.array([np.cos(t0),np.sin(t0)]);ww=np.array([-u[1],u[0]]); b=P(t0)*u+Q(t0)*ww
        f=(a*np.array([[c],[s]])*b[:,None]).sum(0); H=-np.diff(f)
        mth=(th[:-1]+th[1:])/2
        d=(mth-t0)%np.pi; inO=d>np.pi/2
        # sign orientation: use f=+1 at left of cell 0. outer base jump response sign:
        so=np.sign(H.copy()); 
        rows=[];cols=[];vals=[];lb=[];ub=[];q=0;const=np.zeros(n)
        # for each t3 and pair (exclude coincidences approx by treating t3 cell equal as to left/right half): use sorted with tie: t3 split half before/after
        for z in range(n):
            for (i,j),wt in zip(prs,w):
                alts=[(z,1.)] if z not in (i,j) else [(z-.25,.5),(z+.25,.5)]
                for zz,fr in alts:
                    T=sorted([(zz,z),(i,i),(j,j)]); W=wt*fr*eps[z]/2
                    cel=[t[1] for t in T]; sg=np.array([1,-1,1.])*2
                    O=[k for k in range(3) if inO[cel[k]]]
                    if len(O)%2==1:
                        # forced: alternating response with + total on O (in O orientation so)
                        k=O[len(O)//2] if len(O)==3 else O[0]; # for 3: middle is minus
                        gs=so[cel[k]]*np.sign(sg[k])*( -1 if len(O)==3 else 1)
                        lb.append(gs*W);ub.append(gs*W)
                    else: lb.append(-W);ub.append(W)
                    rows+=cel;cols+=[q]*3;vals+=list(sg);q+=1
        # singles: (1-K0) eps response r, |r|<=1 ; on O r=so forced
        A=sp.hstack([sp.csr_matrix((vals,(rows,cols)),shape=(n,q)),sp.eye(n)]).tocsr(); cap=(1-K0)*eps
        # margin t: inner |r|<=cap*? use slack t*(e-|H|)
        sl=np.where(inO,0,np.maximum(e-abs(H),0))
        N=q+n+1; A=sp.hstack([A,sp.csr_matrix((n,1))])
        Au=sp.hstack([sp.csr_matrix((n,q)),sp.eye(n),sl[:,None]]);Al=sp.hstack([sp.csr_matrix((n,q)),-sp.eye(n),sl[:,None]])
        bd=np.r_[np.c_[lb,ub],np.c_[np.where(inO,so*cap,-np.inf),np.where(inO,so*cap,np.inf)],[[-20,1]]]
        # soft: minimise violation of outer equality
        S=sp.csr_matrix((2*n,1)); nn=n
        A2=sp.hstack([A,sp.eye(n),-sp.eye(n)]);z2=sp.csr_matrix((2*n,2*n))
        c2=np.r_[np.zeros(N-1),-1e-4*0,np.ones(2*n)]
        G=sp.hstack([sp.vstack([Au,Al]),z2]).tocsr(); h=np.r_[cap,cap]
        bd2=np.r_[bd,np.tile([0,np.inf],(2*n,1))]; bd2[N-1]=[0,0]
        r=linprog(c2,A_ub=G,b_ub=h,A_eq=A2.tocsr(),b_eq=H,bounds=bd2,method='highs')
        viol=r.fun
        r2=None
        if viol<1e-9:
            c3=np.zeros(N+2*n);c3[N-1]=-1;bd2[N-1]=[-20,1];bd2[N:]=[0,0]
            rr=linprog(c3,A_ub=G,b_ub=h,A_eq=A2.tocsr(),b_eq=H,bounds=bd2,method='highs'); r2=rr.x[N-1] if rr.status==0 else None
        res.append((round(np.tan(t0),4),float('%.2g'%(viol/R)),None if r2 is None else round(r2,3)))
    print('phi',phi,'n',n,'R',round(R,6),'K0/R',round(K0/R,4),'check bal',round((eps.sum()/2),4));print(res,flush=True)
if __name__=='__main__': run(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else None)
E
export OMP_NUM_THREADS=1; for a in ".7853981633974483 3" ".7853981633974483 5" ".5 3" ".3 3" ".1 2" ".03 2"; do timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1 & done; wait; head -c 1500 work/c_*.log

description:
Test the candidate pair law at finite angles
````

### TOOL RESULT  2026-12-31T09:37:28

````
Thu Dec 31 09:37:19 UTC 2026
[1]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[2]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[3]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[4]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[5]-  Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[6]+  Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
==> work/c_.03_2.log <==
/WORK/work/cand_lp.py:20: RuntimeWarning: divide by zero encountered in scalar divide
  def inv(a,b): return abs((0 if np.isinf(b) else 1/b)-(0 if np.isinf(a) else 1/a))
phi 0.03 n 40 R 0.000897 K0/R 2.4023 check bal 1.0
[(np.float64(-1.633123935319537e+16), 0.47, None), (np.float64(-66.6467), 1.2, None), (np.float64(-33.3233), 2.2, None), (np.float64(-20.1936), 2.7, None), (np.float64(-12.2371), 3.1, None), (np.float64(-7.4155), 3.4, None), (np.float64(-4.4937), 3.6, None), (np.float64(-2.7231), 3.7, None), (np.float64(-2.0), 3.8, None), (np.float64(-1.6502), 3.8, None), (np.float64(-1.0), 3.8, None), (np.float64(-0.606), 3.8, None), (np.float64(-0.5), 3.8, None), (np.float64(-0.3672), 3.7, None), (np.float64(-0.2225), 3.6, None), (np.float64(-0.1349), 3.4, None), (np.float64(-0.0817), 3.1, None), (np.float64(-0.0495), 2.7, None), (np.float64(-0.03), 2.2, None), (np.float64(-0.015), 1.2, None), (np.float64(0.0), 0.47, None), (np.float64(0.015), 0.15, None), (np.float64(0.03), 0.0, None), (np.float64(0.0495), 1.2e-11, None), (np.float64(0.0817), 0.0, np.float64(0.948)), (np.float64(0.1349), 0.0, np.float64(0.983)), (np.float64(0.2225), 0.0, np.float64(0.994)), (np.float64(0.3672), 0.0, np.float64(0.997)), (np.float64(0.5), 0.0, np.float64(0.998)), (np.float64(0.606), 0.0, np.float64(0.999)), (np.float64(1.0), 0.0, None), (np.float64(1.6502), 0.0, np.float64(0.999)), (np.float64(2.0), 0.0, np.float64(0.998)), (np.float64(2.7231), 
==> work/c_.1_2.log <==
/WORK/work/cand_lp.py:20: RuntimeWarning: divide by zero encountered in scalar divide
  def inv(a,b): return abs((0 if np.isinf(b) else 1/b)-(0 if np.isinf(a) else 1/a))
phi 0.1 n 28 R 0.009692 K0/R 1.8948 check bal 1.0
[(np.float64(-1.633123935319537e+16), 0.28, None), (np.float64(-19.9333), 0.97, None), (np.float64(-9.9666), 1.8, None), (np.float64(-5.6093), 2.3, None), (np.float64(-3.157), 2.6, None), (np.float64(-2.0), 2.7, None), (np.float64(-1.7768), 2.8, None), (np.float64(-1.0), 2.8, None), (np.float64(-0.5628), 2.8, None), (np.float64(-0.5), 2.7, None), (np.float64(-0.3168), 2.6, None), (np.float64(-0.1783), 2.3, None), (np.float64(-0.1003), 1.8, None), (np.float64(-0.0502), 0.97, None), (np.float64(0.0), 0.28, None), (np.float64(0.0502), 0.0, np.float64(0.024)), (np.float64(0.1003), 0.0, np.float64(0.729)), (np.float64(0.1783), 0.0, np.float64(0.909)), (np.float64(0.3168), 0.0, np.float64(0.967)), (np.float64(0.5), 0.0, np.float64(0.983)), (np.float64(0.5628), 0.0, np.float64(0.986)), (np.float64(1.0), 0.0, np.float64(0.987)), (np.float64(1.7768), 0.0, np.float64(0.986)), (np.float64(2.0), 0.0, np.float64(0.983)), (np.float64(3.157), 0.0, np.float64(0.967)), (np.float64(5.6093), 0.0, np.float64(0.909)), (np.float64(9.9666), 0.0, np.float64(0.729)), (np.float64(19.9333), 0.0, np.float64(0.024))]

==> work/c_.3_3.log <==
/WORK/work/cand_lp.py:20: RuntimeWarning: divide by zero encountered in scalar divide
  def inv(a,b): return abs((0 if np.isinf(b) else 1/b)-(0 if np.isinf(a) else 1/a))
phi 0.3 n 28 R 0.073786 K0/R 1.4859 check bal 1.0
[(np.float64(-1.633123935319537e+16), 0.059, None), (np.float64(-9.6982), 0.51, None), (np.fl
[... 4051 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:37:41

````
command:
cd /WORK; python3 - <<'E'
s=open('work/cand_lp.py').read()
a=s.index("k=O[len(O)//2]"); b=s.index("lb.append(gs*W);ub.append(gs*W)")
s=s[:a]+"gs=np.sign(sum(so[cel[k]]*sg[k] for k in O))\n                        "+s[b:]
s=s.replace("print(res,flush=True)","print(' '.join('%.3g:%s:%s'%(x[0],x[1],x[2]) for x in res),flush=True)").replace("float('%.2g'%(viol/R))","round(viol/R,4)")
s=s.replace("def inv(a,b): return","def inv(a,b):\n      with np.errstate(all='ignore'): return")
open('work/cand_lp.py','w').write(s)
E
export OMP_NUM_THREADS=1; for a in ".7853981633974483 3" ".7853981633974483 4" ".6 3" ".5 3" ".3 3" ".1 2" ".03 2"; do timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1 & done; wait; for f in work/c_*.log; do grep -v Warn $f | head -c 1300;echo; done

description:
Fix the forced-sign rule and rerun the candidate test
````

### TOOL RESULT  2026-12-31T09:37:51

````
[1]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[2]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[3]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[4]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[5]   Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[6]-  Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
[7]+  Done                    timeout 110 /TOOLS/python3 work/cand_lp.py $a > work/c_$(echo $a|tr ' ' _).log 2>&1
phi 0.03 n 40 R 0.000897 K0/R 2.4023 check bal 1.0
-1.63e+16:0.4653:None -66.6:0.5186:None -33.3:0.4536:None -20.2:0.3685:None -12.2:0.2592:None -7.42:0.1624:None -4.49:0.0899:None -2.72:0.0436:None -2:0.0238:None -1.65:0.0148:None -1:0.0013:None -0.606:0.0148:None -0.5:0.0238:None -0.367:0.0436:None -0.223:0.0899:None -0.135:0.1624:None -0.0817:0.2592:None -0.0495:0.3685:None -0.03:0.4536:None -0.015:0.5186:None 0:0.4653:None 0.015:0.1497:None 0.03:0.0:None 0.0495:0.0:None 0.0817:0.0:0.948 0.135:0.0:0.983 0.223:0.0:0.994 0.367:0.0:0.997 0.5:0.0:0.998 0.606:0.0:0.999 1:0.0:None 1.65:0.0:0.999 2:0.0:0.998 2.72:0.0:0.997 4.49:0.0:0.994 7.42:0.0:0.983 12.2:0.0:0.948 20.2:0.0:None 33.3:0.0:None 66.6:0.1497:None

phi 0.1 n 28 R 0.009692 K0/R 1.8948 check bal 1.0
-1.63e+16:0.2798:None -19.9:0.389:None -9.97:0.3586:None -5.61:0.2686:None -3.16:0.1475:None -2:0.0684:None -1.78:0.0514:None -1:0.0078:None -0.563:0.0514:None -0.5:0.0684:None -0.317:0.1475:None -0.178:0.2686:None -0.1:0.3586:None -0.0502:0.389:None 0:0.2798:None 0.0502:0.0:0.024 0.1:0.0:0.729 0.178:0.0:0.909 0.317:0.0:0.967 0.5:0.0:0.983 0.563:0.0:0.986 1:0.0:0.987 1.78:0.0:0.986 2:0.0:0.983 3.16:0.0:0.967 5.61:0.0:0.909 9.97:0.0:0.729 19.9:0.0:0.024

phi 0.3 n 28 R 0.073786 K0/R 1.4859 check bal 1.0
-1.63e+16:0.0589:None -9.7:0.1543:None -4.85:0.1942:None -3.23:0.176:None -3:0.1686:None -1.8:0.0866:None -1.5:0.0541:None -1:0.0262:None -0.667:0.0541:None -0.556:0.0866:None -0.333:0.1686:None -0.309:0.176:None -0.206:0.1942:None -0.103:0.1543:None 0:0.0589:None 0.103:0.0:0.39 0.206:0.0:0.664 0.309:0.0:0.783 0.333:0.0:0.808 0.556:0.0:0.885 0.667:0.0:0.894 1:0.0:0.851 1.5:0.0:0.894 1.8:0.0:0.885 3:0.0:0.808 3.23:0.0:0.783 4.85:0.0:0.664 9.7:0.0:0.39

phi 0.5 n 24 R 0.15615 K0/R 1.2569 check bal 1.0
-1.63e+16:0.0:0.32 -5.49:0.0376:None -3:0.0604:None -2.75:0.0593:None -1.83:0.0376:None -1.5:0.0292:None -1:0.0316:None -0.667:0.0292:None -0.546:0.0376:None -0.364:0.0593:None -0.333:0.0604:None -0.182:0.0376:None 0:0.0:0.32 0.182:0.0:0.564 0.333:0.0:0.647 0.364:0.0:0.657 0.546:0.0:0.715 0.667:0.0:0.713 1:0.0111:None 1.5:0.0:0.713 1.83:0.0:0.715 2.75:0.0:0.657 3:0.0:0.647 5.49:0.0:0.564

phi 0.6 n 24 R 0.188602 K0/R 1.1579 check bal 1.0
-1.63e+16:0.0:0.493 -4.39:0.0:0.163 -3:0.0044:None -2.19:0.013:None -1.5:0.0133:None -1.46:0.0142:None -1:0.0265:None -0.684:0.0142:None -0.667:0.0133:None -0.456:0.013:None -0.333:0.0044:None -0.228:0.0:0.163 0:0.0:0.493 0.228:0.0:0.589 0.333:0.0:0.593 0.456:0.0:0.611 0.667:0.0:0.482 0.684:0.0:0.458 1:0.0182:None 1.46:0.0:0.458 1.5:0.0:0.482 2.19:0.0:0.611 3:0.0:0.593 4.39:0.0:0.589

phi 0.7853981633974483 n 12 R 0.214602 K0/R 1.0 check bal 1.0
-1.63e+16:0.0:0.699 -3:0.0:0.526 -1.5:0.0:0.132 -1:0.0783:None -0.667:0.0:0.132 -0.333:0.0:0.526 0:0.0:0.699 0.333:0.0:0.526 0.667:0.0:0.132 1:0.0783:None 1.5:0.0:0.132 3:0.0:0.526

phi 0.7853981633974483 n 16 R 0.214602 K0/R 1.0 check bal 1.0
-1.63e+16:0.0:0.65 -4:0.0:0.592 -2:0.0:0.374 -1.33:0.0147:None -1:0.0762:None -0.75:0.0147:None -0.5:0.0:0.374 -0.25:0.0:0.592 0:0.0:0.65 0.25:0.0:0.592 0.5:0.0:0.374 0.75:0.0147:None 1:0.0762:None 1.33:0.0147:None 
[... 925 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:38:50

````
command:
cd /WORK; cat >> notes.md <<'E'
- 10:10 candidate tested (work/cand_lp.py): works for all b with layer (theta=pi/2) in the INNER arc, with margin. Fails (viol ~.3-.5R) when base layer in O_b, and small viol (.08R) at iso tau0=+-1. Next: make pair law depend on base position t3 (rotate theta so t3 -> infinity).
E
cat > work/rot_lp.py <<'E'
import numpy as np,sys,scipy.sparse as sp
from scipy.optimize import linprog
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
np.set_printoptions(linewidth=200,precision=4,suppress=True)
gx,gw=leggauss(5);gx=(gx+1)/2;gw=gw/2
def grid(phi,nq):
    s,c=np.sin(phi),np.cos(phi);L=s/c
    g=np.linspace(0,1,nq+1)[1:]; ly=1/(L*g); k=int(np.log(1/L)/.8); ex=np.exp(np.log(1/L)*np.arange(1,k+1)/(k+1))
    pos=np.r_[g,1/g,ly,1/ly,ex,1/ex]; pos=np.unique(np.round(np.log(pos),9)); pos=pos[np.r_[True,np.diff(pos)>.02]]; pos=pos[np.array([np.min(abs(pos+p))<1e-7 for p in pos])]
    t=np.arctan(np.exp(pos)); return np.r_[-np.pi/2,-t[::-1],0,t,np.pi/2]
def std(tx,ty,L):  # density wrt dtau dtau of standard const-flux pair law, scale L (1/L>=1)
    ax,ay=abs(tx),abs(ty);big=np.maximum(ax,ay);sm=np.minimum(ax,ay)
    same=(tx*ty>0)
    return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
def kap_rot(Lf):
    def f(t3,x,y,c,s):
        P=np.hypot(c*np.cos(t3),s*np.sin(t3));Q=np.hypot(c*np.sin(t3),s*np.cos(t3))
        a=np.tan(x-t3+np.pi/2);b=np.tan(y-t3+np.pi/2); L=Lf(P,Q,s,c)
        return std(a,b,L)*(1+a*a)*(1+b*b)
    return f
def build(phi,nq,kf):
    c,s=np.cos(phi),np.sin(phi); th=grid(phi,nq); n=len(th)-1; lo,hi=th[:-1],th[1:]
    P=lambda t:np.hypot(c*np.cos(t),s*np.sin(t));Q=lambda t:np.hypot(c*np.sin(t),s*np.cos(t))
    ef=lambda t:c*c*s*s*Q(t)/P(t)**3
    e=np.array([quad(ef,lo[i],hi[i],epsabs=1e-14,epsrel=1e-11)[0] for i in range(n)]);R=1-e.sum()/2
    N=(lo[:,None]+(hi-lo)[:,None]*gx)  # n x 5
    We=ef(N)*(hi-lo)[:,None]*gw; We*=(e/We.sum(1))[:,None]/2/(1-R)
    pr=np.array([(i,j) for i in range(n) for j in range(i,n)]);
    W=np.zeros((n,len(pr)))
    wi=(hi-lo)[:,None]*gw
    X=N[pr[:,0]][:,:,None];Y=N[pr[:,1]][:,None,:]; ww=wi[pr[:,0]][:,:,None]*wi[pr[:,1]][:,None,:]*np.where(pr[:,0]==pr[:,1],.5,1)[:,None,None]
    for z in range(n):
        for q in range(5):
            W[z]+=We[z,q]*(kf(N[z,q],X,Y,c,s)*ww).sum((1,2))
    return c,s,th,e,R,pr,W*R
def feas(phi,nq,kf,m2=None,name=''):
    c,s,th,e,R,pr,W=build(phi,nq,kf); n=len(e); K0=W.sum()
    base=np.array([e[i]/(1-R) for i in range(n)]); cap=base-2*W.sum(1)   # single-jump capacity in -dF units (base total = base)
    P=lambda t:np.hypot(c*np.cos(t),s*np.sin(t));Q=lambda t:np.hypot(c*np.sin(t),s*np.cos(t))
    a=np.stack([c*np.cos(th),s*np.sin(th)])/P(th); mth=(th[:-1]+th[1:])/2; out=[]
    z,p=np.nonzero(W>1e-13*R); w=W[z,p]; i,j=pr[p].T
    ok=(i!=j); 
    # order of three cells; ties: z with i or j -> split evenly
    Z=[];I=[];J=[];WW=[];ZZ=[]
    for dz in (-.25,.25):
        Z.append(z);I.append(i);J.append(j);WW.append(np.where((z==i)|(z==j),.5*w,(.5+0*w)*w));ZZ.append(z+dz)
    z=np.concatenate(Z);i=np.concatenate(I);j=np.concatenate(J);w=np.concatenate(WW);zz=np.concatenate(ZZ)
    # merge duplicates not needed; i==j: pair in the same cell cancels -> acts as single
    sz=np.where((zz>i)&(zz<j),-1.,1.); si=np.where(zz<i,-1.,1.); sj=np.where(zz>j,-1.,1.) # signs alternate in cell order (absolute); 
    si=np.where(i==j,0,si); sj=np.where(i==j,0,sj); sz=np.where(i==j,1.,sz)
    # for zz<i: order z,i,j: +,-,+ ; i<z<j: i+,z-,j+ ; zz>j: i+,j-,z+ 
    m=len(z)
    ths=[t for t in th[:-1] if np.min(abs(np.mod(th-t-np.pi/2+.1,np.pi)-.1))<1e-7]
    for t0 in ths:
        if t0>1e-9 and np.tan(t0)>1+1e-6 or (t0<-1e-9 and np.tan(t0)<-1-1e-6): continue
        u=np.array([np.cos(t0),np.sin(t0)]);v=np.array([-u[1],u[0]]);b=P(t0)*u+Q(t0)*v
        f=(a*np.array([[c],[s]])*b[:,None]).sum(0);H=-np.diff(f); inO=(mth-t0)%np.pi>np.pi/2; so=np.sign(H)
        no=inO[z].astype(int)+np.where(i==j,0,inO[i].astype(int)+inO[j].astype(int)); tot=(inO[z]*so[z]*sz+inO[i]*so[i]*si+inO[j]*so[j]*sj)
        fo=no%2==1; gs=np.where(fo,np.sign(tot),0)
        A=sp.csr_matrix((2*np.r_[sz,si,sj],(np.r_[z,i,j],np.tile(np.arange(m),3))),shape=(n,m))
        lb=np.where(fo,gs*w,-w);ub=np.where(fo,gs*w,w)
        sl=np.where(inO,0,np.maximum(e-abs(H),0))
        A2=sp.hstack([A,sp.eye(n),sp.eye(n),-sp.eye(n)]).tocsr()
        c2=np.r_[np.zeros(m+n),np.ones(2*n)]
        bd=np.r_[np.c_[lb,ub],np.c_[np.where(inO,so*cap,-cap),np.where(inO,so*cap,cap)],np.tile([0,np.inf],(2*n,1))]
        r=linprog(c2,A_eq=A2,b_eq=H,bounds=bd,method='highs'); viol=r.fun/R
        out.append('%.3g:%.4f'%(np.tan(t0),viol) if abs(t0)<1.57 else 'inf:%.4f'%viol)
    print(name,'phi %.3f'%phi,'n',n,'R %.5f K0/R %.3f capmin %.3g'%(R,K0/R,(cap/e).min()),' '.join(out),flush=True)
laws={'s/c':lambda P,Q,s,c:s/c,'P/Q':lambda P,Q,s,c:np.minimum(1,P/Q),'P':lambda P,Q,s,c:P,'2P':lambda P,Q,s,c:np.minimum(1,2*P),'P/2Q':lambda P,Q,s,c:np.minimum(1,P/Q/2)}
if __name__=='__main__':
    feas(float(sys.argv[1]),int(sys.argv[2]),kap_rot(laws[sys.argv[3]]),name=sys.argv[3])
E
export OMP_NUM_THREADS=1; for a in ".785398 3 s/c" ".5 3 s/c" ".5 3 P/Q" ".5 3 P" ".2 3 P/Q" ".05 2 P/Q" ".05 2 s/c" ".05 2 2P" ".05 2 P/2Q"; do timeout 110 /TOOLS/python3 work/rot_lp.py $a & done; wait

description:
Test pair laws that follow the base jump
````

### TOOL RESULT  2026-12-31T09:38:51

````
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
s/c phi 0.785 n 2 R 0.21460 K0/R 0.932 capmin 1.02 0:0.0241
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
/WORK/work/rot_lp.py:15: RuntimeWarning: divide by zero encountered in divide
  return np.where(same,np.where((big>1)&(sm<1/L),.25/big**2,0),np.where(big<1,.25,0)+np.where(sm>1/L,.25/(L*L*(tx*ty)**2+1e-300),0))
[1]   Done                    timeout 110 /TOOLS/python3 work/rot_lp.py $a
s/c phi 0.500 n 24 R 0.15615 K0/R 1.302 capmin 0.944 -1:0.0063 -0.667:0.0024 -0.546:0.0011 -0.364:0.0113 -0.333:0.0069 -0.182:0.0050 0:0.0058 0.182:0.0067 0.333:0.0078 0.364:0.0075 0.546:0.0083 0.667:0.0074 1:0.0044
P/Q phi 0.500 n 24 R 0.15615 K0/R 1.181 capmin 0.946 -1:0.0042 -0.667:0.0025 -0.546:0.0026 -0.364:0.0163 -0.333:0.0124 -0.182:0.0076 0:0.0052 0.182:0.0093 0.333:0.0087 0.364:0.0083 0.546:0.0069 0.667:0.0061 1:0.0030
P phi 0.500 n 24 R 0.15615 K0/R 1.274 capmin 0.933 -1:0.0033 -0.667:0.0021 -0.546:0.0043 -0.364:0.0189 -0.333:0.0139 -0.182:0.0045 0:0.0059 0.182:0.0101 0.333:0.0105 0.364:0.0105 0.546:0.0063 0.667:0.0060 1:0.0033
[2]   Done                    timeout 110 /TOOLS/python3 work/rot_lp.py $a
[3]   Done                    timeout 110 /TOOLS/python3 work/rot_lp.py $a
[4]   Done                    timeout 110 /TOOLS/python3 work/rot_lp.py $a
s/c phi 0.050 n 28 R 0.00248 K0/R 2.496 capmin 0.996 -1:0.0227 -0.5:0.0632 -0.473:0.0666 -0.224:0.1476 -0.106:0.2896 -0.05:0.4405 -0.025:0.5097 0:0.4513 0.025:0.1417 0.05:0.0263 0.106:0.0200 0.224:0.0138 0.473:0.0058 0.5:0.0055 1:0.0020
P/2Q phi 0.050 n 28 R 0.00248 K0/R 2.691 capmin 0.995 -1:0.0421 -0.5:0.0869 -0.473:0.0929 -0.224:0.1809 -0.106:0.3084 -0.05:0.4320 -0.025:0.4399 0:0.4357 0.025:0.1808 0.05:0.0322 0.106:0.0229 0.224:0.0115 0.473:0.0055 0.5:0.0053 1:0.0020
P/Q phi 0.050 n 28 R 0.00248 K0/R 2.346 capmin 0.996 -1:0.0233 -0.5:0.0572 -0.473:0.0618 -0.224:0.1474 -0.106:0.2864 -0.05:0.4158 -0.025:0.4521 0:0.4321 0.025:0.1591 0.05:0.0177 0.106:0.0154 0.224:0.0080 0.473:0.0051 0.5:0.0048 1:0.0019
2P phi 0.050 n 28 R 0.00248 K0/R 2.001 capmin 0.997 -1:0.0084 -0.5:0.0334 -0.473:0.0374 -0.224:0.1213 -0.106:0.2731 -0.05:0.4168 -0.025:0.4646 0:0.4167 0.025:0.140
[... 739 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:39:46

````
command:
date -u; cd /WORK; cat >> notes.md <<'E'
- 10:20 OBSTACLE for hop-only laws in the layer (s->0): take z in layer. b with l=-inf forces e1+2(rho_ext-rho_mid)=e+eps/2, edge b with l=z forces e1+2(rho_ext-rho_mid)<=e, difference must come from triples with a FAR member (bulk, theta~0). So long jumps layer<->bulk of total mass O(R) are necessary.
E
cat > work/cat_lp.py <<'E'
import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
sys.path.insert(0,'work'); from rot_lp import grid
from scipy.integrate import quad
def run(phi,nq,obj):
    c,s=np.cos(phi),np.sin(phi);th=grid(phi,nq);n=len(th)-1
    P=lambda t:np.hypot(c*np.cos(t),s*np.sin(t));Q=lambda t:np.hypot(c*np.sin(t),s*np.cos(t))
    e=np.array([quad(lambda t:c*c*s*s*Q(t)/P(t)**3,th[i],th[i+1],epsabs=1e-15,epsrel=1e-11)[0] for i in range(n)]);R=1-e.sum()/2
    a=np.stack([c*np.cos(th),s*np.sin(th)])/P(th);mth=(th[:-1]+th[1:])/2
    T=np.array(list(itertools.combinations(range(n),3)));nT=len(T);sg=np.array([1,-1,1.])
    idt={tuple(t):k for k,t in enumerate(T)}; mir=np.array([idt[tuple(sorted(n-1-t))] for t in T]); rep=np.minimum(mir,np.arange(nT)); cls,inv=np.unique(rep,return_inverse=True);nc=len(cls)
    ths=[t for t in th[:-1] if np.min(abs(np.mod(th-t-np.pi/2+.1,np.pi)-.1))<1e-7]; ths=[t for t in ths if abs(np.tan(t))<=1+1e-6 ]
    A0=sp.csr_matrix((np.tile(sg*2,nT),(T.ravel(),np.repeat(np.arange(nT),3))),shape=(n,nT))
    # scale by R. vars nu_c, e1(n)=e+R*m , per b: xi(nT), r(n)
    nb=len(ths);N=nc+n+nb*(nT+n)+1
    Aeq=[];beq=[];Aub=[];bub=[];Z=lambda p,q:sp.csr_matrix((p,q));lbs=[np.zeros(nc),-e/R];ubs=[np.full(nc,np.inf),np.full(n,np.inf)]
    C=sp.csr_matrix((np.ones(nT),(np.arange(nT),inv)),shape=(nT,nc))
    for k,t0 in enumerate(ths):
        u=np.array([np.cos(t0),np.sin(t0)]);v=np.array([-u[1],u[0]]);b=P(t0)*u+Q(t0)*v
        f=(a*np.array([[c],[s]])*b[:,None]).sum(0);H=-np.diff(f);inO=(mth-t0)%np.pi>np.pi/2;so=np.sign(H)
        pre=k*(nT+n);post=(nb-1-k)*(nT+n)+1
        # M/R + r = H/R ; on O r=so*(e/R+m) -> r - so*m = so*e/R ; r measured minus so*e/R
        D=sp.diags(np.where(inO,1.,0))
        Aeq.append(sp.hstack([Z(n,nc+n+pre),A0,sp.eye(n),Z(n,post)]));beq.append((H-so*e)/R)   # r' = r - so e/R
        Aeq.append(sp.hstack([Z(n,nc),sp.diags(np.where(inO,-so,0.)),Z(n,pre+nT),D,Z(n,post)]));beq.append(np.zeros(n))
        I=sp.eye(nT)
        for q in (1,-1):
            Aub.append(sp.hstack([-C,Z(nT,n+pre),q*I,Z(nT,n+post)]));bub.append(np.zeros(nT))
        # inner: |r'+so e| <= e+m : so r' <= m , so r' >= -2e-m  (units R)
        J=sp.diags(so); sl=np.where(inO,0,(e-abs(H))/R)
        Aub.append(sp.hstack([Z(n,nc),-sp.eye(n),Z(n,pre+nT),J,Z(n,post-1),Z(n,1)]).tocsr()[~inO]);bub.append(np.zeros((~inO).sum()))
        Aub.append(sp.hstack([Z(n,nc),-sp.eye(n),Z(n,pre+nT),-J,Z(n,post)]).tocsr()[~inO]);bub.append((2*e/R)[~inO])
    mult=np.bincount(inv,minlength=nc)*1.
    Aeq.append(sp.csr_matrix(np.r_[mult,.5*np.ones(n),np.zeros(nb*(nT+n)+1)][None]));beq.append([1.0])
    A=sp.vstack(Aeq).tocsr();B=sp.vstack(Aub).tocsr();bd=np.c_[np.full(N,-np.inf),np.full(N,np.inf)];bd[:nc,0]=0;bd[nc:nc+n,0]=-e/R
    cst=np.zeros(N)
    cst[:nc]=mult if obj=='min' else 1e-3*mult
    t=time.time();r=linprog(cst,A_ub=B,b_ub=np.concatenate(bub),A_eq=A,b_eq=np.concatenate(beq),bounds=bd,method='highs-ipm')
    if r.status: print(r.message);return
    nu=(C@r.x[:nc]); tau=np.tan(mth);y=c/s/tau
    def cat(i): 
        return ('B' if abs(tau[i])<1 else 'L' if abs(y[i])<1 else 'T')+('+' if tau[i]>0 else '-')
    d={}
    for k in range(nT):
        if nu[k]>1e-7: 
            key=' '.join(sorted(cat(i) for i in T[k])); d[key]=d.get(key,0)+nu[k]
    print('phi',phi,'n',n,'R',R,'nu/R',nu.sum(),'time',round(time.time()-t,1)); print(sorted(((k,round(v,4)) for k,v in d.items()),key=lambda x:-x[1])[:24])
    print('m/eps*... m (R units)/ (e/ (1-R)) ',np.round(r.x[nc:nc+n]/e,3)); print('m',np.round(r.x[nc:nc+n],3)); print('tau',np.round(tau,3)); print('y',np.round(y,2))
run(float(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
E
export OMP_NUM_THREADS=1; timeout 115 /TOOLS/python3 work/cat_lp.py .02 2 min > work/cat1.log 2>&1 & 
cd /WORK; OMP_NUM_THREADS=1 timeout 115 /TOOLS/python3 work/cat_lp.py .02 1 min; wait; cat work/cat1.log

description:
Categorise linear-program triples at small angle
````

### TOOL RESULT  2026-12-31T09:41:41

````
Thu Dec 31 09:39:46 UTC 2026
phi 0.02 n 24 R 0.0003992497706509779 nu/R 0.6025607239854993 time 43.4
[('B- T+ T-', np.float64(0.1335)), ('B+ T+ T-', np.float64(0.1335)), ('B+ T- T-', np.float64(0.0768)), ('B- T+ T+', np.float64(0.0768)), ('B+ L- T+', np.float64(0.0158)), ('B- L+ T-', np.float64(0.0158)), ('T+ T- T-', np.float64(0.0156)), ('T+ T+ T-', np.float64(0.0156)), ('B+ B- L-', np.float64(0.0091)), ('B+ B- L+', np.float64(0.0091)), ('B- L- T-', np.float64(0.0083)), ('B+ L+ T+', np.float64(0.0083)), ('B- T- T-', np.float64(0.007)), ('B+ T+ T+', np.float64(0.007)), ('L- T- T-', np.float64(0.0055)), ('B- B- T-', np.float64(0.0055)), ('B+ B+ T+', np.float64(0.0055)), ('L+ T+ T+', np.float64(0.0055)), ('B- L- T+', np.float64(0.0054)), ('B+ L+ T-', np.float64(0.0054)), ('B+ B+ T-', np.float64(0.0044)), ('B- B- T+', np.float64(0.0044)), ('B+ L- T-', np.float64(0.003)), ('B- L+ T+', np.float64(0.003))]
m/eps*... m (R units)/ (e/ (1-R))  [    0.422     0.729     1.726     5.897    28.535    66.143    88.098  -686.461  2512.304  9936.72  18930.816 23502.373 23502.373 18930.816  9936.72   2512.304  -686.461  -370.437  -137.658
   -16.733    -5.672    -0.922     0.182     0.378]
m [ 0.299  0.147  0.12   0.098  0.102  0.05   0.014 -0.023  0.018  0.015  0.007  0.004  0.004  0.007  0.015  0.018 -0.023 -0.059 -0.104 -0.06  -0.094 -0.064  0.037  0.267]
tau [-99.997 -31.381 -14.359  -6.583  -3.043  -1.439  -0.695  -0.329  -0.152  -0.07   -0.032  -0.01    0.01    0.032   0.07    0.152   0.329   0.695   1.439   3.043   6.583  14.359  31.381  99.997]
y [   -0.5     -1.59    -3.48    -7.59   -16.43   -34.73   -71.96  -152.11  -329.09  -717.84 -1568.84 -4999.17  4999.17  1568.84   717.84   329.09   152.11    71.96    34.73    16.43     7.59     3.48
     1.59     0.5 ]
[1]+  Exit 124                timeout 115 /TOOLS/python3 work/cat_lp.py .02 2 min > work/cat1.log 2>&1
````

### TOOL CALL Bash  2026-12-31T09:46:04

````
command:
cd /WORK; cat >> notes.md <<'E'
- 10:45 Swap Alice/Bob symmetry shows: layer pairs (y1,y2) need a far third member on the OPPOSITE side. New candidate: T=(pair,q), pair types: P0 box tau in(-1,0)x(0,1); Pinf box |y|<1; P+ 0<t1<t2 (dens 1/(4 t2^2), t2>1,t1<1/Lam); P- mirror. Third q: far from the pair (P0: near inf; Pinf: near 0; P+: negative side; P-: positive side), laws lam_type(q) to be found (work/type_lp.py).
E
cat > work/type_lp.py <<'E'
import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
sys.path.insert(0,'work'); from rot_lp import grid
from scipy.integrate import quad
np.set_printoptions(linewidth=230,precision=3,suppress=True)
def run(phi,nq,obj='min'):
    c,s=np.cos(phi),np.sin(phi);L=s/c;th=grid(phi,nq);n=len(th)-1
    P=lambda t:np.hypot(c*np.cos(t),s*np.sin(t));Q=lambda t:np.hypot(c*np.sin(t),s*np.cos(t))
    e=np.array([quad(lambda t:c*c*s*s*Q(t)/P(t)**3,th[i],th[i+1],epsabs=1e-15,epsrel=1e-11)[0] for i in range(n)]);R=1-e.sum()/2
    a=np.stack([c*np.cos(th),s*np.sin(th)])/P(th);mth=(th[:-1]+th[1:])/2;tm=np.tan(mth)
    lo,hi=th[:-1],th[1:];dt=np.abs(np.tan(np.clip(hi,-1.570796326794,1.570796326794))-np.tan(np.clip(lo,-1.570796326794,1.570796326794)))
    dy=np.abs(np.tan(np.pi/2-np.where(lo<0,lo+np.pi,lo))-np.tan(np.pi/2-np.where(hi<=1e-12,hi+np.pi,hi)))/1. # d(1/tau)
    typ=[];pairs=[];w=[]
    for i in range(n):
        for j in range(i,n):
            x,y=tm[i],tm[j];v=0;half=.5 if i==j else 1
            if x*y>0:
                big,sm=(j,i) if abs(y)>=abs(x) else (i,j)
                if abs(tm[big])>1 and abs(tm[sm])<1/L: v=.25*dt[sm]*dy[big]*half; k=2 if x>0 else 3
            elif abs(x)<1 and abs(y)<1: v=.25*dt[i]*dt[j];k=0
            elif abs(x)>1/L and abs(y)>1/L: v=.25*dy[i]*dy[j]/L**2;k=1
            if v and i!=j: typ.append(k);pairs.append((i,j));w.append(v)
    typ=np.array(typ);pairs=np.array(pairs);w=np.array(w);m=len(w)
    ths=[t for t in th[:-1] if np.min(abs(np.mod(th-t-np.pi/2+.1,np.pi)-.1))<1e-7]; ths=[t for t in ths if abs(np.tan(t))<=1+1e-6];nb=len(ths)
    # columns (q,pair) q not in pair cells
    q=np.repeat(np.arange(n),m);p=np.tile(np.arange(m),n);ok=(q!=pairs[p,0])&(q!=pairs[p,1]);q=q[ok];p=p[ok];M=len(q)
    i,j=pairs[p].T;tp=typ[p]
    sq=np.where((q>i)&(q<j),-1.,1.);si=np.where(q<i,-1.,1.);sj=np.where(q>j,-1.,1.)
    # vars: lam (4*n), m(n), per b xi(M), r'(n)
    lamcol=tp*n+q; N=4*n+n+nb*(M+n);Z=lambda x,y:sp.csr_matrix((x,y))
    A0=sp.csr_matrix((2*np.r_[sq,si,sj],(np.r_[q,i,j],np.tile(np.arange(M),3))),shape=(n,M)); C=sp.csr_matrix((w[p],(np.arange(M),lamcol)),shape=(M,5*n))
    Aeq=[];beq=[];Aub=[];bub=[]
    for k,t0 in enumerate(ths):
        u=np.array([np.cos(t0),np.sin(t0)]);v=np.array([-u[1],u[0]]);b=P(t0)*u+Q(t0)*v
        f=(a*np.array([[c],[s]])*b[:,None]).sum(0);H=-np.diff(f);inO=(mth-t0)%np.pi>np.pi/2;so=np.sign(H);pre=k*(M+n);post=(nb-1-k)*(M+n)
        D=sp.diags(np.where(inO,1.,0))
        Aeq.append(sp.hstack([Z(n,5*n+pre),A0,sp.eye(n),Z(n,post)]));beq.append((H-so*e)/R)
        Aeq.append(sp.hstack([Z(n,4*n),sp.diags(np.where(inO,-so,0.)),Z(n,pre+M),D,Z(n,post)]));beq.append(np.zeros(n))
        for g in (1,-1): Aub.append(sp.hstack([-C,Z(M,pre),g*sp.eye(M),Z(M,n+post)]));bub.append(np.zeros(M))
        J=sp.diags(so)
        Aub.append(sp.hstack([Z(n,4*n),-sp.eye(n),Z(n,pre+M),J,Z(n,post)]).tocsr()[~inO]);bub.append(np.zeros((~inO).sum()))
        Aub.append(sp.hstack([Z(n,4*n),-sp.eye(n),Z(n,pre+M),-J,Z(n,post)]).tocsr()[~inO]);bub.append((2*e/R)[~inO])
    mass=np.array([w[typ==k].sum() for k in range(4)])
    tot=np.array([C[:,r].sum() for r in range(4*n)])
    Aeq.append(sp.csr_matrix(np.r_[np.asarray(C.sum(0)).ravel()[:4*n],.5*np.ones(n),np.zeros(nb*(M+n))][None]));beq.append([1.])
    # mirror symmetry of lam and m; lam total free scale
    rows=[]
    for r in range(n):
        for k,kk in ((0,0),(1,1),(2,3)):
            x=np.zeros(5*n);x[k*n+r]+=1;x[kk*n+n-1-r]-=1
            if np.any(x): rows.append(x)
        x=np.zeros(5*n);x[4*n+r]+=1;x[5*n-1-r]-=1;rows.append(x) if np.any(x) else None
    Aeq.append(sp.hstack([sp.csr_matrix(np.array(rows)),Z(len(rows),N-5*n)]));beq.append(np.zeros(len(rows)))
    # slack elastic on outer eq
    E=sum(x.shape[0] for x in Aeq);A=sp.vstack(Aeq).tocsr();B=sp.vstack(Aub).tocsr();be=np.concatenate(beq)
    sel=np.arange(2*n*nb); S=sp.csr_matrix((np.ones(len(sel)),(sel,np.arange(len(sel)))),shape=(E,len(sel)))
    A=sp.hstack([A,S,-S]).tocsr();B=sp.hstack([B,Z(B.shape[0],2*len(sel))]).tocsr()
    bd=np.full((A.shape[1],2),np.inf);bd[:,0]=-np.inf;bd[:4*n,0]=0;bd[4*n:5*n,0]=-e/R;bd[N:,0]=0
    cost=np.zeros(A.shape[1]);cost[N:]=1;cost[:4*n]=1e-6
    t=time.time();r=linprog(cost,A_ub=B,b_ub=np.concatenate(bub),A_eq=A,b_eq=be,bounds=bd,method='highs-ipm',options=dict(time_limit=85))
    print('phi',phi,'n',n,'nb',nb,'M',M,'R',round(R,6),'viol/R',None if r.x is None else round(r.x[N:].sum(),5),'time',round(time.time()-t,1),r.message[:40] if r.status else '')
    if r.x is None: return
    print('tau',tm);
    for k,nm in enumerate(('P0','Pinf','P+')): print(nm,'mass',round(mass[k],3),'lamtot',round(r.x[k*n:k*n+n].sum(),3),r.x[k*n:k*n+n])
    print('m',r.x[4*n:5*n])
run(float(sys.argv[1]),int(sys.argv[2]))
E
export OMP_NUM_THREADS=1; for a in ".785398163 3" ".785398163 4" ".5 2" ".3 1" ".1 1" ".05 1"; do timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1 & done; wait; cat work/ty_*.log | cut -c1-420; date -u

description:
Test the typed pair-plus-far-third candidate
````

### TOOL RESULT  2026-12-31T09:46:31

````
[1]   Done                    timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1
[2]   Done                    timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1
[4]   Done                    timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1
[3]   Done                    timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1
[5]-  Done                    timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1
[6]+  Done                    timeout 118 /TOOLS/python3 work/type_lp.py $a > work/ty_$(echo $a|tr ' ' _).log 2>&1
phi 0.05 n 20 nb 11 M 1728 R 0.002476 viol/R 0.11498 time 26.8 
tau [-39.992 -12.843  -6.09   -2.911  -1.42   -0.704  -0.344  -0.164  -0.078  -0.025   0.025   0.078   0.164   0.344   0.704   1.42    2.911   6.09   12.843  39.992]
P0 mass 0.25 lamtot 0.869 [ 0.355  0.08  -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.     0.08   0.355]
Pinf mass 0.25 lamtot 0.04 [-0.    -0.    -0.    -0.    -0.    -0.    -0.     0.004  0.007  0.009  0.009  0.007  0.004 -0.    -0.    -0.    -0.    -0.    -0.     0.   ]
P+ mass 0.777 lamtot 1.232 [ 0.226  0.202  0.223  0.058  0.014 -0.    -0.    -0.    -0.    -0.     0.    -0.     0.002 -0.    -0.    -0.    -0.    -0.     0.153  0.353]
m [-0.225 -0.254 -0.241 -0.047 -0.004 -0.088 -0.038 -0.004  0.006  0.008  0.008  0.006 -0.004 -0.038 -0.088 -0.004 -0.047 -0.241 -0.254 -0.225]
phi 0.1 n 16 nb 9 M 854 R 0.009692 viol/R 0.04885 time 4.6 
tau [-19.983  -6.345  -2.979  -1.43   -0.699  -0.336  -0.158  -0.05    0.05    0.158   0.336   0.699   1.43    2.979   6.345  19.983]
P0 mass 0.25 lamtot 0.757 [ 0.338  0.04  -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.     0.04   0.338]
Pinf mass 0.25 lamtot 0.068 [-0.    -0.    -0.    -0.    -0.    -0.     0.018  0.016  0.016  0.018 -0.    -0.    -0.    -0.    -0.     0.   ]
P+ mass 0.651 lamtot 1.207 [ 0.322  0.247  0.27   0.035 -0.    -0.    -0.    -0.     0.005 -0.    -0.    -0.    -0.    -0.    -0.     0.329]
m [-0.072 -0.169 -0.255 -0.014 -0.111 -0.034  0.015  0.025  0.025  0.015 -0.034 -0.111 -0.014 -0.255 -0.169 -0.072]
phi 0.3 n 12 nb 7 M 340 R 0.073786 viol/R 0.0 time 0.6 
tau [-6.617 -2.34  -1.325 -0.755 -0.427 -0.151  0.151  0.427  0.755  1.325  2.34   6.617]
P0 mass 0.25 lamtot 0.596 [ 0.298 -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.     0.298]
Pinf mass 0.25 lamtot 0.085 [-0.    -0.    -0.    -0.    -0.     0.043  0.043 -0.    -0.    -0.    -0.     0.   ]
P+ mass 0.472 lamtot 0.39 [ 0.048  0.189  0.131 -0.     0.022 -0.    -0.    -0.    -0.    -0.    -0.    -0.   ]
m [ 0.304 -0.098 -0.029  0.077  0.087  0.121  0.121  0.087  0.077 -0.029 -0.098  0.304]
phi 0.5 n 16 nb 9 M 882 R 0.15615 viol/R 0.0 time 3.9 
tau [-7.456 -2.616 -1.912 -1.336 -0.749 -0.523 -0.382 -0.134  0.134  0.382  0.523  0.749  1.336  1.912  2.616  7.456]
P0 mass 0.25 lamtot 0.253 [ 0.126 -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.     0.126]
Pinf mass 0.25 lamtot 0.227 [-0.    -0.    -0.    -0.    -0.    -0.     0.035  0.079  0.079  0.035 -0.    -0.    -0.    -0.    -0.    -0.   ]
P+ mass 0.363 lamtot 0.327 [-0.    -0.     0.015  0.229  0.071  0.006  0.007 -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.    -0.   ]
m [0.184 0.132 0.02  0.004 0.085 0.015 0.084 0.118 0.118 0.084 0.015 0.085 0.004 0.02  0.132 0.184]
phi 0.785398163 n 12 nb 7 M 360 R 0.214602 viol/R 0.0 time 0.5 
tau [-6.162 -2.045 -1.22  -0.82  -0.489 -0.162  0.162  0.489  0.82   1.22   2.045  6.162]
P0 mass 0.25 lamtot 0.32 [ 0.16 -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.   -0.    0.16]
Pinf mass 0.25 lamtot 0.32 [-0.   -0.   -0.   -0.   -0.    0.16  0.16 -0.   -0.   -0.   -0.   -0.  ]
P+ mass 0.25 la
[... 905 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:53:38

````
command:
date -u; cd /WORK; cat >> notes.md <<'E'
## 11:0x KEY IDEA 2 ("acute law, no free response")
Take only ACUTE triples (all gaps <90deg in theta). Then every quarter arc O_b holds 1 or 2 members. 1 in O: forced +. 2 in O: free, CHOOSE g=0. With m=0 (single density e1=e, total triple mass R) the outer equation is
   nu-density{z in T, other two not in O_b} = W_b(z)/2  for all z in O_b.   (COV)
No inequality except nu>=0 and the inner bound. All of |g|<=1 is slack for corrections (product flows between far pairs).
Isotropic: a_i=90-gap_i, sum 90, marginal cdf G: G(x)+G(90-x)-1=c(x) solvable with lots of room. Necessary for small s: 3R >= (1/2) int max_b W, so expected to hold for s/c >= ~.05 only.
- s->0 limit facts: layer coordinate zeta=tan(pi/4+eta/2) (eta=angle of a from e2 dir), V=(zeta-Z)(1+zeta Z)/(1+zeta^2)^2, pair kernel dz1dz2/(2 z2^2), third far+/far- half each, flow h in [0,1], solved by k=1-h=[(1+xZ)^2-(x-Z)^2]/(1+x^2)^2 for Z>=1, and (1+3xy)/(1+xy)^3 for Z=0. Tube is inherently tight at the edges.
E
cat > work/acute_lp.py <<'E'
import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
from scipy.integrate import quad
np.set_printoptions(linewidth=220,precision=3,suppress=True)
def geom(phi,N,gridpow=None):
    c,s=np.cos(phi),np.sin(phi)
    # N cells per quarter; grid from natural coordinate mix, symmetric about 45deg
    x=np.linspace(0,np.pi/2,40001);P=np.hypot(c*np.cos(x),s*np.sin(x));Q=P[::-1]
    dens=1/P+1/Q; w=np.concatenate([[0],np.cumsum((dens[1:]+dens[:-1])/2)]);w/=w[-1]
    q=np.interp(np.arange(N)/N,w,x); th=np.r_[q,q+np.pi/2,q+np.pi,q+1.5*np.pi]
    return c,s,th
def data(phi,N):
    c,s,th=geom(phi,N);n=2*N
    P=lambda t:np.hypot(c*np.cos(t),s*np.sin(t));Q=lambda t:np.hypot(c*np.sin(t),s*np.cos(t))
    e=np.array([quad(lambda t:c*c*s*s*Q(t)/P(t)**3,th[i],th[i+1],epsabs=1e-15,epsrel=1e-11)[0] for i in range(n)]);R=1-e.sum()/2
    a=np.stack([c*np.cos(th),s*np.sin(th)])/P(th)
    # O_k = cells k..k+N-1 (theta0=th[k] left end). b with inner arc ending at theta0: b=b(theta0-90)
    WW=np.zeros((n,N)); IN=np.zeros((n,N))
    for k in range(n):
        t0=th[k]-np.pi/2;u=np.array([np.cos(t0),np.sin(t0)]);v=np.array([-u[1],u[0]]);b=P(t0)*u+Q(t0)*v
        f=(a*np.array([[c],[s]])*b[:,None]).sum(0); H=f[k:k+2*N]-f[k+1:k+2*N+1]
        sg=np.sign(H[N//2]);WW[k]=sg*H[:N]-e[np.arange(k,k+N)%n]; IN[k]=sg*H[N:]
    return c,s,th,e,R,WW,IN
def run(phi,N,mode='slack'):
    c,s,th,e,R,WW,IN=data(phi,N);n=2*N
    # acute triples: cells i<j<k with gaps <N (allow =N? cells i and i+N: treat as excluded)
    T=[(i,j,k) for i in range(n) for j in range(i+1,min(i+N,n)) for k in range(max(j+1,i+n-N+1),min(j+N,n))]
    T=np.array(T);nT=len(T)
    rows=[];cols=[]
    for r in range(3):
        z=T[:,r];p=T[:,(r+1)%3];q=T[:,(r+2)%3]
        dp=(p-z)%n;dq=(z-q)%n  # next at distance dp, prev at dq ; O=[k,k+N): z-k=x in 0..N-1, need p>=k+N -> dp>=N-x ; q<k -> dq>x
        for x in range(N):
            ok=np.nonzero((dp>=N-x)&(dq>x))[0]; k0=(z[ok]-x)%n
            rows.append(k0*N+x);cols.append(ok)
    rows=np.concatenate(rows);cols=np.concatenate(cols);A=sp.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n*N,nT))
    b=WW.ravel()/2/R
    # reference measure: product of cell weights (dens) to define slack
    dw=np.diff(th[:n+1]); 
    t=time.time()
    ref=np.ones(nT)/nT
    A1=sp.hstack([A,sp.csr_matrix(A@ref).T]);r=linprog(np.r_[np.zeros(nT),-1],A_eq=A1.tocsr(),b_eq=b,bounds=[(0,None)]*nT+[(-5,None)],method='highs')
    if r.status:
        # elastic
        E=sp.eye(n*N);r=linprog(np.r_[np.zeros(nT),np.ones(2*n*N)],A_eq=sp.hstack([A,E,-E]).tocsr(),b_eq=b,method='highs');print('phi',phi,'N',N,'R',round(R,6),'INFEASIBLE viol',round(r.fun/(2*N),5),'3R/halfmax',round(3*R/(sum(max(WW[(i-x)%n,x] for x in range(N)) for i in range(n))/2),3));return
    nu=r.x[:nT]+r.x[-1]*ref
    # inner check with g=0 for 2-in-O
    worst=[]
    for k in range(n):
        inO=((T-k)%n)<N; one=inO.sum(1)==1; M=np.zeros(n)
        for r2 in range(3): pass
        # signs alternate in O-order starting at k: position in window
        w=(T-k)%n;o=np.argsort(w,1);ws=np.take_along_axis(w,o,1);sg=np.array([1,-1,1.])
        # one in O is first in window -> + ; the others -,+
        for r2 in range(3): M+=np.bincount(ws[one,r2],weights=nu[one]*sg[r2]*2,minlength=n)
        cells=np.arange(k,k+n)%n; res=np.abs(IN[k]-M[N:]*R)/e[cells[N:]]; worst.append(res.max())
    print('phi',phi,'N',N,'R',round(R,6),'slack t',round(r.x[-1],4),'nu/R',round(nu.sum(),4),'inner max |H-M|/e',round(max(worst),3),'3R/halfmax',round(3*R/(sum(max(WW[(i-x)%n,x] for x in range(N)) for i in range(n))/2),3),'time',round(time.time()-t,1),flush=True)
if __name__=='__main__': run(float(sys.argv[1]),int(sys.argv[2]))
E
export OMP_NUM_THREADS=1; for a in ".785398163 8" ".785398163 12" ".5 8" ".5 12" ".3 8" ".3 12" ".2 10" ".1 10" ".05 10" ".02 10" ; do timeout 100 /TOOLS/python3 work/acute_lp.py $a & done; wait 2>/dev/null

description:
Test acute-triple laws without free responses
````

### TOOL RESULT  2026-12-31T09:53:39

````
Thu Dec 31 09:53:38 UTC 2026
phi 0.785398163 N 8 R 0.214602 INFEASIBLE viol 0.04183 3R/halfmax 2.023
phi 0.02 N 10 R 0.000399 INFEASIBLE viol 0.28739 3R/halfmax 1.205
phi 0.5 N 8 R 0.15615 INFEASIBLE viol 0.07909 3R/halfmax 1.939
phi 0.05 N 10 R 0.002476 INFEASIBLE viol 0.2408 3R/halfmax 1.314
phi 0.785398163 N 12 R 0.214602 INFEASIBLE viol 0.01906 3R/halfmax 1.998
phi 0.3 N 8 R 0.073786 INFEASIBLE viol 0.12064 3R/halfmax 1.81
phi 0.1 N 10 R 0.009692 INFEASIBLE viol 0.18867 3R/halfmax 1.45
phi 0.2 N 10 R 0.036161 INFEASIBLE viol 0.12681 3R/halfmax 1.666
phi 0.5 N 12 R 0.15615 INFEASIBLE viol 0.04407 3R/halfmax 1.926
phi 0.3 N 12 R 0.073786 INFEASIBLE viol 0.08005 3R/halfmax 1.777
````

## ASSISTANT  2026-12-31T09:54:39

The violation falls as the grid is refined, probably because I excluded triples whose gap is exactly one quarter in cells. I'll include them and rerun.

### TOOL CALL Bash  2026-12-31T09:54:41

````
command:
cd /WORK; sed -i 's/range(i+1,min(i+N,n)) for k in range(max(j+1,i+n-N+1),min(j+N,n))/range(i+1,min(i+N+1,n)) for k in range(max(j+1,i+n-N),min(j+N+1,n))/' work/acute_lp.py; grep -c "i+N+1" work/acute_lp.py
export OMP_NUM_THREADS=1; for a in ".785398163 8" ".785398163 12" ".6 10" ".5 12" ".4 10" ".3 12" ".2 10" ".1 10" ".05 10" ".02 10" ".05 14" ; do timeout 110 /TOOLS/python3 work/acute_lp.py $a & done; wait; date -u

description:
Rerun acute-triple LP with boundary gaps included
````

### TOOL RESULT  2026-12-31T09:54:42

````
1
phi 0.4 N 10 R 0.115963 INFEASIBLE viol 0.03028 3R/halfmax 1.871
phi 0.785398163 N 8 R 0.214602 slack t 0.6694 nu/R 1.0 inner max |H-M|/e 1.661 3R/halfmax 2.023 time 0.0
phi 0.1 N 10 R 0.009692 INFEASIBLE viol 0.10853 3R/halfmax 1.45
phi 0.05 N 10 R 0.002476 INFEASIBLE viol 0.15528 3R/halfmax 1.314
phi 0.3 N 12 R 0.073786 INFEASIBLE viol 0.04458 3R/halfmax 1.777
phi 0.02 N 10 R 0.000399 INFEASIBLE viol 0.20171 3R/halfmax 1.205
phi 0.2 N 10 R 0.036161 INFEASIBLE viol 0.07078 3R/halfmax 1.666
phi 0.6 N 10 R 0.188602 INFEASIBLE viol 0.00947 3R/halfmax 1.97
phi 0.785398163 N 12 R 0.214602 slack t 0.61 nu/R 1.0 inner max |H-M|/e 1.76 3R/halfmax 1.998 time 0.1
phi 0.5 N 12 R 0.15615 INFEASIBLE viol 0.01617 3R/halfmax 1.926
phi 0.05 N 14 R 0.002476 INFEASIBLE viol 0.14734 3R/halfmax 1.25
[1]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[5]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[6]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[8]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[9]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[2]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[3]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[7]   Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[10]-  Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[4]-  Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
[11]+  Done                    timeout 110 /TOOLS/python3 work/acute_lp.py $a
Thu Dec 31 09:54:42 UTC 2026
````

### TOOL CALL Bash  2026-12-31T09:58:00

````
command:
cd /WORK; cat >> notes.md <<'E'
## 10:0x STRUCTURE FACTS
- acute triples + zero free response (work/acute_lp.py): feasible at iso only (slack .6), infeasible for phi<=.6.
- T'b = P0^2 a0 + Q0^2 a0'. So the task: ONE law of f such that for every theta0 it splits in parts of weight P0^2,Q0^2 with E f(a)f(a0)=<a,a0> on part 1, E f(a)f(a0')=<a,a0'> on part 2. One-time types (f=f'?),(g=g'?) are independent with probs (1+g/PQ)/2, P^2; g=-(c^2-s^2)sin(2th)/2.
- PER-b problem: given the law (e1=e+m>=0, nu>=0) the only exact constraint on the law is parity: int_{O_b} e1 + nu(odd in O_b) = phat_b (one scalar per b, solved by choosing m). Then B_b is a 1D flow problem on O_b with kernel om_b(z1,z2)=int_I nu(z1,z2,w)dw. Explicit flow: om*B = d(z1)sig(z2)-d(z2)sig(z1), int sig=1, d=(W-m-forced)/2.
- Tube is tight (B=1 at K=z2) for m=0, but m<0 gives slack (e1=e+m>=0 has room there: e~tau, W~1/tau).
E
wc -l work/gen_lp.py; sed -n 1,80p work/gen_lp.py
````

### TOOL RESULT  2026-12-31T09:58:00

````
63 work/gen_lp.py
# general phi: LP over triples nu(T) (n cells in theta in [0,pi)), responses xi_b(T), b=b(theta_k)
import numpy as np, sys, itertools, scipy.sparse as sp, time
from scipy.optimize import linprog
from scipy.integrate import quad
def setup(phi,n,grid='theta'):
    c,s=np.cos(phi),np.sin(phi); L=n//2
    if grid=='theta': th=(np.arange(L)+0.5*0)*(np.pi/2)/L
    else: # symmetric scale grid: equalise mass of g? use beta-angle + alpha-angle average
        x=np.linspace(0,np.pi/2,20001); P=np.hypot(c*np.cos(x),s*np.sin(x));Q=np.hypot(c*np.sin(x),s*np.cos(x))
        al=np.unwrap(np.arctan2(s*np.sin(x),c*np.cos(x)));al2=np.unwrap(np.arctan2(s*np.cos(x),-c*np.sin(x)))
        be=x+np.arctan2(Q,P)
        lg=np.arcsinh(np.tan(x-np.pi/4+1e-12)/1)
        w=al+al2+2*be+ (np.arcsinh(x/s)-np.arcsinh((np.pi/2-x)/s))*0.7
        w=(w-w[0])/(w[-1]-w[0]); th=np.interp(np.arange(L)/L,w,x)
    th=np.r_[th,th+np.pi/2,th+np.pi]
    P=np.hypot(c*np.cos(th),s*np.sin(th));Q=np.hypot(c*np.sin(th),s*np.cos(th))
    u=np.stack([np.cos(th),np.sin(th)],1);w=np.stack([-np.sin(th),np.cos(th)],1)
    a=u*np.array([c,s])/P[:,None]; b=P[:,None]*u+Q[:,None]*w
    e=np.array([quad(lambda t:c*c*s*s*np.hypot(c*np.sin(t),s*np.cos(t))/np.hypot(c*np.cos(t),s*np.sin(t))**3,th[i],th[i+1],epsabs=1e-13,epsrel=1e-11)[0] for i in range(n)])
    return c,s,th,a,b,e
def run(phi,n,grid,obj='marg'):
    c,s,th,a,b,e=setup(phi,n,grid); L=n//2
    T=np.array(list(itertools.combinations(range(n),3))); nT=len(T); sg=np.array([1,-1,1.])
    F=(a*np.array([c,s]))@b.T     # a index 0..3L, b
    # for b_k (k=0..n-1): b(theta_k): inner arc is a(theta_k)->a(theta_k+90), outer a(th_k+90)->a(th_k+180). M in absolute cells: sign conv f=+ on start of domain cell k
    rows=[];rhs=[]
    # vars nu(nT), e1(n), xi_k(nT*n), r_k(L*n), t
    H=-(F[1:n+1]-F[:n]) # cell i (0..n-1), b k  : -dF
    ext=[]
    N=nT+n+n*nT+n*L+1
    A0=sp.csr_matrix((np.tile(sg*2,nT),(T.ravel(),np.repeat(np.arange(nT),3))),shape=(n,nT))
    blocksX=[];blocksE=[];blocksR=[];rh=[];ed=[]
    for k in range(n):
        # B as function relative to f with f=+ at cell-0 left. outer cells: (k+L ... k+2L-1) mod n with sign flips
        o=(np.arange(k+L,k+2*L)); oi=o%n; osg=np.where(o>=n,-1.,1.)
        ii=np.arange(k,k+L); ini=ii%n
        # on outer single jump responds with sgn: H*osg>0 normalised so that B=+1 for outer in orientation
        # eq: H[i,k]= M[i]+ sgn_i*e1[i]
        s0=np.sign(H[oi,k]);
        E=sp.csr_matrix((s0,(oi,oi)),shape=(n,n))
        R=sp.csr_matrix((np.ones(L),(ini,np.arange(L))),shape=(n,L))
        blocksX.append(A0);blocksE.append(E);blocksR.append(R);rh.append(H[:n,k]);ed.append((ini,(e[ini]-np.abs(H[ini,k]))))
    X=sp.block_diag(blocksX);E=sp.vstack(blocksE);R=sp.block_diag(blocksR)
    Aeq=sp.hstack([sp.csr_matrix((n*n,nT)),E,X,R,sp.csr_matrix((n*n,1))])
    Aeq=sp.vstack([Aeq,sp.csr_matrix(np.r_[np.ones(nT),.5*np.ones(n),np.zeros(n*nT+n*L+1)][None,:])]).tocsr()
    beq=np.r_[np.concatenate(rh),1]
    Cn=sp.vstack([sp.eye(nT)]*n)
    Er=sp.vstack([sp.csr_matrix((np.ones(L),(np.arange(L),d[0])),shape=(L,n)) for d in ed]); em=np.concatenate([d[1] for d in ed])
    I=sp.eye(n*nT);J=sp.eye(n*L);Z=lambda p,q:sp.csr_matrix((p,q))
    tm=sp.csr_matrix(np.maximum(em,0)[:,None])
    Aub=sp.vstack([sp.hstack([-Cn,Z(n*nT,n),I,Z(n*nT,n*L),Z(n*nT,1)]),sp.hstack([-Cn,Z(n*nT,n),-I,Z(n*nT,n*L),Z(n*nT,1)]),
      sp.hstack([Z(n*L,nT),-Er,Z(n*L,n*nT),J,tm]),sp.hstack([Z(n*L,nT),-Er,Z(n*L,n*nT),-J,tm])]).tocsr()
    cc=np.zeros(N)
    if obj=='marg': cc[-1]=-1; cc[:nT]=1e-4
    else: cc[:nT]=1
    bd=[(0,None)]*(nT+n)+[(None,None)]*(n*nT+n*L)+[(None,1.0) if obj=='marg' else (0,0)]
    t0=time.time(); r=linprog(cc,A_ub=Aub,b_ub=np.zeros(Aub.shape[0]),A_eq=Aeq,b_eq=beq,bounds=bd,method='highs-ipm' if n>12 else 'highs')
    print('phi',phi,'n',n,grid,'status',r.status,'t',None if r.x is None else round(r.x[-1],4),'nu',None if r.x is None else round(r.x[:nT].sum(),5),'time',round(time.time()-t0,
[... 442 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:58:20

````
command:
cd /WORK; cat > work/slack_lp.py <<'E'
# outer equations only, all triples, m free (e1=e+m>=0), free responses |B|<=1-t. b at grid vertices
import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
sys.path.insert(0,'work')
from acute_lp import data
np.set_printoptions(linewidth=230,precision=3,suppress=True)
import acute_lp
def geom2(phi,N,x0=None):
    c,s=np.cos(phi),np.sin(phi);x=np.linspace(0,np.pi/2,400001)
    # log-type density, symmetric about 45: weight 1/(x+s)+1/(pi/2-x+s) + const
    d=1/(x+s)+1/(np.pi/2-x+s)+1.0;w=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2)]);w/=w[-1]
    q=np.interp(np.arange(N)/N,w,x);return c,s,np.r_[q,q+np.pi/2,q+np.pi,q+1.5*np.pi]
acute_lp.geom=geom2
def solve(phi,N,t,obj='nu',ret=False):
    c,s,th,e,R,WW,IN=data(phi,N);n=2*N
    T=np.array(list(itertools.combinations(range(n),3)));nT=len(T);cidx=-np.ones((n,n),int)
    pr=[(i,j) for i in range(N) for j in range(i+1,N)];pi=np.array(pr);npr=len(pr)
    pid=-np.ones((N,N),int);pid[pi[:,0],pi[:,1]]=np.arange(npr)
    nv=nT+n+n*npr
    R1=[];C1=[];V1=[];R2=[];C2=[]
    for k in range(n):
        w=(T-k)%n;w.sort(1);inO=(w<N).sum(1)
        for r,cc,sg in ((0,(inO==1)|(inO==3),1),(1,inO==3,-1),(2,inO==3,1)):
            i=np.nonzero(cc)[0];R1.append(k*N+w[i,r]);C1.append(i);V1.append(np.full(len(i),2.*sg))
        x=np.arange(N);R1.append(k*N+x);C1.append(nT+(k+x)%n);V1.append(np.ones(N))
        f=nT+n+k*npr+np.arange(npr);R1+= [k*N+pi[:,0],k*N+pi[:,1]];C1+=[f,f];V1+=[np.full(npr,2.),np.full(npr,-2.)]
        i=np.nonzero(inO==2)[0];R2.append(k*npr+pid[w[i,0],w[i,1]]);C2.append(i)
    A=sp.csr_matrix((np.concatenate(V1),(np.concatenate(R1),np.concatenate(C1))),shape=(n*N,nv))
    b=(WW/R).ravel()
    Om=sp.csr_matrix((np.ones(sum(map(len,R2))),(np.concatenate(R2),np.concatenate(C2))),shape=(n*npr,nT))
    I=sp.eye(n*npr);Z=sp.csr_matrix((n*npr,n))
    Aub=sp.vstack([sp.hstack([-(1-t)*Om,Z,I]),sp.hstack([-(1-t)*Om,Z,-I])]).tocsr()
    E=sp.eye(n*N);nn=2*n*N;ne=n*N
    A=sp.hstack([A,E,-E]).tocsr();Aub=sp.hstack([Aub,sp.csr_matrix((Aub.shape[0],nn))]).tocsr()
    cost=np.r_[np.full(nT,1e-4),np.zeros(n+n*npr),np.ones(nn)]
    bd=[(0,None)]*nT+[(-x/R,None) for x in e]+[(None,None)]*(n*npr)+[(0,None)]*nn
    t0=time.time();r=linprog(cost,A_ub=Aub,b_ub=np.zeros(Aub.shape[0]),A_eq=A,b_eq=b,bounds=bd,method='highs-ipm')
    v=r.x[-nn:].sum()/n;nu=r.x[:nT];m=r.x[nT:nT+n]
    print('phi',phi,'N',N,'t',t,'viol/R per b',round(v,5),'nu/R',round(nu.sum(),4),'time',round(time.time()-t0,1),flush=True)
    if ret: return T,nu,m,e/R,th,r
if __name__=='__main__':
    for t in map(float,sys.argv[3].split(',')): solve(float(sys.argv[1]),int(sys.argv[2]),t)
E
export OMP_NUM_THREADS=1; for a in ".785398163 10 .2,.5,1" ".3 10 0,.2,.4,.7" ".1 10 0,.2,.4" ".03 12 0,.1" ".03 12 .2,.3" ".01 12 0,.1" ".1 13 0,.2" ; do timeout 115 /TOOLS/python3 work/slack_lp.py $a & done; wait; date -u

description:
Find how much slack the free responses can have for each angle
````

### TOOL RESULT  2026-12-31T09:58:23

````
phi 0.785398163 N 10 t 0.2 viol/R per b -0.0 nu/R 0.2514 time 0.2
phi 0.1 N 10 t 0.0 viol/R per b 0.0 nu/R 0.5259 time 0.3
phi 0.3 N 10 t 0.0 viol/R per b -0.0 nu/R 0.3408 time 0.3
phi 0.785398163 N 10 t 0.5 viol/R per b -0.0 nu/R 0.291 time 0.2
phi 0.785398163 N 10 t 1.0 viol/R per b 0.0 nu/R 0.7274 time 0.0
[1]   Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
phi 0.1 N 10 t 0.2 viol/R per b 0.0 nu/R 0.5882 time 0.3
phi 0.3 N 10 t 0.2 viol/R per b -0.0 nu/R 0.3664 time 0.3
phi 0.03 N 12 t 0.2 viol/R per b 0.0 nu/R 0.82 time 0.7
phi 0.01 N 12 t 0.0 viol/R per b 0.0 nu/R 0.9055 time 0.7
phi 0.3 N 10 t 0.4 viol/R per b -0.0 nu/R 0.404 time 0.2
phi 0.03 N 12 t 0.0 viol/R per b 0.0 nu/R 0.7308 time 0.8
phi 0.1 N 10 t 0.4 viol/R per b 0.0 nu/R 0.6698 time 0.3
phi 0.3 N 10 t 0.7 viol/R per b -0.0 nu/R 0.5036 time 0.2
phi 0.1 N 13 t 0.0 viol/R per b -0.0 nu/R 0.5461 time 1.1
[2]   Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
[3]   Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
phi 0.03 N 12 t 0.3 viol/R per b 0.0 nu/R 0.8736 time 0.7
phi 0.01 N 12 t 0.1 viol/R per b 0.0 nu/R 0.957 time 0.7
phi 0.03 N 12 t 0.1 viol/R per b 0.0 nu/R 0.7728 time 0.7
[4]   Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
[5]   Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
[6]-  Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
phi 0.1 N 13 t 0.2 viol/R per b -0.0 nu/R 0.6094 time 1.1
[7]+  Done                    timeout 115 /TOOLS/python3 work/slack_lp.py $a
Thu Dec 31 09:58:23 UTC 2026
````

## ASSISTANT  2026-12-31T09:58:26

The picture is better than I expected. Once the base density may drop (m<0), the free responses have real slack at every angle tested. I'll look for the maximum slack and what those laws look like.

### TOOL CALL Bash  2026-12-31T09:58:30

````
command:
cd /WORK; cat > work/slack_show.py <<'E'
import sys,numpy as np
sys.path.insert(0,'work');from slack_lp import *
phi,N=float(sys.argv[1]),int(sys.argv[2])
best=None
for t in map(float,sys.argv[3].split(',')):
    o=solve(phi,N,t,ret=True)
    if o[-1].x[-2*2*N*N:].sum()/(2*N)<1e-5: best=(t,o)
t,(T,nu,m,e,th,r)=best;n=2*N;s,c=np.sin(phi),np.cos(phi)
print('best t',t);print('th',th[:n]);print('m/e',m/e);print('e',e)
o=np.argsort(-nu)[:16];print([(tuple(int(q) for q in T[i]),float('%.2g'%nu[i])) for i in o])
E
export OMP_NUM_THREADS=1; P=/TOOLS/python3
for a in ".5 12 .6,.8,.9,1" ".3 12 .7,.8,.9,1" ".1 12 .5,.6,.7,.8,.9,1" ".03 14 .5,.6,.7,.8,.9,1" ".01 14 .5,.6,.7,.8,1" ".003 16 .3,.5,.7,1"; do timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1 & done; wait; grep -h viol work/ss_*.log; tail -n 9 work/ss_.03.log; tail -n 5 work/ss_.5.log

description:
Find maximal slack and show the resulting laws
````

### TOOL RESULT  2026-12-31T09:58:44

````
[1]   Done                    timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1
[2]   Done                    timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1
[3]   Done                    timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1
[4]   Done                    timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1
[5]-  Done                    timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1
[6]+  Done                    timeout 115 $P work/slack_show.py $a > work/ss_${a%% *}.log 2>&1
phi 0.003 N 16 t 0.3 viol/R per b 0.0 nu/R 1.4476 time 4.2
phi 0.003 N 16 t 0.5 viol/R per b 0.0 nu/R 1.8281 time 4.1
phi 0.003 N 16 t 0.7 viol/R per b 0.0 nu/R 2.8157 time 4.6
phi 0.003 N 16 t 1.0 viol/R per b 0.35655 nu/R 0.8884 time 0.6
phi 0.01 N 14 t 0.5 viol/R per b 0.0 nu/R 1.3998 time 1.9
phi 0.01 N 14 t 0.6 viol/R per b 0.0 nu/R 1.6286 time 1.8
phi 0.01 N 14 t 0.7 viol/R per b 0.0 nu/R 2.0893 time 2.1
phi 0.01 N 14 t 0.8 viol/R per b 0.00356 nu/R 3.1251 time 2.1
phi 0.01 N 14 t 1.0 viol/R per b 0.32016 nu/R 0.6722 time 0.3
phi 0.03 N 14 t 0.5 viol/R per b 0.0 nu/R 1.1087 time 1.7
phi 0.03 N 14 t 0.6 viol/R per b -0.0 nu/R 1.2683 time 1.8
phi 0.03 N 14 t 0.7 viol/R per b 0.0 nu/R 1.5572 time 1.8
phi 0.03 N 14 t 0.8 viol/R per b 0.0 nu/R 2.2992 time 2.0
phi 0.03 N 14 t 0.9 viol/R per b 0.0508 nu/R 3.1816 time 2.1
phi 0.03 N 14 t 1.0 viol/R per b 0.26606 nu/R 0.7034 time 0.3
phi 0.1 N 12 t 0.5 viol/R per b 0.0 nu/R 0.7411 time 0.7
phi 0.1 N 12 t 0.6 viol/R per b -0.0 nu/R 0.8065 time 0.7
phi 0.1 N 12 t 0.7 viol/R per b -0.0 nu/R 0.9228 time 0.7
phi 0.1 N 12 t 0.8 viol/R per b -0.0 nu/R 1.1936 time 0.9
phi 0.1 N 12 t 0.9 viol/R per b 0.0 nu/R 2.5396 time 0.9
phi 0.1 N 12 t 1.0 viol/R per b 0.17543 nu/R 0.7098 time 0.1
phi 0.3 N 12 t 0.7 viol/R per b 0.0 nu/R 0.5162 time 0.7
phi 0.3 N 12 t 0.8 viol/R per b 0.0 nu/R 0.613 time 0.8
phi 0.3 N 12 t 0.9 viol/R per b -0.0 nu/R 0.7828 time 0.9
phi 0.3 N 12 t 1.0 viol/R per b 0.06657 nu/R 0.8114 time 0.1
phi 0.5 N 12 t 0.6 viol/R per b -0.0 nu/R 0.3778 time 0.6
phi 0.5 N 12 t 0.8 viol/R per b 0.0 nu/R 0.5256 time 0.8
phi 0.5 N 12 t 0.9 viol/R per b 0.0 nu/R 0.6559 time 0.9
phi 0.5 N 12 t 1.0 viol/R per b 0.0209 nu/R 0.837 time 0.1
phi 0.03 N 14 t 0.7 viol/R per b 0.0 nu/R 1.5572 time 1.8
phi 0.03 N 14 t 0.8 viol/R per b 0.0 nu/R 2.2992 time 2.0
phi 0.03 N 14 t 0.9 viol/R per b 0.0508 nu/R 3.1816 time 2.1
phi 0.03 N 14 t 1.0 viol/R per b 0.26606 nu/R 0.7034 time 0.3
best t 0.8
th [0.    0.027 0.074 0.15  0.263 0.412 0.591 0.785 0.98  1.158 1.308 1.421 1.497 1.544 1.571 1.598 1.644 1.721 1.834 1.983 2.162 2.356 2.551 2.729 2.879 2.991 3.068 3.115]
m/e [-1.    -1.    -1.    -1.    -1.    -1.    -1.    -0.68  -0.147 -0.061 -0.009  0.001  0.     0.     0.     0.    -0.    -0.011 -0.057 -0.158 -0.649 -1.    -1.    -1.    -1.    -1.    -1.    -1.   ]
e [  0.001   0.003   0.009   0.025   0.06    0.13    0.276   0.611   1.499   4.249  14.447  60.797 291.278 741.028 741.028 291.278  60.797  14.447   4.249   1.499   0.611   0.276   0.13    0.06    0.025   0.009   0.003   0.001]
[((7, 15, 17), 0.037), ((7, 11, 15), 0.03), ((7, 13, 21), 0.027), ((10, 12, 19), 0.026), ((12, 25, 26), 0.025), ((1, 2, 15), 0.025), ((7, 20, 25), 0.024), ((7, 21, 26), 0.023), ((6, 10, 20), 0.023), ((8, 12, 21), 0.022), ((12, 15, 20), 0.021), ((9, 12, 21), 0.021), ((6, 13, 20), 0.02), ((10, 12, 20), 0.02), ((5, 14, 19), 0.02), ((9, 17, 21), 0.02)]
best t 0.9
th [0.    0.11  0.232 0.362 0.499 0.641 0.785 0.93  1.071 1.209 1.339 1.46  1.571 1.681 1.803 1.933 2.07  2.212 2.356 2.5   2.642 2.779 2.91  3.031]
m/e [0.201 0.153 0.175 0.146 0.109 0.079 0.067 0.059 0.054 0.048 0.043 0.043 0.043 0.043 0.048 0.054 0.06  0.067 0.079 0.109 0.146 0.174 0.152 0.2  ]
e [0.09  0.104 0.127 0.16  0.21  0.282 0.385 0.524 0.695 0.866 0.98  0.982 0.982 0.98  0.866 0.695 0.524 0.385 0.282 0.21  0.16  0.127 0.104 0.09 ]
[((1, 10, 15), 0.011), ((8, 13, 22), 0.011), ((6, 14, 20), 0.0
[... 297 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:02:57

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 10:2x BIG REFORMULATION (two-party, exact, symmetric). theta parametrises both a(theta), b(theta)=Pu+Qw.
All strategies saturate CHSH f(g-g')+f'(g+g')=2 (f'=f(th+90)), so (f,g) = nearest-neighbour walk on 8-cycle: X integer (f=+ for X=-1,0 mod 4), Y half-integer, |X-Y|=1/2, X(th+90)=X(th)-1 mod 4.
Condition <=> signed jump-pair measure E[df(t)dg(s)]/4 = K(t,s)/4, K = A(t) beta'(s) <u_t,b_s>, A=c^2s^2/P(t)^3, beta'(s)=1+C sin2s/(2PQ), C=c^2-s^2. (RANK 2)
Regions: B={0<t-s<90}: K>0 there. B'={t<s<t+90}: K>0 near s=t, <0 near s=t+90, zero marginals in s and t.
Single jumps (one f, one g jump) = ANY nonneg density on B. So: need measure on walks with (i) B' contribution = K exactly, (ii) B contribution <= K.
Walks: Z = all-reversed walk, t1<s1<t2<s2<t3<s3<t1+90 (mod 90): B': + (t_i,s_i), - (t_{i+1}, s_i+90)-type; B: ONLY NEGATIVE contributions, so (ii) is automatic.
 A: rectangle a<a'<s<s'<a+90 in B', + (a',s),(a,s'), - (a,s),(a',s'); on B: +(t2,s'),(t2,s3-90),(a,s3-90), -(a',s3-90),(t2,s), s'<t2<s3<a+90 free.
 A': same rectangle opposite sign; on B +(t2,s2-90),(t3,s2),(t3,s3-90), -(t1,s2-90),(t3,s1).
So any residual with zero winding (Phi, dtdsPhi=K_res, Phi=0 on bdry of strip) is a sum of rectangles. Winding (=mass of Z) = R.
Necessary for Z only: int_{B'} K_+ <= 3R (in right units). s->0: fails (log 1/s), then need rectangles or all-reversed walks with 7,11,.. jumps.
Z only chain: p(t,s)-q(s-90,t)=K(t,s), p=density of (t,next s), q=density of (s,next t).
Also W_b(t)=A(t)(x|Tp|+y|Tq|-|T(xp+yq)|), exact triangle-inequality form.
E
cat > work/kplus.py <<'E'
import numpy as np
from scipy.integrate import quad
for phi in (.785398163,.6,.5,.4,.3,.2,.1,.07,.05,.03,.01):
    c,s=np.cos(phi),np.sin(phi);C=c*c-s*s
    # coordinates stretched
    n=4001;z=np.linspace(-1,1,n);
    x=np.linspace(0,np.pi/2,200001);d=1/(x+s)+1/(np.pi/2-x+s)+1;w=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)];w/=w[-1]
    N=1200;e=np.interp(np.arange(N+1)/N,w,x);e=np.r_[e,e[1:]+np.pi/2,e[1:]+np.pi];t=(e[1:]+e[:-1])/2;dt=np.diff(e)
    P=np.hypot(c*np.cos(t),s*np.sin(t));Q=np.hypot(c*np.sin(t),s*np.cos(t))
    A=c*c*s*s/P**3;bp=1+C*np.sin(2*t)/2/P/Q
    T,S=np.meshgrid(t[:2*N],t,indexing='ij');D=T-S
    K=A[:2*N,None]*bp[None]*(P[None]*np.cos(D)+Q[None]*np.sin(D))*dt[:2*N,None]*dt[None]
    m=(S>T)&(S<T+np.pi/2)
    R=1-.5*(A*Q*dt)[:2*N].sum()
    print(phi,'R',round(R,6),'zero-sum',round((K*m).sum()/R,4),'K+ mass / (4R... )',round((K*m*(K>0)).sum()/R,4),'B mass',round((K*((D>0)&(D<np.pi/2))).sum(),3))
E
/TOOLS/python3 work/kplus.py

description:
Record the reformulation and compute the positive mass of the kernel
````

### TOOL RESULT  2026-12-31T10:03:01

````
Thu Dec 31 10:02:57 UTC 2026
0.785398163 R 0.214602 zero-sum -0.0006 K+ mass / (4R... ) 3.0271 B mass 2.355
0.6 R 0.188602 zero-sum -0.0005 K+ mass / (4R... ) 3.0692 B mass 2.795
0.5 R 0.15615 zero-sum -0.0007 K+ mass / (4R... ) 3.1326 B mass 3.071
0.4 R 0.115963 zero-sum -0.0008 K+ mass / (4R... ) 3.2364 B mass 3.348
0.3 R 0.073786 zero-sum -0.0007 K+ mass / (4R... ) 3.403 B mass 3.603
0.2 R 0.036161 zero-sum -0.0012 K+ mass / (4R... ) 3.6853 B mass 3.812
0.1 R 0.009694 zero-sum -0.0018 K+ mass / (4R... ) 4.2545 B mass 3.951
0.07 R 0.004821 zero-sum -0.0026 K+ mass / (4R... ) 4.5729 B mass 3.976
0.05 R 0.002481 zero-sum -0.0042 K+ mass / (4R... ) 4.8793 B mass 3.987
0.03 R 0.000904 zero-sum -0.0048 K+ mass / (4R... ) 5.3308 B mass 3.995
0.01 R 0.000114 zero-sum -0.0101 K+ mass / (4R... ) 5.6467 B mass 3.999
````

### TOOL CALL Bash  2026-12-31T10:09:23

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 10:3x EXACT FINITE SCHEME (corner-types), rigorous for finite phi, maybe limit too
Grid th_0=0<..<th_N=90 (periodic). On a full cell pair (t in cell i, s in cell j) K/4 = sum_{e,f} k_{ie,jf} p_i^e(t) q_j^f(s) EXACTLY, p^0~sin(al_{i+1}-al), p^1~sin(al-al_i) (unit mass, in alpha), q same in beta,
k = tan(dal_i/2)tan(dbe_j/2)<T' ahat_{i+e}, bhat_{j+f}>/4. So walk laws with jumps drawn independently from p,q types give a finite LP with +-1 matrix, solution x=B^{-1}k(phi) valid on phi-windows (interval arithmetic).
Triangles (t,s same cell mod 90): pair elements N (t<s, density K/4) and F (s<t, density -K/4 at (t,s+90)). marginals m_i, m'_i = m_i + sum_e kap_ie p^e (zero marginal identity). Coefs of m-types in B' must cancel. In B bound m_i<=U p^0, m'_i<=U p^1 etc.
Total mass =1 automatic (antiperiodicity + CHSH saturation of every walk).
E
cat > work/walk_lp.py <<'E'
import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
np.set_printoptions(linewidth=220,precision=4,suppress=True)
SEQ={'Z':'U'*6,'A':'UUDDDD','B':'UUDDDD'}   # jump sequence; Z: t s t s t s ; A: t s s t s t ; B(A'): s t t s t s
PARTY={'Z':'tststs','A':'tsstst','B':'sttsts'}
def walkinfo(kind):
    # returns list of jumps in time order: (party, shift in units of 90, sign) location = time+90*shift
    X,Y=0,0.5
    if PARTY[kind][0]=='s': Y=-0.5   # going up by s first
    out=[]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1 if d=='U' else -1
        if p=='t':
            n=X if s==1 else X-1; out.append(('t',int(n),s)); X+=s
        else:
            m=Y+.5 if s==1 else Y-.5; out.append(('s',int(round(m))-1,s)); Y+=s
        assert abs(abs(X-Y)-.5)<1e-9,(kind,X,Y)
    return out
def pairinfo(kind):
    # for pair of jumps (index a of t, index b of s): returns shift & sign so that loc_s-loc_t in (-90,90) given order
    W=walkinfo(kind);res={}
    for a in range(6):
        for b in range(6):
            if W[a][0]=='t' and W[b][0]=='s':
                nt,ns=W[a][1],W[b][1];sg=W[a][2]*W[b][2]
                # s_b - t_a in (0,90) if b>a else (-90,0)
                base=0 if b>a else -1  # floor of (s-t)/90
                fl=base+ns-nt          # floor of (locs-loct)/90
                k=0
                while fl>0: fl-=2;k+=1
                while fl<-1: fl+=2;k+=1
                res[a,b]=(fl,sg*(-1)**k)   # fl=0: B' ; fl=-1: B
    return W,res
if __name__=='__main__':
    for k in 'ZAB':
        W,r=pairinfo(k);print(k,W)
        print("  B':",{q:v[1] for q,v in r.items() if v[0]==0},' B:',{q:v[1] for q,v in r.items() if v[0]==-1})
E
/TOOLS/python3 work/walk_lp.py

description:
Encode the three walk types and print their sign tables
````

### TOOL RESULT  2026-12-31T10:09:24

````
Thu Dec 31 10:09:23 UTC 2026
Z [('t', 0, 1), ('s', 0, 1), ('t', 1, 1), ('s', 1, 1), ('t', 2, 1), ('s', 2, 1)]
  B': {(0, 1): 1, (0, 5): -1, (2, 1): -1, (2, 3): 1, (4, 3): -1, (4, 5): 1}  B: {(0, 3): -1, (2, 5): -1, (4, 1): -1}
A [('t', 0, 1), ('s', 0, 1), ('s', 0, -1), ('t', 0, -1), ('s', -1, -1), ('t', -1, -1)]
  B': {(0, 1): 1, (0, 2): -1, (5, 1): -1, (5, 2): 1}  B: {(0, 4): -1, (3, 1): -1, (3, 2): 1, (3, 4): 1, (5, 4): 1}
B [('s', -1, 1), ('t', 0, 1), ('t', 0, -1), ('s', -1, -1), ('t', -1, -1), ('s', -2, -1)]
  B': {(1, 0): -1, (1, 5): 1, (2, 0): 1, (2, 5): -1}  B: {(1, 3): -1, (2, 3): 1, (4, 0): -1, (4, 3): 1, (4, 5): 1}
````

### TOOL CALL Bash  2026-12-31T10:10:33

````
command:
cd /WORK; cat > work/wcg.py <<'E'
import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
sys.path.insert(0,'work')
from walk_lp import SEQ,PARTY,pairinfo
import walk_lp
SEQ['Y']='U'*6;PARTY['Y']='ststst'
np.set_printoptions(linewidth=220,precision=4,suppress=True)
def nodes(phi,N,mix=1.0):
    s=np.sin(phi);x=np.linspace(0,np.pi/2,400001);d=1/(x+s)+1/(np.pi/2-x+s)+mix;w=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)];w/=w[-1]
    return np.interp(np.arange(N+1)/N,w,x)
class Geo:
    def __init__(g,phi,th):
        c,s=np.cos(phi),np.sin(phi);N=len(th)-1;g.N=N;g.phi=phi;g.th=th
        full=np.concatenate([th[:N]+k*np.pi/2 for k in range(-2,5)]);g.off=2*N  # index 0 -> off
        P=np.hypot(c*np.cos(full),s*np.sin(full));Q=np.hypot(c*np.sin(full),s*np.cos(full))
        a=np.stack([c*np.cos(full),s*np.sin(full)])/P;b=np.stack([P*np.cos(full)-Q*np.sin(full),P*np.sin(full)+Q*np.cos(full)])
        ah=np.stack([-a[1],a[0]]);bh=np.stack([-b[1],b[0]]);g.Kh=c*ah[0][:,None]*bh[0]+s*ah[1][:,None]*bh[1]
        g.ta=np.tan(np.arccos(np.clip((a[:,1:]*a[:,:-1]).sum(0),-1,1))/2);g.tb=np.tan(np.arccos(np.clip((b[:,1:]*b[:,:-1]).sum(0),-1,1))/2)
        g.c,g.s=c,s
    def k(g,i,e,j,f): o=g.off;return .25*g.ta[i+o]*g.tb[j+o]*g.Kh[i+e+o,j+f+o]
    def kblock(g,i,j): return np.array([[g.k(i,e,j,f) for f in (0,1)] for e in (0,1)])
    def dens(g,t,s):
        c,S=g.c,g.s;P=lambda x:np.hypot(c*np.cos(x),S*np.sin(x));Q=lambda x:np.hypot(c*np.sin(x),S*np.cos(x));C=c*c-S*S
        return .25*c*c*S*S/P(t)**3*(1+C*np.sin(2*s)/2/P(s)/Q(s))*(P(s)*np.cos(t-s)+Q(s)*np.sin(t-s))
    def bounds(g):
        # ratios of m, m', n, n' to p0,p1,q1,q0 (sup, inf)
        N=g.N;G=np.polynomial.legendre.leggauss(12);r={k:np.zeros((2,2*N)) for k in ('m','mf','n','nf')}
        c,S=g.c,g.s;th=np.concatenate([g.th[:N]+k*np.pi/2 for k in range(4)]);P=lambda x:np.hypot(c*np.cos(x),S*np.sin(x));Q=lambda x:np.hypot(c*np.sin(x),S*np.cos(x));C=c*c-S*S
        al=lambda x:np.arctan2(S*np.sin(x),c*np.cos(x));be=lambda x:x+np.arctan2(Q(x),P(x))
        for i in range(2*N):
            l,h=th[i],th[i+1];x=l+(h-l)*(np.arange(41)+.5)/41
            da=lambda y:np.angle(np.exp(1j*(al(y))));D=np.angle(np.exp(1j*(al(h)-al(l))));u=np.angle(np.exp(1j*(al(x)-al(l))));al1=c*S/P(x)**2
            p1=np.sin(u)/(1-np.cos(D))*al1;p0=np.sin(D-u)/(1-np.cos(D))*al1
            E=be(h)-be(l);v=be(x)-be(l);bp=1+C*np.sin(2*x)/2/P(x)/Q(x);q1=np.sin(v)/(1-np.cos(E))*bp;q0=np.sin(E-v)/(1-np.cos(E))*bp
            I=lambda f,A,B:((B-A)/2)*sum(w*f((A+B)/2+(B-A)/2*z) for z,w in zip(*G))
            m=I(lambda y:g.dens(x,y),x,h);mf=I(lambda y:-g.dens(x,y),l+np.pi/2,x+np.pi/2);n=I(lambda y:g.dens(y,x),l,x);nf=I(lambda y:-g.dens(y,x+np.pi/2),x,h)
            for k,z,p in (('m',m,p0),('mf',mf,p1),('n',n,q1)): r[k][:,i]=(z/p).max(),(z/p).min()
            be2=be(h+np.pi/2)-be(l+np.pi/2);v=be(x+np.pi/2)-be(l+np.pi/2);xx=x+np.pi/2;bp=1+C*np.sin(2*xx)/2/P(xx)/Q(xx);q0=np.sin(be2-v)/(1-np.cos(be2))*bp
            r['nf'][:,(i+N)%(2*N)]=(nf/q0).max(),(nf/q0).min()
        return r
PAT={'Z':[p for k in range(4) for p in itertools.combinations([(0,1),(1,2),(2,3),(3,4),(4,5)],k) if len(set(sum(p,())))==2*k],'Y':[((0,1),(2,3),(4,5))],'A':[(),((0,1),)],'B':[(),((0,1),)]}
def columns(N,kinds='ZYAB'):
    # yields groups: kind, pattern, arrays: cell[ncol,6], typ[ncol,6] (0,1 = end types, 2 = near pair, 3 = far pair)
    out=[]
    for K in kinds:
        for pat in PAT[K]:
            el=[];used=set(sum(pat,()));j=0
            while j<6:
                if any(j==p[0] for p in pat): el.append((j,j+1));j+=2
                else: el.append((j,));j+=1
            r=len(el);combs=np.array(list(itertools.combinations(range(1,N),r-1)),int).reshape(-1,r-1)
            combs=np.c_[np.zeros(len(combs),int),combs];C=(combs[None]+np.arange(2*N)[:,None,None]).reshape(-1,r)
            singles=[q for q in range(r) if len(el[q])==1];E=np.array(list(itertools.product((0,1),repeat=len(singles))),int).reshape(-1,len(singles))
            nC,nE=len(C),len(E);cell=np.zeros((nC*nE,6),int);typ=np.zeros((nC*nE,6),int)
            CC=np.repeat(C,nE,0);EE=np.tile(E,(nC,1))
            for q,x in enumerate(el):
                for y in x: cell[:,y]=CC[:,q]
                if len(x)==2: typ[:,list(x)]=2 if PARTY[K][x[0]]=='t' else 3
                else: typ[:,x[0]]=EE[:,singles.index(q)]
            out.append((K,pat,cell,typ))
    return out
class Model:
    def __init__(M,g):
        M.g=g;N=g.N;M.N=N;n2=2*N
        M.kap=np.zeros((n2,2));M.lam=np.zeros((n2,2))
        for i in range(n2):
            for d in range(1,N): M.kap[i]+=g.kblock(i,i+d).sum(1)
            for d in range(1,N): M.lam[i]+=g.kblock(i-d,i).sum(0)
        M.bd=g.bounds()
        # rows: Bp: (i,d-1,3,3); near i ; far i ; then ineq (i,d-1,2,2)
        M.nB=n2*(N-1)*9;M.nT=2*n2;M.nI=n2*(N-1)*4
        rhs=np.zeros((n2,N-1,3,3));cap=np.zeros((n2,N-1,2,2))
        for i in range(n2):
            for d in range(1,N): rhs[i,d-1,:2,:2]=g.kblock(i,i+d);cap[i,d-1]=g.kblock(i,i-d)
        M.rhs=np.r_[rhs.ravel(),np.ones(M.nT)];M.cap=cap
        # expansion matrices for t types 0..3 -> (p0,p1,m), s types
        M.Et=np.zeros((n2,4,3));M.Es=np.zeros((n2,4,3))
        for E,k in ((M.Et,M.kap),(M.Es,M.lam)):
            E[:,0,0]=1;E[:,1,1]=1;E[:,2,2]=1;E[:,3,2]=1;E[:,3,0]=k[:,0];E[:,3,1]=k[:,1]
        b=M.bd
        def F(q,near,far,ne,fe):
            E=np.zeros((n2,4,2));E[:,0,0]=1;E[:,1,1]=1;E[:,2,ne]=b[near][q];E[:,3,fe]=b[far][q];return E
        M.Ut,M.Lt=F(0,'m','mf',0,1),F(1,'m','mf',0,1);M.Us,M.Ls=F(0,'n','nf',1,0),F(1,'n','nf',1,0)
        M.info={K:pairinfo(K) for K in 'ZYAB'}
    def pairs(M,K,pat,cell,typ):
        W,res=M.info[K];N=M.N;n2=2*N
        for (a,b),(fl,sg) in res.items():
            if any(set((a,b))==set(p) for p in pat):
                yield 'tri',(cell[:,a]+N*W[a][1])%n2,PARTY[K][min(a,b)]=='t',None,None,None,fl,sg;continue
            i=cell[:,a]+N*W[a][1];j=cell[:,b]+N*W[b][1];d=(j-i)%N;i=i%n2;j=j%n2
            yield 'full',i,j,d,typ[:,a],typ[:,b],fl,sg
    def build(M,groups,sel):
        # sel: list of index arrays per group ; returns Aeq, Aub (sparse)
        R=[];C=[];V=[];R2=[];C2=[];V2=[];off=0;N=M.N;n2=2*N
        for (K,pat,cell,typ),ix in zip(groups,sel):
            if len(ix)==0: continue
            ce,ty=cell[ix],typ[ix];cols=off+np.arange(len(ix));off+=len(ix)
            for q in M.pairs(K,pat,ce,ty):
                if q[0]=='tri':
                    _,i,near,_,_,_,fl,sg=q;assert fl==0 and sg==(1 if near else -1),(K,pat,fl,sg,near)
                    R.append(M.nB+i+(0 if near else n2));C.append(cols);V.append(np.ones(len(cols)));continue
                _,i,j,d,ta,sb,fl,sg=q
                if fl==0:
                    X=M.Et[i,ta][:,:,None]*M.Es[j,sb][:,None,:]*sg;base=(i*(N-1)+d-1)*9
                    for x in range(3):
                        for y in range(3): R.append(base+3*x+y);C.append(cols);V.append(X[:,x,y])
                else:
                    X=(M.Ut[i,ta][:,:,None]*M.Us[j,sb][:,None,:]) if sg>0 else -(M.Lt[i,ta][:,:,None]*M.Ls[j,sb][:,None,:])
                    dd=N-d;base=(i*(N-1)+dd-1)*4
                    for x in range(2):
                        for y in range(2): R2.append(base+2*x+y);C2.append(cols);V2.append(X[:,x,y])
        f=lambda R,C,V,n:sp.csc_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,off))
        A=f(R,C,V,M.nB+M.nT);B=f(R2,C2,V2,M.nI);A.eliminate_zeros();B.eliminate_zeros();return A,B
    def price(M,groups,yeq,yub):
        # returns reduced costs list: c - y'A with c=0
        N=M.N;n2=2*N;Y=yeq[:M.nB].reshape(n2,N-1,3,3);T=yeq[M.nB:];U=yub.reshape(n2,N-1,2,2)
        I=np.arange(n2)[:,None];Dd=np.arange(1,N)[None];J=(I+Dd)%n2
        D1=np.einsum('iax,idxy,idby->idab',M.Et,Y,M.Es[J]);J2=(I-Dd)%n2
        Dp=np.einsum('iax,idxy,idby->idab',M.Ut,U,M.Us[J2]);Dm=np.einsum('iax,idxy,idby->idab',M.Lt,U,M.Ls[J2]);out=[]
        for K,pat,cell,typ in groups:
            v=np.zeros(len(cell))
            for q in M.pairs(K,pat,cell,typ):
                if q[0]=='tri': v+=T[q[1]+(0 if q[2] else n2)];continue
                _,i,j,d,ta,sb,fl,sg=q
                v+= sg*D1[i,d-1,ta,sb] if fl==0 else (Dp if sg>0 else -Dm)[i,N-d-1,ta,sb]
            out.append(-v)
        return out
def solve(phi,N,maxit=40,kinds='ZYAB',th=None,verbose=1,seed=0,nadd=3000):
    rng=np.random.default_rng(seed);g=Geo(phi,nodes(phi,N) if th is None else th);M=Model(g);gr=columns(N,kinds)
    kmin=min(M.cap.min(),1);
    sizes=[len(x[2]) for x in gr];tot=sum(sizes)
    sel=[np.sort(rng.choice(n,min(n,max(200,int(6000*n/tot)+200)),replace=False)) for n in sizes]
    t0=time.time();ne=M.nB+M.nT;capv=M.cap.ravel();R=1-None if False else None
    scale=np.r_[np.repeat(np.maximum(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),1e-300),9),np.ones(M.nT)]
    for it in range(maxit):
        A,B=M.build(gr,sel);n=A.shape[1]
        big=30.
        S=sp.diags(np.ones(ne));Aeq=sp.hstack([A,S,-S,sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([B,sp.csc_matrix((M.nI,2*ne)),sp.csc_matrix(-capv[:,None])]).tocsc()
        cost=np.r_[np.zeros(n),np.full(2*ne,big),1.]
        # triangle artificial cost scaled by triangle mass is ignored
        r=linprog(cost,A_ub=Aub,b_ub=np.zeros(M.nI),A_eq=Aeq,b_eq=M.rhs,bounds=[(0,None)]*(n+2*ne)+[(0,None)],method='highs-ipm' if n>4000 else 'highs')
        if r.x is None: print('fail',r.message);return
        art=r.x[n:n+2*ne].sum();lam=r.x[-1]
        rc=M.price(gr,r.eqlin.marginals,r.ineqlin.marginals);mn=min(x.min() for x in rc)
        if verbose: print(f'it {it} n {n} obj {r.fun:.5f} art {art:.2e} lam {lam:.4f} minrc {mn:.2e} t {time.time()-t0:.1f}',flush=True)
        if mn>-1e-7: break
        # keep columns with small reduced cost, add most negative
        allrc=np.concatenate(rc);k=min(nadd,(allrc<-1e-8).sum());thr=np.partition(allrc,k-1)[k-1]
        x=r.x[:n];p=0;new=[]
        for q,ix in enumerate(sel):
            xx=x[p:p+len(ix)];p+=len(ix);keep=ix[(xx>1e-12)|(rc[q][ix]<.02)] if len(ix) else ix
            new.append(np.union1d(keep,np.nonzero(rc[q]<=thr)[0]))
        sel=new
    return M,gr,sel,r,art,lam
if __name__=='__main__':
    solve(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 40)
E
export OMP_NUM_THREADS=1; for a in ".785398163 7 25" ".785398163 8 20" ".5 8 20" ".2 8 20"; do timeout 110 /TOOLS/python3 work/wcg.py $a > "work/wcg_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; tail -n 4 work/wcg_*.log

description:
Build the exact finite walk LP with column generation and test it
````

### TOOL RESULT  2026-12-31T10:10:33

````
==> work/wcg_.2_8_20.log <==
  File "/WORK/work/wcg.py", line 53, in columns
    singles=[q for q in range(r) if len(el[q])==1];E=np.array(list(itertools.product((0,1),repeat=len(singles))),int).reshape(-1,len(singles))
                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 0 into shape (0)

==> work/wcg_.5_8_20.log <==
  File "/WORK/work/wcg.py", line 53, in columns
    singles=[q for q in range(r) if len(el[q])==1];E=np.array(list(itertools.product((0,1),repeat=len(singles))),int).reshape(-1,len(singles))
                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 0 into shape (0)

==> work/wcg_.785398163_7_25.log <==
  File "/WORK/work/wcg.py", line 53, in columns
    singles=[q for q in range(r) if len(el[q])==1];E=np.array(list(itertools.product((0,1),repeat=len(singles))),int).reshape(-1,len(singles))
                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 0 into shape (0)

==> work/wcg_.785398163_8_20.log <==
  File "/WORK/work/wcg.py", line 53, in columns
    singles=[q for q in range(r) if len(el[q])==1];E=np.array(list(itertools.product((0,1),repeat=len(singles))),int).reshape(-1,len(singles))
                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 0 into shape (0)
````

### TOOL CALL Bash  2026-12-31T10:10:38

````
command:
cd /WORK; sed -i 's/,int).reshape(-1,len(singles))/,int).reshape(2**len(singles),len(singles))/' work/wcg.py
export OMP_NUM_THREADS=1; for a in ".785398163 7 25" ".785398163 8 20" ".5 8 20" ".2 8 20"; do timeout 110 /TOOLS/python3 work/wcg.py $a > "work/wcg_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; tail -n 4 work/wcg_*.log

description:
Rerun the exact walk LP after the reshape fix
````

### TOOL RESULT  2026-12-31T10:12:28

````
==> work/wcg_.2_8_20.log <==
it 4 n 4666 obj 427.54703 art 1.42e+01 lam 0.1482 minrc -7.57e+01 t 15.9
it 5 n 4743 obj 427.53600 art 1.42e+01 lam 0.1497 minrc -9.48e+01 t 26.9
it 6 n 4821 obj 427.52724 art 1.42e+01 lam 0.1600 minrc -7.68e+01 t 57.1
it 7 n 4842 obj 427.52166 art 1.42e+01 lam 0.1630 minrc -7.09e+01 t 64.0

==> work/wcg_.5_8_20.log <==
it 16 n 5275 obj 375.41943 art 6.52e-01 lam 355.8621 minrc -9.86e+01 t 10.0
it 17 n 5340 obj 375.34354 art 6.40e-01 lam 356.1301 minrc -1.14e+02 t 10.6
it 18 n 5233 obj 375.31301 art 6.42e-01 lam 356.0397 minrc -1.35e+02 t 11.1
it 19 n 5279 obj 375.28045 art 6.38e-01 lam 356.1414 minrc -1.17e+02 t 11.7

==> work/wcg_.785398163_7_25.log <==
it 19 n 3868 obj 164.41600 art 9.83e-12 lam 164.4160 minrc -1.39e+02 t 94.6
it 20 n 5658 obj 164.41600 art 2.29e-12 lam 164.4160 minrc -1.80e+02 t 95.2
it 21 n 3840 obj 164.41600 art 6.75e-13 lam 164.4160 minrc -1.52e+02 t 104.4
it 22 n 5658 obj 164.41600 art -2.19e-11 lam 164.4160 minrc -1.80e+02 t 105.1

==> work/wcg_.785398163_8_20.log <==
it 16 n 4081 obj 176.67724 art 4.14e-11 lam 176.6772 minrc -1.80e+02 t 9.4
it 17 n 4082 obj 176.62659 art 4.12e-05 lam 176.6254 minrc -1.80e+02 t 9.9
it 18 n 4089 obj 176.58950 art -4.65e-12 lam 176.5895 minrc -1.80e+02 t 10.3
it 19 n 4077 obj 176.51525 art 1.96e-12 lam 176.5152 minrc -1.80e+02 t 10.9
````

### TOOL CALL Bash  2026-12-31T10:12:41

````
command:
cd /WORK; cat > work/t1.py <<'E'
import sys;sys.path.insert(0,'work');from wcg import *
N=6;g=Geo(.785398163,nodes(.785398163,N));M=Model(g);gr=columns(N);rng=np.random.default_rng(1)
sel=[np.sort(rng.choice(len(x[2]),min(200,len(x[2])),replace=False)) for x in gr];A,B=M.build(gr,sel)
ye=rng.normal(size=A.shape[0]);yu=rng.normal(size=B.shape[0]);p=np.concatenate([r[i] for r,i in zip(M.price(gr,ye,yu),sel)])
print('price err',abs(p+A.T@ye+B.T@yu).max(),'cap min/max',M.cap.min(),M.cap.max(),'cap sum',M.cap.sum(),1-.2146)
for k,v in M.bd.items(): print(k,v[:,:4])
r=M.rhs[:M.nB].reshape(2*N,N-1,3,3);print('Bprime sums',r[0].sum((1,2)),'kap',M.kap[0]);print([ (x[0],len(x[2])) for x in gr])
E
timeout 60 /TOOLS/python3 work/t1.py

description:
Check pricing against the built matrix and print capacities
````

### TOOL RESULT  2026-12-31T10:12:41

````
price err 2.220446049250313e-15 cap min/max 0.0018668999023857774 0.003334575211504489 cap sum 0.6738796319159557 0.7854
m [[0.0037 0.0044 0.0047 0.0047]
 [0.0032 0.0038 0.0041 0.0041]]
mf [[0.0037 0.0044 0.0047 0.0047]
 [0.0032 0.0038 0.0041 0.0041]]
n [[0.0037 0.0044 0.0047 0.0047]
 [0.0032 0.0038 0.0041 0.0041]]
nf [[0.0037 0.0044 0.0047 0.0047]
 [0.0032 0.0038 0.0041 0.0041]]
Bprime sums [ 0.0058  0.003  -0.0002 -0.0032 -0.0054] kap [-0.0032  0.0032]
[('Z', 768), ('Z', 960), ('Z', 960), ('Z', 960), ('Z', 960), ('Z', 960), ('Z', 480), ('Z', 480), ('Z', 480), ('Z', 480), ('Z', 480), ('Z', 480), ('Z', 120), ('Y', 120), ('A', 768), ('A', 960), ('B', 768), ('B', 960)]
````

## ASSISTANT  2026-12-31T10:12:45

The exact scheme solves the equality part at iso to within 1e-11, but column generation converges slowly. I'll solve with all columns at small N first.

### TOOL CALL Bash  2026-12-31T10:12:52

````
command:
cd /WORK; cat > work/full.py <<'E'
import sys;sys.path.insert(0,'work');from wcg import *
def full(phi,N,kinds='ZYAB',mix=1.0,th=None):
    t0=time.time();g=Geo(phi,nodes(phi,N,mix) if th is None else th);M=Model(g);gr=columns(N,kinds);A,B=M.build(gr,[np.arange(len(x[2])) for x in gr]);n=A.shape[1]
    ne=A.shape[0];capv=M.cap.ravel()
    # drop zero rows
    rs=1/np.maximum(np.r_[np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9),np.ones(M.nT)],1e-300)
    for b in range(0,M.nB,9): pass
    big=1.0
    D=sp.diags(rs);ci=sp.diags(1/capv)
    Aeq=sp.hstack([D@A,sp.eye(ne),-sp.eye(ne),sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([ci@B,sp.csc_matrix((M.nI,2*ne)),sp.csc_matrix(-np.ones((M.nI,1)))]).tocsc()
    r=linprog(np.r_[np.zeros(n),np.full(2*ne,10*big),1],A_ub=Aub,b_ub=np.zeros(M.nI),A_eq=Aeq,b_eq=[email redacted],bounds=[(0,None)]*(n+2*ne+1),method='highs-ipm',options=dict(time_limit=95))
    if r.x is None: print(phi,N,'none',r.message,flush=True);return
    print('phi',phi,'N',N,kinds,'cols',n,'art',r.x[n:-1].sum().round(6),'lam',r.x[-1].round(4),'time',round(time.time()-t0,1),flush=True)
    return M,gr,r
if __name__=='__main__': full(float(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
E
export OMP_NUM_THREADS=1; for a in ".785398163 6 ZYAB" ".785398163 7 ZYAB" ".785398163 6 ZY" ".785398163 7 ZY" ".5 6 ZYAB" ".5 7 ZYAB" ".3 7 ZYAB" ".6 7 ZYAB" ".1 7 ZYAB" ".785398163 8 ZYAB"; do timeout 115 /TOOLS/python3 work/full.py $a & done; wait 2>/dev/null; date -u

description:
Solve the exact walk LP with all columns for several angles in parallel
````

### TOOL RESULT  2026-12-31T10:14:28

````
phi 0.785398163 N 6 ZY cols 8688 art 106.284259 lam 0.0 time 0.2
phi 0.785398163 N 7 ZY cols 29316 art 126.29486 lam 0.0 time 0.5
phi 0.5 N 6 ZYAB cols 12144 art 18.416006 lam 373.6553 time 0.5
phi 0.785398163 N 6 ZYAB cols 12144 art -0.0 lam 168.816 time 0.8
phi 0.3 N 7 ZYAB cols 46788 art 66.73362 lam 1.8328 time 4.0
phi 0.5 N 7 ZYAB cols 46788 art 8.665161 lam 361.8194 time 4.2
phi 0.6 N 7 ZYAB cols 46788 art 4.927496 lam 239.6321 time 4.5
phi 0.785398163 N 7 ZYAB cols 46788 art -0.0 lam 164.416 time 5.9
0.1 7 none (HiGHS Status 4: Solve error)
0.785398163 8 none Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None)
Thu Dec 31 10:14:28 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:14:39

````
command:
cd /WORK; cat > work/t2.py <<'E'
import sys;sys.path.insert(0,'work');from full import *
M,gr,r=full(.785398163,6);p=0
for K,pat,cell,typ in gr:
    x=r.x[p:p+len(cell)];p+=len(cell)
    # true masses: pair weight -> multiply by triangle mass
    print(K,pat,'sumw',x.sum().round(4),'nnz',(x>1e-9).sum())
A,B=M.build(gr,[np.arange(len(x[2])) for x in gr]);n=A.shape[1]
c=(B@r.x[:n]).reshape(12,5,2,2)/M.cap;print(c[0]);print('mean abs',abs(c).mean())
E
timeout 60 /TOOLS/python3 work/t2.py

description:
Look at where the capacity excess comes from
````

### TOOL RESULT  2026-12-31T10:14:40

````
phi 0.785398163 N 6 ZYAB cols 12144 art -0.0 lam 168.816 time 0.8
Z () sumw 0.0 nnz 0
Z ((0, 1),) sumw 0.0 nnz 0
Z ((1, 2),) sumw 0.0 nnz 0
Z ((2, 3),) sumw 0.0 nnz 0
Z ((3, 4),) sumw 0.0 nnz 0
Z ((4, 5),) sumw 0.0 nnz 0
Z ((0, 1), (2, 3)) sumw 0.0 nnz 0
Z ((0, 1), (3, 4)) sumw 6.0303 nnz 92
Z ((0, 1), (4, 5)) sumw 0.0 nnz 0
Z ((1, 2), (3, 4)) sumw 0.0 nnz 0
Z ((1, 2), (4, 5)) sumw 0.0 nnz 0
Z ((2, 3), (4, 5)) sumw 0.0 nnz 0
Z ((0, 1), (2, 3), (4, 5)) sumw 0.0 nnz 0
Y ((0, 1), (2, 3), (4, 5)) sumw 0.0 nnz 0
A () sumw 0.0722 nnz 53
A ((0, 1),) sumw 5.9697 nnz 115
B () sumw 0.0722 nnz 49
B ((0, 1),) sumw 5.9697 nnz 118
[[[168.816  168.816 ]
  [152.961  168.816 ]]

 [[ -5.2639   1.024 ]
  [-24.5508   1.5024]]

 [[-46.6655  -8.3494]
  [-48.7924 -51.3789]]

 [[ -5.208    1.2492]
  [ -6.9179  -0.9005]]

 [[103.8349 164.7954]
  [168.816  168.816 ]]]
mean abs 67.16620210525723
````

### TOOL CALL Bash  2026-12-31T10:14:53

````
command:
cd /WORK; cat > work/patch.py <<'E'
s=open('work/wcg.py').read()
s=s.replace("""            r['nf'][:,(i+N)%(2*N)]=(nf/q0).max(),(nf/q0).min()
        return r""","""            r['nf'][:,(i+N)%(2*N)]=(nf/q0).max(),(nf/q0).min()
            z,wz=np.polynomial.legendre.leggauss(16);X=(l+h)/2+(h-l)/2*z
            r.setdefault('mu',np.zeros(2*N))[i]=((h-l)/2*wz*I(lambda y:g.dens(X,y),X,h)).sum()
            r.setdefault('muf',np.zeros(2*N))[i]=((h-l)/2*wz*I(lambda y:-g.dens(X,y),l+np.pi/2,X+np.pi/2)).sum()
        return r""")
s=s.replace("M.rhs=np.r_[rhs.ravel(),np.ones(M.nT)];M.cap=cap","b=M.bd;mu,muf=b['mu'],b['muf'];mufs=np.roll(muf,N);M.rhs=np.r_[rhs.ravel(),mu,muf];M.cap=cap;b['m']=b['m']/mu;b['mf']=b['mf']/muf;b['n']=b['n']/mu;b['nf']=b['nf']/mufs")
s=s.replace("for E,k in ((M.Et,M.kap),(M.Es,M.lam)):","for E,k,m0,m1 in ((M.Et,M.kap,mu,muf),(M.Es,M.lam,mu,mufs)):")
s=s.replace("E[:,3,2]=1;E[:,3,0]=k[:,0];E[:,3,1]=k[:,1]","E[:,3,2]=m0/m1;E[:,3,0]=k[:,0]/m1;E[:,3,1]=k[:,1]/m1")
open('work/wcg.py','w').write(s)
f=open('work/full.py').read();f=f.replace(",np.ones(M.nT)],1e-300)","  ,M.rhs[M.nB:]],1e-300)").replace("(M.nI,1)))]).tocsc()","(M.nI,1)))]).tocsc()")
f=f.replace("time_limit=95","time_limit=80");open('work/full.py','w').write(f)
E
python3 -I work/patch.py; grep -c "mufs" work/wcg.py
export OMP_NUM_THREADS=1; for a in ".785398163 6 ZYAB" ".785398163 7 ZYAB" ".785398163 6 ZY"  ".5 6 ZYAB" ".5 7 ZYAB" ".3 7 ZYAB" ".6 7 ZYAB" ".2 7 ZYAB" ".1 7 ZYAB" ; do timeout 90 /TOOLS/python3 work/full.py $a & done; wait 2>/dev/null; date -u

description:
Normalise the pair elements correctly and rerun the full LPs
````

### TOOL RESULT  2026-12-31T10:14:59

````
2
phi 0.785398163 N 6 ZY cols 8688 art 88.973789 lam 0.0 time 0.2
phi 0.785398163 N 6 ZYAB cols 12144 art 14.168052 lam 0.5394 time 0.5
phi 0.5 N 6 ZYAB cols 12144 art 32.819739 lam 1.3207 time 0.7
phi 0.1 N 7 ZYAB cols 46788 art 119.305736 lam 5.397 time 4.0
phi 0.2 N 7 ZYAB cols 46788 art 86.347021 lam 3.9863 time 4.1
phi 0.3 N 7 ZYAB cols 46788 art 57.212229 lam 2.5739 time 4.2
phi 0.785398163 N 7 ZYAB cols 46788 art 10.621249 lam 0.2965 time 4.4
phi 0.5 N 7 ZYAB cols 46788 art 15.743127 lam 0.5784 time 5.1
phi 0.6 N 7 ZYAB cols 46788 art 12.201129 lam 0.3132 time 5.5
Thu Dec 31 10:14:59 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:15:08

````
command:
cd /WORK; cat > work/t3.py <<'E'
import sys;sys.path.insert(0,'work');from full import *
phi,N=float(sys.argv[1]),int(sys.argv[2])
M,gr,r=full(phi,N);print('kap id',abs(M.kap.sum(1)-(M.bd['muf']-M.bd['mu'])).max(),M.bd['mu'][:3])
A,B=M.build(gr,[np.arange(len(x[2])) for x in gr]);n=A.shape[1];res=(A@r.x[:n]-M.rhs);q=res[:M.nB].reshape(2*N,N-1,3,3);sc=abs(M.rhs[:M.nB].reshape(2*N,N-1,9)).max(2)
print('by d',(abs(q).sum((2,3))/sc).sum(0));print('by type\n',(abs(q)/sc[:,:,None,None]).sum((0,1)));print('tri near/far',(abs(res[M.nB:]/M.rhs[M.nB:])).reshape(2,-1).sum(1));p=0
R=1-4*M.cap.sum()/4
for K in 'ZYAB': print(K,sum(r.x[p0:p0+len(c)].sum() for (k,pp,c,t),p0 in zip(gr,np.r_[0,np.cumsum([len(g[2]) for g in gr])]) if k==K).round(4),end=' ')
print()
E
for a in ".785398163 7" ".5 7" ".2 7"; do timeout 60 /TOOLS/python3 work/t3.py $a & done; wait 2>/dev/null

description:
Locate which equality rows stay unsatisfied
````

### TOOL RESULT  2026-12-31T10:15:13

````
phi 0.2 N 7 ZYAB cols 46788 art 86.347021 lam 3.9863 time 4.1
kap id 2.0448052973076614e-16 [0.0002 0.0004 0.0007]
by d [11.843   5.8994 21.5258 24.0763  6.3213 12.7171]
by type
 [[19.5208 15.5293  1.0179]
 [24.095  17.4365  1.2536]
 [ 0.5989  1.89    1.041 ]]
tri near/far [1.7725 2.1916]
Z 0.0064 Y 0.0 A 0.0088 B 0.0096 
phi 0.785398163 N 7 ZYAB cols 46788 art 10.621249 lam 0.2965 time 4.5
kap id 3.7730235602495554e-17 [0.0025 0.0029 0.0032]
by d [0.    3.711 0.    0.    3.711 0.   ]
by type
 [[0.    3.711 0.   ]
 [3.711 0.    0.   ]
 [0.    0.    0.   ]]
tri near/far [1.5996 1.5996]
Z 0.055 Y 0.0 A 0.0244 B 0.0244 
phi 0.5 N 7 ZYAB cols 46788 art 15.743127 lam 0.5784 time 5.0
kap id 9.974659986866641e-17 [0.0012 0.002  0.0027]
by d [1.0697 1.4788 2.2992 2.6429 1.7544 3.3236]
by type
 [[3.6554 2.6056 0.8557]
 [2.4373 2.3776 0.    ]
 [0.     0.3947 0.2423]]
tri near/far [1.9131 1.2615]
Z 0.0401 Y 0.0 A 0.0259 B 0.0266
````

## ASSISTANT  2026-12-31T10:15:20

The remaining violation is small and shrinks with finer grids, and the winding mass comes out near R/4 as predicted. I'll improve the column generation so I can reach N = 8 to 10.

### TOOL CALL Bash  2026-12-31T10:15:31

````
command:
cd /WORK; cat > work/cg2.py <<'E'
import sys;sys.path.insert(0,'work');from wcg import *
def cg(phi,N,tmax=55,kinds='ZYAB',mix=1.0,th=None,start=9000,nadd=5000,seed=0,big=3.,verbose=True,stop_ok=True,lamstop=.9):
    rng=np.random.default_rng(seed);t0=time.time();g=Geo(phi,nodes(phi,N,mix) if th is None else th);M=Model(g);gr=columns(N,kinds);sizes=[len(x[2]) for x in gr];tot=sum(sizes)
    sc=np.r_[np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9),M.rhs[M.nB:]];rs=1/sc;capv=M.cap.ravel();ci=1/capv;ne=len(rs)
    sel=[np.sort(rng.choice(n,min(n,150+int(start*n/tot)),replace=False)) for n in sizes];hist=[]
    it=0
    while True:
        A,B=M.build(gr,sel);n=A.shape[1]
        # column scaling: use weight units of typical capacity
        cs=np.median(sc)
        Aeq=sp.hstack([sp.diags(rs*cs)@A,sp.eye(ne),-sp.eye(ne),sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([sp.diags(ci*cs)@B,sp.csc_matrix((M.nI,2*ne)),sp.csc_matrix(-np.ones((M.nI,1)))]).tocsc()
        r=linprog(np.r_[np.zeros(n),np.full(2*ne,big),.1],A_ub=Aub,b_ub=np.zeros(M.nI),A_eq=Aeq,b_eq=rs*M.rhs,bounds=[(0,None)]*(n+2*ne+1),method='highs-ipm',options=dict(time_limit=max(5,tmax+20-(time.time()-t0))))
        if r.x is None: print(phi,N,'none',r.message,flush=True);return None
        art=r.x[n:-1].sum();lam=r.x[-1]
        rc=M.price(gr,r.eqlin.marginals*rs*cs,r.ineqlin.marginals*ci*cs);mn=min(x.min() for x in rc);neg=sum((x<-1e-7).sum() for x in rc)
        hist.append((n,round(art,3),round(lam,3)));it+=1
        if verbose: print('phi',phi,'N',N,'it',it,'n',n,'art',round(art,5),'lam',round(lam,4),'minrc',round(mn,3),'neg',neg,'t',round(time.time()-t0,1),flush=True)
        done=(art<1e-7 and lam<lamstop and stop_ok) or mn>-1e-7 or time.time()-t0>tmax
        if done: return M,gr,sel,r.x[:n]*cs,art,lam,r
        x=r.x[:n];p=0;new=[]
        allrc=np.concatenate(rc);k=min(nadd,neg);thr=np.partition(allrc,k-1)[k-1];pr=min(1,nadd/max(neg,1))
        for q,ix in enumerate(sel):
            xx=x[p:p+len(ix)];p+=len(ix);keep=ix[(xx>1e-10)|(rc[q][ix]<.03)] if len(ix) else ix
            m=rc[q]<-1e-7;w=np.clip(rc[q]/mn,0,1);rand=np.nonzero(m&(rng.random(len(m))<pr*w*3))[0]
            new.append(np.union1d(np.union1d(keep,np.nonzero(rc[q]<=thr)[0][:nadd]),rand))
        sel=new
if __name__=='__main__': cg(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]) if len(sys.argv)>3 else 55)
E
export OMP_NUM_THREADS=1; for a in ".785398163 7" ".785398163 8" ".785398163 9" ".5 8" ".5 9" ".3 8" ".3 9" ".2 9" ".5 10" ".1 9"; do timeout 100 /TOOLS/python3 work/cg2.py $a >"work/cg2_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/cg2_*.log; do tail -n 1 $f|cut -c1-150; done; date -u

description:
Run improved column generation on several angles and grid sizes
````

### TOOL RESULT  2026-12-31T10:16:27

````
phi 0.1 N 9 it 82 n 7105 art 43.04276 lam 48.4259 minrc -18450.391 neg 70686 t 55.4
phi 0.2 N 9 it 82 n 6988 art 10.55995 lam 21.6457 minrc -1606.579 neg 67084 t 55.1
phi 0.3 N 8 it 118 n 7151 art 21.03961 lam 4.8569 minrc -181.404 neg 21568 t 55.3
phi 0.3 N 9 it 92 n 6763 art -0.0 lam 5.8605 minrc -760.503 neg 170492 t 55.1
phi 0.5 N 10 it 1 n 11691 art -0.0 lam 0.609 minrc -44.027 neg 105052 t 2.2
phi 0.5 N 8 it 2 n 11898 art 0.0 lam 0.3908 minrc -76.809 neg 20649 t 2.4
phi 0.5 N 9 it 1 n 11691 art -0.0 lam 0.6344 minrc -12.859 neg 34720 t 1.7
phi 0.785398163 N 7 it 68 n 11121 art 10.62668 lam 0.2992 minrc -19.941 neg 4381 t 55.7
phi 0.785398163 N 8 it 2 n 7965 art -0.0 lam 0.3411 minrc -28.472 neg 23221 t 2.3
phi 0.785398163 N 9 it 1 n 11691 art 0.0 lam 0.3391 minrc -8.793 neg 9042 t 2.5
Thu Dec 31 10:16:27 UTC 2026
````

## ASSISTANT  2026-12-31T10:16:36

Exact finite solutions exist: at φ=π/4 with N=8 (λ=0.34) and at φ=0.5 (λ=0.39), where λ<1 is all that's needed. This route gives rigorous certificates. Next I'll push to smaller angles.

### TOOL CALL Bash  2026-12-31T10:16:41

````
command:
cd /WORK; cat >> notes.md <<'E'
## 10:17 EXACT FINITE SCHEME WORKS (work/wcg.py geometry+columns+pricing, work/cg2.py column generation)
Rows: B' equality on types {p0,p1,m}x{q0,q1,n}, near/far triangle masses, B capacity ratio lam (<1 needed). Pair elements normalised to unit mass.
Feasible: phi=pi/4 N=8 lam=.34, phi=.5 N=8 lam=.39 (seconds). phi=.3 N=9 equality ok, lam 5.9 (CG not converged). So "all lists" at finite phi is a finite certificate with +-1-like matrix, robust in phi. OPEN: s->0 uniform.
E
sed -i "s/if __name__=='__main__': cg(.*/if __name__=='__main__': cg(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),mix=float(sys.argv[4]),start=int(sys.argv[5]))/" work/cg2.py
export OMP_NUM_THREADS=1; for a in ".3 10 50 1 20000" ".3 10 50 3 20000" ".3 10 50 0.3 20000" ".3 11 50 1 20000" ".2 11 50 1 20000" ".2 11 50 3 20000" ".2 10 50 1 20000" ".4 9 50 1 20000" ".1 11 50 1 20000"; do timeout 100 /TOOLS/python3 work/cg2.py $a >"work/cg3_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/cg3_*.log; do tail -n 1 $f|cut -c1-150; done; date -u

description:
Test smaller angles with finer grids and different grid shapes
````

### TOOL RESULT  2026-12-31T10:17:37

````
phi 0.1 N 11 it 19 n 11605 art -0.0 lam 24.9488 minrc -7631.369 neg 264567 t 50.5
phi 0.2 N 10 it 16 n 19051 art 0.0 lam 2.9598 minrc -1543.262 neg 84503 t 51.3
phi 0.2 N 11 it 10 n 25411 art 0.0 lam 2.621 minrc -1154.345 neg 134981 t 56.1
phi 0.2 N 11 it 10 n 23380 art 0.0 lam 3.4159 minrc -1221.729 neg 153453 t 51.6
phi 0.3 N 10 it 11 n 29143 art -0.0 lam 0.9513 minrc -168.872 neg 51808 t 52.3
phi 0.3 N 10 it 10 n 29218 art 0.0 lam 0.9609 minrc -146.917 neg 52424 t 51.6
phi 0.3 N 10 it 11 n 28993 art 0.0 lam 1.0346 minrc -225.899 neg 52253 t 55.1
phi 0.3 N 11 it 9 n 26261 art 0.0 lam 0.997 minrc -260.989 neg 133339 t 51.6
phi 0.4 N 9 it 1 n 22695 art 0.0 lam 0.659 minrc -24.299 neg 18834 t 3.0
Thu Dec 31 10:17:37 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:20:23

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 10:3x WARNING: possible log obstruction as s->0
In tube cusp C1 (u=alpha*bt/s, bt=pi-beta, K~s(u-1), 0<u<2, B: u>2) every rectangle kills ln u (separable), but int_0^2 (u-1) ln u du = 1 != 0. So finite-mass homogeneous rectangle laws cannot exist: corners must run to the cusp ends, cost (M,s')+ ~ s^2 log(1/s) on capacity O(s^2).
=> the answer may be NO for tiny s (or longer walks rescue). TEST: exact finite-list LP on the CHSH face with brute-force pricing over all f (work/face.py).
E
cat > work/face.py <<'E'
# finite lists: a(th_k), b(th_k), k=0..2N-1 on theta grid closed under +90. Exact LP on the CHSH face, brute force pricing over all sign vectors f.
import numpy as np,sys,time,scipy.sparse as sp
from scipy.optimize import linprog
def grid(s,N,X=1.0):
    # nodes in [0,90): tan symmetric log grid
    x=np.linspace(0,np.pi/2,2000001);d=1/(x+X*s)+1/(np.pi/2-x+X*s);w=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)];w/=w[-1];return np.interp(np.arange(N)/N,w,x)
def setup(s,th):
    N=len(th);c=np.sqrt(1-s*s);f=np.r_[th,th+np.pi/2];P=np.hypot(c*np.cos(f),s*np.sin(f));Q=np.hypot(c*np.sin(f),s*np.cos(f))
    a=np.stack([c*np.cos(f),s*np.sin(f)],1)/P[:,None];b=np.stack([P*np.cos(f)-Q*np.sin(f),P*np.sin(f)+Q*np.cos(f)],1);F=(a*[c,s])@b.T
    from scipy.integrate import quad
    D=lambda M:np.concatenate([M[1:],-M[:1]])-M   # forward difference with antiperiodicity
    K=D(D(F).T).T/4       # cell t in [k,k+1], s in [l,l+1], indices mod 2N with antiperiodicity
    y=np.linspace(0,1,1);R=None
    return N,F,K
def solve(s,N,X=1.0,tmax=50,verbose=1,th=None,nadd=3000):
    t0=time.time();th=grid(s,N,X) if th is None else th;N,F,K=setup(s,th);n=2*N
    # region of cell pair (k,l): d=(l-k) in lift; reduce sign so that loc diff in [-N,N)
    d=np.arange(n)[None]-np.arange(n)[:,None];eq=((d>0)&(d<N))|((d<-N));sgn=np.where((d<-N)|(d>=N),-1.,1.)
    # d in (0,N): B' ; d in(-N,0): B ; d=0 : mixed (>=) ; |d|=N mixed ; for d<-N: d+2N in (0,N) B' sign - ; d>N: d-2N in (-N,0) B sign -
    ineq=~eq;KS=K*sgn;R=np.abs(KS[eq]).sum()/2   # scale
    # strategies f : all sign vectors with f_0=+
    m=n-1;idx=np.arange(2**m,dtype=np.int64);f=np.ones((2**m,n),np.int8)
    for q in range(m): f[:,q+1]=1-2*((idx>>q)&1)
    df=np.concatenate([f[:,1:],-f[:,:1]],1)-f;same=(f[:,:N]==f[:,N:])   # f=f'
    # face: f(g-g')+f'(g+g')=2: if f=f' g=f free g' ; else g'=-f , free g
    ei=np.nonzero(eq.ravel())[0];ii=np.nonzero(ineq.ravel())[0];rows=np.r_[ei,ii];be=KS.ravel()[ei]/R;bi=KS.ravel()[ii]/R
    def respond(D,fsel,dfs,sm,rand=None):
        # D: dual matrix on cells (signed): value sum D*df*dg/4 = sum_l g coefficient
        G=dfs.astype(float)@D/4     # coefficient of dg_l
        cg=-G.copy();cg[:,1:]+=G[:,:-1];cg[:,0]-=G[:,-1]   # dg_l=g_{l+1}-g_l, g_n=-g_0
        g=np.zeros_like(cg);A,B=cg[:,:N],cg[:,N:]
        g[:,:N]=np.where(sm,fsel[:,:N],np.sign(A)+(A==0));g[:,N:]=np.where(sm,np.sign(B)+(B==0),-fsel[:,:N])
        return g,(cg*g).sum(1)
    def col(fs,gs):
        df_=np.concatenate([fs[:,1:],-fs[:,:1]],1)-fs;dg=np.concatenate([gs[:,1:],-gs[:,:1]],1)-gs
        return (df_[:,:,None]*dg[:,None,:]/4*sgn[None]).reshape(len(fs),-1)
    cols=np.zeros((0,n*n));rng=np.random.default_rng(0);hist=None
    g0,_=respond(rng.normal(size=(n,n))*1.0,f[:1],df[:1],same[:1]);D=None
    # start: random
    pick=np.nonzero((df!=0).sum(1)<=3)[0]
    for rep in range(3):
        g,_=respond(rng.normal(size=(n,n)),f[pick],df[pick],same[pick]);cols=np.r_[cols,col(f[pick],g)]
    keys=None
    while True:
        C=np.unique(cols,axis=0);C=C[np.abs(C[:,rows]).sum(1)>0];A=sp.csc_matrix(C.T)
        ne,ni=len(ei),len(ii);ni_=ni
        # minimise total artificial mass: eq elastic +-, ineq elastic +
        r=linprog(np.r_[np.zeros(A.shape[1]),np.ones(2*ne+ni)],A_eq=sp.hstack([A[ei],sp.eye(ne),-sp.eye(ne),sp.csc_matrix((ne,ni))]).tocsc(),b_eq=be,A_ub=sp.hstack([A[ii],sp.csc_matrix((ni,2*ne)),-sp.eye(ni)]).tocsc(),b_ub=bi,method='highs-ds' if A.shape[1]<4000 else 'highs-ipm')
        Y=np.zeros(n*n);Y[ei]=r.eqlin.marginals;Y[ii]=r.ineqlin.marginals;D=(Y*sgn.ravel()).reshape(n,n)
        best=[];mx=-1
        for ch in range(0,2**m,200000):
            sl=slice(ch,ch+200000);g,v=respond(D,f[sl],df[sl],same[sl]);k=np.nonzero(v>1e-7)[0];mx=max(mx,v.max())
            if len(k)>nadd: k=k[np.argsort(-v[k])[:nadd]]
            best.append((v[k],f[sl][k],g[k]))
        v=np.concatenate([b_[0] for b_ in best]);fs=np.concatenate([b_[1] for b_ in best]);gs=np.concatenate([b_[2] for b_ in best])
        hist=(r.fun,mx,r.fun/(1+0))
        if verbose>1: print('  n',A.shape[1],'viol',round(r.fun,5),'max viol walk',round(mx,5),'t',round(time.time()-t0,1),flush=True)
        if mx<1e-6 or time.time()-t0>tmax: break
        o=np.argsort(-v)[:nadd];x=r.x[:A.shape[1]];red=-(C[:,rows]@Y[rows]);C=C[(x>1e-11)|(red<.02)];cols=np.r_[C,col(fs[o].astype(float),gs[o])]
    print('s',s,'N',N,'X',X,'R~',R,'viol/R',round(r.fun,6),'conv',round(mx,6),'cols',A.shape[1],'t',round(time.time()-t0,1),flush=True)
    return th,D,r,C,F,K,sgn,eq
if __name__=='__main__': solve(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]) if len(sys.argv)>3 else 1.,verbose=2 if len(sys.argv)>4 else 1)
E
export OMP_NUM_THREADS=1; for a in ".7071 4" ".1 5" ".01 6" ".01 7" ".001 7" ".001 8" ".0001 8" ".01 8" ".0001 7 1"; do timeout 100 /TOOLS/python3 work/face.py $a & done; wait 2>/dev/null; date -u

description:
Test finite setting lists at very small s for a possible violation
````

### TOOL RESULT  2026-12-31T10:20:58

````
Thu Dec 31 10:20:23 UTC 2026
s 0.7071 N 4 X 1.0 R~ 0.08524224713468972 viol/R 0.0 conv 0.0 cols 178 t 0.1
s 0.1 N 5 X 1.0 R~ 0.004205983386629086 viol/R 0.0 conv 0.0 cols 347 t 0.1
s 0.01 N 6 X 1.0 R~ 5.690255858596419e-05 viol/R 0.0 conv 0.0 cols 1042 t 0.2
s 0.01 N 7 X 1.0 R~ 6.206170578300363e-05 viol/R 0.0 conv 0.0 cols 3305 t 0.7
s 0.001 N 7 X 1.0 R~ 7.363600376120161e-07 viol/R 0.0 conv 0.0 cols 1468 t 1.1
s 0.0001 N 7 X 1.0 R~ 8.014108238141304e-09 viol/R 0.0 conv 0.0 cols 3189 t 1.8
s 0.01 N 8 X 1.0 R~ 6.585833761974736e-05 viol/R 0.0 conv 0.0 cols 3164 t 12.0
s 0.001 N 8 X 1.0 R~ 7.657653541959177e-07 viol/R 0.0 conv 0.0 cols 3190 t 16.6
s 0.0001 N 8 X 1.0 R~ 8.651252242374064e-09 viol/R 0.0 conv 0.0 cols 3337 t 35.6
Thu Dec 31 10:20:58 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:23:23

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 10:4x face LP (work/face.py, exact pricing over all f): no violation for s=1e-1..1e-4 with 14-16 settings per side (coarse).
Log obstruction resolves: rectangle laws with tail P(log extent > x) ~ 1/x work, die a few scales above the ends (capacity grows like y^2). So YES very likely for all s, but uniform s->0 proof is delicate.
## PLAN (finite certificate): walks with at most ONE pair element; weights w of pair walks in unnormalised units satisfy INTEGER constraints (tri sums =1, m/n cancellation), single-only walks y>=0 approx, residual r(phi) corrected by elementary rectangles A or A' (sign-free!) with cost in B slack. Windows in phi. Mirror symmetry t->-t, s->90-s swaps A,A'. Target phi0<.0743 (beats disc radius .99931), best s/c>=1/20.
E
cat > work/lp3.py <<'E'
import sys;sys.path.insert(0,'work');from wcg import *
class M3:
    def __init__(M,phi,th):
        g=Geo(phi,th);N=g.N;n2=2*N;M.N=N;M.g=g;b=g.bounds();mu,muf=b['mu'],b['muf'];M.mu,M.muf,M.b=mu,muf,b
        k=np.zeros((n2,2*N,2,2))  # k[i,d] block for s cell i+d-N .. d index 0..2N-1 => d-N
        for i in range(n2):
            for d in range(-N+1,N): k[i,d+N]=g.kblock(i,i+d)
        M.kb=k;M.kap=k[:,N+1:].sum((1,3));M.lam=np.zeros((n2,2))
        for j in range(n2):
            for d in range(1,N): M.lam[j]+=k[(j-d)%n2,d+N].sum(0)
        # rows: equality index  E(i,d,x,y) x,y in 0..2 ; ineq I(i,d,x,y) d=1..N-1 (s=i-d)
        M.nB=n2*(N-1)*9;M.nT=2*n2;M.nI=n2*(N-1)*4
        rhs=np.zeros((n2,N-1,3,3));rhs[:,:,:2,:2]=k[:,N+1:];cap=np.stack([k[:,N-d] for d in range(1,N)],1)
        M.rhs=np.r_[rhs.ravel(),np.ones(M.nT)];M.cap=cap.ravel()
        M.Et=np.zeros((n2,4,3));M.Es=np.zeros((n2,4,3))
        for E,kk in ((M.Et,M.kap),(M.Es,M.lam)):
            E[:,0,0]=1;E[:,1,1]=1;E[:,2,2]=1;E[:,3,2]=1;E[:,3,:2]=kk
        def F(q,near,far,ne,fe):
            E=np.zeros((n2,4,2));E[:,0,0]=1;E[:,1,1]=1;E[:,2,ne]=b[near][q];E[:,3,fe]=b[far][q];return E
        M.Ut,M.Lt=F(0,'m','mf',0,1),F(1,'m','mf',0,1);M.Us,M.Ls=F(0,'n','nf',1,0),F(1,'n','nf',1,0)
        M.info={K:pairinfo(K) for K in 'ZYAB'}
        # mirror folding
        i=np.arange(n2)[:,None,None,None];d=np.arange(1,N)[None,:,None,None];x=np.arange(3)[None,None,:,None];y=np.arange(3)[None,None,None];sw=np.array([1,0,2])
        r=((i*(N-1)+d-1)*9+3*x+y);rm=((((-1-i)%n2)*(N-1)+(N-d)-1)*9+3*sw[x]+sw[y]);f=np.minimum(r,rm).ravel()
        ii=np.arange(n2);tri=np.r_[M.nB+np.minimum(ii,(-1-ii)%n2),M.nB+n2+np.minimum(ii,(-1-ii)%n2)]
        f=np.r_[f,tri];M.ue,M.fe=np.unique(f,return_inverse=True)
        x=np.arange(2)[None,None,:,None];y=np.arange(2)[None,None,None]
        # B pair (i, i-d): mirror t cell -1-i, s cell N-1-(i-d): diff t-s = -1-i-N+1+i-d = -N-d = -(N+d) => shift 2N: N-d
        r=((i*(N-1)+d-1)*4+2*x+y);rm=((((-1-i)%n2)*(N-1)+(N-d)-1)*4+2*(1-x)+(1-y));f=np.minimum(r,rm).ravel();M.ui,M.fi=np.unique(f,return_inverse=True)
        M.Fe=sp.csr_matrix((np.ones(len(M.fe)),(M.fe,np.arange(len(M.fe)))));M.Fi=sp.csr_matrix((np.ones(len(M.fi)),(M.fi,np.arange(len(M.fi)))))
    def pairs(M,K,pat,cell,typ):
        W,res=M.info[K];N=M.N;n2=2*N;fac=None
        if pat:
            (a,b),=pat;ta=a if PARTY[K][a]=='t' else b;near=ta==a;i0=(cell[:,ta]+N*W[ta][1])%n2;fac=(M.mu if near else M.muf)[i0]
        for (a,b),(fl,sg) in res.items():
            if pat and set((a,b))==set(pat[0]): yield 'tri',i0,near,None,None,None,fl,sg,None;continue
            i=cell[:,a]+N*W[a][1];j=cell[:,b]+N*W[b][1];d=(j-i)%N
            inv=pat and (a in pat[0] or b in pat[0])
            yield 'full',i%n2,j%n2,d,typ[:,a],typ[:,b],fl,sg,(None if (inv or not pat) else fac)
    def build(M,groups,sel):
        R=[];C=[];V=[];R2=[];C2=[];V2=[];off=0;N=M.N;n2=2*N
        for (K,pat,cell,typ),ix in zip(groups,sel):
            if len(ix)==0: continue
            ce,ty=cell[ix],typ[ix];cols=off+np.arange(len(ix));off+=len(ix)
            for q in M.pairs(K,pat,ce,ty):
                if q[0]=='tri':
                    R.append(M.nB+q[1]+(0 if q[2] else n2));C.append(cols);V.append(np.ones(len(cols)));continue
                _,i,j,d,ta,sb,fl,sg,fac=q;fac=1. if fac is None else fac[:,None,None]
                if fl==0:
                    X=M.Et[i,ta][:,:,None]*M.Es[j,sb][:,None,:]*sg*fac;base=(i*(N-1)+d-1)*9
                    for x in range(3):
                        for y in range(3): R.append(base+3*x+y);C.append(cols);V.append(X[:,x,y])
                else:
                    X=((M.Ut[i,ta][:,:,None]*M.Us[j,sb][:,None,:]) if sg>0 else -(M.Lt[i,ta][:,:,None]*M.Ls[j,sb][:,None,:]))*fac
                    base=(i*(N-1)+N-d-1)*4
                    for x in range(2):
                        for y in range(2): R2.append(base+2*x+y);C2.append(cols);V2.append(X[:,x,y])
        f=lambda R,C,V,n:sp.csc_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,off))
        return f(R,C,V,M.nB+M.nT),f(R2,C2,V2,M.nI)
    def price(M,groups,yeq,yub):
        N=M.N;n2=2*N;Y=yeq[:M.nB].reshape(n2,N-1,3,3);T=yeq[M.nB:];U=yub.reshape(n2,N-1,2,2)
        I=np.arange(n2)[:,None];Dd=np.arange(1,N)[None];J=(I+Dd)%n2;J2=(I-Dd)%n2
        D1=np.einsum('iax,idxy,idby->idab',M.Et,Y,M.Es[J],optimize=True);Dp=np.einsum('iax,idxy,idby->idab',M.Ut,U,M.Us[J2],optimize=True);Dm=np.einsum('iax,idxy,idby->idab',M.Lt,U,M.Ls[J2],optimize=True);out=[]
        for K,pat,cell,typ in groups:
            v=np.zeros(len(cell))
            for q in M.pairs(K,pat,cell,typ):
                if q[0]=='tri': v+=T[q[1]+(0 if q[2] else n2)];continue
                _,i,j,d,ta,sb,fl,sg,fac=q;z=sg*D1[i,d-1,ta,sb] if fl==0 else (Dp if sg>0 else -Dm)[i,N-d-1,ta,sb]
                v+=z if fac is None else z*fac
            out.append(-v)
        return out
def groups3(N): return [x for x in columns(N,'ZYA') if len(x[1])<=1]
def cg3(phi,N,tmax=50,mix=1.0,th=None,start=6000,nadd=4000,seed=0,big=3.,verbose=1,lamstop=.7,init=None,crit=1e-7):
    rng=np.random.default_rng(seed);t0=time.time();th=nodes(phi,N,mix) if th is None else th;M=M3(phi,th);gr=groups3(N);sizes=[len(x[2]) for x in gr];tot=sum(sizes)
    sc=np.r_[np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9),M.rhs[M.nB:]];ne=len(M.ue);ni=len(M.ui);rs=1/sc[M.ue];ci=1/M.cap[M.ui];be=rs*([email redacted]);cp=ci*([email redacted]);cs=np.median(M.cap)
    sel=init or [np.sort(rng.choice(n,min(n,150+int(start*n/tot)),replace=False)) for n in sizes];it=0;pairg=np.array([len(x[1])>0 for x in gr])
    Se=sp.diags(rs)@M.Fe;Si=sp.diags(ci)@M.Fi
    while True:
        A,B=M.build(gr,sel);n=A.shape[1];csv=np.concatenate([np.full(len(ix),1. if p else cs) for ix,p in zip(sel,pairg)]);S=sp.diags(csv)
        Aeq=sp.hstack([Se@A@S,sp.eye(ne),-sp.eye(ne),sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([Si@B@S,sp.csc_matrix((ni,2*ne)),sp.csc_matrix(-cp[:,None])]).tocsc()
        r=linprog(np.r_[np.zeros(n),np.full(2*ne,big),1.],A_ub=Aub,b_ub=np.zeros(ni),A_eq=Aeq,b_eq=be,bounds=[(0,None)]*(n+2*ne+1),method='highs-ipm',options=dict(time_limit=max(5,tmax+15-(time.time()-t0))))
        if r.x is None: print(phi,N,'none',r.message,flush=True);return None
        art=r.x[n:-1].sum();lam=r.x[-1]
        rc=M.price(gr,[email redacted],[email redacted]);rc=[x*(1. if p else cs) for x,p in zip(rc,pairg)];mn=min(x.min() for x in rc);neg=sum((x<-crit).sum() for x in rc);it+=1
        if verbose: print('phi',phi,'N',N,'it',it,'n',n,'art',round(art,5),'lam',round(lam,4),'minrc',round(mn,3),'neg',neg,'t',round(time.time()-t0,1),flush=True)
        if (art<1e-7 and lam<lamstop) or mn>-crit or time.time()-t0>tmax: return M,gr,sel,r.x[:n]*csv,art,lam
        x=r.x[:n];p=0;new=[];allrc=np.concatenate(rc);k=min(nadd,neg);thr=np.partition(allrc,k-1)[k-1];pr=min(1,nadd/max(neg,1))
        for q,ix in enumerate(sel):
            xx=x[p:p+len(ix)];p+=len(ix);keep=ix[(xx>1e-10)|(rc[q][ix]<.03)] if len(ix) else ix
            m=rc[q]<-crit;w=np.clip(rc[q]/mn,0,1);rand=np.nonzero(m&(rng.random(len(m))<pr*w*3))[0]
            new.append(np.union1d(np.union1d(keep,np.nonzero(rc[q]<=thr)[0][:nadd]),rand))
        sel=new
if __name__=='__main__': cg3(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),mix=float(sys.argv[4]),lamstop=float(sys.argv[5]))
E
export OMP_NUM_THREADS=1; for a in ".785398163 8 40 1 .7" ".785398163 9 40 1 .5" ".5 9 40 1 .7" ".5 10 40 1 .5" ".3 10 40 1 .7" ".3 11 40 1 .7" ".2 11 40 1 .7" ".2 12 40 1 .7" ".1 12 40 1 .7"; do timeout 80 /TOOLS/python3 work/lp3.py $a >"work/l3_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/l3_*.log; do tail -n 1 $f|cut -c1-150; done; date -u

description:
Test the simplified certificate LP with one pair element per walk and mirror folding
````

### TOOL RESULT  2026-12-31T10:23:35

````
Thu Dec 31 10:23:23 UTC 2026
phi 0.1 N 12 it 1 n 7194 art 0.0 lam 0.0372 minrc -591286.531 neg 151157 t 11.2
phi 0.2 N 11 it 1 n 7196 art -0.0 lam 0.011 minrc -86136.886 neg 82024 t 1.6
phi 0.2 N 12 it 1 n 7194 art 0.0 lam 0.0367 minrc -151924.625 neg 158381 t 8.5
phi 0.3 N 10 it 1 n 7196 art 0.0 lam 0.0172 minrc -39684.121 neg 31655 t 3.7
phi 0.3 N 11 it 1 n 7196 art 0.0 lam 0.0173 minrc -46045.488 neg 76868 t 5.2
phi 0.5 N 10 it 1 n 7196 art 0.0 lam 0.0303 minrc -21309.559 neg 33140 t 3.5
phi 0.5 N 9 it 1 n 7194 art 0.0 lam 0.0322 minrc -10966.396 neg 9519 t 0.9
phi 0.785398163 N 8 it 1 n 7196 art 0.0 lam -0.0 minrc -6755.932 neg 64 t 0.5
phi 0.785398163 N 9 it 1 n 7194 art 0.0 lam -0.0 minrc -12288.963 neg 308 t 0.6
Thu Dec 31 10:23:35 UTC 2026
````

## ASSISTANT  2026-12-31T10:23:40

λ dropped suspiciously low, so I need to check the mirror folding before trusting it.

### TOOL CALL Bash  2026-12-31T10:23:43

````
command:
cd /WORK; cat > work/t4.py <<'E'
import sys;sys.path.insert(0,'work');from lp3 import *
N=8;phi=.4;M=M3(phi,nodes(phi,N))
def chk(v,f,name):
    s=np.zeros(f.max()+1);c=np.bincount(f);s=np.bincount(f,v);print(name,'orbits',np.bincount(c),'max asym',abs(v-(s/c)[f]).max(),'max',abs(v).max())
chk(M.rhs,M.fe,'rhs');chk(M.cap,M.fi,'cap')
o=cg3(phi,N,30,lamstop=.7);M,gr,sel,x,art,lam=o;A,B=M.build(gr,sel)
re=M.Fe@([email redacted]);print('folded eq res',abs(re).max(),'max cap ratio',((M.Fi@(B@x))/([email redacted])).max())
p=0
for (K,pat,c,t),ix in zip(gr,sel): print(K,pat,'w',x[p:p+len(ix)].sum().round(5),end=' | ');p+=len(ix)
E
timeout 60 /TOOLS/python3 work/t4.py

description:
Verify mirror symmetry of the data and the folded solution
````

### TOOL RESULT  2026-12-31T10:23:45

````
rhs orbits [  0   0 520] max asym 0.0016314391881980313 max 1.0
cap orbits [  0   0 224] max asym 2.905661822261152e-16 max 0.008131919121413998
phi 0.4 N 8 it 1 n 7196 art 0.0 lam 0.0361 minrc -7098.344 neg 2139 t 1.9
folded eq res 4.107825191113079e-15 max cap ratio 0.03609912545991592
Z () w 0.0417 | Z ((0, 1),) w 2.91827 | Z ((1, 2),) w 6.01902 | Z ((2, 3),) w 3.17423 | Z ((3, 4),) w 9.98098 | Z ((4, 5),) w 2.26957 | A () w 0.00087 | A ((0, 1),) w 7.63793 |
````

## ASSISTANT  2026-12-31T10:23:59

The mirror maps K to −K on that region (near and far corners swap), so the folding needs a sign. I'll fix it with a symmetric basis.

### TOOL CALL Bash  2026-12-31T10:24:04

````
command:
cd /WORK; cat > work/patch2.py <<'E'
s=open('work/lp3.py').read()
s=s.replace("E[:,3,2]=1;E[:,3,:2]=kk","E[:,3,2]=1;E[:,3,:2]=kk/2;E[:,2,:2]=-kk/2")
s=s.replace("tri=np.r_[M.nB+np.minimum(ii,(-1-ii)%n2),M.nB+n2+np.minimum(ii,(-1-ii)%n2)]","tri=np.r_[M.nB+ii,M.nB+(-1-ii)%n2]")
s=s.replace("f=np.r_[f,tri];M.ue","sgn=np.r_[np.where((r<=rm).ravel(),1.,-1.),np.ones(2*n2)];f=np.r_[f,tri];M.ue")
s=s.replace("M.Fe=sp.csr_matrix((np.ones(len(M.fe)),","M.Fe=sp.csr_matrix((sgn,")
open('work/lp3.py','w').write(s)
t=open('work/t4.py').read().replace("chk(M.rhs,M.fe,'rhs')","u=M.Fe.T@([email redacted])/2;print('asym rhs',abs(u-M.rhs).max())");open('work/t4.py','w').write(t)
E
python3 -I work/patch2.py;export OMP_NUM_THREADS=1; timeout 60 /TOOLS/python3 work/t4.py|tail -n 5
for a in ".785398163 8 40 1 .7" ".785398163 9 40 1 .5" ".5 9 40 1 .7" ".5 10 40 1 .5" ".3 10 40 1 .7" ".3 11 40 1 .7" ".2 11 40 1 .7" ".2 12 40 1 .7" ".1 12 40 1 .7"; do timeout 80 /TOOLS/python3 work/lp3.py $a >"work/l3_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/l3_*.log; do tail -n 1 $f|cut -c1-150; done; date -u

description:
Fix the mirror folding, verify it, and rerun the certificate LPs
````

### TOOL RESULT  2026-12-31T10:25:15

````
phi 0.4 N 8 it 198 n 6247 art 1.79984 lam 2.2493 minrc -24248.657 neg 30570 t 29.7
phi 0.4 N 8 it 199 n 7974 art 1.79881 lam 2.2515 minrc -24637.948 neg 15889 t 29.9
phi 0.4 N 8 it 200 n 6251 art 1.79881 lam 2.2515 minrc -24249.947 neg 30409 t 30.0
folded eq res 0.026509492931745093 max cap ratio 2.251503686220649
Z () w 0.00409 | Z ((0, 1),) w 5.67831 | Z ((1, 2),) w 3.62768 | Z ((2, 3),) w 2.70551 | Z ((3, 4),) w 1.21763 | Z ((4, 5),) w 2.88843 | A () w 0.03847 | A ((0, 1),) w 16.11756 | phi 0.1 N 12 it 65 n 6647 art 73.53709 lam 58.9634 minrc -6351947.923 neg 368832 t 40.3
phi 0.2 N 11 it 111 n 6057 art 5.67293 lam 25.4328 minrc -461255.517 neg 341283 t 40.2
phi 0.2 N 12 it 68 n 6125 art 5.6303 lam 35.7949 minrc -442591.867 neg 533449 t 40.2
phi 0.3 N 10 it 119 n 7687 art -0.0 lam 1.9702 minrc -87778.934 neg 77351 t 40.1
phi 0.3 N 11 it 96 n 6638 art -0.0 lam 3.4766 minrc -113064.148 neg 269725 t 40.4
phi 0.5 N 10 it 1 n 7196 art -0.0 lam 0.4336 minrc -25678.654 neg 57885 t 1.0
phi 0.5 N 9 it 1 n 7194 art -0.0 lam 0.4879 minrc -20284.108 neg 19024 t 0.8
phi 0.785398163 N 8 it 2 n 5971 art -0.0 lam 0.4495 minrc -11452.978 neg 17258 t 1.0
phi 0.785398163 N 9 it 1 n 7194 art 0.0 lam 0.3525 minrc -12693.801 neg 5279 t 0.9
Thu Dec 31 10:25:15 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:25:28

````
command:
cd /WORK; cat > work/patch3.py <<'E'
s=open('work/lp3.py').read()
s=s.replace("def groups3(N)","""def norms(M,groups):
    N=M.N;n2=2*N;se=1/np.abs(M.rhs[:M.nB].reshape(n2,N-1,9)).max(2);sb=1/M.cap.reshape(n2,N-1,4).min(2);out=[]
    mm=np.ones((n2,4));mm[:,2]=M.mu;mm[:,3]=M.muf;mn=np.ones((n2,4));mn[:,2]=M.mu;mn[:,3]=np.roll(M.muf,N)
    for K,pat,cell,typ in groups:
        v=np.full(len(cell),1. if pat else 0.)
        for q in M.pairs(K,pat,cell,typ):
            if q[0]=='tri': continue
            _,i,j,d,ta,sb_,fl,sg,fac=q;z=(se[i,d-1] if fl==0 else sb[i,N-d-1])*mm[i,ta]*mn[j,sb_]
            if fac is not None: z=z*fac
            v+=z if (fl==0 or sg>0) else .3*z
        out.append(v)
    return out
def groups3(N)""")
s=s.replace("sel=init or [np.sort(rng.choice(n,min(n,150+int(start*n/tot)),replace=False)) for n in sizes]","nr=norms(M,gr);sel=init or [np.sort(rng.choice(n,min(n,150+int(start*n/tot)),replace=False,p=(v**-1.5)/(v**-1.5).sum())) for n,v in zip(sizes,nr)]")
s=s.replace("csv=np.concatenate([np.full(len(ix),1. if p else cs) for ix,p in zip(sel,pairg)])","csv=np.concatenate([1/v[ix] for ix,v in zip(sel,nr)])")
s=s.replace("rc=[x*(1. if p else cs) for x,p in zip(rc,pairg)]","rc=[x/v for x,v in zip(rc,nr)]")
s=s.replace("crit=1e-7","crit=1e-6")
open('work/lp3.py','w').write(s)
E
python3 -I work/patch3.py;export OMP_NUM_THREADS=1
for a in ".5 9 40 1 .3" ".3 9 40 1 .7" ".3 10 40 1 .7" ".3 11 40 1 .7" ".2 10 40 1 .7" ".2 11 40 1 .7" ".2 12 40 1 .7" ".1 11 40 1 .7" ".1 12 40 1 .7" ".1 13 40 1 .7"; do timeout 80 /TOOLS/python3 work/lp3.py $a >"work/l3_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/l3_*40_1*.log; do tail -n 1 $f|cut -c1-150; done; date -u

description:
Normalise columns in the column generation and retest small angles
````

### TOOL RESULT  2026-12-31T10:26:09

````
phi 0.1 N 11 it 114 n 5876 art 232.47896 lam 20.2758 minrc -511380.903 neg 313086 t 40.1
phi 0.1 N 12 it 70 n 5998 art 272.15732 lam 15.5152 minrc -702806.738 neg 637837 t 40.3
phi 0.1 N 13 it 43 n 6681 art 294.23891 lam 13.0451 minrc -828228.151 neg 1046646 t 40.3
phi 0.2 N 10 it 167 n 6644 art 147.32763 lam 7.6018 minrc -32234.966 neg 128743 t 40.2
phi 0.2 N 11 it 109 n 6676 art 146.69104 lam 6.8099 minrc -43181.785 neg 257068 t 40.0
phi 0.2 N 12 it 67 n 6572 art 168.07455 lam 6.3363 minrc -53752.244 neg 505670 t 40.1
phi 0.3 N 10 it 167 n 6160 art 43.78831 lam 5.8454 minrc -9363.998 neg 149521 t 40.1
phi 0.3 N 11 it 111 n 6241 art 45.9051 lam 7.7391 minrc -11514.475 neg 247146 t 40.0
phi 0.3 N 9 it 202 n 6290 art 46.6706 lam 6.1884 minrc -6924.32 neg 59811 t 40.0
phi 0.5 N 10 it 1 n 7196 art -0.0 lam 0.4336 minrc -25678.654 neg 57885 t 1.0
phi 0.5 N 9 it 4 n 12266 art -0.0 lam 0.2525 minrc -1436.873 neg 18730 t 3.8
phi 0.5 N 9 it 1 n 7194 art -0.0 lam 0.4879 minrc -20284.108 neg 19024 t 0.8
phi 0.785398163 N 8 it 2 n 5971 art -0.0 lam 0.4495 minrc -11452.978 neg 17258 t 1.0
phi 0.785398163 N 9 it 1 n 7194 art 0.0 lam 0.3525 minrc -12693.801 neg 5279 t 0.9
Thu Dec 31 10:26:09 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:26:18

````
command:
cd /WORK; cat > work/t5.py <<'E'
import sys;sys.path.insert(0,'work');from lp3 import *
N=8;phi=.4;M=M3(phi,nodes(phi,N));gr=groups3(N);rng=np.random.default_rng(1);nr=norms(M,gr)
sel=[np.sort(rng.choice(len(x[2]),min(200,len(x[2])),replace=False)) for x in gr];A,B=M.build(gr,sel)
ye=rng.normal(size=A.shape[0]);yu=rng.normal(size=B.shape[0]);p=M.price(gr,ye,yu);off=0
sc=np.r_[np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9),M.rhs[M.nB:]]
Ab=abs(sp.diags(1/sc)@A).max(0).toarray().ravel();Bb=abs(sp.diags(1/M.cap)@B).max(0).toarray().ravel()
for q,(g,ix) in enumerate(zip(gr,sel)):
    c=slice(off,off+len(ix));off+=len(ix);print(g[0],g[1],'err',abs(p[q][ix]+A[:,c].T@ye+B[:,c].T@yu).max().round(12),'A/nr',(Ab[c]/nr[q][ix]).max().round(3),'B/nr',(Bb[c]/nr[q][ix]).max().round(3),'nr range',nr[q].min().round(2),nr[q].max().round(1))
E
timeout 60 /TOOLS/python3 work/t5.py

description:
Check pricing and column norms of the new LP
````

### TOOL RESULT  2026-12-31T10:26:18

````
Z () err 0.0 A/nr 0.315 B/nr 0.613 nr range 11939.95 18116.9
Z ((0, 1),) err 0.0 A/nr 541.254 B/nr 0.625 nr range 4.5 54.5
Z ((1, 2),) err 0.0 A/nr 554.617 B/nr 0.632 nr range 4.5 54.5
Z ((2, 3),) err 0.0 A/nr 606.671 B/nr 0.634 nr range 4.5 54.5
Z ((3, 4),) err 0.0 A/nr 607.981 B/nr 0.624 nr range 4.5 54.5
Z ((4, 5),) err 0.0 A/nr 607.981 B/nr 0.632 nr range 4.5 54.5
A () err 0.0 A/nr 0.318 B/nr 0.351 nr range 8115.33 34253.6
A ((0, 1),) err 0.0 A/nr 370.477 B/nr 0.372 nr range 10.45 36.6
````

### TOOL CALL Bash  2026-12-31T10:26:26

````
command:
cd /WORK; cat > work/patch4.py <<'E'
s=open('work/lp3.py').read()
s=s.replace("sc=np.r_[np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9),M.rhs[M.nB:]]","z=np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9).reshape(-1,3,3);z[:,2,:]=1;z[:,:,2]=1;sc=np.r_[z.ravel(),M.rhs[M.nB:]]")
open('work/lp3.py','w').write(s)
E
python3 -I work/patch4.py;export OMP_NUM_THREADS=1
for a in ".5 9 41 1 .3" ".3 9 41 1 .7" ".3 10 41 1 .7" ".3 11 41 1 .7" ".2 10 41 1 .7" ".2 11 41 1 .7" ".2 12 41 1 .7" ".1 11 41 1 .7" ".1 12 41 1 .7" ".1 13 41 1 .7"; do timeout 80 /TOOLS/python3 work/lp3.py $a >"work/l3_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/l3_*41_1*.log; do tail -n 1 $f|cut -c1-150; done; date -u

description:
Fix row scaling and retest small angles
````

### TOOL RESULT  2026-12-31T10:27:08

````
phi 0.1 N 11 it 63 n 7172 art 1.49124 lam 9.0305 minrc -3.949 neg 176579 t 41.5
phi 0.1 N 12 it 46 n 7927 art 1.04065 lam 9.5654 minrc -5.401 neg 349162 t 41.3
phi 0.1 N 13 it 31 n 8561 art 1.09202 lam 11.954 minrc -6.681 neg 775365 t 41.8
phi 0.2 N 10 it 77 n 8985 art 0.0 lam 2.732 minrc -2.393 neg 101930 t 41.5
phi 0.2 N 11 it 57 n 8273 art 0.0 lam 2.6422 minrc -1.741 neg 218975 t 41.6
phi 0.2 N 12 it 42 n 7785 art 0.0 lam 3.1369 minrc -4.815 neg 450754 t 41.4
phi 0.3 N 10 it 82 n 8507 art 0.0 lam 1.4157 minrc -3.33 neg 113540 t 41.2
phi 0.3 N 11 it 59 n 8473 art -0.0 lam 1.4703 minrc -2.074 neg 252035 t 41.5
phi 0.3 N 9 it 96 n 8650 art 0.0 lam 1.3122 minrc -2.688 neg 41420 t 41.0
phi 0.5 N 9 it 4 n 12439 art 0.0 lam 0.2561 minrc -0.803 neg 17972 t 3.7
Thu Dec 31 10:27:08 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:27:17

````
command:
cd /WORK; sed -i 's/(rc\[q\]\[ix\]<.03)/(rc[q][ix]<.6)/; s/return M,gr,sel,r.x\[:n\]\*csv,art,lam/return M,gr,sel,r.x[:n]*csv,art,lam,[email redacted],[email redacted]/' work/lp3.py
cat > work/t6.py <<'E'
import sys;sys.path.insert(0,'work');from lp3 import *
phi,N=float(sys.argv[1]),int(sys.argv[2]);o=cg3(phi,N,40,lamstop=.5,verbose=0,nadd=8000);M,gr,sel,x,art,lam,ye,yu=o
print('phi',phi,'N',N,'art',round(art,4),'lam',round(lam,4));print('theta deg',np.degrees(M.g.th))
z=yu*M.cap;f=np.zeros(len(M.ui));f=np.bincount(M.fi,z);k=np.argsort(f)[:10]
for q in k:
    r=M.ui[q];i,d,t=r//4//(N-1),(r//4)%(N-1)+1,r%4;print('t cell',i,'e',t//2,'s cell',i-d,'f',t%2,'dual',f[q].round(3),'cap/s2',(M.cap[r]/np.sin(phi)**2).round(4))
p=0
for (K,pat,c,t),ix in zip(gr,sel):
    xx=x[p:p+len(ix)];p+=len(ix);j=np.argsort(-xx)[:3];print(K,pat,'w',xx.sum().round(5),[(c[ix[q]]-0).tolist()+t[ix[q]].tolist() for q in j])
E
export OMP_NUM_THREADS=1;P=/TOOLS/python3;for a in ".3 9" ".2 10" ".1 11" ".1 10"; do timeout 90 $P work/t6.py $a > "work/t6_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; cat work/t6_.3_9.log; head -14 work/t6_.1_11.log; head -1 work/t6_.2_10.log work/t6_.1_10.log

description:
Show which capacity constraints bind at small angles
````

### TOOL RESULT  2026-12-31T10:28:13

````
phi 0.3 N 9 art 0.0 lam 0.9854
theta deg [ 0.      7.7018 17.0547 27.6951 39.1408 50.8592 62.3049 72.9453 82.2982 90.    ]
t cell 1 e 0 s cell 0 f 0 dual -0.109 cap/s2 0.0018
t cell 1 e 0 s cell 0 f 1 dual -0.104 cap/s2 0.0017
t cell 2 e 0 s cell 1 f 0 dual -0.059 cap/s2 0.0036
t cell 4 e 0 s cell -4 f 0 dual -0.059 cap/s2 0.001
t cell 4 e 1 s cell -4 f 0 dual -0.057 cap/s2 0.0009
t cell 1 e 1 s cell 0 f 0 dual -0.056 cap/s2 0.0019
t cell 1 e 1 s cell 0 f 1 dual -0.055 cap/s2 0.0018
t cell 2 e 0 s cell 1 f 1 dual -0.055 cap/s2 0.0033
t cell 5 e 0 s cell -3 f 1 dual -0.044 cap/s2 0.002
t cell 5 e 1 s cell -3 f 1 dual -0.043 cap/s2 0.002
Z () w 0.00174 [[13, 16, 17, 18, 20, 21, 0, 1, 1, 0, 1, 1], [3, 4, 5, 8, 9, 10, 1, 1, 0, 0, 0, 1], [14, 16, 17, 18, 21, 22, 0, 1, 1, 1, 0, 0]]
Z ((0, 1),) w 13.83082 [[17, 17, 18, 20, 24, 25, 2, 2, 0, 0, 0, 0], [15, 15, 16, 17, 21, 22, 2, 2, 0, 0, 0, 1], [17, 17, 18, 20, 24, 25, 2, 2, 0, 0, 1, 1]]
Z ((1, 2),) w 1.63786 [[11, 12, 12, 13, 16, 19, 1, 3, 3, 0, 0, 1], [9, 10, 10, 12, 13, 17, 1, 3, 3, 0, 0, 1], [12, 13, 13, 14, 17, 20, 1, 3, 3, 0, 0, 1]]
Z ((2, 3),) w 2.09341 [[4, 6, 7, 7, 8, 9, 1, 1, 2, 2, 0, 0], [2, 5, 6, 6, 7, 8, 1, 0, 2, 2, 0, 0], [5, 6, 7, 7, 9, 10, 0, 1, 2, 2, 0, 1]]
Z ((3, 4),) w 0.39729 [[12, 16, 18, 19, 19, 20, 0, 0, 0, 3, 3, 0], [1, 3, 5, 6, 6, 7, 1, 1, 1, 3, 3, 0], [3, 4, 6, 8, 8, 9, 1, 1, 1, 3, 3, 0]]
Z ((4, 5),) w 0.04062 [[17, 18, 19, 21, 24, 24, 0, 0, 0, 1, 2, 2], [0, 3, 4, 6, 7, 7, 0, 0, 0, 1, 2, 2], [17, 20, 21, 24, 25, 25, 0, 1, 0, 0, 2, 2]]
A () w 0.0263 [[4, 6, 8, 9, 10, 12, 1, 0, 1, 1, 1, 0], [7, 8, 10, 11, 12, 13, 0, 0, 1, 1, 1, 0], [5, 6, 7, 8, 9, 13, 0, 0, 0, 0, 1, 1]]
A ((0, 1),) w 18.0 [[3, 3, 4, 6, 8, 11, 2, 2, 0, 1, 1, 0], [8, 8, 9, 11, 15, 16, 2, 2, 0, 1, 0, 1], [12, 12, 15, 17, 19, 20, 2, 2, 1, 0, 0, 1]]
0.1 11 none Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None)
Traceback (most recent call last):
  File "/WORK/work/t6.py", line 2, in <module>
    phi,N=float(sys.argv[1]),int(sys.argv[2]);o=cg3(phi,N,40,lamstop=.5,verbose=0,nadd=8000);M,gr,sel,x,art,lam,ye,yu=o
                                                                                             ^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: cannot unpack non-iterable NoneType object
==> work/t6_.2_10.log <==
phi 0.2 N 10 art -0.0 lam 1.8174

==> work/t6_.1_10.log <==
phi 0.1 N 10 art 3.1698 lam 5.8768
````

## ASSISTANT  2026-12-31T10:28:31

Small angles need finer grids. I'll run a sweep over grid size and shape in the background with a longer time limit, and write up the verification theory in the meantime.

### TOOL CALL Bash  2026-12-31T10:28:35

````
command:
cd /WORK; date -u; cat > work/sweep.sh <<'E'
export OMP_NUM_THREADS=1;P=/TOOLS/python3
cat > work/t7.py <<'F'
import sys;sys.path.insert(0,'work');from lp3 import *
phi,N,T,mix=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);cg3(phi,N,T,mix=mix,lamstop=.5,nadd=int(sys.argv[5]))
F
for a in ".3 10 170 1 8000" ".3 11 170 1 8000" ".3 12 170 1 8000" ".3 10 170 5 8000" ".3 10 170 0 8000" ".2 11 170 1 8000" ".2 12 170 1 8000" ".2 13 170 1 8000" ".2 11 170 5 8000" ".1 13 170 1 8000" ".1 12 170 4 8000"; do $P work/t7.py $a > "work/sw_${a// /_}.log" 2>&1 & done; wait
E
bash work/sweep.sh

description:
Sweep grid sizes and shapes in the background

timeout:
300000

run_in_background:
True
````

### TOOL RESULT  2026-12-31T10:28:35

````
Command running in background with ID: btvtpy6kk. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-31T10:28:40

````
command:
cd /WORK; cat >> notes.md <<'E'
## VERIFICATION THEORY (one window [phi_l,phi_h], fixed theta grid, fixed data w (pair walks), y (single walks))
1. K/4 on full cell pair = sum k p q exact. Triangles N_i,F_i with density |K|/4 (need K>0 on N_i, K<0 on F_i).
2. Pair walks: weight w (rational) times |K|/4 on triangle times unit p,q. Integer constraints: sum_N(i) w=1, sum_F(i) w=1; for each i and partner s-type: signed coefficient of m_i cancels between N_i and F_i walks; same for n.
3. residual on p x q: r = k - contributions(w,y), has zero marginals (each jump of each walk has zero net in B' ... with triangles) and zero winding, so r = sum of elementary rectangles, realised by A or A' walks of single type: cost in B only.
4. B: contributions(+ upper bound U p, - lower L p) + correction cost <= k coefficientwise.
5. mass 1 automatic. 
E
sed -n 1,20p out/log.md | cut -c1-200; wc -l out/log.md out/sources.md; python3 -I /TOOLS/list_issues.py PC-91359 2>&1 | cut -c1-180 | head -20

description:
Record the verification theory and rerun the public issue check
````

### TOOL RESULT  2026-12-31T10:28:41

````
# Log
- 2026-12-29 22:36 UTC. Started. Read the problem entry, the proposal and the source passages.
- 2026-12-29 22:43 UTC. Linear programs over CHSH-saturating strategies done (up to five quadruples per party). No counterexample. Found the walk description of these strategies. First isotropic run w
- 2026-12-29 22:44 UTC. Wrote the plan.

## 2026-12-31 09:16 UTC Prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and the web. No public proof of the full disk for all lists was found. Partial results are public: an arc near c=s, the disc of ra
   7 out/log.md
  18 out/sources.md
  25 total
#14906 by misterjac, 2026-12-30T09:43:00Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Planar Bell locality with four settings versus any finite list
  Result: For every $c^2+s^2\le1$ the stated correlations are local when one list has at most four entries. Thus a counterexample needs at least five settings on **both** sides. We

#14888 by ing-mattioni, 2026-12-30T09:04:39Z, labels solution,type:solution,no-checker,accepted
  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) and a closed-form region of radi
  Result: For reals c, s and finite lists of angles, E_ij = c cos α_i cos β_j + s sin α_i sin β_j. Loc is the set of pairs (c, s) for which E is local for all lists; it lies in

#14638 by gitchw, 2026-12-30T04:00:09Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Bell locality on a near-isotropic CHSH boundary arc for all finite lists
  Result: Let $C=\max(|c|,|s|)$ and $S=\min(|c|,|s|)$. If $C^2+S^2\le1$ and $10000(C-S)\le C+S$, the correlation matrix in PC-91359 is in the convex hull of sign products for every

3 issue(s) name PC-91359
````

### TOOL CALL Bash  2026-12-31T10:29:24

````
command:
cd /WORK; cat >> notes.md <<'E'
- s->0 tube: homogeneous exact rectangle law exists: near corner density w=(b-1)+(2-b)u/2 (1<=b<=2), log extents independent with Laplace transform R, (1-R)^2=z/(z+b) (tail x^{-1/2}); one-sided version (1-R)=z/(z+p) = type I. Needs truncation at cusp ends and coupling to bulk/layer: not done. OBSTACLE for the full answer.
E
sleep 45; date -u; for f in work/sw_*.log; do tail -n 1 $f|cut -c1-150; done

description:
Record the tube law and check the sweep results
````

### TOOL RESULT  2026-12-31T10:30:09

````
Thu Dec 31 10:30:09 UTC 2026
phi 0.1 N 12 it 12 n 85598 art 2.06066 lam 4.9319 minrc -0.034 neg 32651 t 64.5
phi 0.1 N 13 it 12 n 88489 art -0.0 lam 4.0102 minrc -0.014 neg 167138 t 83.6
phi 0.2 N 11 it 11 n 73592 art -0.0 lam 1.3361 minrc -0.0 neg 0 t 58.5
phi 0.2 N 11 it 12 n 65393 art 0.0 lam 1.7151 minrc -0.0 neg 0 t 63.0
phi 0.2 N 12 it 12 n 92743 art 0.0 lam 0.8693 minrc -0.003 neg 2104 t 81.1
phi 0.2 N 13 it 12 n 94918 art 0.0 lam 0.6431 minrc -0.002 neg 25182 t 86.5
phi 0.3 N 10 it 11 n 51009 art -0.0 lam 0.5392 minrc -0.0 neg 0 t 29.3
phi 0.3 N 10 it 10 n 51514 art 0.0 lam 0.5486 minrc -0.0 neg 0 t 29.2
phi 0.3 N 10 it 11 n 51338 art -0.0 lam 0.5874 minrc -0.0 neg 0 t 34.4
phi 0.3 N 11 it 6 n 50351 art -0.0 lam 0.3979 minrc -0.001 neg 14265 t 16.6
phi 0.3 N 12 it 7 n 59728 art 0.0 lam 0.348 minrc -0.002 neg 45802 t 26.3
````

## ASSISTANT  2026-12-31T10:30:17

Keeping more columns lets the LP converge to the optimum in about 10 iterations. λ falls quickly with N (at φ=0.2 it goes 1.34, 0.87, 0.64 for N=11, 12, 13). Next I'll tune the grid shape.

### TOOL CALL Bash  2026-12-31T10:30:22

````
command:
cd /WORK; sed -i 's/def nodes(phi,N,mix=1.0):/def nodes(phi,N,mix=1.0,X=1.0):/; s/s=np.sin(phi);x=np.linspace(0,np.pi\/2,400001);d=1\/(x+s)+1\/(np.pi\/2-x+s)+mix/s=np.sin(phi);x=np.linspace(0,np.pi\/2,400001);d=1\/(x+X*s)+1\/(np.pi\/2-x+X*s)+mix/' work/wcg.py; grep -c "X\*s" work/wcg.py
cat > work/t8.py <<'F'
import sys;sys.path.insert(0,'work');from lp3 import *
phi,N,T,mix,X=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]);cg3(phi,N,T,th=nodes(phi,N,mix,X),lamstop=.4,nadd=8000)
F
export OMP_NUM_THREADS=1;P=/TOOLS/python3
for a in ".2 10 60 0 1" ".2 10 60 0 .5" ".2 10 60 0 2" ".2 10 60 0 .25" ".2 10 60 -.5 1" ".2 10 60 0 1.5" ".1 11 60 0 1" ".1 11 60 0 .5" ".1 11 60 0 2" ".1 11 60 0 .25"; do timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1 & done; wait; for f in work/gr_*.log; do echo "$f $(tail -n 1 $f|cut -c1-130)"; done; date -u

description:
Compare grid shapes at two small angles
````

### TOOL RESULT  2026-12-31T10:31:37

````
1
[1]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[2]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[3]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[4]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[5]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[6]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[7]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[8]   Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[9]-  Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
[10]+  Done                    timeout 100 $P work/t8.py $a > "work/gr_${a// /_}.log" 2>&1
work/gr_.1_11_60_0_.25.log 0.1 11 none Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None)
work/gr_.1_11_60_0_.5.log phi 0.1 N 11 it 11 n 79949 art 0.0 lam 5.5752 minrc -0.0 neg 480 t 63.3
work/gr_.1_11_60_0_1.log phi 0.1 N 11 it 11 n 77627 art 0.0 lam 5.6944 minrc -0.0 neg 1436 t 61.7
work/gr_.1_11_60_0_2.log phi 0.1 N 11 it 13 n 77470 art 2.17847 lam 5.4648 minrc -0.0 neg 0 t 61.6
work/gr_.2_10_60_-.5_1.log phi 0.2 N 10 it 11 n 54193 art -0.0 lam 1.8281 minrc -0.0 neg 0 t 34.2
work/gr_.2_10_60_0_.25.log phi 0.2 N 10 it 11 n 47818 art 1.8376 lam 3.4713 minrc -0.0 neg 0 t 32.5
work/gr_.2_10_60_0_.5.log phi 0.2 N 10 it 16 n 55664 art -0.0 lam 1.9116 minrc -1.651 neg 408 t 63.9
work/gr_.2_10_60_0_1.5.log phi 0.2 N 10 it 9 n 51707 art -0.0 lam 1.8038 minrc -0.0 neg 0 t 27.4
work/gr_.2_10_60_0_1.log phi 0.2 N 10 it 9 n 53542 art 0.0 lam 1.8048 minrc -0.0 neg 0 t 24.3
work/gr_.2_10_60_0_2.log phi 0.2 N 10 it 20 n 48303 art 0.0 lam 3.4713 minrc -1.245 neg 1120 t 63.6
Thu Dec 31 10:31:37 UTC 2026
````

## ASSISTANT  2026-12-31T10:33:04

The scheme works down to φ≈0.2 with N=12–13. I'm now building the full pipeline: generator, exact integer constraints for the triangle walks, and an interval checker. First, the checker core.

### TOOL CALL Bash  2026-12-31T10:33:32

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## CERTIFICATE DETAILS (10:3x)
rho=s/c. Closed forms: k_{ie,jf}=1/4 tan(da_i/2) tan(db_j/2) Khat(i+e,j+f), Khat(i,j)=(cs/P_i)(P_j cos d+Q_j sin d), d=th_i-th_j.
ratio m_i/p0 = 1/4 P_{i+1}(1-cos da_i) * [P sin d+Q cos d-Q(t)]/sin d, decreasing in d (chord slope of a norm), U at d->0, L at d=full. Same for others. mu_i=1/4(F(i+1,i+1)-F(i,i+1)+E_i), E_i=int_cell c^2s^2Q/P^3 (monotone on quarter, Riemann).
Correction: r in cycle space, c=C r, rectangles by A (c>0) or A'(c<0), winding by evenly spread Z with base weight in y so its coefficient may be negative. Neumann bound for float C.
LP facts: keep columns -> optimum in 10 its. lam*(phi=.2)=1.34(N=11),.87(12),.64(13); phi=.3: .54(10),.40(11). grid X=1,mix=0 best. phi=.1: 5.6(11),4.0(13).
E
cat > out/verify_core.py <<'E'
E
rm out/verify_core.py
cat > work/core.py <<'E'
import numpy as np
# ---------- interval arrays: tuples (lo,hi) ----------
dn=lambda x:np.nextafter(x,-np.inf);up=lambda x:np.nextafter(x,np.inf)
def I(x): x=np.asarray(x,float);return (x,x)
def add(a,b): return dn(a[0]+b[0]),up(a[1]+b[1])
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3])))
def inv(a):
    assert np.all(a[0]>0);return dn(1/a[1]),up(1/a[0])
def div(a,b): return mul(a,inv(b))
def sqrt(a):
    assert np.all(a[0]>=0);return dn(np.sqrt(a[0])),up(np.sqrt(a[1]))
def ix(a,k): return a[0][k],a[1][k]
def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
def scal(a,x): return mul(a,I(x))
def isum(a,axis):
    # rigorous sum: float sum plus n*eps*sum|.|
    n=a[0].shape[axis];e=(n+2)*2.3e-16;l,h=a[0].sum(axis),a[1].sum(axis);m=np.maximum(np.abs(a[0]),np.abs(a[1])).sum(axis)*e*1.01+1e-300;return l-m,h+m
class Quant:
    """all kernel quantities on a theta grid tau[0]=0<tau[1]<..<tau[N-1] (tan of the nodes), rho in [ra,rb]"""
    def __init__(q,tau,ra,rb,M=200):
        N=len(tau);q.N=N;t=I(np.asarray(tau,float));one=I(np.ones(N));cs=inv(sqrt(add(one,mul(t,t))));sn=mul(t,cs)
        # nodes 0..4N-1 over 360 degrees plus one extra
        co=cat(cat(cat(cs,neg(sn)),neg(cs)),sn);si=cat(cat(cat(sn,cs),neg(sn)),neg(cs));co=cat(co,ix(co,slice(0,1)));si=cat(si,ix(si,slice(0,1)))
        # exact zeros/ones at the axis nodes
        for k,(x,y) in enumerate([(1,0),(0,1),(-1,0),(0,-1),(1,0)]):
            for v,z in ((co,x),(si,y)): v[0][k*N]=z;v[1][k*N]=z
        r=(np.float64(ra),np.float64(rb));c=inv(sqrt(add(I(1.),mul(r,r))));s=mul(r,c)
        c2,s2=mul(c,c),mul(s,s);csx=mul(c,s);C=sub(c2,s2);q.c,q.s=c,s
        x2,y2=mul(co,co),mul(si,si);x2=(np.maximum(x2[0],0),x2[1]);y2=(np.maximum(y2[0],0),y2[1])
        P=sqrt(add(mul(c2,x2),mul(s2,y2)));Q=np.roll(P[0][:-1],-N),np.roll(P[1][:-1],-N);Q=cat(Q,ix(Q,slice(0,1)));q.P,q.Q,q.co,q.si=P,Q,co,si
        n4=4*N;i=np.arange(n4)
        cd=lambda a,b:add(mul(ix(co,a),ix(co,b)),mul(ix(si,a),ix(si,b)));sd=lambda a,b:sub(mul(ix(si,a),ix(co,b)),mul(ix(co,a),ix(si,b)))  # cos,sin(th_a-th_b)
        Cd,Sd=cd(i+1,i),sd(i+1,i);q.Cd,q.Sd=Cd,Sd
        Pi,Pj,Qi,Qj=ix(P,i),ix(P,i+1),ix(Q,i),ix(Q,i+1);PP=mul(Pi,Pj)
        # alpha increments: sin = cs*sin(dth)/(PP'), cos = (c^2 co co' + s^2 si si')/(PP')
        dota=add(mul(c2,mul(ix(co,i),ix(co,i+1))),mul(s2,mul(ix(si,i),ix(si,i+1))));q.ta=div(mul(csx,Sd),add(PP,dota));q.omca=div(sub(PP,dota),PP)
        dotb=add(add(PP,mul(Qi,Qj)),I(np.zeros(n4)));dotb=mul(dotb,Cd);x=mul(sub(mul(Qi,Pj),mul(Pi,Qj)),Sd);dotb=add(dotb,x)
        crb=add(mul(add(PP,mul(Qi,Qj)),Sd),mul(sub(mul(Pi,Qj),mul(Qi,Pj)),Cd));q.tb=div(crb,add(I(np.ones(n4)),dotb));q.omcb=mul(crb,q.tb)
        # omca more stably: sin*tan(half)
        q.omca=mul(div(mul(csx,Sd),PP),q.ta)
        # node kernel Kh[i,j], i in 0..2N, j=i+d-(N), stored by j index mod 4N with sign from lift (exact since 360 periodic)
        a=np.arange(4*N+1)[:,None];b=np.arange(4*N+1)[None]
        cD=add(mul(ix(co,a),ix(co,b)),mul(ix(si,a),ix(si,b)));sD=sub(mul(ix(si,a),ix(co,b)),mul(ix(co,a),ix(si,b)))
        q.Kh=mul(mul(csx,inv(ix(P,a))),add(mul(ix(P,b),cD),mul(ix(Q,b),sD)))
        # F(a_i,b_j)= <T'a_i,b_j>, T'a=P u+(g/P) w, g=-C sin cos
        g=neg(mul(C,mul(co,si)));q.g=g;gP=div(g,P)
        Fm=lambda a,b:add(mul(ix(P,b),add(mul(ix(P,a),cd(b,a)),mul(ix(gP,a),sd(b,a)))),mul(ix(Q,b),sub(mul(ix(gP,a),cd(b,a)),mul(ix(P,a),sd(b,a)))))
        q.F=Fm
        # E_i = int over cell of e=c^2s^2 Q/P^3, monotone in each quarter
        n2=2*N;k=np.arange(n2);tt=np.r_[np.asarray(tau,float),np.inf];E=[np.zeros(n2),np.zeros(n2)]
        for m in range(N):
            # subdivision nodes in the cell by angle, rational via tan; use float angles, outward widths by exact algebra: points tan
            if m<N-1: x=np.linspace(np.arctan(tt[m]),np.arctan(tt[m+1]),M+1);tx=np.tan(x);tx[0]=tt[m];tx[-1]=tt[m+1];z=I(tx);cc=inv(sqrt(add(I(1.),mul(z,z))));ss=mul(z,cc)
            else: x=np.linspace(np.pi/2-np.arctan(tt[m]),0,M+1);tx=np.tan(x);z=I(tx);ss=inv(sqrt(add(I(1.),mul(z,z))));cc=mul(z,ss)
            if m==N-1:
                cc[0][0],cc[1][0],ss[0][0],ss[1][0]=co[0][m],co[1][m],si[0][m],si[1][m];cc[0][-1]=cc[1][-1]=0.;ss[0][-1]=ss[1][-1]=1.
            p2=add(mul(c2,mul(cc,cc)),mul(s2,mul(ss,ss)));q2=add(mul(c2,mul(ss,ss)),mul(s2,mul(cc,cc)));pp=sqrt(p2);e=div(mul(mul(c2,s2),sqrt(q2)),mul(pp,p2))
            sw=sub(mul(ix(ss,slice(1,None)),ix(cc,slice(0,-1))),mul(ix(cc,slice(1,None)),ix(ss,slice(0,-1))))   # sin of the sub-width
            # width w: sin w <= w <= sin w (1+sin^2 w/3)   (w<1/2)
            assert sw[1].max()<.4 and sw[0].min()>0
            wh=up(up(sw[1]*(1+sw[1]**2/3)));lo=isum(mul((sw[0],sw[0]),ix(e,slice(0,-1))),0)[0];hi=isum(mul((wh,wh),ix(e,slice(1,None))),0)[1]
            # e is increasing on [0,90], so left values are lower, right values upper
            E[0][m],E[1][m]=lo,hi;E[0][n2-1-m],E[1][n2-1-m]=np.nan,np.nan
        q.Ehalf=E
        q.sym=None
E
echo ok
````

### TOOL RESULT  2026-12-31T10:33:32

````
Thu Dec 31 10:33:32 UTC 2026
ok
````

### TOOL CALL Bash  2026-12-31T10:33:34

````
command:
cd /WORK; for f in work/sw_*.log; do echo "$f $(tail -n 1 $f|cut -c1-130)"; done; date -u; python3 -c "import numpy,sys;print(numpy.__version__,sys.version)" 2>&1|tail -1; nproc; uptime|cut -c1-120

description:
Read final sweep results and check the system python
````

### TOOL RESULT  2026-12-31T10:33:34

````
work/sw_.1_12_170_4_8000.log phi 0.1 N 12 it 16 n 102505 art 2.04184 lam 4.9643 minrc -0.0 neg 29 t 175.9
work/sw_.1_13_170_1_8000.log 0.1 13 none Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None)
work/sw_.2_11_170_1_8000.log phi 0.2 N 11 it 11 n 73592 art -0.0 lam 1.3361 minrc -0.0 neg 0 t 58.5
work/sw_.2_11_170_5_8000.log phi 0.2 N 11 it 12 n 65393 art 0.0 lam 1.7151 minrc -0.0 neg 0 t 63.0
work/sw_.2_12_170_1_8000.log phi 0.2 N 12 it 15 n 95648 art 0.0 lam 0.8691 minrc -0.0 neg 0 t 123.8
work/sw_.2_13_170_1_8000.log 0.2 13 none Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None)
work/sw_.3_10_170_0_8000.log phi 0.3 N 10 it 11 n 51009 art -0.0 lam 0.5392 minrc -0.0 neg 0 t 29.3
work/sw_.3_10_170_1_8000.log phi 0.3 N 10 it 10 n 51514 art 0.0 lam 0.5486 minrc -0.0 neg 0 t 29.2
work/sw_.3_10_170_5_8000.log phi 0.3 N 10 it 11 n 51338 art -0.0 lam 0.5874 minrc -0.0 neg 0 t 34.4
work/sw_.3_11_170_1_8000.log phi 0.3 N 11 it 6 n 50351 art -0.0 lam 0.3979 minrc -0.001 neg 14265 t 16.6
work/sw_.3_12_170_1_8000.log phi 0.3 N 12 it 7 n 59728 art 0.0 lam 0.348 minrc -0.002 neg 45802 t 26.3
Thu Dec 31 10:33:34 UTC 2026
2.3.4 3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0]
1
 10:33:34 up 30 days, 11:43,  3 users,  load average: 40.22, 45.44, 44.06
````

### TOOL CALL Bash  2026-12-31T10:33:59

````
command:
cd /WORK; cat > work/p5.py <<'E'
s=open('work/core.py').read()
a=s.index("            p2=add(mul(c2,mul(cc,cc))");b=s.index("        q.sym=None")
s=s[:a]+"""            p2=add(mul(c2,mul(cc,cc)),mul(s2,mul(ss,ss)));q2=add(mul(c2,mul(ss,ss)),mul(s2,mul(cc,cc)));pp=sqrt(p2);qq=sqrt(q2);cs2=mul(c2,s2)
            e1=div(mul(cs2,qq),mul(pp,p2));e2=div(mul(cs2,pp),mul(qq,q2))       # e on [0,90] (increasing), e(th+90) (decreasing)
            sw=sub(mul(ix(ss,slice(1,None)),ix(cc,slice(0,-1))),mul(ix(cc,slice(1,None)),ix(ss,slice(0,-1))))   # sin of the sub-width
            assert sw[1].max()<.4 and sw[0].min()>0
            w=(sw[0],up(up(sw[1]*up(1+up(sw[1]*sw[1])/3))))      # sin w <= w <= sin w (1+sin^2 w/3) for w<1/2
            L,R=slice(0,-1),slice(1,None)
            for e,lo,hi,m2 in ((e1,L,R,m),(e2,R,L,m+N)): E[0][m2]=isum(mul((w[0],w[0]),ix(e,lo)),0)[0];E[1][m2]=isum(mul((w[1],w[1]),ix(e,hi)),0)[1]
        q.E=(E[0],E[1])
        i=np.arange(n2);qt=lambda a:scal(a,.25)
        q.mu=qt(add(sub(Fm(i+1,i+1),Fm(i,i+1)),q.E));q.muf=qt(sub(sub(Fm(i+1,i+N),Fm(i,i+N)),neg(q.E)))
        hh=neg(g)   # <Tu,Tw> with T=diag(s,c): (c^2-s^2) sin cos = -g
        def rat(p0,q0,h,sd_,cd_,qe,pref):
            # sup = limit d->0 , inf = value at the full cell
            U=add(p0,div(h,q0));L_=add(p0,div(sub(mul(q0,cd_),qe),sd_));return mul(pref,U)[1],mul(pref,L_)[0]
        om=qt(ix(q.omca,i));sd_,cd_=ix(Sd,i),ix(Cd,i)
        q.m=rat(ix(P,i+1),ix(Q,i+1),ix(hh,i+1),sd_,cd_,ix(Q,i),mul(om,ix(P,i+1)))
        q.mf=rat(ix(P,i),ix(Q,i),neg(ix(hh,i)),sd_,cd_,ix(Q,i+1),mul(om,ix(P,i)))
        # s side: dual norm vh(b)=PQ-g=|T^2 b|
        vh=sub(mul(P,Q),g);bx=sub(mul(P,co),mul(Q,si));by=add(mul(P,si),mul(Q,co));s4,c4=mul(s2,s2),mul(c2,c2);dv=mul(sub(c4,s4),mul(bx,by))  # <T^2 b,T^2 Jb>
        omb=qt(ix(q.omcb,np.arange(4*N)));sb=mul(ix(q.tb,np.arange(4*N)),I(np.ones(4*N)));tb2=mul(sb,sb);sbn=div(scal(sb,2.),add(I(1.),tb2));cbn=div(sub(I(1.),tb2),add(I(1.),tb2))
        F0=Fm(i,i);q.n=(mul(ix(omb,i),sub(F0,div(ix(dv,i),ix(vh,i))))[1],mul(ix(omb,i),add(F0,div(sub(mul(ix(vh,i),ix(cbn,i)),ix(vh,i+1)),ix(sbn,i))))[0])
        # far: s in cell j=i+N, t from s-90 to th_{i+1}
        j=i+N;F1=neg(Fm(i+1,j+1));nfU=mul(ix(omb,j),add(F1,div(ix(dv,j+1),ix(vh,j+1))))[1];nfL=mul(ix(omb,j),add(F1,div(sub(mul(ix(vh,j+1),ix(cbn,j)),ix(vh,j)),ix(sbn,j))))[0]
        q.nf=(np.roll(nfU,N),np.roll(nfL,N))
        # sign of K on the triangles: tan(dth_i) < P/Q at the smallest value in the cell
        Pmin=np.minimum(P[0][i],P[0][i+1]);Qmax=np.maximum(Q[1][i],Q[1][i+1]);assert np.all(up(sd_[1]*Qmax)<dn(cd_[0]*Pmin)),'triangle sign'
        # blocks k[i,d+N-1? ] : kb[i,d,e,f] for s cell i+d, d=-(N-1)..N-1 stored at d+N
        ii=np.arange(n2)[:,None,None,None];dd=np.arange(-N,N)[None,:,None,None];e=np.arange(2)[None,None,:,None];f=np.arange(2)[None,None,None]
        jj=(ii+dd)%n4;K=ix(q.Kh,(ii+e,jj+f));q.kb=qt(mul(mul(ix(q.ta,ii+0*dd+0*e+0*f),ix(q.tb,jj+0*e+0*f)),K))
        q.kap=isum(isum(ix(q.kb,(slice(None),slice(N+1,None))),3),1)
        J=np.arange(n2)[:,None];D=np.arange(1,N)[None];z=isum(ix(q.kb,((J-D)%n2,D+N)),2) if False else isum((q.kb[0][(J-D)%n2,D+N],q.kb[1][(J-D)%n2,D+N]),2)
        q.lam=isum(z,1)
"""
open('work/core.py','w').write(s)
E
python3 -I work/p5.py
cat > work/t9.py <<'E'
import sys;sys.path.insert(0,'work');from lp3 import *;import core
for phi,N in ((.3,10),(.785,8),(.12,14)):
    th=nodes(phi,N,0);r=np.tan(phi);q=core.Quant(np.tan(th[:N]),r,r);M=M3(phi,th)
    def c(name,iv,v): print(name,'err',np.abs((iv[0]+iv[1])/2-v).max().round(9),'rel width',((iv[1]-iv[0])/np.abs(v).max()).max().round(9),end=' | ')
    c('mu',q.mu,M.mu);c('muf',q.muf,M.muf);c('kb',(q.kb[0][:,1:],q.kb[1][:,1:]),M.kb[:,1:]);c('kap',q.kap,M.kap);c('lam',q.lam,M.lam);print()
    for k in ('m','mf','n','nf'):
        o=getattr(q,k);b=M.b[k];print(k,'U margin',(o[0]/b[0]).min().round(5),(o[0]/b[0]).max().round(5),'L',(o[1]/b[1]).min().round(5),(o[1]/b[1]).max().round(5),end=' | ')
    print()
E
timeout 100 /TOOLS/python3 work/t9.py

description:
Finish the interval quantities and compare with the float geometry
````

### TOOL RESULT  2026-12-31T10:33:59

````
mu err 0.149937096 rel width 0.090089852 | muf err 0.149937096 rel width 0.090089852 | kb err 0.0 rel width 0.0 | kap err 0.0 rel width 0.0 | lam err 0.0 rel width 0.0 | 
m U margin 1.00016 1.00392 L 0.99664 0.99981 | mf U margin 1.00016 1.00392 L 0.99664 0.99981 | n U margin 1.00014 1.00327 L 0.99596 0.99978 | nf U margin 1.00014 1.00327 L 0.99596 0.99978 | 
mu err 0.054196833 rel width 3.7297e-05 | muf err 0.054196833 rel width 3.7297e-05 | kb err 0.0 rel width 0.0 | kap err 0.0 rel width 0.0 | lam err 0.0 rel width 0.0 | 
m U margin 1.00103 1.00132 L 0.9985 0.99886 | mf U margin 1.00103 1.00132 L 0.9985 0.99886 | n U margin 1.00103 1.00132 L 0.9985 0.99886 | nf U margin 1.00103 1.00132 L 0.9985 0.99886 | 
mu err 0.188515594 rel width 0.667075305 | muf err 0.188515594 rel width 0.667075305 | kb err 0.0 rel width 0.0 | kap err 0.0 rel width 0.0 | lam err 0.0 rel width 0.0 | 
m U margin 1.00002 1.00546 L 0.9959 0.99998 | mf U margin 1.00002 1.00546 L 0.9959 0.99998 | n U margin 1.00002 1.00419 L 0.99431 0.99997 | nf U margin 1.00002 1.00419 L 0.99431 0.99997 |
````

### TOOL CALL Bash  2026-12-31T10:34:27

````
command:
cd /WORK; cat > work/p6.py <<'E'
s=open('work/core.py').read()
# drop the E-integral part
a=s.index("        # E_i = int over cell");b=s.index("        i=np.arange(n2);qt=lambda a:scal(a,.25)")
s=s[:a]+"        n2=2*N\n"+s[b:]
s=s.replace("        q.mu=qt(add(sub(Fm(i+1,i+1),Fm(i,i+1)),q.E));q.muf=qt(sub(sub(Fm(i+1,i+N),Fm(i,i+N)),neg(q.E)))\n","")
s=s.replace("        # s side: dual norm","""        def mass(p,qv,h,pref,sdv,cdv):
            # int over the cell of (unit mass end density) * ratio, ratio decreasing in d, C(d)=1-cos(alpha gap) increasing
            tn=div(sdv,cdv);x=np.linspace(0,1,M+1)[None]*(tn[0]*(1-1e-15))[:,None];X=(x.copy(),x.copy());X[0][:,-1]=tn[0];X[1][:,-1]=tn[1]
            r1=inv(sqrt(add(I(1.),mul(X,X))));sx=mul(X,r1);ex=lambda v:(v[0][:,None],v[1][:,None]);p,qv,h,pref=map(ex,(p,qv,h,pref))
            q2=add(sub(mul(mul(qv,qv),mul(r1,r1)),scal(mul(h,mul(sx,r1)),2.)),mul(mul(p,p),mul(sx,sx)));qt_=sqrt(q2);p2=sub(I(1.),q2);pt=sqrt(p2)
            G=add(p,div(sub(scal(mul(h,r1),2.),mul(mul(p,p),sx)),add(mul(qv,r1),qt_)));rho=mul(pref,G)
            sa=div(mul(csx,sx),mul(p,pt));sa2=mul(sa,sa);sa2=(np.maximum(sa2[0],0),sa2[1]);Cc=div(sa2,add(I(1.),sqrt(sub(I(1.),sa2))));dC=sub(ix(Cc,(slice(None),slice(1,None))),ix(Cc,(slice(None),slice(0,-1))));dC=(np.maximum(dC[0],0),dC[1])
            tot=ix(Cc,(slice(None),-1));hi=isum(mul(ix(rho,(slice(None),slice(0,-1))),dC),1);lo=isum(mul(ix(rho,(slice(None),slice(1,None))),dC),1)
            return div(lo,tot)[0],div(hi,tot)[1]
        q.mu=mass(ix(P,i+1),ix(Q,i+1),ix(hh,i+1),mul(om,ix(P,i+1)),sd_,cd_);q.muf=mass(ix(P,i),ix(Q,i),neg(ix(hh,i)),mul(om,ix(P,i)),sd_,cd_)
        # s side: dual norm""")
open('work/core.py','w').write(s)
E
python3 -I work/p6.py; timeout 100 /TOOLS/python3 work/t9.py | grep mu

description:
Replace the triangle masses with a stable enclosure and recheck
````

### TOOL RESULT  2026-12-31T10:34:27

````
mu err 0.0 rel width 9.5487e-05 | muf err 0.0 rel width 9.5487e-05 | kb err 0.0 rel width 0.0 | kap err 0.0 rel width 0.0 | lam err 0.0 rel width 0.0 | 
mu err 1e-09 rel width 0.000582574 | muf err 1e-09 rel width 0.000582574 | kb err 0.0 rel width 0.0 | kap err 0.0 rel width 0.0 | lam err 0.0 rel width 0.0 | 
mu err 0.0 rel width 1.7025e-05 | muf err 0.0 rel width 1.7025e-05 | kb err 0.0 rel width 0.0 | kap err 0.0 rel width 0.0 | lam err 0.0 rel width 0.0 |
````

### TOOL CALL Bash  2026-12-31T10:35:09

````
command:
cd /WORK; date -u; python3 -I - <<'E'
s=open('work/lp3.py').read()
# base measure support: rhs shift
s=s.replace("lamstop=.7,init=None,crit=1e-6):","lamstop=.7,init=None,crit=1e-6,base=None,keepc=.6):")
s=s.replace("rs=1/sc[M.ue];ci=1/M.cap[M.ui];be=rs*([email redacted])","rs=1/sc[M.ue];ci=1/M.cap[M.ui];shift=np.zeros(ne);bsh=np.zeros(ni)\n    if base:\n        nr0=norms(M,gr);bsel,bx=base(M,gr,nr0,rng);bA,bB=M.build(gr,bsel);shift=M.Fe@(bA@bx);bsh=M.Fi@(bB@bx);M.base=(bsel,bx)\n    be=rs*([email redacted]-shift)")
s=s.replace("b_ub=np.zeros(ni),A_eq","b_ub=-ci*bsh,A_eq").replace("(rc[q][ix]<.6)","(rc[q][ix]<keepc)")
open('work/lp3.py','w').write(s)
E
cat > work/gen.py <<'E'
import sys;sys.path.insert(0,'work');from lp3 import *;import core
from fractions import Fraction as Fr
KC={'Z':0,'Y':1,'A':2,'B':3};KN='ZYAB'
def base_maker(nb,eta):
    def base(M,gr,nr,rng):
        sing=[q for q,g in enumerate(gr) if len(g[1])==0];sel=[np.zeros(0,int) for _ in gr];w=[]
        for q,g in enumerate(gr):
            if q in sing:
                n=len(g[2]);m=nb if g[0]=='A' else nb//4;p=nr[q]**-2.;ix_=np.sort(rng.choice(n,min(m,n),replace=False,p=p/p.sum()));sel[q]=ix_;w.append(eta/nr[q][ix_])
        return sel,np.concatenate(w)
    return base
def mirror(kind,cell,typ,N):
    # t cell i -> -1-i ; s cell j -> N-1-j ; reversed time order. returns kind code, cells, types in time order
    # reversed order of A (t s s t s t) is t s t s s t -> as time reversal. handled by generic matching below
    raise NotImplementedError
E
cat > work/t10.py <<'E'
import sys;sys.path.insert(0,'work');from lp3 import *
# find how a mirrored A walk looks as a B walk: compare signed pair measures
from walk_lp import pairinfo,walkinfo
def meas(kind,cell,N):
    W,res=pairinfo(kind);d={}
    for (a,b),(fl,sg) in res.items():
        i=cell[a]+N*W[a][1];j=cell[b]+N*W[b][1];D=(j-i)%N+(0 if fl==0 else -N);i%=2*N;d[(i,D)]=d.get((i,D),0)+sg
    return d
N=10
def mir(d): return {((-1-i)%(2*N),(N-D if D>0 else -N-D)):(-v if D>0 else v) for (i,D),v in d.items()}
import itertools
A=meas('A',(0,2,3,5,6,8),N);m=mir(A);print(sorted(m.items()))
for K in ('B','Z','Y','A'):
    for c in itertools.combinations(range(0,3*N),6):
        if c[-1]-c[0]<N and c[0]<2*N:
            if meas(K,c,N)==m: print(K,c)
A=meas('Z',(0,2,3,5,6,8),N);m=mir(A)
for K in ('Y','Z'):
    for c in itertools.combinations(range(0,3*N),6):
        if c[-1]-c[0]<N and c[0]<2*N and meas(K,c,N)==m: print('Z->',K,c)
E
timeout 100 /TOOLS/python3 work/t10.py

description:
Work out how the mirror map acts on walks
````

### TOOL RESULT  2026-12-31T10:35:09

````
Thu Dec 31 10:35:09 UTC 2026
[((1, -8), 1), ((1, 5), -1), ((1, 6), 1), ((14, -8), 1), ((14, -7), -1), ((14, -1), 1), ((19, -6), -1), ((19, 7), 1), ((19, 8), -1)]
B (17, 19, 21, 23, 24, 26)
Z-> Y (4, 6, 7, 9, 11, 13)
Z-> Y (11, 13, 14, 16, 17, 19)
Z-> Y (17, 19, 21, 23, 24, 26)
Z-> Z (6, 7, 9, 11, 13, 14)
Z-> Z (13, 14, 16, 17, 19, 21)
Z-> Z (19, 21, 23, 24, 26, 27)
````

### TOOL CALL Bash  2026-12-31T10:36:19

````
command:
cd /WORK; cat >> work/core.py <<'E'
# ---------- walks ----------
SEQ=['UUUUUU','UUUUUU','UUDDDD','UUDDDD'];PARTY=['tststs','ststst','tsstst','sttsts']
def walktable(kind):
    X,Y=0,0.5
    if PARTY[kind][0]=='s': Y=-0.5
    W=[]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1 if d=='U' else -1
        if p=='t': W.append((X if s>0 else X-1,s));X+=s
        else: W.append((int(round(Y+.5 if s>0 else Y-.5))-1,s));Y+=s
        assert abs(X-Y)==.5
    res=[]
    for a in range(6):
        for b in range(6):
            if PARTY[kind][a]=='t' and PARTY[kind][b]=='s':
                fl=(0 if b>a else -1)+W[b][0]-W[a][0];k=(fl+1)//2;res.append((a,b,W[a][0],W[b][0],fl-2*k,W[a][1]*W[b][1]*(-1)**k))
    return res   # (t index, s index, shifts, 0: region B' / -1: region B, sign)
TAB=[walktable(k) for k in range(4)]
class Flat:
    """contributions of a list of walks: kind[n], pair[n] (index of the first jump of the pair element or -1), cell[n,6], typ[n,6] (0,1 end types; pair jumps ignored), wt[n]"""
    def __init__(q,N,kind,pair,cell,typ,wt):
        n2=2*N;q.N=N
        assert np.all(np.diff(cell,axis=1)>=0) and np.all(cell[:,5]-cell[:,0]<N) and np.all(cell[:,0]>=0) and np.all(wt>=0)
        eqs=np.diff(cell,axis=1)==0;assert np.all(eqs.sum(1)==(pair>=0));pp=pair>=0;assert np.all(eqs[np.nonzero(pp)[0],pair[pp]])
        q.tri=np.zeros(2*n2);sh=(n2,N,2,2);G=2*n2
        L={k:[] for k in ('R0','R2','T','S','B0p','B2p','BT','BS')};cT=[];cS=[]
        for k in range(4):
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                sel=np.nonzero(kind==k)[0]
                if len(sel)==0: continue
                c=cell[sel];p=pair[sel];w=wt[sel];ia=(c[:,a]+N*sa);jb=(c[:,b]+N*sb);d=(jb-ia)%N;i=ia%n2;j=jb%n2;lo,hi=min(a,b),max(a,b)
                own=(p==lo)&(hi==lo+1);tp=(p>=0)&((p==a)|(p+1==a))&~own;sp_=(p>=0)&((p==b)|(p+1==b))&~own;oth=~own&~tp&~sp_
                if own.any():
                    near=a<b;assert fl==0 and sg==(1 if near else -1);np.add.at(q.tri,i[own]+(0 if near else n2),w[own])
                assert np.all(d[~own]>0)
                te,se=typ[sel,a],typ[sel,b]
                # nearness of the pair element and its factor index (t cell of the pair)
                pi=np.where(p>=0,p,0);first=np.array([ch=='t' for ch in PARTY[k]])[pi];ta=np.where(first,pi,np.minimum(pi+1,5))
                shift=np.zeros(6,int)
                for (a2,b2,sa2,sb2,_,_) in TAB[k]: shift[a2]=sa2
                gi=(c[np.arange(len(sel)),ta]+N*shift[ta])%n2+np.where(first,0,n2)
                D=d if fl==0 else N-d      # B' : s=i+D ; B : s=i-D
                key='R' if fl==0 else 'B'
                m=oth&(p<0);L[key+'0'+('' if fl==0 else 'p')].append((((i*N+D)*4+2*te+se)[m],None,sg*w[m]))
                m=oth&(p>=0);L[key+'2'+('' if fl==0 else 'p')].append((((i*N+D)*4+2*te+se)[m],gi[m],sg*w[m]))
                L['T' if fl==0 else 'BT'].append((((i*N+D)*2+se)[tp],np.where(first,0,1)[tp],sg*w[tp]))
                L['S' if fl==0 else 'BS'].append((((j*N+D)*2+te)[sp_],np.where(first,0,1)[sp_],sg*w[sp_]))
        cc=lambda l:[np.concatenate([x[z] for x in l]) if l and l[0][z] is not None else None for z in range(3)]
        nr=n2*N*4
        a=cc(L['R0']);q.R0=np.bincount(a[0],a[2],nr) if a[0] is not None else np.zeros(nr)
        a=cc(L['B0p']);q.B0=np.bincount(a[0],a[2],nr) if a[0] is not None else np.zeros(nr)
        for nm,ky in (('R2','R2'),('B2','B2p')):
            a=cc(L[ky]);M_=np.zeros((nr,G)) if a[0] is None else np.bincount(a[0]*G+a[1],a[2],nr*G).reshape(nr,G);setattr(q,nm,M_)
        # t (s) in a pair: arrays [near/far][i,D,end type of the partner]
        for nm in ('T','S'):
            a=cc(L[nm]);setattr(q,nm,np.bincount(a[1]*n2*N*2+a[0],a[2],2*n2*N*2).reshape(2,n2,N,2))
            a=cc(L['B'+nm]);w=a[2];ps=lambda s:np.bincount(a[1]*n2*N*2+a[0],np.maximum(s*w,0),2*n2*N*2).reshape(2,n2,N,2);setattr(q,'B'+nm+'p',ps(1));setattr(q,'B'+nm+'m',ps(-1))
    def exact_ok(q,W1):
        return np.all(q.tri==W1) and np.all(q.T.sum(0)==0) and np.all(q.S.sum(0)==0)
    def Bp(q,Q):
        """enclosure of the p x q part on B' : [i,D,e,f]"""
        N=q.N;n2=2*N;fac=cat(Q.mu,Q.muf);r=isum(mul(I(q.R2),(fac[0][None],fac[1][None])),1) if False else matvec(q.R2,fac)
        r=add(r,I(q.R0));r=(r[0].reshape(n2,N,2,2),r[1].reshape(n2,N,2,2))
        r=add(r,mul(I(q.T[1][:,:,None,:]),(Q.kap[0][:,None,:,None],Q.kap[1][:,None,:,None])))
        # s in a far pair: n'=n+lam q ; index by j=i+D
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i+D)%n2;S=q.S[1][j,D]   # [i,D,e]
        lam=(Q.lam[0][j],Q.lam[1][j]);return add(r,mul(I(S[:,:,:,None]),(lam[0][:,:,None,:],lam[1][:,:,None,:])))
    def B(q,Q):
        """upper bound on B: [i,D,e,f], s=i-D"""
        N=q.N;n2=2*N;fac=cat(Q.mu,Q.muf);r=add(matvec(q.B2,fac),I(q.B0))[1].reshape(n2,N,2,2).copy()
        for nf,(b,e) in enumerate(((Q.m,0),(Q.mf,1))):
            r[:,:,e,:]=up(r[:,:,e,:]+up(up(q.BTp[nf]*b[0][:,None,None])-dn(q.BTm[nf]*b[1][:,None,None])))
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i-D)%n2
        for nf,(b,f) in enumerate(((Q.n,1),(Q.nf,0))):
            r[:,:,:,f]=up(r[:,:,:,f]+up(up(q.BSp[nf][j,D]*b[0][j][:,:,None])-dn(q.BSm[nf][j,D]*b[1][j][:,:,None])))
        return r
def matvec(M,v):
    """enclosure of M v, M exact float matrix, v interval vector"""
    mid=(v[0]+v[1])/2;rad=up(np.maximum(v[1]-mid,mid-v[0]));A=np.abs(M);y=M@mid;e=(M.shape[1]+4)*2.3e-16;r=(A@rad)*(1+4*e)+([email redacted](mid))*e*1.01+1e-300;return dn(y-r),up(y+r)
E
cat > work/gen2.py <<'E'
import sys;sys.path.insert(0,'work');from gen import *
S40=2.0**40
def expand(M,gr,sel,x,N):
    kind=[];pair=[];cell=[];typ=[];w=[]
    for g,ix,p0 in zip(gr,sel,np.r_[0,np.cumsum([len(z) for z in sel])]):
        if len(ix)==0: continue
        K,pat,c,t=g;xx=x[p0:p0+len(ix)];m=xx>0;c,t,xx=c[ix][m],t[ix][m],xx[m]/2;n=len(c);pr=pat[0][0] if pat else -1
        kind.append(np.full(n,KC[K]));pair.append(np.full(n,pr));cell.append(c);typ.append(t);w.append(xx)
        o=[1,0,5,4,3,2] if K=='A' else [5,4,3,2,1,0];c2=-1-c[:,o]+2*N
        if K=='A': c2[:,2:]+=N
        t2=t[:,o];t2=np.where(t2<2,1-t2,t2);c2=c2-(c2[:,:1]//(2*N))*(2*N)
        kind.append(np.full(n,3 if K=='A' else 1));pair.append(np.full(n,-1 if pr<0 else (0 if K=='A' else 4-pr)));cell.append(c2);typ.append(t2);w.append(xx)
    r=[np.concatenate(z) for z in (kind,pair,cell,typ,w)];r[3]=np.where(r[3]<2,r[3],0);return r
def merge(kind,pair,cell,typ,w):
    # canonical zero type on pair jumps, merge duplicates
    typ=typ.copy();p=np.nonzero(pair>=0)[0];typ[p,pair[p]]=0;typ[p,pair[p]+1]=0
    key=np.c_[kind,pair,cell,typ];u,inv_=np.unique(key,axis=0,return_inverse=True);w2=np.bincount(inv_.ravel(),w);return u[:,0],u[:,1],u[:,2:8],u[:,8:14],w2
def integerize(N,kind,pair,cell,typ,w):
    """pair walks -> integer weights (units 2^-40) satisfying the triangle constraints exactly"""
    n=len(kind);n2=2*N;W=np.zeros(n,dtype=object);grp=np.zeros(n,int);rows=[None]*n
    for q in range(n):
        k,p=kind[q],pair[q];ti=si=None;tab=core.TAB[k];first=core.PARTY[k][p]=='t';ta,sb=(p,p+1) if first else (p+1,p);R=[]
        for (a,b,sa,s_b,fl,sg) in tab:
            i=cell[q,a]+N*sa;j=cell[q,b]+N*s_b
            if a==ta and b==sb: grp[q]=i%n2;R.append((('tri',0 if first else 1),1));continue
            if fl!=0: continue
            if a==ta: R.append((('T',(j-i)%N,typ[q,b]),sg))
            elif b==sb: R.append((('S',(j-i)%N,typ[q,a]),sg))
        # s constraint is per s location cell: near s=i, far s=i+N
        rows[q]=R
    # near pairs: s cell i ; far pairs: s cell i+N -> S constraints couple N_i with F_{i-N}
    sg_=np.array([((grp[q]+(0 if core.PARTY[kind[q]][pair[q]]=='t' else N))%n2) for q in range(n)])
    ids={};A=[]
    for q in range(n): A.append({ids.setdefault((r[0],)+((grp[q],) if r[0][0]=='T' else (sg_[q],) if r[0][0]=='S' else (grp[q],)),len(ids)):r[1] for r in rows[q]})
    rhs={v:(2**40 if k[0][0]=='tri' else 0) for k,v in ids.items()}
    order=np.argsort(-w);piv={};basis=[];red={}
    # exact elimination over the integers/fractions, sparse columns: find a basis among the largest weights
    elim=[]  # list of (pivot row, dict column normalised)
    for q in order:
        c={k:Fr(v) for k,v in A[q].items()}
        for r,col in elim:
            if r in c and c[r]!=0:
                f=c[r]
                for k,v in col.items():
                    z=c.get(k,0)-f*v
                    if z==0: c.pop(k,None)
                    else: c[k]=z
        if c:
            r=max(c,key=lambda k:abs(c[k]));f=c[r];elim.append((r,{k:v/f for k,v in c.items()}));basis.append(q)
        if len(basis)==len(ids): break
    nb=np.ones(n,bool);nb[basis]=False
    res={k:Fr(v) for k,v in rhs.items()}
    for q in np.nonzero(nb)[0]:
        W[q]=int(round(w[q]*2**40))
        for k,v in A[q].items(): res[k]-=v*W[q]
    # solve basis system exactly
    B=[{k:Fr(v) for k,v in A[q].items()} for q in basis];cols=list(range(len(basis)))
    import collections
    rowsm=collections.defaultdict(dict)
    for z,c in enumerate(B):
        for k,v in c.items(): rowsm[k][z]=v
    eq=[(dict(rowsm[k]),res[k]) for k in ids.values()];sol={};done=[]
    active=eq
    for z in cols:
        pv=None
        cand=[e for e in active if z in e[0]]
        if not cand: raise ValueError('rank')
        pv=min(cand,key=lambda e:len(e[0]));active=[e for e in active if e is not pv];f=pv[0][z];pv=({k:v/f for k,v in pv[0].items()},pv[1]/f);done.append((z,pv));new=[]
        for e in active:
            if z in e[0]:
                g=e[0][z];d=dict(e[0])
                for k,v in pv[0].items():
                    y=d.get(k,0)-g*v
                    if y==0: d.pop(k,None)
                    else: d[k]=y
                e=(d,e[1]-g*pv[1])
            new.append(e)
        active=new
    assert all(not e[0] and e[1]==0 for e in active),'inconsistent'
    for z,(c,r) in reversed(done): sol[z]=r-sum(v*sol[k] for k,v in c.items() if k!=z)
    for z,q in enumerate(basis):
        assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
    return W
def make(rho,N,tmax=60,eta=.01,nb=2500,lamstop=.7,seed=0,verbose=1,keepc=.6,nadd=8000):
    phi=np.arctan(rho);th=nodes(phi,N,0);o=cg3(phi,N,tmax,th=th,lamstop=lamstop,nadd=nadd,verbose=verbose,seed=seed,base=base_maker(nb,eta),keepc=keepc)
    if o is None: return None
    M,gr,sel,x,art,lam,_,_=o
    if art>1e-6: return None
    x=np.where(x>1e-13,x,0);a=expand(M,gr,sel,x,N);b=expand(M,gr,M.base[0],M.base[1],N)
    al=[np.concatenate([u,v]) for u,v in zip(a,b)];p=al[1]>=0
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
    return dict(N=N,rho=rho,tau=np.tan(th[:N]),P=P,S=S,lam=lam)
class Check:
    def __init__(q,ce):
        q.ce=ce;N=ce['N'];P,S=ce['P'],ce['S'];q.f1=core.Flat(N,*P[:4],P[4].astype(float));assert q.f1.exact_ok(S40),'integer constraints'
        q.f1=core.Flat(N,*P[:4],P[4]/S40);q.f2=core.Flat(N,*S[:4],S[4]);n=len(S[4]);q.N=N
        # contribution matrices of the single walks: rows B' and B
        n2=2*N;kind,pair,cell,typ,wt=S;R=[];C=[];V=[];R2=[];C2=[];V2=[]
        for k in range(4):
            sel=np.nonzero(kind==k)[0]
            for (a,b,sa,sb,fl,sg) in core.TAB[k]:
                i=cell[sel,a]+N*sa;j=cell[sel,b]+N*sb;d=(j-i)%N;D=d if fl==0 else N-d;r=((i%n2)*N+D)*4+2*typ[sel,a]+typ[sel,b]
                (R if fl==0 else R2).append(r);(C if fl==0 else C2).append(sel);(V if fl==0 else V2).append(np.full(len(sel),float(sg)))
        nr=n2*N*4;q.A=np.zeros((nr,n));np.add.at(q.A,(np.concatenate(R),np.concatenate(C)),np.concatenate(V));q.B=np.zeros((nr,n));np.add.at(q.B,(np.concatenate(R2),np.concatenate(C2)),np.concatenate(V2))
        q.use=np.nonzero(q.A.any(1))[0];D=wt**2;A=q.A[q.use];sc=1/np.sqrt((A**2@D));G=(A*D)@A.T;G=G*sc[:,None]*sc[None];lamv,U=np.linalg.eigh(G);k=lamv>1e-9*lamv[-1];q.rank=k.sum();q.gap=(lamv[k].min(),abs(lamv[~k]).max() if (~k).any() else 0)
        q.C=(D[:,None]*A.T)*sc[None]@(U[:,k]/lamv[k])@U[:,k].T*sc[None]
    def test(q,ra,rb):
        N=q.N;Q=core.Quant(q.ce['tau'],ra,rb);n2=2*N;i=np.arange(n2)[:,None];D=np.arange(N)[None]
        k=(Q.kb[0][:,N:],Q.kb[1][:,N:]);r=core.sub(core.sub(k,q.f1.Bp(Q)),core.I(q.f2.R0.reshape(n2,N,2,2)));r=(r[0].copy(),r[1].copy());r[0][:,0]=0;r[1][:,0]=0
        rr=(r[0].ravel()[q.use],r[1].ravel()[q.use]);c=core.matvec(q.C,rr);mid=(rr[0]+rr[1])/2;ac=np.abs(q.A[q.use]@(q.C@mid)-mid).max()/np.abs(mid).max()
        y=c[0]+q.ce['S'][4];neg_=(c[0]/q.ce['S'][4]).min();y=(q.ce['S'][4]+c[0],q.ce['S'][4]+c[1])
        b=q.f1.B(Q).ravel()+core.matvec(q.B,y)[1];cap=np.zeros((n2,N,2,2));cap[:,1:]=Q.kb[0][:,N-np.arange(1,N)];cap=cap.ravel();m=np.repeat((np.tile(np.arange(N),n2)>0),4)
        return neg_,(b[m]/cap[m]).max(),ac,(rr[1]-rr[0]).max()/cap[m].mean(),np.abs(mid).max()/cap[m].mean()
if __name__=='__main__':
    import time
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
    if ce is None: print('no cert',rho,N);sys.exit()
    print('rho',rho,'N',N,'lam',ce['lam'],'pairs',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1));q=Check(ce);print('rank',q.rank,'of',len(q.use),'expected',8*N*(N-1)-8*N+1,'gap',q.gap,'t',round(time.time()-t,1))
    for f in (0,1e-3,3e-3,1e-2,2e-2,-1e-2): t=time.time();print(f,[float('%.3g'%z) for z in q.test(rho*(1+f),rho*(1+f))],'width',[float('%.3g'%z) for z in q.test(rho*(1+f),rho*(1+f+2e-4))],round(time.time()-t,2))
E
export OMP_NUM_THREADS=2;P=/TOOLS/python3; for a in "1.0 8 .01 1500" ".5 9 .01 2500" ".5 9 .003 2500" ".31 11 .01 3000" ".31 11 .004 3000"; do timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1 & done; wait; tail -n 9 work/g2_*.log | cut -c1-230

description:
Build certificates with exact integer triangle weights and test windows
````

### TOOL RESULT  2026-12-31T10:36:31

````
[1]   Exit 1                  timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1
[2]   Exit 1                  timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1
[3]   Exit 1                  timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1
[4]-  Exit 1                  timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1
[5]+  Exit 1                  timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1
==> work/g2_.31_11_.004_3000.log <==
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
                                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 91, in make
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
                                                                 ^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 82, in integerize
    assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
           ^^^^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'denominator'

==> work/g2_.31_11_.01_3000.log <==
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
                                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 91, in make
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
                                                                 ^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 82, in integerize
    assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
           ^^^^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'denominator'

==> work/g2_.5_9_.003_2500.log <==
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
                                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 91, in make
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
                                                                 ^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 82, in integerize
    assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
           ^^^^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'denominator'

==> work/g2_.5_9_.01_2500.log <==
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
                                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 91, in make
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
                                                                 ^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 82, in integerize
    assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
           ^^^^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'denominator'

==> work/g2_1.0_8_.01_1500.log <==
    rho,N,eta,nb=float(sys.argv[1])
[... 795 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:36:38

````
command:
cd /WORK; sed -i 's/W\[a\]\[1\]\*W\[b\]\[1\]\*(-1)\*\*k/W[a][1]*W[b][1]*(1-2*(k%2))/' work/core.py
export OMP_NUM_THREADS=2;P=/TOOLS/python3; for a in "1.0 8 .01 1500" ".5 9 .01 2500" ".5 9 .003 2500" ".31 11 .01 3000" ".31 11 .004 3000"; do timeout 110 $P work/gen2.py $a > "work/g2_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; tail -n 9 work/g2_*.log | cut -c1-230

description:
Fix a float sign and rebuild the certificates
````

### TOOL RESULT  2026-12-31T10:36:51

````
==> work/g2_.31_11_.004_3000.log <==
rho 0.31 N 11 lam 0.6242725069871635 pairs 870 single 8138 t 11.6
rank 793 of 880 expected 793 gap (np.float64(4.789588905029188e-06), np.float64(9.685606201871215e-16)) t 12.2
0 [-0.154, 0.641, 0.137, 8.87e-05, 8.56e-08] width [-143.0, 13.9, 0.283, 0.0925, 8.37e-05] 0.1
0.001 [-0.719, 0.642, 1.11e-05, 8.9e-05, 0.00107] width [-142.0, 13.9, 0.0212, 0.0925, 0.00112] 0.1
0.003 [-1.98, 0.656, 3.71e-06, 8.94e-05, 0.0032] width [-141.0, 13.8, 0.00724, 0.0926, 0.00325] 0.1
0.01 [-6.45, 0.717, 1.14e-06, 9.08e-05, 0.0107] width [-135.0, 13.7, 0.00217, 0.0929, 0.0107] 0.1
0.02 [-12.9, 0.799, 5.83e-07, 9.29e-05, 0.0213] width [-129.0, 13.5, 0.00107, 0.0934, 0.0214] 0.1
-0.01 [-10.3, 0.737, 1.07e-06, 8.67e-05, 0.0106] width [-151.0, 14.1, 0.00227, 0.0921, 0.0106] 0.1

==> work/g2_.31_11_.01_3000.log <==
rho 0.31 N 11 lam 0.6633711848042656 pairs 884 single 8122 t 11.6
rank 793 of 880 expected 793 gap (np.float64(2.6377022870312162e-05), np.float64(8.349968069677177e-16)) t 12.2
0 [-0.0744, 0.671, 0.134, 8.77e-05, 8.01e-08] width [-56.7, 6.65, 0.23, 0.077, 7.95e-05] 0.15
0.001 [-0.254, 0.672, 9.9e-06, 8.8e-05, 0.00108] width [-56.5, 6.63, 0.0159, 0.077, 0.00114] 0.16
0.003 [-0.685, 0.681, 3.32e-06, 8.84e-05, 0.00325] width [-56.1, 6.59, 0.00548, 0.077, 0.00332] 0.16
0.01 [-2.21, 0.711, 1.01e-06, 9.01e-05, 0.0109] width [-54.6, 6.46, 0.00164, 0.077, 0.0109] 0.16
0.02 [-4.43, 0.754, 5.21e-07, 9.26e-05, 0.0217] width [-52.4, 6.28, 0.000805, 0.0769, 0.0218] 0.16
-0.01 [-3.63, 0.761, 9.61e-07, 8.54e-05, 0.0108] width [-58.8, 6.84, 0.00173, 0.0771, 0.0108] 0.16

==> work/g2_.5_9_.003_2500.log <==
rho 0.5 N 9 lam 0.37873231230839827 pairs 552 single 6614 t 2.0
rank 505 of 576 expected 505 gap (np.float64(6.007228658438249e-06), np.float64(8.168858879458547e-16)) t 2.3
0 [-0.231, 0.386, 0.183, 0.000391, 3.84e-07] width [-103.0, 3.54, 0.155, 0.187, 0.000131] 0.09
0.001 [-0.564, 0.387, 6.77e-05, 0.000391, 0.00104] width [-102.0, 3.54, 0.0189, 0.187, 0.00107] 0.09
0.003 [-1.4, 0.394, 2.26e-05, 0.000393, 0.00311] width [-101.0, 3.52, 0.00644, 0.187, 0.00315] 0.09
0.01 [-4.33, 0.418, 6.87e-06, 0.000398, 0.0103] width [-99.4, 3.46, 0.00194, 0.187, 0.0104] 0.09
0.02 [-8.57, 0.451, 3.49e-06, 0.000405, 0.0205] width [-101.0, 3.37, 0.000969, 0.187, 0.0205] 0.1
-0.01 [-5.9, 0.438, 6.65e-06, 0.000383, 0.0105] width [-106.0, 3.64, 0.00197, 0.188, 0.0104] 0.1

==> work/g2_.5_9_.01_2500.log <==
rho 0.5 N 9 lam 0.4177496943155329 pairs 552 single 6616 t 2.0
rank 505 of 576 expected 505 gap (np.float64(7.685673439602523e-05), np.float64(1.0145496456325282e-15)) t 2.2
0 [-0.095, 0.422, 0.195, 0.000372, 3.63e-07] width [-44.0, 3.13, 0.187, 0.166, 0.00011] 0.06
0.001 [-0.295, 0.425, 6.97e-05, 0.000373, 0.00102] width [-44.2, 3.12, 0.0187, 0.166, 0.00109] 0.06
0.003 [-0.696, 0.432, 2.32e-05, 0.000374, 0.00306] width [-44.6, 3.1, 0.0065, 0.166, 0.00313] 0.06
0.01 [-2.12, 0.456, 7.01e-06, 0.000379, 0.0102] width [-46.2, 3.03, 0.00195, 0.166, 0.0103] 0.06
0.02 [-4.21, 0.49, 3.53e-06, 0.000386, 0.0205] width [-48.4, 2.94, 0.000969, 0.166, 0.0206] 0.06
-0.01 [-1.84, 0.464, 6.91e-06, 0.000365, 0.0101] width [-41.9, 3.23, 0.00209, 0.166, 0.0101] 0.06

==> work/g2_1.0_8_.01_1500.log <==
    rho,N,eta,nb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();ce=make(rho,N,60,eta,nb,verbose=0)
                                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 91, in make
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);W=integerize(N,*P);k=np.array([z>0 for z in W]);P=tuple(u[k] for u in P[:4])+(W[k].astype(np.int64),)
                                                                 ^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 82, in integerize
    assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
           ^^^^^^^^^^^^^^^^
[... 96 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:38:31

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 10:4x CHECKER DESIGN v2 (work/ver.py)
window [r1,r2], fixed grid, two certificates (W1,y1),(W2,y2) (LP at both ends), interpolate linearly in rho, correction c=C r. Jets of order 2 in rho. r linear in z=(kb on B', mu): mu'=mu+sum kap, so c=(A z) with A=C L. Neumann: e=(AC-I)Pi_f r, Pi_f=I-V'YV exact on cycle space.
sg bug: (-1)**k float for negative k. mu enclosures: Abel sums. E - rank(V)=8N(N-1)-8N+1 confirmed.
E
cat > work/ver.py <<'E'
import numpy as np
E16=2.3e-16
def dn(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)
class IV:
    __slots__=('l','h');__array_priority__=100
    def __init__(s,l,h=None): s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=iv(b);return IV(dn(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return IV(-a.h,-a.l)
    def __sub__(a,b): return a+(-iv(b))
    def __rsub__(a,b): return iv(b)+(-a)
    def __mul__(a,b):
        b=iv(b);p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return IV(dn(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def inv(a):
        assert np.all((a.l>0)|(a.h<0));return IV(dn(1/a.h),up(1/a.l))
    def __truediv__(a,b): return a*iv(b).inv()
    def __rtruediv__(a,b): return iv(b)*a.inv()
    def sqrt(a): assert np.all(a.l>=0);return IV(np.maximum(dn(np.sqrt(a.l)),0),up(np.sqrt(a.h)))
    def sq(a): b=a*a;return IV(np.maximum(b.l,0),b.h)
    def __getitem__(a,k): return IV(a.l[k],a.h[k])
    def sum(a,ax):
        n=a.l.shape[ax];m=np.maximum(np.abs(a.l),np.abs(a.h)).sum(ax)*((n+4)*E16)+1e-300;return IV(dn(a.l.sum(ax)-m),up(a.h.sum(ax)+m))
    def abs(a): return np.maximum(np.abs(a.l),np.abs(a.h))
def iv(x): return x if isinstance(x,IV) else IV(x)
class J:
    """value, first and second derivative in rho, as intervals"""
    __slots__=('v','d','e');__array_priority__=200
    def __init__(s,v,d=0.,e=0.): s.v,s.d,s.e=iv(v),iv(d),iv(e)
    def __add__(a,b): b=jt(b);return J(a.v+b.v,a.d+b.d,a.e+b.e)
    __radd__=__add__
    def __neg__(a): return J(-a.v,-a.d,-a.e)
    def __sub__(a,b): return a+(-jt(b))
    def __rsub__(a,b): return jt(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J): b=iv(b);return J(a.v*b,a.d*b,a.e*b)
        return J(a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+2.*(a.d*b.d)+a.v*b.e)
    __rmul__=__mul__
    def inv(a): i=a.v.inv();i2=i*i;d=-(a.d*i2);return J(i,d,-(a.e*i2)+2.*(a.d.sq()*(i2*i)))
    def __truediv__(a,b): return a*(b.inv() if isinstance(b,J) else iv(b).inv())
    def __rtruediv__(a,b): return jt(b)*a.inv()
    def sqrt(a): s=a.v.sqrt();h=(2.*s).inv();d=a.d*h;return J(s,d,(a.e-2.*d.sq())*h)
    def sq(a): return J(a.v.sq(),2.*(a.v*a.d),2.*(a.d.sq()+a.v*a.e))
    def __getitem__(a,k): return J(a.v[k],a.d[k],a.e[k])
    def sum(a,ax): return J(a.v.sum(ax),a.d.sum(ax),a.e.sum(ax))
def jt(x): return x if isinstance(x,J) else J(x,np.zeros(np.shape(iv(x).l)),np.zeros(np.shape(iv(x).l)))
def full(x,shape):
    g=lambda z:np.broadcast_to(z,shape)
    return J(IV(g(x.v.l),g(x.v.h)),IV(g(x.d.l),g(x.d.h)),IV(g(x.e.l),g(x.e.h)))
class Grid:
    """cos and sin of the nodes theta_0=0<...<theta_{4N}=360 degrees from tau_i=tan(theta_i), i<N"""
    def __init__(q,tau):
        tau=np.asarray(tau,float);N=q.N=len(tau);assert tau[0]==0 and np.all(np.diff(tau)>0);q.tau=tau
        cs=(1.+IV(tau).sq()).sqrt().inv();sn=IV(tau)*cs;cs.l[0]=cs.h[0]=1.;sn.l[0]=sn.h[0]=0.
        f=lambda *z:IV(np.concatenate([w.l for w in z]),np.concatenate([w.h for w in z]))
        q.co=f(cs,-sn,-cs,sn,cs[:1]);q.si=f(sn,cs,-sn,-cs,sn[:1])
        i=np.arange(4*N);q.sd=q.sinab(i+1,i);q.cd=q.cosab(i+1,i);assert np.all(q.sd.l>0) and np.all(q.cd.l>0)
    def cosab(q,a,b): return q.co[a]*q.co[b]+q.si[a]*q.si[b]
    def sinab(q,a,b): return q.si[a]*q.co[b]-q.co[a]*q.si[b]
class Quant:
    """kernel quantities; rho = jet with interval value.  M = number of pieces per cell in the triangle masses"""
    def __init__(q,g,r0,r1,M):
        N=g.N;n2=2*N;n4=4*N;rho=J(IV(r0,r1),1.,0.);c=(1.+rho.sq()).sqrt().inv();s=rho*c;c2,s2,cs=c.sq(),s.sq(),c*s
        P=(c2*g.co.sq()+s2*g.si.sq()).sqrt();idx=(np.arange(n4+1)+N)%n4;Q=P[idx];h=(c2-s2)*(g.co*g.si);gP=-h/P   # h=<Tu,Tw>, T=diag(s,c)
        i=np.arange(n4);Pi,Pj,Qi,Qj=P[i],P[i+1],Q[i],Q[i+1];PP=Pi*Pj;QQ=Qi*Qj;X=Pi*Qj-Qi*Pj
        sa=cs*g.sd/PP;da=c2*(g.co[i]*g.co[i+1])+s2*(g.si[i]*g.si[i+1]);ta=cs*g.sd/(PP+da)          # tan(half alpha gap)
        sb=(PP+QQ)*g.sd+X*g.cd;cb=(PP+QQ)*g.cd-X*g.sd;tb=sb/(1.+cb)
        a=np.arange(n2)[:,None,None,None];d=np.arange(-N,N)[None,:,None,None];e=np.arange(2)[None,None,:,None];f=np.arange(2)[None,None,None]
        A,B=np.broadcast_arrays(a+e,(a+d+f)%n4);Kh=cs/P[A]*(P[B]*g.cosab(A,B)+Q[B]*g.sinab(A,B))
        A0,B0=np.broadcast_arrays(a+0*e,(a+d)%n4+0*f);A0=np.broadcast_to(A0,Kh.v.l.shape);B0=np.broadcast_to(B0,Kh.v.l.shape)
        q.kb=.25*(ta[A0]*tb[B0]*Kh)           # s cell i+d, d=-N..N-1 stored at d+N
        q.g,q.M=g,M;i=np.arange(n2);omca,omcb=(sa*ta)[i],sb*tb;q.pre=.25*(omca*P[i+1]),.25*(omca*P[i])
        q.sg=(P[i+1],Q[i+1],h[i+1]),(P[i],Q[i],-h[i]);q.cs=cs;q.N=N
        # one-sided data for the ratios
        sd,cd=g.sd[i],g.cd[i]
        def rat(p0,q0,h0,qe,pref): return (pref*(p0+h0/q0)).v.h,(pref*(p0+(q0*cd-qe)/sd)).v.l
        q.m=rat(P[i+1],Q[i+1],h[i+1],Q[i],q.pre[0]);q.mf=rat(P[i],Q[i],-h[i],Q[i+1],q.pre[1])
        vh=P*Q+h;bx=P*g.co-Q*g.si;by=P*g.si+Q*g.co;dv=(c2.sq()-s2.sq())*(bx*by)
        Fm=lambda a,b:P[b]*(P[a]*g.cosab(b,a)+gP[a]*g.sinab(b,a))+Q[b]*(gP[a]*g.cosab(b,a)-P[a]*g.sinab(b,a))   # F(a_a,b_b)
        q.n=(.25*(omcb[i]*(Fm(i,i)-dv[i]/vh[i]))).v.h,(.25*(omcb[i]*(Fm(i,i)+(vh[i]*cb[i]-vh[i+1])/sb[i]))).v.l
        j=i+N;F1=-Fm(i+1,j+1);u=(.25*(omcb[j]*(F1+dv[j+1]/vh[j+1]))).v.h;l=(.25*(omcb[j]*(F1+(vh[j+1]*cb[j]-vh[j])/sb[j]))).v.l;q.nf=np.roll(u,N),np.roll(l,N)
        # sign of K on the triangles
        assert np.all(up(sd.h*np.maximum(Q.v.h[i],Q.v.h[i+1]))<dn(cd.l*np.minimum(P.v.l[i],P.v.l[i+1]))),'triangle sign'
    def tri(q,k,jets):
        """triangle masses mu (k=0) or mu' (k=1). jets=False: Abel sums (value only). jets=True: interval quadrature with derivatives"""
        g,M=q.g,q.M;n2=2*q.N;p,qv,h=q.sg[k];pref=q.pre[k];i=np.arange(n2);tn=g.sd[i]/g.cd[i];z=lambda x:x[:,None]
        x=np.linspace(0,1,M+1)[None]*(tn.l*(1-1e-15))[:,None];xh=x.copy();x[:,-1]=tn.l;xh[:,-1]=tn.h
        if jets: X=IV(x[:,:-1],xh[:,1:])
        else: X=IV(x,xh)
        r1=(1.+X.sq()).sqrt().inv();sx=X*r1;p,qv,h,pref=z(p),z(qv),z(h),z(pref);q2=qv.sq()*r1.sq()-2.*(h*(sx*r1))+p.sq()*sx.sq();q1=q2.sqrt();p1=(1.-q2).sqrt()
        G=p+(2.*(h*r1)-p.sq()*sx)/(qv*r1+q1)
        if not jets:
            rho=(pref*G).v;sa=(z_(q.cs)*sx/(p*p1)).v;s2=sa.sq();C=s2/(1.+(1.-s2).sqrt());dC=C[:,1:]-C[:,:-1];dC=IV(np.maximum(dC.l,0),dC.h);tot=C[:,-1]
            return IV(((rho[:,1:]*dC).sum(1)/tot).l,((rho[:,:-1]*dC).sum(1)/tot).h)
        # density of m in t: 1/4 A sin(d) G with A=c^2 s^2/P^3 ; dt = d(tan d)/(1+tan^2 d)
        w=(IV(xh[:,1:])-IV(x[:,:-1]));w=IV(np.maximum(w.l,0),w.h);m=.25*(z_(q.cs).sq()/(p1.sq()*p1)*G*sx*r1.sq())*w
        return m.sum(1)
def z_(x): return x
E
cat > work/t11.py <<'E'
import sys,time;sys.path.insert(0,'work');from lp3 import *;import ver
for phi,N in ((.3,11),(.785,8),(.15,14)):
    th=nodes(phi,N,0);r=np.tan(phi);M=M3(phi,th);t=time.time();g=ver.Grid(np.tan(th[:N]));q=ver.Quant(g,r,r,800);mu=q.tri(0,False);muf=q.tri(1,False);t1=time.time()-t
    c=lambda n,v,x:print(n,'err',np.abs((v.l+v.h)/2-x).max().round(10),'rw',((v.h-v.l)/np.abs(x)).max().round(8),end=' | ')
    c('kb',q.kb.v[:,1:],M.kb[:,1:]);c('mu',mu,M.mu);c('muf',muf,M.muf);print('time',round(t1,2))
    for k in ('m','mf','n','nf'): o=getattr(q,k);b=M.b[k];print(k,(o[0]/b[0]).min().round(5),(o[1]/b[1]).max().round(5),end=' | ')
    # derivative check by differences
    e=1e-4*r;qa,qb=ver.Quant(g,r-e,r-e,800),ver.Quant(g,r+e,r+e,800);D1=(qb.kb.v.l-qa.kb.v.l)/(2*e);D2=(qb.kb.v.l+qa.kb.v.l-2*q.kb.v.l)/e**2;S=np.abs(q.kb.v.l).max()
    q.M=60;mj=[q.tri(k,True) for k in (0,1)];print('\n d1',np.abs(D1-q.kb.d.l).max()/S,'d2',np.abs(D2-q.kb.e.l).max()/S,'size',np.abs(D1).max()/S,np.abs(D2).max()/S)
    ma=[x.tri(0,False) for x in (qa,qb)];mid=lambda v:(v.l+v.h)/2;D1=(mid(ma[1])-mid(ma[0]))/(2*e);print(' mu jets contain value',np.all((mj[0].v.l<=mu.h)&(mj[0].v.h>=mu.l)),'d1',np.all((mj[0].d.l<=D1+1e-3*abs(D1))&(mj[0].d.h>=D1-1e-3*abs(D1))),'rw d1',((mj[0].d.h-mj[0].d.l)/abs(D1)).max().round(3))
    w=ver.Quant(g,r*(1-1e-3),r*(1+1e-3),60);print(' window 2e-3: d2 magnitude ratio',(w.kb.e.abs()/np.maximum(q.kb.e.abs(),1e-3*q.kb.e.abs().max())).max().round(2))
E
timeout 100 /TOOLS/python3 work/t11.py

description:
Write the second-order interval core and test values and derivatives
````

### TOOL RESULT  2026-12-31T10:38:32

````
Thu Dec 31 10:38:31 UTC 2026
kb err 0.0 rw 0.0 | mu err 0.0 rw 0.0003289 | muf err 0.0 rw 0.0003289 | time 0.07
m 1.00015 0.99983 | mf 1.00015 0.99983 | n 1.00013 0.99981 | nf 1.00013 0.99981 | 
 d1 2.994729515513228e-08 d2 1.8300935370861066e-06 size 3.9189476620362282 22.225690773523663
 mu jets contain value True d1 True rw d1 0.781
 window 2e-3: d2 magnitude ratio 20.76
kb err 0.0 rw 1.77847066 | mu err 1e-10 rw 0.00014588 | muf err 1e-10 rw 0.00014588 | time 0.06
m 1.00103 0.99886 | mf 1.00103 0.99886 | n 1.00103 0.99886 | nf 1.00103 0.99886 | 
 d1 3.140135568517714e-08 d2 3.2420688464464495e-07 size 2.1377784455025615 5.8285680667846345
 mu jets contain value True d1 True rw d1 0.211
 window 2e-3: d2 magnitude ratio 47.95
kb err 0.0 rw 93.6521433 | mu err 0.0 rw 0.00041304 | muf err 0.0 rw 0.00041304 | time 0.09
m 1.00003 0.99996 | mf 1.00003 0.99996 | n 1.00003 0.99996 | nf 1.00003 0.99996 | 
 d1 5.150137468265363e-08 d2 8.31824346308895e-06 size 6.667124660558824 77.75669139296741
 mu jets contain value True d1 True rw d1 0.399
 window 2e-3: d2 magnitude ratio 5.81
````

### TOOL CALL Bash  2026-12-31T10:39:23

````
command:
cd /WORK; cat > work/win.py <<'E'
import sys;sys.path.insert(0,'work')
import numpy as np,core
from ver import *
def mv(M,v,Ma=None):
    """enclosure of M v for an exact float matrix M and an interval vector v"""
    mid=(v.l+v.h)/2;rad=up(np.maximum(v.h-mid,mid-v.l));Ma=np.abs(M) if Ma is None else Ma;y=M@mid;e=(M.shape[1]+8)*E16;r=(Ma@(rad+np.abs(mid)*e))*(1+4*e)*(1+1e-12)+1e-300;return IV(dn(y-r),up(y+r))
class Qold: pass
class Window:
    def __init__(w,ce):
        """ce: N,tau,r1,r2, P=(kind,pair,cell,typ,W1,W2) integers in units 2^-40, S=(kind,pair,cell,typ,y1,y2)"""
        w.ce=ce;N=w.N=ce['N'];n2=2*N;w.g=Grid(ce['tau']);P,S=ce['P'],ce['S'];w.F=[];U=2.0**40
        for a in (4,5):
            W=P[a];assert W.dtype==np.int64 and W.min()>=0 and W.max()<2**44
            f=core.Flat(N,*P[:4],W.astype(float));assert f.exact_ok(U),'integer constraints';assert not f.R0.any() and not f.B0.any();w.F.append(core.Flat(N,*P[:4],W/U))
        i=np.arange(n2)[:,None,None,None];d=np.arange(1,N)[None,:,None,None];w.sel=((i*N+d)*4+2*np.arange(2)[None,None,:,None]+np.arange(2)[None,None,None]).ravel();E=len(w.sel);w.E=E
        ii,dd,ee,ff=[z.ravel() for z in np.broadcast_arrays(i,d,np.arange(2)[None,None,:,None],np.arange(2)[None,None,None])];jj=(ii+dd)%n2
        tk=ii*2+ee;sk=jj*2+ff;Kt=np.zeros((2*n2,E));Kt[tk,np.arange(E)]=1;Ks=np.zeros((2*n2,E));Ks[sk,np.arange(E)]=1;w.V=np.r_[Kt,Ks];Kf=Kt[0::2]+Kt[1::2]
        w.L=[];w.M=[]
        for f in w.F:
            R2=f.R2[w.sel];L=np.eye(E)-R2[:,n2:]@Kf-f.T[1][ii,dd,ff][:,None]*Kt[tk]-f.S[1][jj,dd,ee][:,None]*Ks[sk];w.L.append(L);w.M.append(R2[:,:n2]+R2[:,n2:])
        kind,pair,cell,typ=S[:4];assert np.all(pair==-1);w.y=S[4],S[5];n=len(kind);nr=n2*N*4;A=np.zeros((nr,n));B=np.zeros((nr,n))
        for k in range(4):
            s=np.nonzero(kind==k)[0]
            if len(s)==0: continue
            assert np.all(np.diff(cell[s],axis=1)>0) and np.all(cell[s,5]-cell[s,0]<N)
            for (a,b,sa,sb,fl,sg) in core.TAB[k]:
                ia=cell[s,a]+N*sa;jb=cell[s,b]+N*sb;d=(jb-ia)%N;D=d if fl==0 else N-d;np.add.at(A if fl==0 else B,(((ia%n2)*N+D)*4+2*typ[s,a]+typ[s,b],s),float(sg))
        w.A=A[w.sel];w.B=B[w.sel]
        wt=np.minimum(*w.y)+.3*np.maximum(*w.y);D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1e-10*lam[-1];w.rank=int(k.sum())
        w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
        Y=np.linalg.pinv(w.V@w.V.T);X=np.eye(E)-w.V.T@(Y@w.V);AC=w.A@w.C;Z=AC@X-X
        err=(2*E+n+20)*E16*4;w.del_=float((np.abs(Z).sum(1)).max()+err*((np.abs(w.A)@(np.abs(w.C)@(np.ones(E)+w.V.T@(np.abs(Y)@([email redacted](E)))))).max()+E));assert w.del_<.01,('neumann',w.del_)
        w.Cs=np.abs(w.C).sum(1)*(1+1e-10);w.CL=[w.C@L for L in w.L];w.CM=[w.C@M for M in w.M];w.aC=np.abs(w.C);w.aCL=[np.abs(z) for z in w.CL];w.aCM=[np.abs(z) for z in w.CM];w.aA=np.abs(w.A);w.aB=np.abs(w.B)
        w.As=[mv(w.A,IV(y),w.aA) for y in w.y];w.Cy=[mv(w.C,z,w.aC) for z in w.As]
    def u(w,a,k,m):
        """C (L_a k - M_a m)"""
        x=mv(w.CL[a],k,w.aCL[a])-mv(w.CM[a],m,w.aCM[a]);e=(2*w.E+20)*E16*2*(w.aC@(np.abs(w.L[a])@k.abs()+np.abs(w.M[a])@m.abs()))*(1+1e-10);return IV(dn(x.l-e),up(x.h+e))
    def test(w,ra,rb,Mv=800,Mj=300,Mw=40):
        r1,r2=w.ce['r1'],w.ce['r2'];N=w.N;n2=2*N;r0=(ra+rb)/2;H=up(max(rb-r0,r0-ra));fl=lambda z:IV(z.l[:,N+1:].ravel(),z.h[:,N+1:].ravel());Dl=IV(r2)-IV(r1)
        q=Quant(w.g,r0,r0,Mv);mu=q.tri(0,False);q.M=Mj;mj=q.tri(0,True);qw=Quant(w.g,ra,rb,Mw);mw=qw.tri(0,True)
        th=(IV(r0)-IV(r1))/Dl;om=1.-th
        v=[w.u(a,fl(q.kb.v),mu)-w.Cy[a] for a in (0,1)];v1=[w.u(a,fl(q.kb.d),mj.d) for a in (0,1)];v2=[w.u(a,fl(qw.kb.e),mw.e) for a in (0,1)]
        hI=IV(-H,H);w1=[v1[a]+hI*v2[a] for a in (0,1)];thw=(IV(ra,rb)-IV(r1))/Dl;omw=1.-thw
        c0=om*v[0]+th*v[1];c1=om*v1[0]+th*v1[1]+(v[1]-v[0])/Dl;c2=omw*v2[0]+thw*v2[1]+2.*((w1[1]-w1[0])/Dl);c=c0+hI*c1+IV(0.,up(H*H/2))*c2
        # Neumann remainder: |r|_inf bounded by |L||k|+|M||m|+|A y|
        kw=fl(qw.kb.v).abs();mm=up(mw.v.abs());rn=max((np.abs(w.L[a])@kw+np.abs(w.M[a])@mm+w.As[a].abs()).max() for a in (0,1))*2
        e=w.Cs*(rn*w.del_*1.02);c=IV(dn(c.l-e),up(c.h+e))
        lo=np.minimum(dn(omw.l*0),0)
        ya=[(1.-(IV(x)-IV(r1))/Dl)*w.y[0]+((IV(x)-IV(r1))/Dl)*w.y[1] for x in (ra,rb)];ymin=np.minimum(ya[0].l,ya[1].l);w.neg=((c.l+ymin)/ymin).min();w.parts=[float((np.abs(z)/ymin).max()) for z in (c0.abs(),H*c1.abs(),H*H/2*c2.abs())]
        ok1=bool(np.all(dn(ymin+c.l)>=0))
        # capacities
        qo=Qold();i2=lambda z:(z.l,z.h);qo.mu=(mw.v.l,mw.v.h);kap=qw.kb.v[:,N+1:].sum(3).sum(1);lam=None;mf=qw.tri(1,True).v;qo.muf=(mf.l,mf.h);qo.m,qo.mf,qo.n,qo.nf=qw.m,qw.mf,qw.n,qw.nf
        Bp=[f.B(qo).ravel()[w.sel] for f in w.F];By=mv(w.B,c,w.aB).h;tot=np.full(w.E,-np.inf)
        for x,yy in zip((ra,rb),ya):
            t=(IV(x)-IV(r1))/Dl;z=((1.-t)*Bp[0]+t*Bp[1]).h;tot=np.maximum(tot,up(up(z+mv(w.B,yy,w.aB).h)+By))
        ii=np.arange(n2)[:,None];dd=np.arange(1,N)[None];cap=qw.kb.v.l[ii,N-dd].ravel();assert np.all(cap>0);w.lam=float((tot/cap).max())
        return ok1 and bool(np.all(tot<=cap))
E
cat > work/gen3.py <<'E'
import sys,time;sys.path.insert(0,'work');import gen2;from gen2 import *;from win import Window
def raw(rho,N,th,eta,nb,seed,tmax,lamstop,verbose=0,keepc=.6,nadd=8000):
    phi=np.arctan(rho);o=cg3(phi,N,tmax,th=th,lamstop=lamstop,nadd=nadd,verbose=verbose,seed=seed,base=base_maker(nb,eta),keepc=keepc)
    if o is None or o[4]>1e-6: return None
    M,gr,sel,x,art,lam,_,_=o;x=np.where(x>1e-13,x,0);a=expand(M,gr,sel,x,N);b=expand(M,gr,M.base[0],M.base[1],N);al=[np.concatenate([u,v]) for u,v in zip(a,b)];p=al[1]>=0
    P=merge(*[u[p] for u in al]);S=merge(*[u[~p] for u in al]);return P,S,lam
def join(A,B):
    ka,kb=[np.c_[X[0],X[1],X[2],X[3]] for X in (A,B)];u,iv_=np.unique(np.r_[ka,kb],axis=0,return_inverse=True);iv_=iv_.ravel();n=len(u);wa=np.zeros(n);wb=np.zeros(n);wa[iv_[:len(ka)]]=A[4];wb[iv_[len(ka):]]=B[4];return (u[:,0],u[:,1],u[:,2:8],u[:,8:14]),wa,wb
def pairW(k,w):
    m=w>0;W=np.zeros(len(w),np.int64);W[m]=integerize(k[3].shape[0] and N_,*[z[m] for z in k],w[m]).astype(np.int64);return W
def window(r1,r2,N,eta,nb,tmax=60,lamstop=.7,seed=0,verbose=0,mid=None):
    global N_;N_=N;th=nodes(np.arctan((r1*r2)**.5 if r2<1 else (r1*r2)**.5),N,0);a=raw(r1,N,th,eta,nb,seed,tmax,lamstop,verbose);b=raw(r2,N,th,eta,nb,seed,tmax,lamstop,verbose)
    if a is None or b is None: return None
    k,wa,wb=join(a[0],b[0]);W1,W2=pairW(k,wa),pairW(k,wb);ks,ya,yb=join(a[1],b[1]);fl=1e-6*np.median(np.r_[ya[ya>0],yb[yb>0]]);m=np.maximum(ya,yb)>fl
    return dict(N=N,tau=np.tan(th[:N]),r1=r1,r2=r2,P=k+(W1,W2),S=tuple(z[m] for z in ks)+(ya[m],yb[m]),lam=(a[2],b[2]))
if __name__=='__main__':
    r1,r2,N,eta,nb=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);t=time.time();ce=window(r1,r2,N,eta,nb)
    if ce is None: print('none');sys.exit()
    print('lam',ce['lam'],'pair',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1),flush=True);t=time.time();w=Window(ce);print('rank',w.rank,'delta',w.del_,'t',round(time.time()-t,1),flush=True)
    for x in (0,.25,.5,.75,1):
        for h in (1e-9,5e-4,2e-3):
            t=time.time();c=r1+(r2-r1)*x;c=min(max(c,r1+h*c),r2-h*c);ok=w.test(c*(1-h),c*(1+h));print(x,h,ok,'min y ratio',round(w.neg,3),'parts',[float('%.2g'%z) for z in w.parts],'lam',round(w.lam,3),'t',round(time.time()-t,2),flush=True)
E
export OMP_NUM_THREADS=2;P=/TOOLS/python3; for a in ".5 .52 9 .01 2500" ".5 .52 9 .03 2500" ".3 .31 11 .02 3000" ".95 1.0 8 .02 1500"; do timeout 115 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1 & done; wait 2>/dev/null; for f in work/g3_*.log; do echo $f; tail -n 17 $f | cut -c1-170; done

description:
Write the window verifier with interpolation and test four windows
````

### TOOL RESULT  2026-12-31T10:39:46

````
work/g3_.3_.31_11_.02_3000.log
Traceback (most recent call last):
  File "/WORK/work/gen3.py", line 17, in <module>
    r1,r2,N,eta,nb=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);t=time.time();ce=window(r1,r2,N,eta,nb)
                                                                                                                               ^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen3.py", line 14, in window
    k,wa,wb=join(a[0],b[0]);W1,W2=pairW(k,wa),pairW(k,wb);ks,ya,yb=join(a[1],b[1]);fl=1e-6*np.median(np.r_[ya[ya>0],yb[yb>0]]);m=np.maximum(ya,yb)>fl
                                              ^^^^^^^^^^^
  File "/WORK/work/gen3.py", line 10, in pairW
    m=w>0;W=np.zeros(len(w),np.int64);W[m]=integerize(k[3].shape[0] and N_,*[z[m] for z in k],w[m]).astype(np.int64);return W
                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/work/gen2.py", line 82, in integerize
    assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: (Fraction(385484862933, 2), np.float64(0.1752982202249095))
work/g3_.5_.52_9_.01_2500.log
/WORK/work/win.py:49: RuntimeWarning: overflow encountered in divide
  ya=[(1.-(IV(x)-IV(r1))/Dl)*w.y[0]+((IV(x)-IV(r1))/Dl)*w.y[1] for x in (ra,rb)];ymin=np.minimum(ya[0].l,ya[1].l);w.neg=((c.l+ymin)/ymin).min();w.parts=[float((np.abs(z)/
0 1e-09 False min y ratio 0.598 parts [0.25, 1.3e-06, 3.3e-14] lam 0.523 t 0.09
0 0.0005 False min y ratio -0.632 parts [0.81, 0.62, 0.009] lam 0.536 t 0.09
0 0.002 False min y ratio -4.105 parts [2.6, 2.3, 0.2] lam 0.577 t 0.09
0.25 1e-09 False min y ratio -0.836 parts [1.8, 1.2e-07, 6.3e-15] lam 0.505 t 0.09
0.25 0.0005 False min y ratio -0.899 parts [1.8, 0.062, 0.0016] lam 0.518 t 0.09
0.25 0.002 False min y ratio -1.088 parts [1.8, 0.25, 0.027] lam 0.561 t 0.09
0.5 1e-09 False min y ratio -1.408 parts [2.4, 5e-09, 6.3e-15] lam 0.48 t 0.09
0.5 0.0005 False min y ratio -1.41 parts [2.4, 0.0025, 0.0016] lam 0.494 t 0.09
0.5 0.002 False min y ratio -1.417 parts [2.4, 0.01, 0.027] lam 0.535 t 0.09
0.75 1e-09 False min y ratio -0.779 parts [1.8, 1.2e-07, 6.3e-15] lam 0.455 t 0.09
0.75 0.0005 False min y ratio -0.842 parts [1.8, 0.062, 0.0016] lam 0.468 t 0.09
0.75 0.002 False min y ratio -1.03 parts [1.8, 0.25, 0.027] lam 0.508 t 0.09
1 1e-09 False min y ratio 0.65 parts [0.23, 3.3e-07, 9.6e-15] lam 0.451 t 0.09
1 0.0005 False min y ratio -5330.671 parts [2800.0, 2500.0, 35.0] lam 0.471 t 0.09
1 0.002 False min y ratio -1201.165 parts [620.0, 580.0, 38.0] lam 0.531 t 0.09
work/g3_.5_.52_9_.03_2500.log
/WORK/work/win.py:49: RuntimeWarning: overflow encountered in divide
  ya=[(1.-(IV(x)-IV(r1))/Dl)*w.y[0]+((IV(x)-IV(r1))/Dl)*w.y[1] for x in (ra,rb)];ymin=np.minimum(ya[0].l,ya[1].l);w.neg=((c.l+ymin)/ymin).min();w.parts=[float((np.abs(z)/
0 1e-09 False min y ratio 0.927 parts [0.048, 1.9e-07, 4.8e-15] lam 0.595 t 0.1
0 0.0005 False min y ratio 0.911 parts [0.11, 0.093, 0.0013] lam 0.609 t 0.1
0 0.002 False min y ratio 0.684 parts [0.37, 0.35, 0.024] lam 0.657 t 0.09
0.25 1e-09 True min y ratio 0.387 parts [0.61, 4.2e-08, 2.1e-15] lam 0.585 t 0.1
0.25 0.0005 True min y ratio 0.365 parts [0.61, 0.021, 0.00055] lam 0.599 t 0.1
0.25 0.002 True min y ratio 0.3 parts [0.61, 0.084, 0.0097] lam 0.65 t 0.1
0.5 1e-09 True min y ratio 0.202 parts [0.8, 1.7e-09, 2.1e-15] lam 0.586 t 0.09
0.5 0.0005 True min y ratio 0.201 parts [0.8, 0.00087, 0.00055] lam 0.601 t 0.1
0.5 0.002 True min y ratio 0.196 parts [0.8, 0.0035, 0.0098] lam 0.651 t 0.1
0.75 1e-09 True min y ratio 0.413 parts [0.59, 4.1e-08, 2.1e-15] lam 0.598 t 0.1
0.75 0.0005 True min y ratio 0.392 parts [0.59, 0.021, 0.00054] lam 0.613 t 0.1
0.75 0.002 True min y ratio 0.328 parts [0.59, 0.082, 0.0099] lam 0.661 t 0.09
1 1e-09
[... 1239 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:40:55

The interpolation works: with a larger spread base (η=.03) a 2–4 percent window in ρ certifies inside, at 0.1 s per sub-window. Next I'm fixing the window endpoints and the integer rounding.

### TOOL CALL Bash  2026-12-31T10:40:56

````
command:
cd /WORK; date -u; grep -n "def integerize" -A32 work/gen2.py | cut -c1-260; tail -n 3 out/log.md | cut -c1-300

description:
Check the clock and view the integer rounding routine
````

### TOOL RESULT  2026-12-31T10:40:56

````
Thu Dec 31 10:40:56 UTC 2026
18:def integerize(N,kind,pair,cell,typ,w):
19-    """pair walks -> integer weights (units 2^-40) satisfying the triangle constraints exactly"""
20-    n=len(kind);n2=2*N;W=np.zeros(n,dtype=object);grp=np.zeros(n,int);rows=[None]*n
21-    for q in range(n):
22-        k,p=kind[q],pair[q];ti=si=None;tab=core.TAB[k];first=core.PARTY[k][p]=='t';ta,sb=(p,p+1) if first else (p+1,p);R=[]
23-        for (a,b,sa,s_b,fl,sg) in tab:
24-            i=cell[q,a]+N*sa;j=cell[q,b]+N*s_b
25-            if a==ta and b==sb: grp[q]=i%n2;R.append((('tri',0 if first else 1),1));continue
26-            if fl!=0: continue
27-            if a==ta: R.append((('T',(j-i)%N,typ[q,b]),sg))
28-            elif b==sb: R.append((('S',(j-i)%N,typ[q,a]),sg))
29-        # s constraint is per s location cell: near s=i, far s=i+N
30-        rows[q]=R
31-    # near pairs: s cell i ; far pairs: s cell i+N -> S constraints couple N_i with F_{i-N}
32-    sg_=np.array([((grp[q]+(0 if core.PARTY[kind[q]][pair[q]]=='t' else N))%n2) for q in range(n)])
33-    ids={};A=[]
34-    for q in range(n): A.append({ids.setdefault((r[0],)+((grp[q],) if r[0][0]=='T' else (sg_[q],) if r[0][0]=='S' else (grp[q],)),len(ids)):r[1] for r in rows[q]})
35-    rhs={v:(2**40 if k[0][0]=='tri' else 0) for k,v in ids.items()}
36-    order=np.argsort(-w);piv={};basis=[];red={}
37-    # exact elimination over the integers/fractions, sparse columns: find a basis among the largest weights
38-    elim=[]  # list of (pivot row, dict column normalised)
39-    for q in order:
40-        c={k:Fr(v) for k,v in A[q].items()}
41-        for r,col in elim:
42-            if r in c and c[r]!=0:
43-                f=c[r]
44-                for k,v in col.items():
45-                    z=c.get(k,0)-f*v
46-                    if z==0: c.pop(k,None)
47-                    else: c[k]=z
48-        if c:
49-            r=max(c,key=lambda k:abs(c[k]));f=c[r];elim.append((r,{k:v/f for k,v in c.items()}));basis.append(q)
50-        if len(basis)==len(ids): break

## 2026-12-31 09:16 UTC Prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and the web. No public proof of the full disk for all lists was found. Partial results are public: an arc near c=s, the disc of radius 0.99931, and all cases with one list of at most four entries. Three theses (Hirsch, Bowles, Ton
````

### TOOL CALL Bash  2026-12-31T10:41:04

````
command:
cd /WORK; sed -n 51,90p work/gen2.py | cut -c1-240; $P true; python3 - <<'E'
s=open('work/win.py').read()
s=s.replace("wt=np.minimum(*w.y)+.3*np.maximum(*w.y);D=wt**2","wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2")
s=s.replace("e=w.Cs*(rn*w.del_*1.02);c=IV(dn(c.l-e),up(c.h+e))","e=w.Cs*(rn*w.del_*1.02);c=IV(np.where(w.act,dn(c.l-e),0.),np.where(w.act,up(c.h+e),0.))")
s=s.replace("w.neg=((c.l+ymin)/ymin).min();w.parts=[float((np.abs(z)/ymin).max())","ac=w.act;w.neg=((c.l+ymin)[ac]/ymin[ac]).min();w.parts=[float((np.abs(z)[ac]/ymin[ac]).max())")
open('work/win.py','w').write(s)
E
grep -n "2-h\|r1,r2=w.ce" work/win.py | cut -c1-120

description:
View the end of the integer rounding and restrict corrections to common support
````

### TOOL RESULT  2026-12-31T10:41:04

````
nb=np.ones(n,bool);nb[basis]=False
    res={k:Fr(v) for k,v in rhs.items()}
    for q in np.nonzero(nb)[0]:
        W[q]=int(round(w[q]*2**40))
        for k,v in A[q].items(): res[k]-=v*W[q]
    # solve basis system exactly
    B=[{k:Fr(v) for k,v in A[q].items()} for q in basis];cols=list(range(len(basis)))
    import collections
    rowsm=collections.defaultdict(dict)
    for z,c in enumerate(B):
        for k,v in c.items(): rowsm[k][z]=v
    eq=[(dict(rowsm[k]),res[k]) for k in ids.values()];sol={};done=[]
    active=eq
    for z in cols:
        pv=None
        cand=[e for e in active if z in e[0]]
        if not cand: raise ValueError('rank')
        pv=min(cand,key=lambda e:len(e[0]));active=[e for e in active if e is not pv];f=pv[0][z];pv=({k:v/f for k,v in pv[0].items()},pv[1]/f);done.append((z,pv));new=[]
        for e in active:
            if z in e[0]:
                g=e[0][z];d=dict(e[0])
                for k,v in pv[0].items():
                    y=d.get(k,0)-g*v
                    if y==0: d.pop(k,None)
                    else: d[k]=y
                e=(d,e[1]-g*pv[1])
            new.append(e)
        active=new
    assert all(not e[0] and e[1]==0 for e in active),'inconsistent'
    for z,(c,r) in reversed(done): sol[z]=r-sum(v*sol[k] for k,v in c.items() if k!=z)
    for z,q in enumerate(basis):
        assert sol[z].denominator==1 and sol[z]>=0,(sol[z],w[q]);W[q]=int(sol[z])
    return W
def make(rho,N,tmax=60,eta=.01,nb=2500,lamstop=.7,seed=0,verbose=1,keepc=.6,nadd=8000):
    phi=np.arctan(rho);th=nodes(phi,N,0);o=cg3(phi,N,tmax,th=th,lamstop=lamstop,nadd=nadd,verbose=verbose,seed=seed,base=base_maker(nb,eta),keepc=keepc)
    if o is None: return None
    M,gr,sel,x,art,lam,_,_=o
    if art>1e-6: return None
    x=np.where(x>1e-13,x,0);a=expand(M,gr,sel,x,N);b=expand(M,gr,M.base[0],M.base[1],N)
    al=[np.concatenate([u,v]) for u,v in zip(a,b)];p=al[1]>=0
39:        r1,r2=w.ce['r1'],w.ce['r2'];N=w.N;n2=2*N;r0=(ra+rb)/2;H=up(max(rb-r0,r0-ra));fl=lambda z:IV(z.l[:,N+1:].ravel
````

### TOOL CALL Bash  2026-12-31T10:41:10

````
command:
cd /WORK; python3 - <<'E'
s=open('work/gen2.py').read()
s=s.replace("W[q]=int(round(w[q]*2**40))","W[q]=5040*0+64*int(round(w[q]*2**34))")
open('work/gen2.py','w').write(s)
s=open('work/gen3.py').read()
s=s.replace("print('rank',w.rank,","print('rank',w.rank,'of',w.E-4*2*N+1,'act',int(w.act.sum()),")
open('work/gen3.py','w').write(s)
E
export OMP_NUM_THREADS=2;P=/TOOLS/python3; rm work/g3_*.log; for a in ".5 .52 9 .03 2500" ".5 .53 9 .05 2500" ".3 .31 11 .03 3000" ".95 1.0 8 .04 1500" ".2 .206 13 .03 4000"; do timeout 230 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1 & done; sleep 110; for f in work/g3_*.log; do echo $f; grep -v Warn $f|tail -n 17 | cut -c1-150; done

description:
Rerun window tests with fixes on five windows
````

### TOOL RESULT  2026-12-31T10:43:00

````
[1]   Exit 1                  timeout 230 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
[2]   Exit 1                  timeout 230 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
[3]   Exit 1                  timeout 230 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
[4]-  Exit 1                  timeout 230 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
work/g3_.2_.206_13_.03_4000.log
work/g3_.3_.31_11_.03_3000.log
lam (np.float64(0.5664966418423615), np.float64(0.6605185542970883)) pair 1834 single 15976 t 26.5
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];la
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];la
  w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
Traceback (most recent call last):
  File "/WORK/work/gen3.py", line 19, in <module>
    print('lam',ce['lam'],'pair',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1),flush=True);t=time.time();w=Window(ce);print('ran
                                                                                                                                 ^^^^^^^^^^
  File "/WORK/work/win.py", line 32, in __init__
    err=(2*E+n+20)*E16*4;w.del_=float((np.abs(Z).sum(1)).max()+err*((np.abs(w.A)@(np.abs(w.C)@(np.ones(E)+w.V.T@(np.abs(Y)@([email redacted](E)))))).max()+
                                                                                                                                                      
AssertionError: ('neumann', nan)
work/g3_.5_.52_9_.03_2500.log
lam (np.float64(0.5022578306012824), np.float64(0.5147082363258071)) pair 1084 single 12826 t 3.7
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];la
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];la
  w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
Traceback (most recent call last):
  File "/WORK/work/gen3.py", line 19, in <module>
    print('lam',ce['lam'],'pair',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1),flush=True);t=time.time();w=Window(ce);print('ran
                                                                                                                                 ^^^^^^^^^^
  File "/WORK/work/win.py", line 32, in __init__
    err=(2*E+n+20)*E16*4;w.del_=float((np.abs(Z).sum(1)).max()+err*((np.abs(w.A)@(np.abs(w.C)@(np.ones(E)+w.V.T@(np.abs(Y)@([email redacted](E)))))).max()+
                                                                                                                                                      
AssertionError: ('neumann', nan)
work/g3_.5_.53_9_.05_2500.log
lam (np.float64(0.6115877049506304), np.float64(0.5761595604921081)) pair 1040 single 12794 t 3.4
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];la
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];la
  w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
Traceback (most recent call last):
  File "/WORK/work/gen3.py", line 19, in <module>
    print('lam',ce['lam'],'pair',len(ce['P'][4]),'single',len(ce['S'][4]),'t',round(time.time()-t,1),flush=True);t=time.time();w=Window(ce);print('ran
                                                                                                                                 ^^^^^^^^^^
  File "/WORK/work/win.py", line 32, in __init__
    err=(2*E+n+20)*E16*4;w
[... 1615 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:43:04

````
command:
cd /WORK; sed -n 1,40p work/gen.py | cut -c1-260; grep -n "base" work/lp3.py | cut -c1-260

description:
Inspect base measure construction
````

### TOOL RESULT  2026-12-31T10:43:04

````
import sys;sys.path.insert(0,'work');from lp3 import *;import core
from fractions import Fraction as Fr
KC={'Z':0,'Y':1,'A':2,'B':3};KN='ZYAB'
def base_maker(nb,eta):
    def base(M,gr,nr,rng):
        sing=[q for q,g in enumerate(gr) if len(g[1])==0];sel=[np.zeros(0,int) for _ in gr];w=[]
        for q,g in enumerate(gr):
            if q in sing:
                n=len(g[2]);m=nb if g[0]=='A' else nb//4;p=nr[q]**-2.;ix_=np.sort(rng.choice(n,min(m,n),replace=False,p=p/p.sum()));sel[q]=ix_;w.append(eta/nr[q][ix_])
        return sel,np.concatenate(w)
    return base
def mirror(kind,cell,typ,N):
    # t cell i -> -1-i ; s cell j -> N-1-j ; reversed time order. returns kind code, cells, types in time order
    # reversed order of A (t s s t s t) is t s t s s t -> as time reversal. handled by generic matching below
    raise NotImplementedError
50:                    X=M.Et[i,ta][:,:,None]*M.Es[j,sb][:,None,:]*sg*fac;base=(i*(N-1)+d-1)*9
52:                        for y in range(3): R.append(base+3*x+y);C.append(cols);V.append(X[:,x,y])
55:                    base=(i*(N-1)+N-d-1)*4
57:                        for y in range(2): R2.append(base+2*x+y);C2.append(cols);V2.append(X[:,x,y])
85:def cg3(phi,N,tmax=50,mix=1.0,th=None,start=6000,nadd=4000,seed=0,big=3.,verbose=1,lamstop=.7,init=None,crit=1e-6,base=None,keepc=.6):
88:    if base:
89:        nr0=norms(M,gr);bsel,bx=base(M,gr,nr0,rng);bA,bB=M.build(gr,bsel);shift=M.Fe@(bA@bx);bsh=M.Fi@(bB@bx);M.base=(bsel,bx)
````

### TOOL CALL Bash  2026-12-31T10:43:12

````
command:
cd /WORK; python3 - <<'E'
s=open('work/gen.py').read()
s=s.replace("def base_maker(nb,eta):\n    def base(M,gr,nr,rng):","def base_maker(nb,eta,store=None):\n    def base(M,gr,nr,rng):\n        if store: return store[0],np.concatenate([eta/nr[q][ix] for q,ix in enumerate(store[0]) if len(ix)])")
s=s.replace("        return sel,np.concatenate(w)\n    return base","        if store is not None: store.append(sel)\n        return sel,np.concatenate(w)\n    return base",1)
open('work/gen.py','w').write(s)
s=open('work/gen3.py').read()
s=s.replace("keepc=.6,nadd=8000):\n","keepc=.6,nadd=8000,store=None):\n",1).replace("base=base_maker(nb,eta)","base=base_maker(nb,eta,store)").replace("global N_;N_=N;","global N_;N_=N;st=[];").replace("lamstop,verbose);b=","lamstop,verbose,store=st);b=").replace("lamstop,verbose)\n","lamstop,verbose,store=st)\n")
open('work/gen3.py','w').write(s)
E
export OMP_NUM_THREADS=2;P=/TOOLS/python3; rm work/g3_*.log; for a in ".5 .52 9 .03 2500" ".5 .53 9 .05 2500" ".3 .31 11 .03 3000" ".95 1.0 8 .04 1500" ".2 .206 13 .03 4000"; do timeout 260 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1 & done; sleep 80; for f in work/g3_*.log; do echo $f; grep -v Warn $f|tail -n 17 | cut -c1-150; done

description:
Reuse one base support for both window ends and retest
````

### TOOL RESULT  2026-12-31T10:44:32

````
[1]   Done                    timeout 260 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
[2]   Done                    timeout 260 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
[3]   Done                    timeout 260 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
[4]-  Exit 1                  timeout 260 $P work/gen3.py $a > "work/g3_${a// /_}.log" 2>&1
work/g3_.2_.206_13_.03_4000.log
work/g3_.3_.31_11_.03_3000.log
lam (np.float64(0.5664966418423615), np.float64(0.5904335707342812)) pair 1786 single 8674 t 30.0
rank 793 of 793 act 7510 delta 1.7403450341891467e-08 t 1.1
0 1e-09 True min y ratio 0.991 parts [0.0067, 1.2e-07, 3.5e-15] lam 0.831 t 0.1
0 0.0005 False min y ratio 0.895 parts [0.061, 0.057, 0.00088] lam 0.86 t 0.1
0 0.002 False min y ratio 0.621 parts [0.22, 0.21, 0.016] lam 0.95 t 0.1
0.25 1e-09 True min y ratio 0.372 parts [0.72, 6e-08, 3.5e-15] lam 0.786 t 0.1
0.25 0.0005 True min y ratio 0.344 parts [0.72, 0.03, 0.0009] lam 0.813 t 0.1
0.25 0.002 True min y ratio 0.262 parts [0.72, 0.12, 0.016] lam 0.898 t 0.1
0.5 1e-09 True min y ratio 0.175 parts [0.95, 3.4e-09, 3.6e-15] lam 0.737 t 0.1
0.5 0.0005 True min y ratio 0.173 parts [0.95, 0.0017, 0.00092] lam 0.758 t 0.1
0.5 0.002 True min y ratio 0.165 parts [0.95, 0.0068, 0.016] lam 0.825 t 0.11
0.75 1e-09 True min y ratio 0.389 parts [0.71, 5.9e-08, 3.7e-15] lam 0.724 t 0.12
0.75 0.0005 True min y ratio 0.362 parts [0.71, 0.029, 0.00094] lam 0.746 t 0.12
0.75 0.002 True min y ratio 0.283 parts [0.71, 0.12, 0.016] lam 0.816 t 0.12
1 1e-09 False min y ratio 0.992 parts [0.0057, 1.2e-07, 3.8e-15] lam 0.769 t 0.13
1 0.0005 True min y ratio 0.899 parts [0.06, 0.057, 0.00096] lam 0.791 t 0.11
1 0.002 True min y ratio 0.631 parts [0.22, 0.21, 0.016] lam 0.858 t 0.13
work/g3_.5_.52_9_.03_2500.log
lam (np.float64(0.5022578306012824), np.float64(0.4937159454161667)) pair 1118 single 6920 t 3.7
rank 505 of 505 act 6276 delta 8.11910881649969e-09 t 0.5
0 1e-09 False min y ratio 0.996 parts [0.0034, 4.7e-08, 1.2e-15] lam 0.594 t 0.08
0 0.0005 False min y ratio 0.951 parts [0.026, 0.023, 0.00031] lam 0.609 t 0.07
0 0.002 False min y ratio 0.822 parts [0.092, 0.086, 0.0055] lam 0.658 t 0.08
0.25 1e-09 True min y ratio 0.649 parts [0.35, 2.4e-08, 1.2e-15] lam 0.588 t 0.07
0.25 0.0005 True min y ratio 0.637 parts [0.35, 0.012, 0.00031] lam 0.602 t 0.07
0.25 0.002 True min y ratio 0.6 parts [0.35, 0.048, 0.0055] lam 0.647 t 0.07
0.5 1e-09 True min y ratio 0.538 parts [0.46, 1e-09, 1.2e-15] lam 0.578 t 0.08
0.5 0.0005 True min y ratio 0.538 parts [0.46, 0.00051, 0.00031] lam 0.592 t 0.08
0.5 0.002 True min y ratio 0.536 parts [0.46, 0.0021, 0.0055] lam 0.636 t 0.07
0.75 1e-09 True min y ratio 0.657 parts [0.34, 2.4e-08, 1.2e-15] lam 0.57 t 0.08
0.75 0.0005 True min y ratio 0.645 parts [0.34, 0.012, 0.00032] lam 0.585 t 0.07
0.75 0.002 True min y ratio 0.608 parts [0.34, 0.048, 0.0056] lam 0.631 t 0.08
1 1e-09 False min y ratio 0.996 parts [0.0034, 4.7e-08, 1.3e-15] lam 0.589 t 0.08
1 0.0005 True min y ratio 0.952 parts [0.025, 0.023, 0.00032] lam 0.608 t 0.08
1 0.002 True min y ratio 0.824 parts [0.091, 0.085, 0.0056] lam 0.669 t 0.08
work/g3_.5_.53_9_.05_2500.log
lam (np.float64(0.6115877049506304), np.float64(0.6066486289061741)) pair 1004 single 6962 t 3.2
rank 505 of 505 act 6270 delta 7.434131756867041e-09 t 0.5
0 1e-09 False min y ratio 0.997 parts [0.0024, 3.4e-08, 5.9e-16] lam 0.714 t 0.07
0 0.0005 False min y ratio 0.976 parts [0.018, 0.017, 0.00015] lam 0.731 t 0.07
0 0.002 False min y ratio 0.909 parts [0.067, 0.064, 0.0026] lam 0.81 t 0.07
0.25 1e-09 True min y ratio 0.736 parts [0.38, 1.7e-08, 5.9e-16] lam 0.716 t 0.07
0.25 0.0005 True min y ratio 0.73 parts [0.38, 0.0085, 0.00015] lam 0.731 t 0.07
0.25 0.002 True min y ratio 0.711 parts [0.38, 0.034, 0.0026] lam 0.779 t 0.07
0.5 1e-09 True min y ratio 0.65 parts [0.49, 6.6e-10, 5.8e-16] lam 0.71 t 0.07
0.5 0.0005 True min y ratio 0.65 parts [0.49, 0.00033, 0.00015] lam 0.724 t 0.07
0.5 0.002 True min y rat
[... 1481 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:44:52

````
command:
cd /WORK; tail -n 8 work/g3_.2_.206_13_.03_4000.log | cut -c1-150; python3 - <<'E'
s=open('work/win.py').read()
s=s.replace("th=(IV(r0)-IV(r1))/Dl;om=1.-th","clip=lambda z:IV(np.clip(z.l,0,1),np.clip(z.h,0,1));assert r1<=ra<=rb<=r2;th=clip((IV(r0)-IV(r1))/Dl);om=clip(1.-th)")
s=s.replace("thw=(IV(ra,rb)-IV(r1))/Dl;omw=1.-thw","thw=clip((IV(ra,rb)-IV(r1))/Dl);omw=clip(1.-thw)")
s=s.replace("        lo=np.minimum(dn(omw.l*0),0)\n","")
s=s.replace("ya=[(1.-(IV(x)-IV(r1))/Dl)*w.y[0]+((IV(x)-IV(r1))/Dl)*w.y[1] for x in (ra,rb)]","tx=[clip((IV(x)-IV(r1))/Dl) for x in (ra,rb)];ya=[clip(1.-t)*w.y[0]+t*w.y[1] for t in tx]")
s=s.replace("ok1=bool(np.all(dn(ymin+c.l)>=0))","ok1=bool(np.all(dn(ymin+c.l)[ac]>=0)) and bool(np.all(w.y[0]>=0) and np.all(w.y[1]>=0))")
s=s.replace("for x,yy in zip((ra,rb),ya):\n            t=(IV(x)-IV(r1))/Dl;z=((1.-t)*Bp[0]+t*Bp[1]).h","for t,yy in zip(tx,ya):\n            z=(clip(1.-t)*Bp[0]+t*Bp[1]).h")
open('work/win.py','w').write(s)
E
grep -n -i "one-sided\|1-R\|1−R\|cusp" notes.md | cut -c1-330 | head -40

description:
Clip interpolation parameter and find cusp notes
````

### TOOL RESULT  2026-12-31T10:44:52

````
9:  (1-2P_O)(1-2S_b)=1-2Pi_b, S_b=straddle prob. If S_b=R/2 for all b then eps=e/(1-R) exactly.
19:Base law eps = e/(1-R), independent of the pair. R=1-1/2 int_0^pi e.
55:In tube cusp C1 (u=alpha*bt/s, bt=pi-beta, K~s(u-1), 0<u<2, B: u>2) every rectangle kills ln u (separable), but int_0^2 (u-1) ln u du = 1 != 0. So finite-mass homogeneous rectangle laws cannot exist: corners must run to the cusp ends, cost (M,s')+ ~ s^2 log(1/s) on capacity O(s^2).
66:- s->0 tube: homogeneous exact rectangle law exists: near corner density w=(b-1)+(2-b)u/2 (1<=b<=2), log extents independent with Laplace transform R, (1-R)^2=z/(z+b) (tail x^{-1/2}); one-sided version (1-R)=z/(z+p) = type I. Needs truncation at cusp ends and coupling to bulk/layer: not done. OBSTACLE for the full answer.
````

### TOOL CALL Bash  2026-12-31T10:45:00

````
command:
cd /WORK; cat > work/genall.py <<'E'
import sys,time,os;sys.path.insert(0,'work');from gen3 import *;import multiprocessing as mp
def job(a):
    r1,r2,N,eta,nb,tm=a;fn='work/cert/w_%.5f_%.5f_%d.npz'%(r1,r2,N)
    if os.path.exists(fn): return
    t=time.time()
    try:
        ce=window(r1,r2,N,eta,nb,tmax=tm)
        if ce is None: print(a,'none',flush=True);return
        w=Window(ce);bad=[];wl=0;nm=9;x=r1;h=3e-3;k=0
        while x<r2*(1-1e-9):
            y=min(x*(1+2*h),r2);ok=w.test(x,y)
            if ok: wl=max(wl,w.lam);nm=min(nm,w.neg);x=y;k+=1;h=min(h*1.2,4e-3)
            else:
                h/=2
                if h<2e-4: bad.append(round((x-r1)/(r2-r1),3));bad.append((round(w.neg,2),round(w.lam,2)));break
        print(a[:4],'lam %.2f %.2f'%ce['lam'],'OK' if not bad else 'BAD',bad,'sub',k,'maxlam %.3f minratio %.3f'%(wl,nm),'np',len(ce['P'][4]),'ns',len(ce['S'][4]),'t',round(time.time()-t),flush=True)
        if not bad: np.savez_compressed(fn,**{'P%d'%i:z for i,z in enumerate(ce['P'])},**{'S%d'%i:z for i,z in enumerate(ce['S'])},tau=ce['tau'],r=np.array([r1,r2]))
    except Exception as e: print(a,'ERR',repr(e)[:150],flush=True)
if __name__=='__main__':
    lo,hi,w,N,eta,nb,tm=[float(z) for z in sys.argv[1:8]];np_=int(sys.argv[8]);n=int(np.ceil(np.log(hi/lo)/np.log(1+w)));g=[float('%.6g'%z) for z in np.geomspace(lo,hi,n+1)]
    os.makedirs('work/cert',exist_ok=True)
    with mp.get_context('fork').Pool(np_) as p: p.map(job,[(g[i],g[i+1],int(N),eta,int(nb),tm) for i in range(n)],1)
E
export OMP_NUM_THREADS=1;P=/TOOLS/python3
nohup $P work/genall.py .5 1.0 .05 9 .05 2500 100 8 > work/ga_a.log 2>&1 &
sleep 55; cat /WORK/work/ga_a.log | cut -c1-200

description:
Generate certificates for the ratio range one half to one in the background
````

### TOOL RESULT  2026-12-31T10:45:55

````
[1]+  Done                    nohup $P work/genall.py .5 1.0 .05 9 .05 2500 100 8 > work/ga_a.log 2>&1
(0.523647, 0.548412, 9, 0.05) lam 0.59 0.54 OK [] sub 7 maxlam 0.777 minratio 0.688 np 1026 ns 6986 t 4
(0.629961, 0.659754, 9, 0.05) lam 0.54 0.47 OK [] sub 7 maxlam 0.651 minratio 0.707 np 1076 ns 6968 t 5
(0.5, 0.523647, 9, 0.05) lam 0.64 0.62 OK [] sub 7 maxlam 0.853 minratio 0.672 np 1056 ns 6948 t 5
(0.690956, 0.723635, 9, 0.05) lam 0.45 0.43 OK [] sub 7 maxlam 0.611 minratio 0.746 np 1090 ns 6974 t 5
(0.659754, 0.690956, 9, 0.05) lam 0.51 0.45 OK [] sub 7 maxlam 0.665 minratio 0.758 np 1078 ns 6988 t 5
(0.601513, 0.629961, 9, 0.05) lam 0.57 0.46 OK [] sub 7 maxlam 0.727 minratio 0.728 np 1048 ns 6994 t 5
(0.548412, 0.574349, 9, 0.05) lam 0.55 0.57 OK [] sub 7 maxlam 0.809 minratio 0.738 np 1106 ns 6940 t 5
(0.574349, 0.601513, 9, 0.05) lam 0.51 0.58 OK [] sub 7 maxlam 0.831 minratio 0.761 np 1050 ns 6974 t 5
(0.723635, 0.757858, 9, 0.05) lam 0.43 0.43 OK [] sub 7 maxlam 0.610 minratio 0.744 np 1060 ns 6992 t 5
(0.831238, 0.870551, 9, 0.05) lam 0.43 0.42 OK [] sub 7 maxlam 0.598 minratio 0.643 np 1068 ns 6990 t 5
(0.757858, 0.793701, 9, 0.05) lam 0.43 0.41 OK [] sub 7 maxlam 0.568 minratio 0.585 np 1092 ns 6992 t 5
(0.793701, 0.831238, 9, 0.05) lam 0.41 0.40 OK [] sub 7 maxlam 0.579 minratio 0.762 np 1042 ns 6994 t 5
(0.870551, 0.911722, 9, 0.05) lam 0.41 0.39 OK [] sub 7 maxlam 0.536 minratio 0.783 np 1048 ns 7000 t 5
(0.954842, 1.0, 9, 0.05) lam 0.40 0.41 OK [] sub 7 maxlam 0.608 minratio 0.752 np 1030 ns 6984 t 5
(0.911722, 0.954842, 9, 0.05) lam 0.39 0.39 OK [] sub 7 maxlam 0.542 minratio 0.749 np 1062 ns 7002 t 6
````

### TOOL CALL Bash  2026-12-31T10:45:59

````
command:
cd /WORK; export OMP_NUM_THREADS=1;P=/TOOLS/python3
(setsid nohup sh -c "$P work/genall.py .3 .5 .04 11 .04 3000 200 7; $P work/genall.py .2 .3 .03 13 .03 4000 900 7" > work/ga_b.log 2>&1 &)
sed -n 1,75p notes.md | cut -c1-420

description:
Launch lower ratio range and reread notes on the small s regime
````

### TOOL RESULT  2026-12-31T10:45:59

````
# Notes (session 2026-12-31 09:16 start)
Reduction (one party): find law Pi of odd sign functions f (Alice) s.t. for each b exists g_b in [-1,1] with E f(a)g_b = F(a,b).
-dF/dalpha = H_b(a)=<Ta,b^>, T=diag(s,c), b^=Jb ; e(a)=|T^2 a| ; outer arc O_b = {H_b>=e}; int_O(H_b-e)=R=1-1/2 int_0^pi e for all b.
Single jumps density e1=e+m, triples nu(t1,t2,t3). Need on outer: 2*nu-flow = H_b-e-m ; inner |H_b-M_b|<=e+m. Budget automatic: int_O m = R-2nu(=_b).
s->0: layer a=(-y,1), b=e1+s*zeta: W=1/2(1+y^2)^-3/2(1+2 zeta y - zeta^2)+ ; bulk a=(1,s tau): W=s^2(cosb+tau sinb-|tau|)+ (tent on [-1/K,K]).
## Findings 09:16-10:00
- LP over three-jump triples (work/iso_lp.py, work/gen_lp.py): feasible at all phi tested (.7854,.3,.1,.03,.01), with inner constraint margin t>=.7 (r<=e1-t(e-|H|)). So plenty of room.
- KEY MODEL "base+pair": Alice = base jump t3 with density eps/2 on half turn, times independent local pair flip (x,y) with density kappa. Parity: P(odd in O_b)=Pi_b gives
  (1-2P_O)(1-2S_b)=1-2Pi_b, S_b=straddle prob. If S_b=R/2 for all b then eps=e/(1-R) exactly.
  Works if kappa=k(x1-x2) in any coordinate x with range <= width of every O_b, 2*int u k = R/2. Natural coordinate x=int dtheta/P(theta) (s->0: x=arcsinh tau; min width 2*arcsinh 1=1.763).
  O_b equation (t3 in I, pair in O): need |g|<=1 with local flow; edges are tight (g=1 at l, g=-1 at r).
## Tube exact solution (10:00)
s->0, tube 1<<tau<<1/s, O=(0,K), W=(2/K)(1-tau/K)dtau (units s^2, R=1). kappa=dt1 dt2/(4 t2^2) on 0<t1<t2, response B(t1,t2)=2(t2/K)^2-1 for t2<K, forced +1 for t1<K<t2.
Exactly solves (1/2)W(z)=int_{y>z}B kappa - int_{x<z}B kappa. Bulk, side-separated: B=(2y^2+1-K^2)/(1+K^2) with same kappa solves tent W, but kappa has log mass at y->0: must be modified near tau=0.
## Exact bulk solution (09:55). VERY PROMISING
kappa0 (units R): (i) box x in(-1,0),y in(0,1) density 1/4; (ii) 0<x<y, y>1 density 1/(4y^2); mirrored. Constant flux 1/4 (mass of pairs around any point), balanced, no arc contains O_K.
Bulk W (tent) solved exactly with m=0 (K>=1): type (ii) response B=(2y^2+1-K^2)/(1+K^2) (y<K); box response g=1-4k^ 1[y>K x'], k^=K/(1+K^2), x'=|x|<1/K.
[setup value] for all phi: tau=tan(theta) (theta = direction of Ta, a=a(theta)), Lam=s/c, y=1/(Lam tau). kappa = R*[ 1/(4 tau2^2) on 0<t1<t2, t2>1, t1<1/Lam (mirrored) + box |tau|<1 opposite signs 1/4 dtdt + box |y|<1 opposite signs 1/4 dy dy ].
Base law eps = e/(1-R), independent of the pair. R=1-1/2 int_0^pi e.
- 10:10 candidate tested (work/cand_lp.py): works for all b with layer (theta=pi/2) in the INNER arc, with margin. Fails (viol ~.3-.5R) when base layer in O_b, and small viol (.08R) at iso tau0=+-1. Next: make pair law depend on base position t3 (rotate theta so t3 -> infinity).
- 10:20 OBSTACLE for hop-only laws in the layer (s->0): take z in layer. b with l=-inf forces e1+2(rho_ext-rho_mid)=e+eps/2, edge b with l=z forces e1+2(rho_ext-rho_mid)<=e, difference must come from triples with a FAR member (bulk, theta~0). So long jumps layer<->bulk of total mass O(R) are necessary.
- 10:45 Swap Alice/Bob symmetry shows: layer pairs (y1,y2) need a far third member on the OPPOSITE side. New candidate: T=(pair,q), pair types: P0 box tau in(-1,0)x(0,1); Pinf box |y|<1; P+ 0<t1<t2 (dens 1/(4 t2^2), t2>1,t1<1/Lam); P- mirror. Third q: far from the pair (P0: near inf; Pinf: near 0; P+: negative side; P-: positive side), laws lam_type(q) to be found (work/type_lp.py).
## 11:0x KEY IDEA 2 ("acute law, no free response")
Take only ACUTE triples (all gaps <90deg in theta). Then every quarter arc O_b holds 1 or 2 members. 1 in O: forced +. 2 in O: free, CHOOSE g=0. With m=0 (single density e1=e, total triple mass R) the outer equation is
   nu-density{z in T, other two not in O_b} = W_b(z)/2  for all z in O_b.   (COV)
No inequality except nu>=0 and the inner bound. All of |g|<=1 is slack for corrections (product flows between far pairs).
Isotropic: a_i=90-gap_i, sum 90, marginal cdf G: G(x)+G(90-x)-1=c(x) solvable with lots of
[... 7710 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:51:26

````
command:
cd /WORK; date -u; cut -c1-190 work/ga_b.log; du -sh work/cert; cat >> notes.md <<'E'
## 10:55 WINDOW CHECKER WORKS (work/win.py, work/gen3.py, work/genall.py). Certificates work/cert/w_r1_r2_N.npz
Same base support at both ends (store), eta .05 (N=9), windows 5 percent wide certify in 7 sub-windows, 0.1 s each. rho in [.5,1] done (15 windows, max cap ratio .85).
## 11:00 s->0 STRUCTURE (for a later full proof, not done)
- In the middle (rho<<tau<<1/rho, tau=tan th): K dt ds = rho^2 dtau_t 2 dtau_s (1-tau_s^2+2 tau_t tau_s)/(1+tau_s^2)^2. Near strip lives on tau in (1,1/rho), far strip on (rho,1), rate rho^2 per log unit.
- Every 6-jump walk = triangle of three points on the circle mod 90, each with local order ts or st: Z=(+++), A'=(-++), A=(--+), Y=(---). Deep pairs have K~0, so triangle edges must cancel: triangulation of a polygon. Load per site bounded <=> zigzag triangulation (partner of x is -x or L-x). So the log obstruction is resolved with O(1) load per site.
- Continuous version: one-sided law M=K+r int_{t'>t}K with a having hazard r (exact), far partner y with symmetric law on (a,t) mirrored makes the far flux divergence free.
- Missing: uniform treatment of the ends (bulk tau~1, layer tau~1/rho) + deep tails + all intermediate rho. Estimated too long for this session.
E

description:
Check certificate progress and record the small s structure
````

### TOOL RESULT  2026-12-31T10:51:26

````
Thu Dec 31 10:51:26 UTC 2026
(0.373421, 0.387298, 11, 0.04) lam 0.65 0.67 OK [] sub 5 maxlam 0.889 minratio 0.373 np 1684 ns 8714 t 15
(0.360042, 0.373421, 11, 0.04) lam 0.63 0.69 OK [] sub 6 maxlam 0.984 minratio 0.309 np 1668 ns 8736 t 19
(0.334704, 0.347142, 11, 0.04) lam 0.59 0.69 OK [] sub 5 maxlam 0.934 minratio 0.175 np 1758 ns 8702 t 22
(0.347142, 0.360042, 11, 0.04) lam 0.61 0.66 OK [] sub 5 maxlam 0.904 minratio 0.373 np 1734 ns 8722 t 22
(0.387298, 0.401691, 11, 0.04) lam 0.63 0.69 OK [] sub 5 maxlam 0.944 minratio 0.311 np 1548 ns 8750 t 11
(0.311148, 0.322711, 11, 0.04) lam 0.61 0.69 BAD [0.318, (np.float64(-0.01), 0.79)] sub 3 maxlam 0.943 minratio 0.005 np 1812 ns 8684 t 28
(0.322711, 0.334704, 11, 0.04) lam 0.54 0.59 OK [] sub 5 maxlam 0.929 minratio 0.407 np 1768 ns 8680 t 29
(0.3, 0.311148, 11, 0.04) lam 0.62 0.65 OK [] sub 7 maxlam 0.951 minratio 0.385 np 1834 ns 8650 t 29
(0.416618, 0.4321, 11, 0.04) lam 0.57 0.55 OK [] sub 5 maxlam 0.863 minratio 0.599 np 1520 ns 8808 t 8
(0.401691, 0.416618, 11, 0.04) lam 0.49 0.70 OK [] sub 5 maxlam 0.997 minratio 0.518 np 1656 ns 8746 t 16
(0.4321, 0.448158, 11, 0.04) lam 0.67 0.70 OK [] sub 5 maxlam 0.935 minratio 0.581 np 1484 ns 8804 t 14
(0.482085, 0.5, 11, 0.04, 3000, 200.0) ERR AssertionError((Fraction(642310525696, 3), np.float64(0.19472600668872858)))
(0.464812, 0.482085, 11, 0.04) lam 0.40 0.66 OK [] sub 5 maxlam 0.899 minratio 0.455 np 1514 ns 8828 t 17
(0.448158, 0.464812, 11, 0.04) lam 0.37 0.34 OK [] sub 5 maxlam 0.592 minratio 0.569 np 1764 ns 8772 t 21
/WORK/work/win.py:29: RuntimeWarning: divide by zero encountered in divide
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1e-10*lam[-
/WORK/work/win.py:29: RuntimeWarning: invalid value encountered in multiply
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1e-10*lam[-
/WORK/work/win.py:30: RuntimeWarning: invalid value encountered in multiply
  w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
(0.237957, 0.244949, 13, 0.03, 4000, 900.0) ERR AssertionError(('neumann', nan))
(0.231164, 0.237957, 13, 0.03) lam 0.66 0.58 BAD [0.262, (np.float64(-0.0), 0.85)] sub 3 maxlam 0.977 minratio 0.046 np 2636 ns 11804 t 111
(0.224565, 0.231164, 13, 0.03) lam 0.63 0.65 BAD [0.0, (np.float64(0.34), 1.0)] sub 0 maxlam 0.000 minratio 9.000 np 2586 ns 11806 t 112
/WORK/work/win.py:29: RuntimeWarning: divide by zero encountered in divide
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1e-10*lam[-
/WORK/work/win.py:29: RuntimeWarning: invalid value encountered in multiply
  wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1e-10*lam[-
/WORK/work/win.py:30: RuntimeWarning: invalid value encountered in multiply
  w.C=(D[:,None]*w.A.T)*sc[None]@(Uu[:,k]/lam[k])@Uu[:,k].T*sc[None]
(0.211927, 0.218154, 13, 0.03, 4000, 900.0) ERR AssertionError(('neumann', nan))
(0.218154, 0.224565, 13, 0.03) lam 0.64 0.64 BAD [0.19, (np.float64(-0.0), 0.9)] sub 5 maxlam 0.995 minratio 0.047 np 2564 ns 11790 t 133
(0.205877, 0.211927, 13, 0.03) lam 0.68 0.68 BAD [0.0, (np.float64(0.84), 1.06)] sub 0 maxlam 0.000 minratio 9.000 np 2504 ns 11844 t 148
(0.244949, 0.252147, 13, 0.03) lam 0.65 0.60 BAD [0.418, (np.float64(-0.0), 0.81)] sub 4 maxlam 0.934 minratio 0.007 np 2582 ns 11840 t 93
(0.252147, 0.259556, 13, 0.03) lam 0.66 0.57 BAD [0.418, (np.float64(-0.0), 0.77)] sub 4 maxlam 0.886 minratio 0.007 np 
[... 695 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:52:35

````
command:
cd /WORK; python3 - <<'E'
s=open('work/genall.py').read()
s=s.replace("def job(a):\n","def job(a):\n    for sd in range(3):\n        if job1(a,sd): return\ndef job1(a,sd):\n").replace("if os.path.exists(fn): return","if os.path.exists(fn): return 1").replace("window(r1,r2,N,eta,nb,tmax=tm)","window(r1,r2,N,eta,nb,tmax=tm,seed=sd,lamstop=LS)")
s=s.replace("print(a,'none',flush=True);return","print(a,'none',flush=True);return 0")
s=s.replace("tau=ce['tau'],r=np.array([r1,r2]))","tau=ce['tau'],r=np.array([r1,r2]))\n        return not bad")
s=s.replace("if __name__","LS=float(sys.argv[9]) if len(sys.argv)>9 else .7\nif __name__")
open('work/genall.py','w').write(s)
E
export OMP_NUM_THREADS=1;P=/TOOLS/python3
(setsid nohup sh -c "$P work/genall.py .482085 .5 .02 10 .05 3500 100 2; $P work/genall.py .3 .322711 .02 11 .04 4500 300 4 .5" > work/ga_c.log 2>&1 &)
(setsid nohup $P work/genall.py .24 .3 .015 13 .04 8000 500 6 .5 > work/ga_d.log 2>&1 &)
(setsid nohup $P work/genall.py .2 .24 .012 14 .04 9000 900 3 .55 > work/ga_e.log 2>&1 &)
nproc; uptime; free -g | sed -n 2p; wc -l work/core.py work/ver.py work/win.py; sed -n 1,80p work/core.py | cut -c1-330

description:
Launch refined low range certificate runs and view the core checker module
````

### TOOL RESULT  2026-12-31T10:52:35

````
1
 10:52:35 up 30 days, 12:02,  3 users,  load average: 52.86, 50.24, 46.01
Mem:            1007         333         427           0         246         667
  164 work/core.py
  100 work/ver.py
   56 work/win.py
  320 total
import numpy as np
# ---------- interval arrays: tuples (lo,hi) ----------
dn=lambda x:np.nextafter(x,-np.inf);up=lambda x:np.nextafter(x,np.inf)
def I(x): x=np.asarray(x,float);return (x,x)
def add(a,b): return dn(a[0]+b[0]),up(a[1]+b[1])
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return dn(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),up(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3])))
def inv(a):
    assert np.all(a[0]>0);return dn(1/a[1]),up(1/a[0])
def div(a,b): return mul(a,inv(b))
def sqrt(a):
    assert np.all(a[0]>=0);return dn(np.sqrt(a[0])),up(np.sqrt(a[1]))
def ix(a,k): return a[0][k],a[1][k]
def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
def scal(a,x): return mul(a,I(x))
def isum(a,axis):
    # rigorous sum: float sum plus n*eps*sum|.|
    n=a[0].shape[axis];e=(n+2)*2.3e-16;l,h=a[0].sum(axis),a[1].sum(axis);m=np.maximum(np.abs(a[0]),np.abs(a[1])).sum(axis)*e*1.01+1e-300;return l-m,h+m
class Quant:
    """all kernel quantities on a theta grid tau[0]=0<tau[1]<..<tau[N-1] (tan of the nodes), rho in [ra,rb]"""
    def __init__(q,tau,ra,rb,M=200):
        N=len(tau);q.N=N;t=I(np.asarray(tau,float));one=I(np.ones(N));cs=inv(sqrt(add(one,mul(t,t))));sn=mul(t,cs)
        # nodes 0..4N-1 over 360 degrees plus one extra
        co=cat(cat(cat(cs,neg(sn)),neg(cs)),sn);si=cat(cat(cat(sn,cs),neg(sn)),neg(cs));co=cat(co,ix(co,slice(0,1)));si=cat(si,ix(si,slice(0,1)))
        # exact zeros/ones at the axis nodes
        for k,(x,y) in enumerate([(1,0),(0,1),(-1,0),(0,-1),(1,0)]):
            for v,z in ((co,x),(si,y)): v[0][k*N]=z;v[1][k*N]=z
        r=(np.float64(ra),np.float64(rb));c=inv(sqrt(add(I(1.),mul(r,r))));s=mul(r,c)
        c2,s2=mul(c,c),mul(s,s);csx=mul(c,s);C=sub(c2,s2);q.c,q.s=c,s
        x2,y2=mul(co,co),mul(si,si);x2=(np.maximum(x2[0],0),x2[1]);y2=(np.maximum(y2[0],0),y2[1])
        P=sqrt(add(mul(c2,x2),mul(s2,y2)));Q=np.roll(P[0][:-1],-N),np.roll(P[1][:-1],-N);Q=cat(Q,ix(Q,slice(0,1)));q.P,q.Q,q.co,q.si=P,Q,co,si
        n4=4*N;i=np.arange(n4)
        cd=lambda a,b:add(mul(ix(co,a),ix(co,b)),mul(ix(si,a),ix(si,b)));sd=lambda a,b:sub(mul(ix(si,a),ix(co,b)),mul(ix(co,a),ix(si,b)))  # cos,sin(th_a-th_b)
        Cd,Sd=cd(i+1,i),sd(i+1,i);q.Cd,q.Sd=Cd,Sd
        Pi,Pj,Qi,Qj=ix(P,i),ix(P,i+1),ix(Q,i),ix(Q,i+1);PP=mul(Pi,Pj)
        # alpha increments: sin = cs*sin(dth)/(PP'), cos = (c^2 co co' + s^2 si si')/(PP')
        dota=add(mul(c2,mul(ix(co,i),ix(co,i+1))),mul(s2,mul(ix(si,i),ix(si,i+1))));q.ta=div(mul(csx,Sd),add(PP,dota));q.omca=div(sub(PP,dota),PP)
        dotb=add(add(PP,mul(Qi,Qj)),I(np.zeros(n4)));dotb=mul(dotb,Cd);x=mul(sub(mul(Qi,Pj),mul(Pi,Qj)),Sd);dotb=add(dotb,x)
        crb=add(mul(add(PP,mul(Qi,Qj)),Sd),mul(sub(mul(Pi,Qj),mul(Qi,Pj)),Cd));q.tb=div(crb,add(I(np.ones(n4)),dotb));q.omcb=mul(crb,q.tb)
        # omca more stably: sin*tan(half)
        q.omca=mul(div(mul(csx,Sd),PP),q.ta)
        # node kernel Kh[i,j], i in 0..2N, j=i+d-(N), stored by j index mod 4N with sign from lift (exact since 360 periodic)
        a=np.arange(4*N+1)[:,None];b=np.arange(4*N+1)[None]
        cD=add(mul(ix(co,a),ix(co,b)),mul(ix(si,a),ix(si,b)));sD=sub(mul(ix(si,a),ix(co,b)),mul(ix(co,a),ix(si,b)))
        q.Kh=mul(mul(csx,inv(ix(P,a))),add(mul(ix(P,b),cD),mul(ix(Q,b),sD)))
        # F(a_i,b_j)= <T'a_i,b_j>, T'a=P u+(g/P) w, g=-C sin cos
        g=neg(mul(C,mul(co,si)));q.g=g;gP=div(g,P)
        Fm=lambda a,b:add(mul(ix(P,b),add(mul(ix(P,a),cd(b,a)),mul(ix(gP,a),sd(b,a)))),mul(ix(Q,b),sub(mul(ix(gP,a),cd(b,a)),mul(ix(P,a),sd(b,a)))))
        q.F=Fm
        n2=2*N
        i=np.arange(n2);qt=lambda a:scal(a,.25)
        hh=neg(g)   # <Tu,Tw> with T=diag(s,c): (c^2-s^2
[... 2847 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T10:52:36

````
command:
cd /WORK; cut -c1-420 work/ver.py; sed -n 80,140p work/core.py | cut -c1-330; date -u

description:
Read the interval core that goes into the final checker
````

### TOOL RESULT  2026-12-31T10:52:36

````
import numpy as np
E16=2.3e-16
def dn(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)
class IV:
    __slots__=('l','h');__array_priority__=100
    def __init__(s,l,h=None): s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=iv(b);return IV(dn(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return IV(-a.h,-a.l)
    def __sub__(a,b): return a+(-iv(b))
    def __rsub__(a,b): return iv(b)+(-a)
    def __mul__(a,b):
        b=iv(b);p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return IV(dn(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def inv(a):
        assert np.all((a.l>0)|(a.h<0));return IV(dn(1/a.h),up(1/a.l))
    def __truediv__(a,b): return a*iv(b).inv()
    def __rtruediv__(a,b): return iv(b)*a.inv()
    def sqrt(a): assert np.all(a.l>=0);return IV(np.maximum(dn(np.sqrt(a.l)),0),up(np.sqrt(a.h)))
    def sq(a): b=a*a;return IV(np.maximum(b.l,0),b.h)
    def __getitem__(a,k): return IV(a.l[k],a.h[k])
    def sum(a,ax):
        n=a.l.shape[ax];m=np.maximum(np.abs(a.l),np.abs(a.h)).sum(ax)*((n+4)*E16)+1e-300;return IV(dn(a.l.sum(ax)-m),up(a.h.sum(ax)+m))
    def abs(a): return np.maximum(np.abs(a.l),np.abs(a.h))
def iv(x): return x if isinstance(x,IV) else IV(x)
class J:
    """value, first and second derivative in rho, as intervals"""
    __slots__=('v','d','e');__array_priority__=200
    def __init__(s,v,d=0.,e=0.): s.v,s.d,s.e=iv(v),iv(d),iv(e)
    def __add__(a,b): b=jt(b);return J(a.v+b.v,a.d+b.d,a.e+b.e)
    __radd__=__add__
    def __neg__(a): return J(-a.v,-a.d,-a.e)
    def __sub__(a,b): return a+(-jt(b))
    def __rsub__(a,b): return jt(b)+(-a)
    def __mul__(a,b):
        if not isinstance(b,J): b=iv(b);return J(a.v*b,a.d*b,a.e*b)
        return J(a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+2.*(a.d*b.d)+a.v*b.e)
    __rmul__=__mul__
    def inv(a): i=a.v.inv();i2=i*i;d=-(a.d*i2);return J(i,d,-(a.e*i2)+2.*(a.d.sq()*(i2*i)))
    def __truediv__(a,b): return a*(b.inv() if isinstance(b,J) else iv(b).inv())
    def __rtruediv__(a,b): return jt(b)*a.inv()
    def sqrt(a): s=a.v.sqrt();h=(2.*s).inv();d=a.d*h;return J(s,d,(a.e-2.*d.sq())*h)
    def sq(a): return J(a.v.sq(),2.*(a.v*a.d),2.*(a.d.sq()+a.v*a.e))
    def __getitem__(a,k): return J(a.v[k],a.d[k],a.e[k])
    def sum(a,ax): return J(a.v.sum(ax),a.d.sum(ax),a.e.sum(ax))
def jt(x): return x if isinstance(x,J) else J(x,np.zeros(np.shape(iv(x).l)),np.zeros(np.shape(iv(x).l)))
def full(x,shape):
    g=lambda z:np.broadcast_to(z,shape)
    return J(IV(g(x.v.l),g(x.v.h)),IV(g(x.d.l),g(x.d.h)),IV(g(x.e.l),g(x.e.h)))
class Grid:
    """cos and sin of the nodes theta_0=0<...<theta_{4N}=360 degrees from tau_i=tan(theta_i), i<N"""
    def __init__(q,tau):
        tau=np.asarray(tau,float);N=q.N=len(tau);assert tau[0]==0 and np.all(np.diff(tau)>0);q.tau=tau
        cs=(1.+IV(tau).sq()).sqrt().inv();sn=IV(tau)*cs;cs.l[0]=cs.h[0]=1.;sn.l[0]=sn.h[0]=0.
        f=lambda *z:IV(np.concatenate([w.l for w in z]),np.concatenate([w.h for w in z]))
        q.co=f(cs,-sn,-cs,sn,cs[:1]);q.si=f(sn,cs,-sn,-cs,sn[:1])
        i=np.arange(4*N);q.sd=q.sinab(i+1,i);q.cd=q.cosab(i+1,i);assert np.all(q.sd.l>0) and np.all(q.cd.l>0)
    def cosab(q,a,b): return q.co[a]*q.co[b]+q.si[a]*q.si[b]
    def sinab(q,a,b): return q.si[a]*q.co[b]-q.co[a]*q.si[b]
class Quant:
    """kernel quantities; rho = jet with interval value.  M = number of pieces per cell in the triangle masses"""
    def __init__(q,g,r0,r1,M):
        N=g.N;n2=2*N;n4=4*N;rho=J(IV(r0,r1),1.,0.);c=(1.+rho.sq()).sqrt().inv();s=rho*c;c2,s2,cs=c.sq(),s.sq(),c*s
        P=(c2*g.co.sq()+s2*g.si.sq()).sqrt();idx=(np.arange(n4+1)+N)%n4;Q=P[idx];h=(c2-s2)*(g.co*g.si);gP=-h/P   # h=<Tu,Tw>, T=diag(s,c)
        i=np.arange(n4);Pi,Pj,Qi,Qj=P[i],P[i+1],Q[i],Q[i+1];PP=Pi*Pj;QQ=Qi*Qj;X=Pi*Qj-Qi*Pj
        sa=cs*g.sd/PP;da=c2*(g.co[i]*g.co[i+1])+s2*(g.si[i]*g.si[i+1]);ta=cs*g.sd/(PP+da)          # tan(half
[... 6993 more characters cut ...]
````

## ASSISTANT  2026-12-31T10:52:54

The checker core is reviewed. Next, progress on the refined runs, then I'll save disk by rounding the certificates.

### TOOL CALL Bash  2026-12-31T10:52:56

````
command:
cd /WORK; sleep 45; date -u; for f in c d e; do echo == $f; grep -v "Warn\|wt=\|w.C=" work/ga_$f.log | cut -c1-200; done; ls -la work/cert | head -5; sed -n 141,164p work/core.py | cut -c1-260

description:
Check refined certificate runs
````

### TOOL RESULT  2026-12-31T10:53:41

````
Thu Dec 31 10:53:41 UTC 2026
== c
(0.482085, 0.490961, 10, 0.05) lam 0.57 0.58 OK [] sub 3 maxlam 0.845 minratio 0.889 np 1296 ns 9718 t 7
(0.490961, 0.5, 10, 0.05) lam 0.68 0.58 OK [] sub 3 maxlam 0.839 minratio 0.908 np 1376 ns 9706 t 9
== d
== e
total 2968
drwxrwxr-x 2 user user   4096 Dec 31 10:52 .
drwxrwxr-x 4 user user   4096 Dec 31 10:52 ..
-rw-rw-r-- 1 user user 195798 Dec 31 10:50 w_0.25956_0.26718_13.npz
-rw-rw-r-- 1 user user 120681 Dec 31 10:46 w_0.30000_0.31115_11.npz
            a=cc(L[nm]);setattr(q,nm,np.bincount(a[1]*n2*N*2+a[0],a[2],2*n2*N*2).reshape(2,n2,N,2))
            a=cc(L['B'+nm]);w=a[2];ps=lambda s:np.bincount(a[1]*n2*N*2+a[0],np.maximum(s*w,0),2*n2*N*2).reshape(2,n2,N,2);setattr(q,'B'+nm+'p',ps(1));setattr(q,'B'+nm+'m',ps(-1))
    def exact_ok(q,W1):
        return np.all(q.tri==W1) and np.all(q.T.sum(0)==0) and np.all(q.S.sum(0)==0)
    def Bp(q,Q):
        """enclosure of the p x q part on B' : [i,D,e,f]"""
        N=q.N;n2=2*N;fac=cat(Q.mu,Q.muf);r=isum(mul(I(q.R2),(fac[0][None],fac[1][None])),1) if False else matvec(q.R2,fac)
        r=add(r,I(q.R0));r=(r[0].reshape(n2,N,2,2),r[1].reshape(n2,N,2,2))
        r=add(r,mul(I(q.T[1][:,:,None,:]),(Q.kap[0][:,None,:,None],Q.kap[1][:,None,:,None])))
        # s in a far pair: n'=n+lam q ; index by j=i+D
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i+D)%n2;S=q.S[1][j,D]   # [i,D,e]
        lam=(Q.lam[0][j],Q.lam[1][j]);return add(r,mul(I(S[:,:,:,None]),(lam[0][:,:,None,:],lam[1][:,:,None,:])))
    def B(q,Q):
        """upper bound on B: [i,D,e,f], s=i-D"""
        N=q.N;n2=2*N;fac=cat(Q.mu,Q.muf);r=add(matvec(q.B2,fac),I(q.B0))[1].reshape(n2,N,2,2).copy()
        for nf,(b,e) in enumerate(((Q.m,0),(Q.mf,1))):
            r[:,:,e,:]=up(r[:,:,e,:]+up(up(q.BTp[nf]*b[0][:,None,None])-dn(q.BTm[nf]*b[1][:,None,None])))
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i-D)%n2
        for nf,(b,f) in enumerate(((Q.n,1),(Q.nf,0))):
            r[:,:,:,f]=up(r[:,:,:,f]+up(up(q.BSp[nf][j,D]*b[0][j][:,:,None])-dn(q.BSm[nf][j,D]*b[1][j][:,:,None])))
        return r
def matvec(M,v):
    """enclosure of M v, M exact float matrix, v interval vector"""
    mid=(v[0]+v[1])/2;rad=up(np.maximum(v[1]-mid,mid-v[0]));A=np.abs(M);y=M@mid;e=(M.shape[1]+4)*2.3e-16;r=(A@rad)*(1+4*e)+([email redacted](mid))*e*1.01+1e-300;return dn(y-r),up(y+r)
````

### TOOL CALL Bash  2026-12-31T10:55:26

````
command:
cd /WORK; date -u; for f in c d e; do echo == $f; grep -v "Warn\|wt=\|w.C=" work/ga_$f.log | cut -c1-200; done; python3 -I /TOOLS/list_issues.py PC-91359 2>&1 | tail -n 8 | cut -c1-200

description:
Check runs and public issues
````

### TOOL RESULT  2026-12-31T10:55:26

````
Thu Dec 31 10:55:26 UTC 2026
== c
(0.482085, 0.490961, 10, 0.05) lam 0.57 0.58 OK [] sub 3 maxlam 0.845 minratio 0.889 np 1296 ns 9718 t 7
(0.490961, 0.5, 10, 0.05) lam 0.68 0.58 OK [] sub 3 maxlam 0.839 minratio 0.908 np 1376 ns 9706 t 9
(0.3, 0.305523, 11, 0.04) lam 0.61 0.59 OK [] sub 14 maxlam 1.000 minratio 0.870 np 1312 ns 12448 t 114
(0.305523, 0.311148, 11, 0.04) lam 0.59 0.57 OK [] sub 12 maxlam 0.999 minratio 0.848 np 1280 ns 12418 t 119
(0.316877, 0.322711, 11, 0.04) lam 0.55 0.54 OK [] sub 6 maxlam 0.986 minratio 0.880 np 1308 ns 12456 t 132
(0.311148, 0.316877, 11, 0.04) lam 0.57 0.55 OK [] sub 7 maxlam 0.983 minratio 0.899 np 1296 ns 12446 t 145
== d
== e
  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) and a closed-form region of radi
  Result: For reals c, s and finite lists of angles, E_ij = c cos α_i cos β_j + s sin α_i sin β_j. Loc is the set of pairs (c, s) for which E is local for all lists; it lies in the unit disc. Know

#14638 by gitchw, 2026-12-30T04:00:09Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Bell locality on a near-isotropic CHSH boundary arc for all finite lists
  Result: Let $C=\max(|c|,|s|)$ and $S=\min(|c|,|s|)$. If $C^2+S^2\le1$ and $10000(C-S)\le C+S$, the correlation matrix in PC-91359 is in the convex hull of sign products for every finite pair of angl

3 issue(s) name PC-91359
````

### TOOL CALL Bash  2026-12-31T10:56:16

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/head.txt <<'E'
"""Checker for: every matrix E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2+s^2 <= 1 and
min(|c|,|s|) >= RHO0 max(|c|,|s|) (and the convex hull of these arcs with the points (+-1,0),(0,+-1)) is a convex combination of
sign matrices, for all finite lists of angles.  Notation and proofs: proof.md.  Data: certificates.npz.
Run: python3 -I verify.py   (numpy and mpmath, one core)"""
import os
for _v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_v,'1')
import sys,time,itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));T0=time.time()
UNIT=2.0**40      # pair weights are integers in units of 2^-40
E16=2.3e-16       # larger than the unit roundoff 2^-53 by a factor of two
np.seterr(divide='raise',invalid='raise',over='raise')
E
python3 - <<'E'
v=open('work/ver.py').read().split('import numpy as np\nE16=2.3e-16\n')[1]
i=v.index('        # blocks k[i,d+N-1? ]') if '        # blocks k[i,d+N-1? ]' in v else len(v)
v=v[:i]
c=open('work/core.py').read();a=c.index('# ---------- walks ----------');b=c.index('    def Bp(q,Q):');b2=c.index('    def B(q,Q):')
walk=c[a:b]+c[b2:]
w=open('work/win.py').read();w=w[w.index('def mv('):]
helpers='''# ---------- tuple versions used by class Flat ----------
def add(a,b): return dn(a[0]+b[0]),up(a[1]+b[1])
def I(x): x=np.asarray(x,float);return (x,x)
def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
'''
open('out/verify_core.txt','w').write(open('out/head.txt').read()+'# ---------- interval arithmetic: every operation is rounded outward by one ulp ----------\n'+v+helpers+walk+w.replace('core.Flat','Flat').replace('core.TAB','TAB'))
E
rm out/head.txt; mv out/verify_core.txt work/vcore.py; grep -n "core\.\|z_(" work/vcore.py | head; wc work/vcore.py; for f in d e; do grep -v "Warn\|wt=\|w.C=" work/ga_$f.log | cut -c1-200; done

description:
Assemble the self-contained checker core from tested modules
````

### TOOL RESULT  2026-12-31T10:56:16

````
106:            rho=(pref*G).v;sa=(z_(q.cs)*sx/(p*p1)).v;s2=sa.sq();C=s2/(1.+(1.-s2).sqrt());dC=C[:,1:]-C[:,:-1];dC=IV(np.maximum(dC.l,0),dC.h);tot=C[:,-1]
109:        w=(IV(xh[:,1:])-IV(x[:,:-1]));w=IV(np.maximum(w.l,0),w.h);m=.25*(z_(q.cs).sq()/(p1.sq()*p1)*G*sx*r1.sq())*w
111:def z_(x): return x
  239  1040 17967 work/vcore.py
````

### TOOL CALL Bash  2026-12-31T10:57:21

````
command:
cd /WORK; cat > work/vmain.py <<'E'
# ---------- data ----------
def load(fn):
    z=np.load(fn,allow_pickle=False);W=[]
    for k in range(int(z['count'])):
        g=lambda s:z['%s%03d'%(s,k)]
        P=(g('Pk').astype(int),g('Pp').astype(int),g('Pc').astype(int),g('Pt').astype(int),g('PV').astype(np.int64),g('PW').astype(np.int64))
        n=len(g('Sk'));S=(g('Sk').astype(int),-np.ones(n,int),g('Sc').astype(int),g('St').astype(int),g('SV').astype(float),g('SW').astype(float))
        r=g('r');tau=g('tau');W.append(dict(N=len(tau),tau=tau,r1=float(r[0]),r2=float(r[1]),P=P,S=S))
    return W
def cover(w,r1,r2,h=4e-3,hmin=1e-4):
    """cover [r1,r2] by sub-windows on which Window.test succeeds"""
    x=r1;n=0;lam=0.;neg=9.
    while x<r2:
        y=min(x*(1+2*h),r2);ok=False
        try: ok=w.test(x,y)
        except AssertionError: pass
        if ok: lam=max(lam,w.lam);neg=min(neg,w.neg);x=y;n+=1;h=min(1.3*h,6e-3)
        else:
            h/=2
            if h<hmin: return False,n,lam,neg,x
    return True,n,lam,neg,x
# ---------- claim 1: the walks, by direct construction of the sign functions ----------
def signs(kind,cell,n2):
    """f and g at the nodes 0..n2-1 (n2=2N, node i+n2 has the opposite sign).  X and Y are followed step by step"""
    N=n2//2;X,Y=0.,(.5 if PARTY[kind][0]=='t' else -.5);st=[(X,Y)]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1. if d=='U' else -1.
        if p=='t': X+=s
        else: Y+=s
        st.append((X,Y))
    f=np.zeros(n2,int);g=np.zeros(n2,int);c0=int(cell[0])
    for i in range(c0,c0+n2):
        k=(i-c0)//N;m=sum(1 for c in cell if c+1<=i-k*N);x,y=st[m][0]-k,st[m][1]-k
        a=1 if (x%4) in (0.,3.) else -1;b=1 if (y%4) in (.5,3.5) else -1;q=-1 if i>=n2 else 1;f[i%n2]=q*a;g[i%n2]=q*b
    return f,g,st
def claim1():
    ok=True
    # (a) CHSH expression equals 2 at all eight states, (b) net winding -1 mod 4 per 90 degrees
    F=lambda x:1 if (x%4) in (0.,3.) else -1
    G=lambda y:1 if (y%4) in (.5,3.5) else -1
    for x in range(4):
        for y in (x+.5,x-.5): ok&=F(x)*(G(y)-G(y-1))+F(x-1)*(G(y)+G(y-1))==2
    # (c) jump table against jumps read off from f and g on random cells, N=9
    rng=np.random.default_rng(1);N=9;n2=2*N
    for k in range(4):
        X=Y=0
        for d,p in zip(SEQ[k],PARTY[k]):
            if p=='t': X+=1 if d=='U' else -1
            else: Y+=1 if d=='U' else -1
        ok&=(X+1)%4==0 and (Y+1)%4==0
        for _ in range(40):
            c=np.sort(rng.choice(N,6,replace=False))+int(rng.integers(0,n2));f,g,st=signs(k,c,n2);ok&=all(abs(x-y)==.5 for x,y in st)
            df=np.array([(f[(i+1)%n2]*(-1 if i==n2-1 else 1)-f[i])//2 for i in range(n2)]);dg=np.array([(g[(i+1)%n2]*(-1 if i==n2-1 else 1)-g[i])//2 for i in range(n2)])
            E=lambda v,i:v[i%n2]*(-1 if (i//n2)%2 else 1)
            Bp={};B={}
            for i in range(n2):
                for d in range(1,N):
                    v=E(df,i)*E(dg,i+d)
                    if v: Bp[i,d]=v
                    v=E(df,i)*E(dg,i-d)
                    if v: B[i,d]=v
            Tp={};Tb={}
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                i=c[a]+N*sa;d=(c[b]+N*sb-i)%N;key=(int(i%n2),int(d if fl==0 else N-d));dd=Tp if fl==0 else Tb;ok&=key not in dd;dd[key]=sg
            ok&=Tp==Bp and Tb==B
            for a in range(6):   # every jump has zero net weight in B'
                ok&=sum(sg for (x,y,_,_,fl,sg) in TAB[k] if fl==0 and a in (x,y))==0
    return ok
# ---------- enclosures against 50 digit values ----------
def mptest(tau,rho,seed):
    import mpmath as mp
    mp.mp.dps=50;rng=np.random.default_rng(seed);N=len(tau);g=Grid(tau);q=Quant(g,rho,rho,400);q2=Quant(g,rho,rho,60);mu=[q.tri(k,False) for k in (0,1)];mj=[q2.tri(k,True) for k in (0,1)]
    th=[mp.atan(mp.mpf(float(t))) for t in tau];node=lambda i:th[i%N]+(i//N)*mp.pi/2
    def geo(r):
        c=1/mp.sqrt(1+r*r);s=r*c
        P=lambda t:mp.sqrt(c*c*mp.cos(t)**2+s*s*mp.sin(t)**2)
        Q=lambda t:mp.sqrt(s*s*mp.cos(t)**2+c*c*mp.sin(t)**2)
        a=lambda t:(c*mp.cos(t)/P(t),s*mp.sin(t)/P(t))
        b=lambda t:(P(t)*mp.cos(t)-Q(t)*mp.sin(t),P(t)*mp.sin(t)+Q(t)*mp.cos(t))
        return c,s,P,Q,a,b
    def gap(u,v): return mp.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1])
    def kij(r,i,j,e,f):
        c,s,P,Q,a,b=geo(r);da=gap(a(node(i)),a(node(i+1)));db=gap(b(node(j)),b(node(j+1)));A,B=a(node(i+e)),b(node(j+f))
        return mp.tan(da/2)*mp.tan(db/2)*(s*A[0]*B[0]+c*A[1]*B[1])/4
    def mt(r,k,i,t):   # t marginal density of |K|/4 on the near (k=0) or far (k=1) triangle of cell i
        c,s,P,Q,a,b=geo(r);A=c*c*s*s/P(t)**3
        if k==0: n=node(i+1);d=n-t;return A*(P(n)*mp.sin(d)+Q(n)*mp.cos(d)-Q(t))/4
        n=node(i);d=t-n;return A*(Q(n)*mp.cos(d)+P(n)*mp.sin(d)-Q(t))/4
    def pt(r,k,i,t):
        c,s,P,Q,a,b=geo(r);A0,A1,x=a(node(i)),a(node(i+1)),a(t);D=gap(A0,A1);z=gap(x,A1) if k==0 else gap(A0,x);return mp.sin(z)/(1-mp.cos(D))*c*s/P(t)**2
    def ms(r,k,i,s0): # s marginal: near s in cell i, far s=s0+90 with s0 in cell i
        c,s,P,Q,a,b=geo(r);S=s0 if k==0 else s0+mp.pi/2;dbt=1+(c*c-s*s)*mp.sin(S)*mp.cos(S)/(P(S)*Q(S));B=b(S);bp=(-B[1],B[0]);H=lambda t:c*a(t)[0]*bp[0]+s*a(t)[1]*bp[1]
        return dbt*((H(s0)-H(node(i))) if k==0 else -(H(node(i+1))-H(s0)))/4
    def qs(r,k,i,s0):
        c,s,P,Q,a,b=geo(r);sh=0 if k==0 else mp.pi/2;S=s0+sh;B0,B1,x=b(node(i)+sh),b(node(i+1)+sh),b(S);D=gap(B0,B1);dbt=1+(c*c-s*s)*mp.sin(S)*mp.cos(S)/(P(S)*Q(S));z=gap(B0,x) if k==0 else gap(x,B1);return mp.sin(z)/(1-mp.cos(D))*dbt
    R=mp.mpf(float(rho));bad=0;n=0
    def chk(iv_,x): 
        nonlocal bad,n;n+=1;bad+=not (mp.mpf(float(iv_.l))<=x<=mp.mpf(float(iv_.h)))
    for _ in range(12):
        i=int(rng.integers(0,2*N));d=int(rng.integers(-N,N));e,f=[int(z) for z in rng.integers(0,2,2)];fn=lambda r:kij(r,i,i+d,e,f);ix=(i,d+N,e,f)
        chk(q.kb.v[ix],fn(R));chk(q.kb.d[ix],mp.diff(fn,R));chk(q.kb.e[ix],mp.diff(fn,R,2))
    for _ in range(3):
        for k in (0,1):
            i=int(rng.integers(0,2*N));fn=lambda r:mp.quad(lambda t:mt(r,k,i,t),[node(i),(node(i)+node(i+1))/2,node(i+1)]);chk(mu[k][i],fn(R));chk(mj[k].v[i],fn(R));h=mp.mpf(10)**-12;a0,a1,a2=fn(R-h),fn(R),fn(R+h);chk(mj[k].d[i],(a2-a0)/(2*h));chk(mj[k].e[i],(a2-2*a1+a0)/h**2)
    for _ in range(12):
        for k,(A_,B_) in enumerate(((q.m,q.n),(q.mf,q.nf))):
            i=int(rng.integers(0,2*N));u=mp.mpf(float(rng.choice([1e-9,1e-4,.5,.9999,1-1e-9]) if rng.random()<.5 else rng.random()));t=node(i)+u*(node(i+1)-node(i))
            chk(IV(A_[1][i],A_[0][i]),mt(R,k,i,t)/pt(R,k,i,t));chk(IV(B_[1][i],B_[0][i]),ms(R,k,i,t)/qs(R,k,i,t))
    return bad,n
# ---------- the resulting decomposition at the grid nodes, built from sign vectors ----------
def direct(w,rho):
    """explicit convex combination of f g^T for the 2N x 2N list of nodes; compares with c cos cos + s sin sin (floating point)"""
    N=w.N;n2=2*N;ce=w.ce;t=(rho-ce['r1'])/(ce['r2']-ce['r1']);g=w.g;q=Quant(g,rho,rho,2000);mid=lambda z:(z.l+z.h)/2;mu=mid(q.tri(0,False));muf=mid(q.tri(1,False));k=mid(q.kb.v)
    kk=k[:,N+1:].ravel();v=[w.CL[a]@kk-w.CM[a]@mu-w.C@(w.A@w.y[a]) for a in (0,1)];y=(1-t)*(w.y[0]+v[0])+t*(w.y[1]+v[1])
    P,S=ce['P'],ce['S'];W=((1-t)*P[4]+t*P[5])/UNIT;kd=np.r_[P[0],S[0]];ce_=np.r_[P[2],S[2]];pr=np.r_[P[1],S[1]];n=len(kd);wt=np.r_[W,y];fs=np.zeros((n,n2));gs=np.zeros((n,n2));used=np.zeros((n2,N))
    for z in range(n): fs[z],gs[z],_=signs(kd[z],ce_[z],n2)
    m=len(W)
    for z in range(m):
        p=P[1][z];cl=int(P[2][z,p]);tfirst=PARTY[P[0][z]][p]=='t'
        # t jump of the pair in cell cl mod N; near element if t comes first. which half turn the f jump sits in is read off from f
        fz=fs[z];i=next(i for i in (cl%n2,(cl+N)%n2) if fz[(i+1)%n2]*(-1 if i==n2-1 else 1)!=fz[i]);wt[z]*=mu[i] if tfirst else muf[i]
    df=(np.c_[fs[:,1:],-fs[:,:1]]-fs)/2;dg=(np.c_[gs[:,1:],-gs[:,:1]]-gs)/2;J=(df*wt[:,None]).T@dg     # signed jump mass per cell pair (s index mod 2N)
    F=(fs*wt[:,None]).T@gs;tot=wt.sum();mn=wt.min()
    co,si=mid(g.co)[:n2+1],mid(g.si)[:n2+1];c=1/np.sqrt(1+rho*rho);s=rho*c;Pn=np.sqrt(c*c*co**2+s*s*si**2);Qn=np.sqrt(s*s*co**2+c*c*si**2)
    a=np.c_[c*co/Pn,s*si/Pn];b=np.c_[Pn*co-Qn*si,Pn*si+Qn*co];E=c*np.outer(a[:,0],b[:,0])+s*np.outer(a[:,1],b[:,1]);M=(E[1:,1:]-E[:-1,1:]-E[1:,:-1]+E[:-1,:-1])/4   # K/4 mass of the cell pairs
    err=0.
    for i in range(n2):
        for j in range(n2):
            D=(j-i)%n2                     # s cell i+D, D<N: region B' (D>0); D>N: region B
            r=M[i,j]-J[i,j]
            if 0<D<N: err=max(err,abs(r));continue
            # single jump pairs: f changes sign at t (cell i), g at s (cell j)
            mn=min(mn,r);tot+=r;f=np.array([1. if x<=i else -1. for x in range(n2)]);h=np.array([1. if x<=j else -1. for x in range(n2)])
            if D>N and j>i: h=-h           # s = theta_j - 180 lies before t
            if D==N and j>i: h=-h
            F+=r*np.outer(f,h)
    return err,float(np.abs(F-E[:-1,:-1]).max()),float(mn),float(tot)
# ---------- main ----------
def main():
    fn=os.path.join(HERE,'certificates.npz');CE=load(fn);CE.sort(key=lambda z:z['r1']);allok=True
    def claim(n,ok,txt):
        nonlocal allok;allok&=bool(ok);print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',txt),flush=True)
    claim(1,claim1(),'jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B\'')
    bad=n=0
    for k in sorted({0,len(CE)//2,len(CE)-1}):
        b,m=mptest(CE[k]['tau'],(CE[k]['r1']*CE[k]['r2'])**.5,k);bad+=b;n+=m
    claim(2,bad==0,'interval enclosures of k, mu, mu\', their first two derivatives and the end ratios contain the 50 digit values (%d of %d tests)'%(n-bad,n))
    ok=CE[-1]['r2']==1. and all(CE[k]['r2']==CE[k+1]['r1'] for k in range(len(CE)-1));lam=0.;neg=9.;ns=0;keep=[];rng=np.random.default_rng(5);res=[]
    for k,ce in enumerate(CE):
        try: w=Window(ce);o,m,l,g,x=cover(w,ce['r1'],ce['r2'])
        except AssertionError as e: o,m,l,g,x=False,0,0,0,str(e)
        ok&=o;lam=max(lam,l);neg=min(neg,g);ns+=m
        if not o: print('  window',k,ce['r1'],ce['r2'],'failed at',x,flush=True)
        elif k%6==0 or k==len(CE)-1: res.append((ce['N'],)+direct(w,ce['r1']+(ce['r2']-ce['r1'])*float(rng.random())))
        if k%10==0: print('  window %d of %d: s/c in [%.6g, %.6g], N=%d, %d sub-windows, %.0f s'%(k+1,len(CE),ce['r1'],ce['r2'],ce['N'],m,time.time()-T0),flush=True)
        if k==len(CE)-1: keep=[w]
    claim(3,ok,'certificate conditions (C1)-(C5) hold for every s/c in [%.6g, 1]: %d windows, %d sub-windows, largest use of capacity <= %.4f'%(CE[0]['r1'],len(CE),ns,np.ceil(lam*1e4)/1e4))
    e1=max(r[1] for r in res);e2=max(r[2] for r in res);mn=min(r[3] for r in res);e3=max(abs(r[4]-1) for r in res)
    claim(4,e1<1e-6 and e2<1e-6 and mn>-1e-9 and e3<1e-6,'floating point rebuild at the grid nodes for %d values of s/c: max |E - sum w f g^T| = %.1e, smallest weight %.1e, |sum of weights - 1| = %.1e'%(len(res),e2,mn,e3))
    # negative controls
    w=keep[0];ce=dict(CE[-1]);ctl=[]
    P=list(ce['P']);W=P[4].copy();W[np.argmax(W)]+=1;P[4]=W;c2=dict(ce);c2['P']=tuple(P)
    try: Window(c2);ctl.append(False)
    except AssertionError as e: ctl.append('integer' in str(e))
    c3=dict(ce);c3['r1'],c3['r2']=ce['r1']*.7,ce['r2']*.7
    try: w3=Window(c3);ctl.append(not w3.test(c3['r1']*1.001,c3['r1']*1.002))
    except AssertionError: ctl.append(True)
    c4=dict(ce);S=list(ce['S']);S[4]=S[4]*40.;S[5]=S[5]*40.;c4['S']=tuple(S);x=.5*(ce['r1']+ce['r2'])
    try: w4=Window(c4);ctl.append(not w4.test(x,x*1.0001))
    except AssertionError: ctl.append(True)
    claim(5,all(ctl),'negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: %s'%ctl)
    print('time %.0f s'%(time.time()-T0));return 0 if allok else 1
if __name__=='__main__': sys.exit(main())
E
cat > work/bundle.py <<'E'
import sys,glob,numpy as np
def rnd(y,b=11):
    m,e=np.frexp(y);return np.ldexp(np.round(m*2**b)/2**b,e).astype(np.float32)
lo=float(sys.argv[1]);out=sys.argv[2];L=[]
for f in glob.glob('work/cert/w_*.npz'):
    z=np.load(f);L.append((float(z['r'][0]),float(z['r'][1]),f))
# chain from 1 downwards, choosing the longest step
D={};x=1.0;ch=[]
while x>lo*(1+1e-9):
    c=[t for t in L if t[1]==x]
    if not c: print('stop at',x);break
    t=min(c);ch.append(t);x=t[0]
o={'count':np.array(len(ch))}
for k,t in enumerate(ch[::-1]):
    z=np.load(t[2]);s='%03d'%k;i8=lambda a:a.astype(np.int8)
    P=[z['P%d'%i] for i in range(6)];S=[z['S%d'%i] for i in range(6)]
    q=np.lexsort(tuple(P[3].T)+tuple(P[2].T)+(P[0],));P=[a[q] for a in P];q=np.lexsort(tuple(S[3].T)+tuple(S[2].T)+(S[0],));S=[a[q] for a in S]
    o.update({'Pk'+s:i8(P[0]),'Pp'+s:i8(P[1]),'Pc'+s:i8(P[2]),'Pt'+s:i8(P[3]),'PV'+s:P[4],'PW'+s:P[5],'Sk'+s:i8(S[0]),'Sc'+s:i8(S[2]),'St'+s:i8(S[3]),'SV'+s:rnd(S[4]),'SW'+s:rnd(S[5]),'r'+s:z['r'],'tau'+s:z['tau']})
np.savez_compressed(out,**o);import os;print(len(ch),'windows from',x,'size',os.path.getsize(out)/1e6)
E
python3 - <<'E'
s=open('work/vcore.py').read()
s=s.replace("class Qold: pass","class Qold: pass")
a=s.index("        err=(2*E+n+20)*E16*4;");b=s.index("w.Cs=np.abs(w.C).sum(1)")
s=s[:a]+"""        aX=1.+w.V.T@(np.abs(Y)@([email redacted](E)));err=(2*E+n+20)*E16*4   # row sums of |X| <= aX, forward error of the products
        w.del_=float((np.abs(Z).sum(1)).max()+err*((np.abs(w.A)@(np.abs(w.C)@aX)).max()+aX.max())*1.001);assert w.del_<.01,('neumann',w.del_)
        """+s[b:]
s=s.replace("w.ce=ce;N=w.N=ce['N']","w.ce=ce;N=w.N=ce['N'];assert 0<ce['r1']<ce['r2']<=1")
open('out/verify.py','w').write(s+open('work/vmain.py').read())
E
P=/TOOLS/python3; $P work/bundle.py .3 out/certificates.npz; cd out; time timeout 600 python3 -I verify.py > ../work/v1.log 2>&1; tail -n 25 ../work/v1.log | cut -c1-260; for f in d e; do grep -v "Warn\|wt=\|w.C=" ../work/ga_$f.log | cut -c1-200; done; date -u

description:
Bundle certificates, assemble the checker and run it
````

### TOOL RESULT  2026-12-31T10:58:26

````
31 windows from 0.3 size 1.660961

real	1m3.943s
user	1m1.810s
sys	0m2.095s
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: FAIL  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (294 of 324 tests)
  window 1 of 31: s/c in [0.3, 0.311148], N=11, 7 sub-windows, 7 s
  window 11 of 31: s/c in [0.416618, 0.4321], N=11, 4 sub-windows, 35 s
  window 21 of 31: s/c in [0.601513, 0.629961], N=9, 5 sub-windows, 51 s
  window 31 of 31: s/c in [0.954842, 1], N=9, 5 sub-windows, 62 s
CLAIM 3: PASS  certificate conditions (C1)-(C5) hold for every s/c in [0.3, 1]: 31 windows, 149 sub-windows, largest use of capacity <= 0.9941
CLAIM 4: FAIL  floating point rebuild at the grid nodes for 6 values of s/c: max |E - sum w f g^T| = 4.3e-01, smallest weight -9.4e-03, |sum of weights - 1| = 4.3e-01
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: [True, True, True]
time 64 s
Thu Dec 31 10:58:26 UTC 2026
````

### TOOL CALL Bash  2026-12-31T10:58:35

````
command:
cd /WORK; cat > work/dbg.py <<'E'
import sys,importlib.util
sp=importlib.util.spec_from_file_location('v','out/verify.py');v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v);import numpy as np
s=open('out/verify.py').read();a=s.index('def mptest');b=s.index('# ---------- the resulting');src=s[a:b].replace("bad+=not (mp.mpf(float(iv_.l))<=x<=mp.mpf(float(iv_.h)))","ok_=(mp.mpf(float(iv_.l))<=x<=mp.mpf(float(iv_.h)));bad+=not ok_;ok_ or print(sys._getframe(1).f_lineno,k_(),float(iv_.l),float(iv_.h),mp.nstr(x,20))").replace("    def chk(","    def k_():\n        L=sys._getframe(2).f_locals;return {z:L.get(z) for z in ('i','k','d','u') if z in L and z!='u'}\n    def chk(")
exec(src,v.__dict__);CE=v.load('out/certificates.npz');CE.sort(key=lambda z:z['r1']);ce=CE[-1];print(v.mptest(ce['tau'],(ce['r1']*ce['r2'])**.5,0))
w=v.Window(ce);rho=.97;N=w.N;n2=2*N
s=s[s.index('def direct'):s.index('# ---------- main')].replace("    return err,float","    v_=dict(M=M,J=J,E=E,F=F,wt=wt,tot=tot,kd=kd,m=m,mu=mu,muf=muf);return v_,err,float");exec(s,v.__dict__);o=v.direct(w,rho);d=o[0];print(o[1:]);R=d['M']-d['J'];q=np.array([[R[i,(i+D)%n2] for D in range(n2)] for i in range(n2)]);print(np.round(np.abs(q).max(0),4));print('min',np.round(q.min(0),4));print(d['wt'].sum(),d['wt'].min());K=d['F']-d['E'][:-1,:-1];print(np.round(K[:3,:],3))
E
/TOOLS/python3 work/dbg.py 2>&1 | cut -c1-200 | tail -n 45

description:
Locate the mismatching quantities in both cross-checks
````

### TOOL RESULT  2026-12-31T10:58:36

````
Traceback (most recent call last):
  File "/WORK/work/dbg.py", line 4, in <module>
    exec(src,v.__dict__);CE=v.load('out/certificates.npz');CE.sort(key=lambda z:z['r1']);ce=CE[-1];print(v.mptest(ce['tau'],(ce['r1']*ce['r2'])**.5,0))
                                                                                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 2, in mptest
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-31T10:58:38

````
command:
cd /WORK; python3 work/dbg.py 2>&1 | cut -c1-210 | tail -n 50

description:
Rerun diagnosis with the interpreter that has mpmath
````

### TOOL RESULT  2026-12-31T10:58:40

````
41 {'i': 17, 'k': 1, 'd': 3} 0.0013104004631025834 0.001414145736510364 0.0013050407369361523534
41 {'i': 2, 'k': 1, 'd': 3} 0.0019176182606052503 0.002103273423311268 0.0019013669110922347641
41 {'i': 1, 'k': 1, 'd': 3} 0.0016384824019039514 0.001783477794565699 0.0015921772968028474008
41 {'i': 13, 'k': 1, 'd': 3} 0.0020714716759062586 0.002299343881324575 0.0023867365267338827269
41 {'i': 1, 'k': 1, 'd': 3} 0.0016384824019039514 0.001783477794565699 0.0016215540098857076878
41 {'i': 7, 'k': 1, 'd': 3} 0.001578126030968777 0.0017241200168076909 0.0017521778820776489955
41 {'i': 15, 'k': 1, 'd': 3} 0.001860484739238175 0.002046139901944195 0.0020503374269998664342
(7, 108)
(np.float64(2.123284187360852e-13), 0.42876788257129295, -0.00938156726261383, 0.5712321174302305)
[0.0026 0.     0.     0.     0.     0.     0.     0.     0.     0.0026
 0.0034 0.0068 0.0097 0.0094 0.0094 0.0097 0.0068 0.0034]
min [ 0.0014 -0.     -0.     -0.     -0.     -0.     -0.     -0.     -0.
 -0.0024 -0.0031 -0.006  -0.0089 -0.0094 -0.0083 -0.0056 -0.0029 -0.0018]
0.11105911910844243 0.0
[[ 0.429  0.429  0.429  0.429  0.429  0.429  0.429  0.429  0.429  0.429
   0.423  0.408  0.378  0.312  0.208  0.067 -0.099 -0.269]
 [ 0.275  0.275  0.275  0.275  0.275  0.275  0.275  0.275  0.275  0.275
   0.281  0.282  0.275  0.266  0.222  0.137  0.017 -0.129]
 [ 0.11   0.11   0.11   0.11   0.11   0.11   0.11   0.11   0.11   0.11
   0.116  0.131  0.145  0.17   0.19   0.168  0.114  0.013]]
````

### TOOL CALL Bash  2026-12-31T10:58:56

````
command:
cd /WORK; python3 - <<'E'
s=open('work/vmain.py').read()
s=s.replace("chk(IV(B_[1][i],B_[0][i]),ms(","js=(i+k*N)%(2*N);chk(IV(B_[1][js],B_[0][js]),ms(")
s=s.replace("""            mn=min(mn,r);tot+=r;f=np""","""            q_=-1. if (D>=N and j>i) else 1.;r*=q_       # then s = theta_j - 180 lies before t, both g and K change sign
            mn=min(mn,r);tot+=r;f=np""").replace("""            if D>N and j>i: h=-h           # s = theta_j - 180 lies before t
            if D==N and j>i: h=-h
            F+=r*np.outer(f,h)""","""            F+=r*np.outer(f,q_*h)""")
s=s.replace("near s in cell i, far s=s0+90 with s0 in cell i","near s in cell i, far s=s0+90 with s0 in cell i, stored under the s cell i+N")
open('work/vmain.py','w').write(s)
v=open('out/verify.py').read();i=v.index('# ---------- data ----------');open('out/verify.py','w').write(v[:i]+s)
E
python3 work/dbg.py 2>&1 | cut -c1-210 | head -n 5; for f in d e; do echo $f;grep -v "Warn\|wt=\|w.C=" work/ga_$f.log | cut -c1-200; done; date -u

description:
Fix the two tests and rerun the cross-checks
````

### TOOL RESULT  2026-12-31T10:58:59

````
(0, 108)
(np.float64(2.123284187360852e-13), 1.5397128017013983e-12, 0.0, 1.0000000000000022)
[0.0026 0.     0.     0.     0.     0.     0.     0.     0.     0.0026
 0.0034 0.0068 0.0097 0.0094 0.0094 0.0097 0.0068 0.0034]
min [ 0.0014 -0.     -0.     -0.     -0.     -0.     -0.     -0.     -0.
d
e
Thu Dec 31 10:58:59 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:02:13

````
command:
cd /WORK; date -u; for f in d e; do echo $f; grep -v "Warn\|wt=\|w.C=" work/ga_$f.log | cut -c1-200; done; ps -o pid,etimes,rss,args -u user | grep genall | grep -v grep | awk '{print $1,$2,$3/1e6}' | head -14; head -c 1500 out/sources.md; echo; wc out/*.md; grep -n "^#" out/sources.md | head; python3 -I /TOOLS/list_issues.py --help 2>&1 | head -5; python3 - <<'E'
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:700]) for k,v in d.items()})
E

description:
Check runs, sources file and the problem statement
````

### TOOL RESULT  2026-12-31T11:02:13

````
Thu Dec 31 11:02:13 UTC 2026
d
(0.250953, 0.254715, 13, 0.04) lam 0.59 0.58 OK [] sub 10 maxlam 0.998 minratio 0.910 np 1848 ns 21836 t 388
(0.258532, 0.262407, 13, 0.04) lam 0.56 0.55 OK [] sub 7 maxlam 0.990 minratio 0.882 np 1804 ns 21858 t 393
(0.243597, 0.247248, 13, 0.04) lam 0.61 0.59 BAD [0.0, (np.float64(0.97), 1.05)] sub 0 maxlam 0.000 minratio 9.000 np 1838 ns 21814 t 413
(0.254715, 0.258532, 13, 0.04) lam 0.58 0.57 OK [] sub 11 maxlam 0.997 minratio 0.897 np 1826 ns 21870 t 467
(0.24, 0.243597, 13, 0.04) lam 0.62 0.61 BAD [0.637, (np.float64(0.79), 1.0)] sub 10 maxlam 0.995 minratio 0.775 np 1860 ns 21844 t 471
(0.247248, 0.250953, 13, 0.04) lam 0.60 0.58 BAD [0.0, (np.float64(0.97), 1.01)] sub 0 maxlam 0.000 minratio 9.000 np 1820 ns 21878 t 475
e
3045080 578 0.074416
3045086 578 0.074144
3045144 578 1.44257
3045146 578 1.0906
3045147 578 1.47415
3045148 578 1.03329
3045149 578 1.42544
3045151 578 1.08912
3045154 578 1.00524
3045155 578 1.09041
3045156 578 0.839028
# Sources opened
- https://arxiv.org/abs/2611.24604 (S. Wu). Proposition 2, its proof of part (v), and the open questions. Took the statement, the proved cases and the open remark.
- https://arxiv.org/abs/quant-ph/0606138 (Acín, Gisin, Toner). Abstract and section outline, location of Theorem 2.
- https://zenodo.org/records/25685719 (A. J. Maley). Record description only. Region for anisotropic states.
- https://zenodo.org/records/25685454 (A. J. Maley). Record description only. Fixed-plane threshold 1/sqrt(2).

## Added by the prior-work search, 2026-12-31
- https://arxiv.org/abs/2611.24604 : Proposition 2 and its proof, and the open-question remarks.
- https://arxiv.org/abs/quant-ph/0606138 : Theorem 2, the planar isotropic threshold.
- https://arxiv.org/abs/1405.7321 : review text on planar measurements of Werner states.
- https://zenodo.org/records/25638210 : S. Putumbaka, abstract, introduction and Section 11. Wu's inequality with constant one when one party has at most four settings.
- https://zenodo.org/records/25685454 and https://zenodo.org/records/25685719 : A. J. Maley, abstracts and passages on rank-two and planar correlations.
- https://zenodo.org/records/25791096 : A. J. Maley, abstract and Theorem 1. It concerns rank-two states and is a different question.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14638 with https://github.com/gitchw/physics-commons-contributions/tree/471dde2307271f7aed245b8fd0c3cb9e469147d2/pc91359 : near-isotropic arc fo
   7  124  756 out/log.md
  18  239 2276 out/sources.md
  25  363 3032 total
1:# Sources opened
7:## Added by the prior-work search, 2026-12-31
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
{'id': 'PC-091359', 'no': '91359', 'title': 'Does satisfying all CHSH inequalities over two fixed measurement planes imply Bell locality for two qubits with unbiased marginals?', 'summary': 'Alice and Bob each measure a qubit along any finite list of directions in a fixed local plane. The observables are $X\\cos\\theta+Z\\sin\\theta$ for Pauli matrices $X,Z$. For $c,s\\in[-1,1]$ let the outcomes $a,b=\\pm1$ have', 'statement': 'Alice and Bob each measure a qubit along any finite list of directions in a fixed local plane. The observables are $X\\cos\\theta+Z\\sin\\theta$ for Pauli matrices $X,Z$. For $c,s\\in[-1,1]$ let the outcomes $a,b=\\pm1$ have distribution\n\n$$\np(a,b\\mid i,j)=\\tfrac14(1+abE_{ij}),\\qquad\nE_{ij}=c\\cos\\alpha_i\\cos\\beta_j+s\\sin\\alpha_i\\sin\\beta_j .\n$$\n\nThese statistics are realized by $\\rho=(I+cX\\otimes X)(I+sZ\\otimes Z)/4$. The two factors commute and are positive semidefinite, and the local marginals are maximally mixed.\n\nAssume $c^2+s^2\\le1$. For every finite pair of angle lists, must $E$ lie in the convex hull of the sign matrices $uv^T$, $u\\in\\{\\pm1\\}^m$, $v\\in\\{
[... 1794 more characters cut ...]
````

## ASSISTANT  2026-12-31T11:02:22

Status: [0.3, 1] is done, and 0.247 to 0.3 is nearly done. I'm writing the full proof now while the lower windows keep running.

### TOOL CALL Bash  2026-12-31T11:03:32

````
command:
cd /WORK; cat > work/proof_t.md <<'E'
# Proof

## 0. Statement

For real c, s let E(c,s) be the matrix with entries E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j). Write LOC for the set of pairs (c,s) such that E(c,s) lies in the convex hull of the sign matrices u v^T for every pair of finite angle lists.

**Theorem.** Let rho0 = @R0@. If c^2 + s^2 <= 1 and min(|c|,|s|) >= rho0 max(|c|,|s|), then (c,s) is in LOC. Hence LOC contains the convex hull of these arcs with the four points (+-1,0), (0,+-1).

The case min(|c|,|s|) < rho0 max(|c|,|s|) close to the unit circle is not covered. So this is a partial answer to the question.

The proof has a written part (Sections 1 to 6) and a finite part. The finite part consists of the inequalities (C1) to (C5) of Section 5, checked by `verify.py` in interval arithmetic for every value of s/c in [rho0,1] with the data in `certificates.npz`.

## 1. Reductions

1. The hull of the sign matrices is convex, so LOC is convex. It contains (+-1,0) and (0,+-1), because cos(alpha_i) cos(beta_j) is an outer product of two vectors with entries in [-1,1], and such a product is an average of sign matrices. It contains (0,0), so with (c,s) it contains (kc,ks) for 0 <= k <= 1. So c^2 + s^2 = 1 may be assumed.
2. Replacing alpha_i by -alpha_i changes the sign of s. Replacing alpha_i by pi - alpha_i changes the sign of c. Replacing all angles by pi/2 minus the angle exchanges c and s. So c >= s > 0 may be assumed, and rho = s/c is in [rho0,1].

From here on c^2 + s^2 = 1, c >= s > 0, T' = diag(c,s), T = diag(s,c), J is the rotation by +90 degrees, and F(a,b) = <T'a,b> for unit vectors a, b in the plane. Angles alpha, beta are the polar angles of a, b. The entries are E_ij = F(a_i,b_j).

## 2. One parameter for both parties

For real theta put u = (cos theta, sin theta), w = Ju, and

P = sqrt(c^2 cos^2 theta + s^2 sin^2 theta), Q = P(theta + 90 deg) = sqrt(s^2 cos^2 theta + c^2 sin^2 theta), h = (c^2 - s^2) sin theta cos theta.

Then P^2 + Q^2 = 1. Define a(theta) = T'u/P and b(theta) = P u + Q w. Both are unit vectors, and both change sign under theta -> theta + 180 deg.

**Lemma 1.** With ' for d/dtheta:
(i) a' = (cs/P^2) Ja and b' = (1 + h/(PQ)) Jb, with 1 + h/(PQ) > 0. So theta -> a(theta) and theta -> b(theta) are both bijections from the circle to the circle.
(ii) K(t,s) := d/dt d/ds F(a(t),b(s)) = A(t) B(s) <u_t,b(s)> with A = c^2 s^2/P^3, B = 1 + h/(PQ), and <u_t,b(s)> = P(s) cos(t-s) + Q(s) sin(t-s).
(iii) d/dt F(a(t),b(s)) = A(t) <w_t,b(s)>. This equals A(t) Q(t) at s = t and at s = t + 90 deg.
(iv) <T'a(t),Jb(t)> = -|T^2 b(t)| = -(PQ + h)(t), and <T'a(t), Jb(t+90 deg)> = -(PQ - h)(t) = -|T^2 b(t+90 deg)|.

Proof. (i) For a = T'u/P the polar angle has derivative det(T'u,T'w)/P^2 = cs/P^2. From P^2 = c^2 cos^2 + s^2 sin^2 one gets PP' = -h and QQ' = h. For b the derivative of the angle is <b',Jb> with b' = (P' - Q)u + (P + Q')w and Jb = Pw - Qu. This gives P^2 + Q^2 + PQ' - QP' = 1 + Ph/Q + Qh/P = 1 + h/(PQ). Next PQ + h > 0 holds because P^2 Q^2 - h^2 = c^2 s^2 (direct expansion: P^2Q^2 = c^2 s^2 (cos^4 + sin^4) + (c^4 + s^4) sin^2 cos^2, and h^2 = (c^4 + s^4 - 2c^2s^2) sin^2 cos^2). (ii) T'Ja = T'JT'u/P = cs Ju/P = cs w/P, so T'a' = A w. Then <w_t, b'(s)> = B(s) <Ju_t,Jb(s)> = B(s) <u_t,b(s)>. The last formula follows from <u_t,u_s> = cos(t-s) and <u_t,w_s> = sin(t-s). (iii) The first sentence is T'a' = Aw. At s = t we have <w,Pu+Qw> = Q. At s = t + 90 deg we have b = Qw - Pu, because u -> w, w -> -u, P -> Q, Q -> P, and again <w,b> = Q. (iv) T'a = T'^2u/P = Pu - (h/P) w, since <T'^2u,u> = P^2 and <T'^2u,w> = -h. So <T'a,Jb> = -PQ - h. The vector T^2 b has squared norm s^4 b_1^2 + c^4 b_2^2 with b_1 = P cos - Q sin, b_2 = P sin + Q cos. Put C = cos theta, S = sin theta. Then T'^2 u = P T'a and T T' = cs I, so T^2 T'^2 = c^2 s^2 I. The point a maximises a -> <T'a, b>/... is not needed: expand s^4 b_1^2 + c^4 b_2^2 = P^2 (s^4 C^2 + c^4 S^2) + Q^2 (s^4 S^2 + c^4 C^2) + 2PQ (c^4 - s^4) SC. Because c^2 + s^2 = 1 we have (c^4 - s^4) SC = h, s^4 C^2 + c^4 S^2 = Q^2 - c^2 s^2 and s^4 S^2 + c^4 C^2 = P^2 - c^2 s^2. The sum is 2P^2Q^2 - c^2 s^2 + 2PQh = P^2 Q^2 + h^2 + 2PQh = (PQ + h)^2, by P^2Q^2 - c^2s^2 = h^2. For t + 90 deg: b = Qw - Pu, Jb = -Qu - Pw, so <T'a,Jb> = -PQ + h, and |T^2 b(t+90)| = (PQ + h)(t+90) = (PQ - h)(t). QED

Two regions matter: B' = {t < s < t + 90 deg} and B = {t - 90 deg < s < t}. On B we have K > 0, because sin(t-s) and cos(t-s) are positive. By Lemma 1 (iii) the integral of K(t,s) over s in (t,t+90) is 0 for every t. By (iv) the integral of K(t,s) over t in (s-90,s) is B(s)(<T'a(s),Jb(s)> - <T'a(s-90),Jb(s)>) = B(s)(-|T^2b(s)| + |T^2b(s)|) = 0.

## 3. Strategies as walks

Let (X,Y) be a state with X an integer, Y a half-integer, |X - Y| = 1/2, both taken mod 4. Put f = +1 for X in {-1,0} and f = -1 for X in {1,2}. Put g = +1 for Y in {-1/2,1/2} and g = -1 for Y in {3/2,5/2}. A walk is a choice of six jump positions in one window of length 90 deg and an order of steps +-1 of X (jump of f, letter t) and of Y (jump of g, letter s) that keeps |X - Y| = 1/2, extended by X(theta + 90) = X(theta) - 1, Y(theta + 90) = Y(theta) - 1 mod 4. The four types used are

- Z: order t s t s t s, all steps +1. Start (0,1/2).
- Y: order s t s t s t, all steps +1. Start (0,-1/2).
- A: order t s s t s t, steps + + - - - -. Start (0,1/2).
- A': order s t t s t s, steps + + - - - -. Start (0,-1/2).

In all four cases X and Y change by -1 mod 4 over the window, so the extension is consistent. Then f(theta + 180) = -f(theta) and g(theta + 180) = -g(theta). So f defines a function on unit vectors a = a(theta), and g one on unit vectors b = b(theta). Checking the eight states gives, with f_1 = f(theta + 90) and g_1 = g(theta + 90),

f (g - g_1) + f_1 (g + g_1) = 2 at every theta. (1)

A fifth family are the single-jump strategies: f jumps at t and g at s with t - 90 < s < t, f = +1 on (t-180,t), g = +1 on (s-180,s). For theta outside the jump set (1) holds as well: for theta in (s,t) f = +1, g = -1, f_1 = -1, g_1 = -1, and for theta in (t-90,s) f = 1, g = 1, g_1 = -1, f_1 = -1 on (t-90, s) and f_1 = +1, g_1 = -1 or +1 before, with value 2 each time. The other cases follow by antiperiodicity.

**Lemma 2.** Let M be a finite positive measure on these strategies with jump positions that have a density. Suppose the signed jump measure satisfies E[df(t) dg(s)] = K(t,s) dt ds on B' and on B and has no mass on the lines s = t and s = t +- 90 deg. Then M is a probability measure and E[f(a) g(b)] = F(a,b) for all unit vectors a, b.

Proof. Let G(t,s) be the integral of f(t) g(s) dM and H = G - F. Both are antiperiodic with period 180 deg in each variable. The strips B' and B and their translates by 180 deg in s cover the plane up to the lines, and K and df dg both change sign under such a translation. So the mixed derivative of H vanishes, H(t,s) = p(t) + q(s). Antiperiodicity in t gives p(t+180) + p(t) = -2 q(s), so q is constant, and in the same way p is constant. Then H is constant and antiperiodic, so H = 0. Integrating (1) gives 2 M(total) = G(t,t) - G(t,t+90) + G(t+90,t) + G(t+90,t+90) = F(t,t) - F(t,t+90) + F(t+90,t) + F(t+90,t+90) with F(t,s) = F(a(t),b(s)). From T'a = Pu - (h/P)w this sum is 2P^2 + 2Q^2 = 2. So M has mass 1. QED

For finite lists of vectors, almost surely no jump sits at a listed angle, so E is the average of finitely many sign matrices u v^T with u_i = f(a_i), v_j = g(b_j). So the theorem follows once a measure as in Lemma 2 is found for each rho in [rho0,1].

The single-jump strategies have df dg = +4 at (t,s) in B and nothing in B' (in one period). So any nonnegative density on B is available. It is therefore enough to find a finite positive measure on walks of types Z, Y, A, A' with

(I) E[df dg]/4 = K/4 on B', and (II) E[df dg]/4 <= K/4 on B. (2)

For each type, the list of pairs (jump of f, jump of g), their region and the sign of df dg/4 is computed in `verify.py` (function `walktable`). CLAIM 1 compares this table with the jumps of the functions f, g built step by step. For Z and Y there are six pairs in B' and three in B, and those in B have sign -. For A and A' there are four pairs in B' and five in B. Every single jump has total sign zero in B'.

## 4. Cells

Fix a grid 0 = theta_0 < theta_1 < ... < theta_N = 90 deg, extended by theta_{i+N} = theta_i + 90. Cell i is (theta_i,theta_{i+1}). Indices of cells are taken mod 2N for the pair (t,s) up to the common shift by 180 deg. Write Da_i, Db_j for the increments of alpha over cell i and of beta over cell j. Define unit densities on cell i

p_i^0 = sin(alpha_{i+1} - alpha)/(1 - cos Da_i) d alpha, p_i^1 = sin(alpha - alpha_i)/(1 - cos Da_i) d alpha,

and q_j^0, q_j^1 in the same way with beta.

**Lemma 3.** If t is in cell i and s is in cell j then K/4 dt ds = sum over e,f in {0,1} of k_{ie,jf} p_i^e q_j^f with

k_{ie,jf} = (1/4) tan(Da_i/2) tan(Db_j/2) (cs/P_{i+e}) (P_{j+f} cos d + Q_{j+f} sin d), d = theta_{i+e} - theta_{j+f}.

Proof. K dt ds = <T'Ja,Jb> d alpha d beta = <Ta,b> d alpha d beta, since JT'J^{-1} = T. On cell i, a = [sin(alpha_{i+1}-alpha) a_i + sin(alpha-alpha_i) a_{i+1}]/sin Da_i, and the same for b. The form is bilinear. The factor (1 - cos D)/sin D = tan(D/2) comes from the normalisation. Finally Ta = TT'u/P = cs u/P. QED

**Triangles.** On the near triangle N_i = {t < s, both in cell i} K is positive, and on the far triangle F_i = {(t,s+90): s < t, both in cell i} K is negative, provided

tan(theta_{i+1} - theta_i) < min P/max Q on the cell. (3)

Indeed on N_i the sign is that of P(s) cos d + Q(s) sin d with d = t - s in (-(theta_{i+1}-theta_i),0). On F_i it is that of Q(s) sin d - P(s) cos d with d = t - s > 0. P and Q are monotone on each quarter turn, so the minimum and maximum are at the nodes.

Let m_i(t), n_i(s) be the two marginals of K/4 on N_i, and m'_i(t), n'_{i+N}(s) the marginals of -K/4 on F_i, where s runs over cell i+N. Let mu_i and mu'_i be the masses.

**Lemma 4.** (i) As functions on cell i, m'_i = m_i + sum_e kap_{ie} p_i^e where kap_{ie} is the sum of k_{ie,jf} over f and over the cells j = i+1,...,i+N-1. In the same way n'_j = n_j + sum_f lam_{jf} q_j^f with lam_{jf} the sum of k_{ie,jf} over e and i = j-N+1,...,j-1. In particular mu'_i = mu_i + sum_e kap_{ie}.
(ii) With d = theta_{i+1} - t, m_i/p_i^0 = (1/4)(1 - cos Da_i) P_{i+1} [P_{i+1} + (Q_{i+1} cos d - Q(t))/sin d]. With d = t - theta_i, m'_i/p_i^1 = (1/4)(1 - cos Da_i) P_i [P_i + (Q_i cos d - Q(t))/sin d]. Both decrease in d. Their suprema are the limits at d = 0, where the quotient tends to h_{i+1}/Q_{i+1} and -h_i/Q_i. Their infima are the values at the full cell.
(iii) With x = beta(s) - beta_i, V = |T^2 b| = PQ + h and dV = (c^4 - s^4) b_1 b_2, n_i/q_i^1 = (1/4)(1 - cos Db_i)[F(a_i,b_i) + (V_i cos x - V(s))/sin x]. It decreases in x, the limit at x = 0 of the quotient is -dV_i/V_i. With j = i+N and x = beta_{j+1} - beta(s), n'_j/q_j^0 = (1/4)(1 - cos Db_j)[-F(a_{i+1},b_{j+1}) + (V_{j+1} cos x - V(s))/sin x]. It decreases in x, and the limit at x = 0 of the quotient is +dV_{j+1}/V_{j+1}.

Proof. (i) The integral of K over s in (t,t+90) is zero. It splits into N_i, the full cells and F_i. The s statement is the same with the second zero marginal. (ii) By Lemma 1 (iii), m_i = (1/4) A(t) [<w_t,b(theta_{i+1})> - Q(t)] = (1/4) A(t) [P_{i+1} sin d + Q_{i+1} cos d - Q(t)], and m'_i = (1/4) A(t)[Q_i cos d + P_i sin d - Q(t)] because at the far end the value is again A Q(t) and <w_t,b(theta_i + 90)> = Q_i cos d + P_i sin d. Since sin(alpha_{i+1} - alpha) = det(a(t),a_{i+1}) = cs sin d/(P(t) P_{i+1}) and d alpha = cs/P(t)^2 dt, p_i^0 = A(t) sin d/(P_{i+1}(1 - cos Da_i)) dt. The formula for m_i follows, and that for m'_i in the same way. For the monotonicity note Q(t) = |T u_t| with T = diag(s,c) and u_t = cos d u_{i+1} - sin d w_{i+1}. With z = cot d the quotient is z|v_1| - |z v_1 - v_2|, v_1 = Tu_{i+1}, v_2 = Tw_{i+1}. Its z-derivative is |v_1| - <v_1, z v_1 - v_2>/|z v_1 - v_2| >= 0. So it increases in z and decreases in d. For z -> infinity it tends to <v_1,v_2>/|v_1| = h_{i+1}/Q_{i+1}. For m'_i replace w by -w. (iii) By Lemma 1 (iv), n_i = (1/4)[<T'a(s),Jb(s)> - <T'a_i,Jb(s)>] d beta = (1/4)[-V(s) - <T'a_i,Jb(s)>] d beta, and Jb(s) = -sin x b_i + cos x Jb_i, <T'a_i,Jb_i> = -V_i. The formula follows. Here V(s) = |cos x T^2 b_i + sin x T^2 Jb_i|, and <T^2b,T^2Jb> = (c^4 - s^4) b_1 b_2. The monotonicity argument is the same. For n'_j write S = s and t from S - 90 to theta_{i+1}: n'_j = -(1/4)[<T'a_{i+1},Jb(S)> - <T'a(S-90),Jb(S)>] d beta = (1/4)[-V(S) - <T'a_{i+1},Jb(S)>] d beta, Jb(S) = sin x b_{j+1} + cos x Jb_{j+1}, and <T'a_{i+1},Jb_{j+1}> = -V_{j+1}. QED

Write U and L for the supremum and the infimum in (ii) and (iii). Then L p <= m <= U p on the cell, and the same for the others.

## 5. Certificates

**Single walks.** A type in {Z,Y,A,A'}, six different increasing cells c_0 < ... < c_5 with c_5 - c_0 < N and six end types e_0,...,e_5. The jumps are independent, with density p^{e} (jumps of f) or q^{e} (jumps of g) in their cells. The weight is y >= 0.

**Pair walks.** The same, except that two consecutive jumps of different letters lie in the same cell. If f jumps first, their joint law is K/4 on N_i divided by nothing (total mass mu_i). If g jumps first, it is -K/4 on F_i (total mass mu'_i). The other four jumps are independent with unit densities. The walk is multiplied by W >= 0. Consecutive jumps of different letters with f first have sign + in B' (near), with g first sign - in B' (far), by the table.

In B' the contribution of a walk to E[df dg]/4 is a sum of signed products of the marginals. A product of two unpaired jumps gives +-W mu p^e q^f. A paired f-jump with an unpaired g-jump gives +-W m_i q^f (or m'_i), and so on. Use Lemma 4 (i) to write m' = m + sum kap p and n' = n + sum lam q. Then (I) holds if

(C1) the weights W of the pair walks on N_i sum to 1 for each i, the same for F_i, and for each i the signed sum of W over the terms m_i q_j^f vanishes for each (j,f), and for each j the signed sum of W over the terms p_i^e n_j vanishes for each (i,e).
(C2) for all full cell pairs in B', k_{ie,jf} = [sum of all remaining coefficients of p_i^e q_j^f from pair walks and single walks].

Condition (3) is (C3). For (II), all single jumps are in different cells, so the walks contribute to B only on full cell pairs (i, j = i - D), 1 <= D <= N-1. On the parts of B with t, s in the same cell mod 90 deg the left side of (II) is zero and K > 0. On full cell pairs positive terms with m, m', n, n' are bounded by U p or U q, negative ones by L p or L q. So (II) holds if

(C4) for each full cell pair in B and each (e,f), the resulting coefficient of p_i^e q_j^f is at most k_{ie,jf}.
(C5) all weights W and y are nonnegative.

(C1) is a statement about integers when the W are integers in units of 2^-40. It does not involve rho.

**Windows.** [rho0,1] is divided into windows [r1,r2]. A window has one grid and two weight sets (W1,y1), (W2,y2) on the same walks. For rho = (1-x) r1 + x r2 take W = (1-x) W1 + x W2 and y = (1-x) y1 + x y2 + g(rho), where g(rho) corrects (C2). (C1) is linear with right side 1 and 0, so it holds for W.

**Lemma 5 (correction).** Let R be the matrix of the contributions of the single walks to the coefficients in (C2), with entries sums of +-1. Let r = r(rho) be the residual of (C2) before the correction. Let C and Y be any real matrices, V the matrix that maps a coefficient vector on B' to its sums over all partners for each (i,e) and for each (j,f), and Z = (RC - I)(I - V^T Y V). If the maximal absolute row sum of Z is at most d < 1, then there is g with Rg = r and |g - Cr| <= rowsum|C| d/(1-d) max|r| in every coordinate, and g is zero in each coordinate in which the row of C is zero.

Proof. Every jump of every walk has total sign zero in B', and the total K-marginals on B' vanish. The near and far triangles are matched exactly by (C1). So the remaining function sum r p q has zero t-marginals and zero s-marginals. Since p_i^0 and p_i^1 are linearly independent, Vr = 0. The columns of R satisfy VR = 0 for the same reason. So for v with Vv = 0 we have RCv = v + Zv and VZv = V(RCv - v) = 0. The series g = C(r - Zr + Z^2 r - ...) converges, and Rg = r. The bound is the geometric series. QED

`verify.py` takes for C a floating-point weighted pseudo-inverse. Nothing about C is assumed. The row sum of Z is bounded by its computed value plus a forward error bound for the products.

**Sub-windows.** r is affine in the vector z(rho) = (k on B', mu), because mu' = mu + sum kap, and it is affine in x. On a sub-window [ra,rb] with centre rm and half width H the program encloses Cr(rho) by Cr(rm) + [-H,H] (Cr)'(rm) + [0,H^2/2] (Cr)''([ra,rb]). The derivatives of z are computed with interval jets of order two in rho, and those of x are 1/(r2-r1) and 0. This gives an interval for g valid for every rho in the sub-window. (C5) is checked with the lower end of g and the smaller of the two end values of the affine part. (C4) is affine in x for fixed bounds of m, m', n, n', mu, mu', so it is checked at both ends of the sub-window with bounds valid on all of it, plus the upper bound of the contribution of g, against the lower bound of k.

The masses are enclosed in two ways. mu_i is the integral of (m_i/p_i^0) p_i^0, and by monotonicity the integral over each of M pieces lies between the end values of the ratio times the p_i^0 mass of the piece. For the derivatives the integral of m_i in the variable tan d is enclosed piece by piece with interval jets.

**Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [@R0@,1], with @NW@ windows and @NS@ sub-windows. With Section 3 this proves the theorem for c >= s > 0, c^2 + s^2 = 1, and with Section 1 in general. QED

## 6. The convex region

By Section 1, LOC contains the convex hull of (+-1,0), (0,+-1) and the arcs. In the first quadrant the arc runs from polar angle phi0 = arctan(@R0@) to 90 deg - phi0, with phi0 < @PHI@ rad. The part of the disc that is missing is cut off by the chords from (1,0) to (cos phi0, sin phi0) and their mirror images. The distance of these chords from the origin is cos(phi0/2) > @COS@. So the disc of radius @COS@ is contained in LOC by this proof alone.

## 7. What is not proved

For s/c -> 0 the positive part of K near t = s spreads over about log(c/s) scales, and any finite grid of this method fails for small enough s/c. No violation is known there. The question for the thin remaining part min(|c|,|s|) < @R0@ max(|c|,|s|) near the unit circle stays open here.
E
date -u; grep -v "Warn\|wt=\|w.C=" work/ga_d.log work/ga_e.log| cut -c1-190 | tail -n 9

description:
Write the proof template and check the runs
````

### TOOL RESULT  2026-12-31T11:03:32

````
Thu Dec 31 11:03:32 UTC 2026
work/ga_d.log:(0.250953, 0.254715, 13, 0.04) lam 0.59 0.58 OK [] sub 10 maxlam 0.998 minratio 0.910 np 1848 ns 21836 t 388
work/ga_d.log:(0.258532, 0.262407, 13, 0.04) lam 0.56 0.55 OK [] sub 7 maxlam 0.990 minratio 0.882 np 1804 ns 21858 t 393
work/ga_d.log:(0.243597, 0.247248, 13, 0.04) lam 0.61 0.59 BAD [0.0, (np.float64(0.97), 1.05)] sub 0 maxlam 0.000 minratio 9.000 np 1838 ns 21814 t 413
work/ga_d.log:(0.254715, 0.258532, 13, 0.04) lam 0.58 0.57 OK [] sub 11 maxlam 0.997 minratio 0.897 np 1826 ns 21870 t 467
work/ga_d.log:(0.24, 0.243597, 13, 0.04) lam 0.62 0.61 BAD [0.637, (np.float64(0.79), 1.0)] sub 10 maxlam 0.995 minratio 0.775 np 1860 ns 21844 t 471
work/ga_d.log:(0.247248, 0.250953, 13, 0.04) lam 0.60 0.58 BAD [0.0, (np.float64(0.97), 1.01)] sub 0 maxlam 0.000 minratio 9.000 np 1820 ns 21878 t 475
````

### TOOL CALL Bash  2026-12-31T11:04:51

````
command:
cd /WORK; python3 - <<'E'
v=open('out/verify.py').read()
v=v.replace("def rat(p0,q0,h0,qe,pref): return (pref*(p0+h0/q0)).v.h,(pref*(p0+(q0*cd-qe)/sd)).v.l","def rat(p0,q0,h0,qe,pref): return pref*(p0+h0/q0),pref*(p0+(q0*cd-qe)/sd)")
v=v.replace("q.n=(.25*(omcb[i]*(Fm(i,i)-dv[i]/vh[i]))).v.h,(.25*(omcb[i]*(Fm(i,i)+(vh[i]*cb[i]-vh[i+1])/sb[i]))).v.l","q.n=.25*(omcb[i]*(Fm(i,i)-dv[i]/vh[i])),.25*(omcb[i]*(Fm(i,i)+(vh[i]*cb[i]-vh[i+1])/sb[i]))")
v=v.replace("u=(.25*(omcb[j]*(F1+dv[j+1]/vh[j+1]))).v.h;l=(.25*(omcb[j]*(F1+(vh[j+1]*cb[j]-vh[j])/sb[j]))).v.l;q.nf=np.roll(u,N),np.roll(l,N)","jr=np.roll(j,N);u=.25*(omcb[jr]*(F1[jr-N]+dv[jr+1]/vh[jr+1]));l=.25*(omcb[jr]*(F1[jr-N]+(vh[jr+1]*cb[jr]-vh[jr])/sb[jr]));q.nf=u,l   # stored under the s cell mod 2N")
v=v.replace("Fm=lambda a,b:P[b]","q.rows=('m','mf','n','nf');Fm=lambda a,b:P[b]")
a=v.index("        # capacities");b=v.index("        ii=np.arange(n2)[:,None];dd=np.arange(1,N)[None];cap=")
v=v[:a]+"""        # capacities: Taylor enclosures on the sub-window from the jets at r0 and the second derivatives on [ra,rb]
        tw=lambda a,b,v0=None:(a.v if v0 is None else v0)+hI*a.d+IV(0.,up(H*H/2))*b.e
        qo=Qold();mt=tw(mj,mw,mu);kt=tw(q.kb,qw.kb);kap=kt[:,N+1:].sum(3).sum(1);mf=mt+kap.sum(1);qo.mu=(mt.l,mt.h);qo.muf=(mf.l,mf.h)
        for nm in q.rows: x,y=getattr(q,nm),getattr(qw,nm);setattr(qo,nm,(tw(x[0],y[0]).h,tw(x[1],y[1]).l))
"""+"""        Bp=[f.B(qo).ravel()[w.sel] for f in w.F];By=mv(w.B,c,w.aB).h;tot=np.full(w.E,-np.inf)
        for t,yy in zip(tx,ya):
            z=(clip(1.-t)*Bp[0]+t*Bp[1]).h;tot=np.maximum(tot,up(up(z+mv(w.B,yy,w.aB).h)+By))
"""+v[b:].replace("cap=qw.kb.v.l[ii,N-dd].ravel()","cap=np.maximum(kt.l,qw.kb.v.l)[ii,N-dd].ravel()",1)
v=v.replace("chk(IV(A_[1][i],A_[0][i]),","chk(IV(A_[1].v.l[i],A_[0].v.h[i]),").replace("chk(IV(B_[1][js],B_[0][js]),","chk(IV(B_[1].v.l[js],B_[0].v.h[js]),")
open('out/verify.py','w').write(v)
m=v.index('# ---------- data');open('work/vcore.py','w').write(v[:m]);open('work/vmain.py','w').write(v[m:])
# generator uses the same checker
open('work/win.py','w').write(v[:m].replace("HERE=os.path.dirname(os.path.abspath(__file__));",""))
E
grep -n "kap.sum(1)\|jr-N\|def test" out/verify.py | cut -c1-140
for i in 1 2; do :; done; (python3 work/dbg.py > work/dbg.log 2>&1; head -4 work/dbg.log | cut -c1-200) & 
(cd out; timeout 900 python3 -I verify.py > ../work/v2.log 2>&1; tail -n 12 ../work/v2.log | cut -c1-240) & wait; date -u

description:
Tighten capacity enclosures in the checker and rerun it
````

### TOOL RESULT  2026-12-31T11:05:58

````
94:        j=i+N;F1=-Fm(i+1,j+1);jr=np.roll(j,N);u=.25*(omcb[jr]*(F1[jr-N]+dv[jr+1]/vh[jr+1]));l=.25*(omcb[jr]*(F1[jr-N]+(vh[jr+1]*cb[jr]-vh
222:    def test(w,ra,rb,Mv=800,Mj=300,Mw=40):
236:        qo=Qold();mt=tw(mj,mw,mu);kt=tw(q.kb,qw.kb);kap=kt[:,N+1:].sum(3).sum(1);mf=mt+kap.sum(1);qo.mu=(mt.l,mt.h);qo.muf=(mf.l,mf.h)
(0, 108)
(np.float64(2.123284187360852e-13), 1.5397128017013983e-12, 0.0, 1.0000000000000022)
[0.0026 0.     0.     0.     0.     0.     0.     0.     0.     0.0026
 0.0034 0.0068 0.0097 0.0094 0.0094 0.0097 0.0068 0.0034]
[1]-  Done                    ( python3 work/dbg.py > work/dbg.log 2>&1; head -4 work/dbg.log | cut -c1-200 )
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
  window 1 of 31: s/c in [0.3, 0.311148], N=11, 7 sub-windows, 7 s
  window 11 of 31: s/c in [0.416618, 0.4321], N=11, 4 sub-windows, 36 s
  window 21 of 31: s/c in [0.601513, 0.629961], N=9, 5 sub-windows, 53 s
  window 31 of 31: s/c in [0.954842, 1], N=9, 5 sub-windows, 65 s
CLAIM 3: PASS  certificate conditions (C1)-(C5) hold for every s/c in [0.3, 1]: 31 windows, 144 sub-windows, largest use of capacity <= 0.9811
CLAIM 4: PASS  floating point rebuild at the grid nodes for 6 values of s/c: max |E - sum w f g^T| = 2.2e-11, smallest weight 0.0e+00, |sum of weights - 1| = 4.2e-14
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: [True, True, True]
time 66 s
[2]+  Done                    ( cd out; timeout 900 python3 -I verify.py > ../work/v2.log 2>&1; tail -n 12 ../work/v2.log | cut -c1-240 )
Thu Dec 31 11:05:58 UTC 2026
````

## ASSISTANT  2026-12-31T11:06:02

All five claims pass for [0.3, 1]. The capacity use is still well above the LP value, so I'm finding where the margin goes.

### TOOL CALL Bash  2026-12-31T11:06:09

````
command:
cd /WORK; cat > work/gap.py <<'E'
import sys;sys.path.insert(0,'work');import numpy as np,glob
from win import *
f=[z for z in glob.glob('work/cert/w_0.25*_13.npz')][0];z=np.load(f);ce=dict(N=13,tau=z['tau'],r1=float(z['r'][0]),r2=float(z['r'][1]),P=tuple(z['P%d'%i] for i in range(6)),S=tuple(z['S%d'%i] for i in range(6)))
w=Window(ce);r1,r2=ce['r1'],ce['r2'];print(f,w.rank)
for x in (0,.25,.5,1):
    for h in (1e-8,1e-3,3e-3):
        c=r1+(r2-r1)*x;c=min(max(c,r1*(1+h)),r2*(1-h));print(x,h,w.test(max(c*(1-h),r1),min(c*(1+h),r2)),round(w.lam,3),round(w.neg,3))
g=w.g;q=Quant(g,r1,r1,800);k=q.kb.v.l;N=13;n2=26;ii=np.arange(n2)[:,None];dd=np.arange(1,N)[None];cap=k[ii,N-dd].ravel();y=w.y[0];act=(w.B@y)/cap
base=np.abs(w.B)@np.where(y<np.quantile(y,.8),y,0)/cap
qo=Qold();mu=q.tri(0,False);mf=q.tri(1,False);qo.mu=(mu.l,mu.h);qo.muf=(mf.l,mf.h)
for nm in q.rows: a=getattr(q,nm);setattr(qo,nm,(a[0].v.h,a[1].v.l))
bp=w.F[0].B(qo).ravel()[w.sel]/cap;print('pair part max %.3f  single part max %.3f  sum max %.3f'%(bp.max(),act.max(),(bp+act).max()));s=np.argsort(-(bp+act))[:8]
for t in s: i,r=divmod(t,4*(N-1));d,ef=divmod(r,4);print(i,d+1,ef,round(bp[t],3),round(act[t],3),'%.2e'%cap[t])
E
timeout 100 python3 work/gap.py 2>&1 | tail -n 24; grep -n "Fi@\|bsh\|lamstop" work/lp3.py | cut -c1-220 | head -20; grep -v "Warn\|wt=\|w.C=" work/ga_d.log work/ga_e.log| cut -c1-170 | tail -n 7

description:
Break down capacity use between LP value and checker value
````

### TOOL RESULT  2026-12-31T11:06:22

````
work/cert/w_0.25853_0.26241_13.npz 1145
0 1e-08 True 0.567 0.993
0 0.001 True 0.802 0.933
0 0.003 False 1.278 0.846
0.25 1e-08 True 0.57 0.915
0.25 0.001 True 0.795 0.899
0.25 0.003 False 1.275 0.866
0.5 1e-08 True 0.57 0.887
0.5 0.001 True 0.786 0.886
0.5 0.003 False 1.256 0.883
1 1e-08 True 0.557 0.994
1 0.001 True 0.782 0.943
1 0.003 False 1.236 0.87
pair part max 2.870  single part max 2.700  sum max 0.566
23 11 0 -0.888 1.455 4.19e-05
2 2 3 -0.888 1.455 4.19e-05
24 11 1 -1.348 1.915 2.53e-05
1 2 2 -1.348 1.915 2.53e-05
25 3 1 0.73 -0.164 9.74e-06
0 10 2 0.73 -0.164 9.74e-06
7 11 3 -0.595 1.161 5.45e-05
18 2 0 -0.595 1.161 5.45e-05
85:def cg3(phi,N,tmax=50,mix=1.0,th=None,start=6000,nadd=4000,seed=0,big=3.,verbose=1,lamstop=.7,init=None,crit=1e-6,base=None,keepc=.6):
87:    z=np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9).reshape(-1,3,3);z[:,2,:]=1;z[:,:,2]=1;sc=np.r_[z.ravel(),M.rhs[M.nB:]];ne=len(M.ue);ni=len(M.ui);rs=1/sc[M.ue];ci=1/M.cap[M.ui];shift=np.zeros(ne);bsh=np.ze
89:        nr0=norms(M,gr);bsel,bx=base(M,gr,nr0,rng);bA,bB=M.build(gr,bsel);shift=M.Fe@(bA@bx);bsh=M.Fi@(bB@bx);M.base=(bsel,bx)
90:    be=rs*([email redacted]-shift);cp=ci*([email redacted]);cs=np.median(M.cap)
96:        r=linprog(np.r_[np.zeros(n),np.full(2*ne,big),1.],A_ub=Aub,b_ub=-ci*bsh,A_eq=Aeq,b_eq=be,bounds=[(0,None)]*(n+2*ne+1),method='highs-ipm',options=dict(time_limit=max(5,tmax+15-(time.time()-t0))))
101:        if (art<1e-7 and lam<lamstop) or mn>-crit or time.time()-t0>tmax: return M,gr,sel,r.x[:n]*csv,art,lam,[email redacted],[email redacted]
108:if __name__=='__main__': cg3(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),mix=float(sys.argv[4]),lamstop=float(sys.argv[5]))
work/ga_d.log:(0.254715, 0.258532, 13, 0.04) lam 0.58 0.57 OK [] sub 11 maxlam 0.997 minratio 0.897 np 1826 ns 21870 t 467
work/ga_d.log:(0.24, 0.243597, 13, 0.04) lam 0.62 0.61 BAD [0.637, (np.float64(0.79), 1.0)] sub 10 maxlam 0.995 minratio 0.775 np 1860 ns 21844 t 471
work/ga_d.log:(0.247248, 0.250953, 13, 0.04) lam 0.60 0.58 BAD [0.0, (np.float64(0.97), 1.01)] sub 0 maxlam 0.000 minratio 9.000 np 1820 ns 21878 t 475
work/ga_d.log:(0.26634, 0.270331, 13, 0.04) lam 0.55 0.54 OK [] sub 4 maxlam 0.971 minratio 0.921 np 1820 ns 21868 t 373
work/ga_d.log:(0.243597, 0.247248, 13, 0.04) lam 0.61 0.60 BAD [0.0, (np.float64(0.98), 1.01)] sub 0 maxlam 0.000 minratio 9.000 np 1916 ns 21790 t 411
work/ga_e.log:(0.2, 0.202292, 14, 0.04) lam 0.69 0.67 BAD [0.0, (np.float64(0.92), 1.23)] sub 0 maxlam 0.000 minratio 9.000 np 2244 ns 24692 t 714
work/ga_e.log:(0.20461, 0.206955, 14, 0.04) lam 0.66 0.64 BAD [0.0, (np.float64(0.94), 1.16)] sub 0 maxlam 0.000 minratio 9.000 np 2232 ns 24718 t 806
````

### TOOL CALL Bash  2026-12-31T11:06:55

````
command:
cd /WORK; python3 - <<'E'
v=open('out/verify.py').read()
# linear map on enclosures
a=v.index("    def B(q,Q):");b=v.index("def matvec(M,v):") if "def matvec(M,v):" in v else None
b2=v.index("def mv(")
v=v[:a]+'''    def B(q,z):
        """coefficients on B, linear in z = (mu,mu',(U,L) of m,m',n,n') given as enclosures of values or of derivatives.  With values and
        the end ratios U,L this is an upper bound of the coefficients: positive terms use U, negative ones L.  Index [i,D,e,f], s cell i-D"""
        N=q.N;n2=2*N;mu,muf,m,mf,n,nf=z;fac=IV(np.concatenate([mu.l,muf.l]),np.concatenate([mu.h,muf.h]));r=(mv(q.B2,fac)+q.B0);l,h=r.l.reshape(n2,N,2,2).copy(),r.h.reshape(n2,N,2,2).copy()
        def acc(ix,t): u=IV(l[ix],h[ix])+t;l[ix],h[ix]=u.l,u.h
        for k,(b,e) in enumerate(((m,0),(mf,1))): acc((slice(None),slice(None),e),b[0][:,None,None]*q.BTp[k]-b[1][:,None,None]*q.BTm[k])
        i=np.arange(n2)[:,None];D=np.arange(N)[None];j=(i-D)%n2
        for k,(b,f) in enumerate(((n,1),(nf,0))): acc((slice(None),slice(None),slice(None),f),b[0][j][:,:,None]*q.BSp[k][j,D]-b[1][j][:,:,None]*q.BSm[k][j,D])
        return IV(l,h)
'''+v[b2:]
v=v.replace("w.As=[mv(w.A,IV(y),w.aA) for y in w.y]","w.BC=w.B@w.C;w.aBC=[email redacted];w.BCL=[w.BC@L for L in w.L];w.BCM=[w.BC@M for M in w.M];w.aBCL=[np.abs(z) for z in w.BCL];w.aBCM=[np.abs(z) for z in w.BCM];w.As=[mv(w.A,IV(y),w.aA) for y in w.y]")
v=v.replace("w.Cy=[mv(w.C,z,w.aC) for z in w.As]","w.Cy=[mv(w.C,z,w.aC) for z in w.As];eb=(2*w.E+n+20)*E16*2;w.BCy=[]\n        for z in w.As: t=mv(w.BC,z,w.aBC);e=eb*([email redacted]())*1.001;w.BCy.append(IV(dn(t.l-e),up(t.h+e)))\n        w.By=[mv(w.B,IV(y),w.aB) for y in w.y]")
v=v.replace("    def test(w,ra,rb","""    def ub(w,a,k,m):
        \"\"\"B C (L_a k - M_a m), with the rounding errors of the matrix products\"\"\"
        x=mv(w.BCL[a],k,w.aBCL[a])-mv(w.BCM[a],m,w.aBCM[a]);e=(3*w.E+w.A.shape[1]+30)*E16*2*(w.aBC@(np.abs(w.L[a])@k.abs()+np.abs(w.M[a])@m.abs()))*(1+1e-10);return IV(dn(x.l-e),up(x.h+e))
    def test(w,ra,rb""")
a=v.index("        # capacities: Taylor");b=v.index("# ---------- data")
v=v[:a]+'''        # capacities: T(rho) = (use of B by all walks) - k as one function of rho, second order Taylor enclosure on the sub-window
        capix=lambda z:IV(z.l[ii,N-dd].ravel(),z.h[ii,N-dd].ravel());ii=np.arange(n2)[:,None];dd=np.arange(1,N)[None]
        def zz(Q,mjet,part,val=None):
            m=getattr(mjet,part) if val is None else val;kap=getattr(Q.kb,part)[:,N+1:].sum(3).sum(1);return (m,m+kap.sum(1))+tuple((getattr(x[0],part),getattr(x[1],part)) for x in (q_row(Q,nm) for nm in Q.rows))
        q_row=getattr;Z0,Z1,Z2=zz(q,mj,'v',mu),zz(q,mj,'d'),zz(qw,mw,'e');sl=lambda z:IV(z.l.ravel()[w.sel],z.h.ravel()[w.sel])
        t0=[sl(w.F[a].B(Z0))+w.By[a]+w.ub(a,fl(q.kb.v),mu)-w.BCy[a] for a in (0,1)];t1=[sl(w.F[a].dB(Z1))+w.ub(a,fl(q.kb.d),mj.d) for a in (0,1)];t2=[sl(w.F[a].dB(Z2))+w.ub(a,fl(qw.kb.e),mw.e) for a in (0,1)]
        s1=[t1[a]+hI*t2[a] for a in (0,1)];T0=om*t0[0]+th*t0[1]-capix(q.kb.v);T1=om*t1[0]+th*t1[1]+(t0[1]-t0[0])/Dl-capix(q.kb.d);T2=omw*t2[0]+thw*t2[1]+2.*((s1[1]-s1[0])/Dl)-capix(qw.kb.e)
        T=T0+hI*T1+IV(0.,up(H*H/2))*T2;eB=up((w.aB@e)*(1+1e-10));top=up(T.h+eB);cap=capix(q.kb.v+hI*q.kb.d+IV(0.,up(H*H/2))*qw.kb.e);assert np.all(cap.l>0);w.lam=float(1+(top/cap.h).max())
        return ok1 and bool(np.all(top<=0))
'''+v[b:]
v=v.replace("    def B(q,z):","    def dB(q,z):\n        c=q.B0;q.B0=np.zeros_like(c);r=q.B(z);q.B0=c;return r\n    def B(q,z):")
v=v.replace("        qo=Qold()","        qo=None").replace("class Qold: pass\n","")
open('out/verify.py','w').write(v)
m=v.index('# ---------- data');open('work/vcore.py','w').write(v[:m]);open('work/win.py','w').write(v[:m].replace("HERE=os.path.dirname(os.path.abspath(__file__));",""))
g=open('work/gap.py').read();g=g[:g.index("g=w.g;")].replace("(1e-8,1e-3,3e-3)","(1e-8,3e-3,6e-3)");open('work/gap.py','w').write(g)
E
timeout 100 python3 work/gap.py 2>&1 | tail -n 14; date -u

description:
Replace the capacity check by a joint Taylor enclosure and retest
````

### TOOL RESULT  2026-12-31T11:07:10

````
work/cert/w_0.25853_0.26241_13.npz 1145
0 1e-08 True 0.567 0.993
0 0.003 True 0.578 0.846
0 0.006 True 0.594 0.822
0.25 1e-08 True 0.57 0.915
0.25 0.003 True 0.577 0.866
0.25 0.006 True 0.594 0.822
0.5 1e-08 True 0.57 0.887
0.5 0.003 True 0.581 0.883
0.5 0.006 True 0.594 0.831
1 1e-08 True 0.557 0.994
1 0.003 True 0.579 0.87
1 0.006 True 0.594 0.827
Thu Dec 31 11:07:10 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:07:26

````
command:
cd /WORK; for p in $(ps -eo pid,ppid,pgid,args | grep "work/genall.py" | grep "WORK/other-env" | grep -v grep | awk '{print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
python3 - <<'E'
s=open('work/genall.py').read()
s=s.replace("x=r1;h=3e-3;k=0","x=r1;h=1e-2;k=0").replace("h=min(h*1.2,4e-3)","h=min(h*1.2,1.5e-2)")
open('work/genall.py','w').write(s)
v=open('out/verify.py').read();v=v.replace("def cover(w,r1,r2,h=4e-3,hmin=1e-4)","def cover(w,r1,r2,h=1e-2,hmin=1e-4)").replace("h=min(1.3*h,6e-3)","h=min(1.3*h,1.5e-2)");open('out/verify.py','w').write(v)
E
export OMP_NUM_THREADS=1;P=/TOOLS/python3
r(){ setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1 & }
r .24 .3 .038 12 .06 5000 600 4 .8
r .2 .208 .05 13 .06 5000 900 1 .85
r .2 .204 .05 13 .03 5000 900 1 .85
r .17 .1768 .05 14 .06 5000 1500 1 .88
r .14 .1456 .05 15 .05 5000 2400 1 .88
r .11 .1144 .05 16 .05 5000 3000 1 .9
sleep 50; (cd out; timeout 300 python3 -I verify.py > ../work/v3.log 2>&1; tail -n 11 ../work/v3.log | cut -c1-240); cat work/gb_*.log | grep -v "Warn\|wt=\|w.C=" | cut -c1-200; date -u

description:
Restart generation with wide windows at lower ratios and rerun the checker
````

### TOOL RESULT  2026-12-31T11:09:25

````
[1]   Done                    setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1
[2]   Done                    setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1
[3]   Done                    setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1
[4]   Done                    setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1
[5]-  Done                    setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1
[6]+  Done                    setsid nohup $P work/genall.py $1 $2 $3 $4 $5 $6 $7 $8 $9 > work/gb_$1.log 2>&1
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
  window 1 of 31: s/c in [0.3, 0.311148], N=11, 2 sub-windows, 7 s
  window 11 of 31: s/c in [0.416618, 0.4321], N=11, 2 sub-windows, 36 s
  window 21 of 31: s/c in [0.601513, 0.629961], N=9, 3 sub-windows, 55 s
  window 31 of 31: s/c in [0.954842, 1], N=9, 3 sub-windows, 66 s
CLAIM 3: PASS  certificate conditions (C1)-(C5) hold for every s/c in [0.3, 1]: 31 windows, 74 sub-windows, largest use of capacity <= 0.7217
CLAIM 4: PASS  floating point rebuild at the grid nodes for 6 values of s/c: max |E - sum w f g^T| = 2.2e-11, smallest weight 0.0e+00, |sum of weights - 1| = 4.2e-14
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: [True, True, True]
time 68 s
(0.268328, 0.278495, 12, 0.06) lam 0.74 0.80 OK [] sub 2 maxlam 0.823 minratio 0.311 np 2118 ns 13954 t 67
(0.258532, 0.268328, 12, 0.06) lam 0.78 0.72 OK [] sub 2 maxlam 0.817 minratio 0.646 np 2058 ns 13954 t 76
(0.249094, 0.258532, 12, 0.06) lam 0.80 0.77 OK [] sub 4 maxlam 0.856 minratio 0.038 np 2024 ns 13964 t 88
Thu Dec 31 11:09:25 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:09:41

````
command:
cd /WORK; python3 - <<'E'
s=open('work/proof_t.md').read()
a=s.index("The vector T^2 b has squared norm");b=s.index("expand s^4 b_1^2 + c^4 b_2^2")
s=s[:a]+"The vector T^2 b has squared norm s^4 b_1^2 + c^4 b_2^2 with b_1 = P cos - Q sin, b_2 = P sin + Q cos. Put C = cos theta, S = sin theta and "+s[b:]
a=s.index("A fifth family are the single-jump");b=s.index("**Lemma 2.**")
s=s[:a]+"""A fifth family are the single-jump strategies: f jumps at t and g at s with t - 90 < s < t, f = +1 on (t-180,t), g = +1 on (s-180,s), both extended with period 360 and antiperiodic with period 180. They satisfy (1) too. Both sides of (1) are unchanged when f and g are both negated, so it is enough to take theta in one half turn, say theta in (s-90,s+90). There are four parts. For theta in (s-90,t-90): f = g = f_1 = g_1 = 1. For theta in (t-90,s): wait-free check below. The values (f,g,f_1,g_1) on the four parts (s-90,t-90), (t-90,s), (s,t), (t,s+90) are (1,1,1,-1), (1,1,-1,-1), (1,-1,-1,-1), (-1,-1,-1,-1), and (1) gives 1*2 + 1*0, 1*2 + (-1)*0, 1*0 + (-1)*(-2), (-1)*0 + (-1)*(-2). Each is 2.

"""+s[b:]
s=s.replace(" There are four parts. For theta in (s-90,t-90): f = g = f_1 = g_1 = 1. For theta in (t-90,s): wait-free check below. The values"," The values")
a=s.index("(C5) is checked with the lower end");b=s.index("The masses are enclosed in two ways.")
s=s[:a]+"""(C5) is checked with the lower end of g and the smaller of the two end values of the affine part. For (C4) let T(rho) be the upper bound of the coefficients on B (with U and L in place of the ratios) minus k. It is affine in the vector of k, mu, mu', U, L with coefficients that are affine in x, and the contribution of Cr(rho) enters through the matrix product of C with the table of the single walks on B. So T is one function of rho with interval jets, and it is enclosed by the same second order formula. (C4) holds on the sub-window if the upper end of this enclosure, plus the remainder of Lemma 5 multiplied by the absolute table, is at most 0.

"""+s[b:]
open('work/proof_t.md','w').write(s)
E
A=/TOOLS
python3 -I $A/list_citing.py 2611.24604 --grep local,Bell,CHSH 2>&1 | tail -n 12 | cut -c1-200; python3 -I $A/list_issues.py PC-91359 --comments 13201 2>&1 | tail -n 12 | cut -c1-220; cat work/gb_*.log | grep -v "Warn\|wt=\|w.C=" | cut -c1-170 | tail -n 9; date -u

description:
Update proof text, search citing papers and the proposal thread, check probes
````

### TOOL CALL WebSearch  2026-12-31T11:09:42

````
query:
local hidden variable model planar correlation matrix c cos α cos β + s sin α sin β all measurements in plane c²+s²≤1 two-qubit Bell-diagonal state CHSH sufficient planar measurements

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T11:09:42

````
query:
thesis Grothendieck constant order two anisotropic bilinear form planar measurements "CHSH" necessary and sufficient locality plane two-qubit state Zenodo github.io

mode:
standard
````

### TOOL RESULT  2026-12-31T11:10:25

````
== public issues that name 2611.24604: 1
  #14888 2026-12-30  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) an  solution,type:solution,no-checker,accepted
== papers that cite 2611.24604 (INSPIRE only, the list can be incomplete, so add a web search for the title): 1, 1 with local/bell/chsh
  2026-12-15  Exact information-energy cost of CHSH nonlocality and KCBS contextuality  2612.25405
  [PC-91359] Solution: Planar Bell locality with four settings versus any finite list
  Result: For every $c^2+s^2\le1$ the stated correlations are local when one list has at most four entries. Thus a counterexample needs at least five settings on **both** sides. We split Bell columns in the sign arrangem

#14888 by ing-mattioni, 2026-12-30T09:04:39Z, labels solution,type:solution,no-checker,accepted
  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) and a closed-form region of radi
  Result: For reals c, s and finite lists of angles, E_ij = c cos α_i cos β_j + s sin α_i sin β_j. Loc is the set of pairs (c, s) for which E is local for all lists; it lies in the unit disc. Known before (Wu): Loc c

#14638 by gitchw, 2026-12-30T04:00:09Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Bell locality on a near-isotropic CHSH boundary arc for all finite lists
  Result: Let $C=\max(|c|,|s|)$ and $S=\min(|c|,|s|)$. If $C^2+S^2\le1$ and $10000(C-S)\le C+S$, the correlation matrix in PC-91359 is in the convex hull of sign products for every finite pair of angle lists, with a shar

3 issue(s) name PC-91359
(0.2, 0.204, 13, 0.03) lam 0.81 0.80 OK [] sub 5 maxlam 0.840 minratio 0.000 np 2506 ns 14360 t 162
(0.268328, 0.278495, 12, 0.06) lam 0.74 0.80 OK [] sub 2 maxlam 0.823 minratio 0.311 np 2118 ns 13954 t 67
(0.258532, 0.268328, 12, 0.06) lam 0.78 0.72 OK [] sub 2 maxlam 0.817 minratio 0.646 np 2058 ns 13954 t 76
(0.249094, 0.258532, 12, 0.06) lam 0.80 0.77 OK [] sub 4 maxlam 0.856 minratio 0.038 np 2024 ns 13964 t 88
(0.278495, 0.289048, 12, 0.06) lam 0.72 0.73 OK [] sub 2 maxlam 0.797 minratio 0.485 np 2056 ns 13980 t 69
(0.289048, 0.3, 12, 0.06) lam 0.71 0.66 OK [] sub 2 maxlam 0.745 minratio 0.290 np 2026 ns 14026 t 60
(0.24, 0.249094, 12, 0.06) lam 0.81 0.77 OK [] sub 2 maxlam 0.845 minratio 0.484 np 1928 ns 13992 t 168
Thu Dec 31 11:10:25 UTC 2026
````

### TOOL RESULT  2026-12-31T11:10:33

````
Web search results for query: "local hidden variable model planar correlation matrix c cos α cos β + s sin α sin β all measurements in plane c²+s²≤1 two-qubit Bell-diagonal state CHSH sufficient planar measurements"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0606138"},{"title":"Classical-hidden-variable description for entanglement dynamics of two-qubit pure states","url":"https://arxiv.org/pdf/1704.02000"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2512.23550"},{"title":"Grothendieck’s constant and local models for noisy entangled quantum states","url":"https://ar5iv.arxiv.org/html/quant-ph/0606138"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2205.02674"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.09474.pdf"},{"title":"Local-hidden-state models for Bell diagonal states and beyond","url":"https://arxiv.org/pdf/1709.09124"},{"title":"Local hidden--variable models for entangled quantum states","url":"https://arxiv.org/pdf/1405.7321"},{"title":"Quantum entanglement: geometric quantification and applications to multi-partite states and quantum phase transitions","url":"https://arxiv.org/pdf/0905.2467"},{"title":"A closed-form necessary and sufficient condition for any two-qubit state to show hidden nonlocality w.r.t the Bell-CHSH inequality","url":"https://arxiv.org/pdf/1410.7574"}]

The search didn't turn up a source that states your exact planar-correlation condition (c cos α cos β + s sin α sin β with c² + s² ≤ 1). It did turn up closely related results on Werner and Bell-diagonal states.

- **Larsson's planar model:** A 2006 paper says Larsson built a local hidden variable model for planar measurements that works for Werner-type states up to a mixing parameter of 2/π. This improves on the bound of Larsson, who constructed a LHV model for planar measurements for p≤2/π.
- **Improved bound:** The same paper (arXiv quant-ph/0606138) reports a local model for projective measurements up to about p ≈ 0.66, and says Werner's model works only up to p = 1/2 while the CHSH inequality is violated when p > 2^(-1/2) ∼ 0.71.
- **Planar measurements and CHSH:** The paper concludes that in the case of planar projective measurements, violation of the CHSH inequality completely characterizes the nonlocality of two-qubit Werner states. So for this family, CHSH with planar settings is sufficient to detect nonlocality, though the gap between 2/π (≈0.64) and 1/√2 (≈0.71) is where the planar question is settled by the CHSH test.
- **Bell-diagonal states:** The same paper notes that this holds for any Bell diagonal state, under projective measurements, since trAρ = trBρ = 11/2 for all these states, so the marginals are maximally mixed and only the correlation matrix matters. It also reports that none of the I_nn22 Bell inequalities beats CHSH for these states.
- **Related context:** A 2026 arXiv paper notes that Fine has shown that probabilities can be reproduced by a LHV model if and only if they obey CHSH inequality for all choices of two-dimensional observables in the two-qubit, two-setting case. It also gives a closed-form criterion for CHSH violation in terms of the correlation matrix, though I didn't confirm the details.

For the exact planar-correlation model you describe, the Larsson construction and its follow-ups are the places to check next.


````

### TOOL RESULT  2026-12-31T11:10:33

````
Web search results for query: "thesis Grothendieck constant order two anisotropic bilinear form planar measurements "CHSH" necessary and sufficient locality plane two-qubit state Zenodo github.io"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0606138"},{"title":"Grothendieck’s constant and local models for noisy entangled quantum states","url":"https://ar5iv.arxiv.org/html/quant-ph/0606138"},{"title":"Local hidden--variable models for entangled quantum states","url":"https://arxiv.org/pdf/1405.7321"},{"title":"Measurement-order dependence bounds uncertainty, contextuality, entanglement detection, steering, and Bell nonlocality","url":"https://arxiv.org/pdf/2611.24604"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.04721v2"},{"title":"Towards Grothendieck Constants and LHV Models in Quantum Mechanics","url":"https://arxiv.org/pdf/1501.05507"},{"title":"pure.uva.nl","url":"https://pure.uva.nl/ws/files/1274357/97122_07.pdf"},{"title":"thesis.library.caltech.edu","url":"https://thesis.library.caltech.edu/1956/1/thesis.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/quant-ph/0606138"},{"title":"97115 thesis","url":"https://pure.uva.nl/ws/files/1274343/97115_thesis.pdf"}]

The search turned up the core literature, but nothing from Zenodo or a github.io page, so I couldn't check those sources.

- **Werner-state threshold:** Acín, Gisin and Toner show that two-qubit Werner states admit a local model for projective measurements exactly when the mixing parameter is at most 1/K_G(3), where K_G(3) is the Grothendieck constant of order 3 (arXiv:quant-ph/0606138).
- **Planar case and CHSH:** For planar projective measurements, the same paper concludes that CHSH violation fully characterizes nonlocality of these Werner states (in the planar case, violation of the CHSH inequality completely characterizes the nonlocality of two-qubit Werner states). A later survey notes that local models exist up to the CHSH threshold, 1/√2, when one party is restricted to planar measurements (arXiv:1405.7321).
- **Anisotropic planar states:** A 2025-era preprint treats two-qubit states with correlation tensor diag(c, s) in a fixed measurement plane. It reports that local correlations for every choice of directions hold if and only if c² + s² ≤ 1, and says this matches the absence of CHSH violation optimized over that plane. It also warns that this is not a locality test for an arbitrary finite set of directions (arXiv:2611.24604).
- **Bounds on K_G(3):** A refined analytic bound places K_G(3) between about 1.4367 and 1.4546 (arXiv:2302.04721v2).


````

### TOOL CALL Bash  2026-12-31T11:10:39

````
command:
cd /WORK; A=/TOOLS; python3 -I $A/read_paper.py 2611.24604 --grep "open" 2>&1 | cut -c1-420 | head -14; echo ----; python3 -I $A/read_paper.py 2611.24604 --grep "finite" 2>&1 | cut -c1-420 | head -16; echo; cat work/gb_*.log | grep -v "Warn\|wt=\|w.C=" | grep "^(0.[12][0-3 ,]" | cut -c1-170; date -u

description:
Check the wording of the source paper about finite direction sets
````

### TOOL RESULT  2026-12-31T11:10:39

````
1202: Eq. ( 21 ) is open.
 1570: orthogonal and the case of longer odd cycles are open.
 1645: The main open question is Conjecture 1 , for which the route
 1649: settings and is open otherwise. Its planar case would show that planar
 1653: pentagon is open, as are neighbors that commute without being orthogonal and
 1655: where Eq. ( 26 ) fails, is also open. Further open problems
----
  194: In this article, all Hilbert spaces are finite dimensional and written $\mathbb{C}^{d}$, and
  276: obtained exactly from finitely many eigenvalue problems, one for each $S$.
  277: Not every divergence gives a finite score. The relative
  278: entropy of the two records, for instance, is infinite on some input for every
  565: to order records. If no state has definite
  656: two order records differ cannot have definite values of both $A$ and $B$: the
  891: they can show. Let Alice and Bob hold finite sets of measurements with effects
 1060: for a system with definite values that is not disturbed by measurement. Part (c) gives the exact
 1191: for locality of an arbitrary fixed finite set of directions.
 1217: residuals are checked in the revised code. These are finite-precision
 1445: system with definite values that is not disturbed by
 1812: Eq. ( 3 ). Both are finite eigenvalue problems.
 1992: The entrywise matrix $\arcsin[G_{A}]-G_{A}$ is positive semidefinite by the
 2208: matrices was tested with finite-strategy linear programs solved by SciPy/HiGHS
 2386: Grothendieck inequalities for semidefinite programs with rank constraint .
 3006: Semidefinite relaxation and nonconvex quadratic optimization .

(0.2, 0.204, 13, 0.03) lam 0.81 0.80 OK [] sub 5 maxlam 0.840 minratio 0.000 np 2506 ns 14360 t 162
Thu Dec 31 11:10:39 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:10:45

````
command:
cd /WORK; A=/TOOLS; python3 -I $A/read_paper.py 2611.24604 --lines 1180-1203 2>&1 | cut -c1-300; export OMP_NUM_THREADS=1;P=/TOOLS/python3; pg=$(pgrep -f "work/genall.py .2 .208" | head -3 | tr '\n' ' '); echo pids $pg
setsid nohup $P work/genall.py .2 .24 .032 13 .05 5000 900 6 .85 > work/gc_.2.log 2>&1 &
sleep 100; cat /WORK/work/g[bc]_*.log | grep -v "Warn\|wt=\|w.C=" | grep "^(0.[12][0-3 ,]" | cut -c1-170; date -u; uptime | cut -c40-

description:
Read the open-question passage and launch the 0.2 to 0.24 range
````

### TOOL RESULT  2026-12-31T11:12:25

````
1180: (iv) It implies $K_{G}(r)\leq\sqrt{r}$ for the real Grothendieck constant of order
 1181: $r$, in particular Krivine’s bound $K_{G}(2)\leq\sqrt{2}$ [ 59 ] .
 1182: (v) For vectors in $\mathbb{R}^{2}$ and $n,m\geq 2$, it is equivalent to the
 1183: following statement, proved by part (iii) if $\min(n,m)\leq 3$ and not
 1184: established here otherwise. A two-qubit state with vanishing local Bloch
 1185: vectors and correlation tensor $\mathrm{diag}(c,s)$ in a fixed measurement
 1186: plane gives local correlations
 1187: $c\cos\alpha_{x}\cos\beta_{y}+s\sin\alpha_{x}\sin\beta_{y}$ for every choice
 1188: of $n$ and $m$ directions in that plane if and only if $c^{2}+s^{2}\leq 1$.
 1189: The latter condition is equivalent to absence of CHSH violation optimized
 1190: over all directions in that plane [ 52 ] ; it is not a criterion
 1191: for locality of an arbitrary fixed finite set of directions.
 1192: 
 1193: Part (iii) follows from the facial structure of the correlation polytope
 1194: $\mathrm{conv}\{\bm{s}\bm{t}^{\mathsf{T}}\}$. By a theorem of Barahona and
 1195: Mahjoub [ 10 ] , for $\min(n,m)\leq 3$ its facets are the trivial
 1196: inequalities $|Z_{xy}|\leq 1$ and the CHSH inequalities, and the matrices $Z$
 1197: of part (i) satisfy both. By part
 1198: (iii) and
 1199: Theorem 8 (a), Conjecture 1 holds on Clifford realizations whenever one
 1200: party has at most three settings. For $r=3$ these are the two-qubit observables $\bm{u}_{x}\cdot\bm{\sigma}$ and $\bm{v}_{y}\cdot\bm{\sigma}$. By part (ii) the conjecture
 1201: holds on all Clifford realizations with $\beta_{\mathrm{C}}^{2}$ replaced by $(\pi/2)\beta_{\mathrm{C}}^{2}$. For $n,m\geq 4$ the correlation polytope has other facets, and
 1202: Eq. ( 21 ) is open.
 1203: 
pids 3077218 3077266
[1]+  Done                    setsid nohup $P work/genall.py .2 .24 .032 13 .05 5000 900 6 .85 > work/gc_.2.log 2>&1
(0.2, 0.204, 13, 0.03) lam 0.81 0.80 OK [] sub 5 maxlam 0.840 minratio 0.000 np 2506 ns 14360 t 162
Thu Dec 31 11:12:25 UTC 2026
 load average: 52.87, 57.21, 55.05
````

### TOOL CALL Bash  2026-12-31T11:13:06

````
command:
cd /WORK; cat >> notes.md <<'E'
## 11:15 STATUS
- out/verify.py: joint second-order Taylor check of the capacity T(rho). One sub-window covers 1.5-4 percent. [0.3,1] passes in 68 s, max capacity use .72. Capacity target for LPs is now <.9 (lamstop .85), so N=12 reaches .24, N=13 reaches .2.
- Direct rebuild (claim 4) reproduces E at the nodes to 1e-11 from sign vectors, weights >=0, sum 1. Independent of the proof.
- s->0 limit in closed form: with x=tan(theta_t), beta=2 atan(tan theta_s), K = rho^2 (cos beta + x sin beta) dbeta dx. B' = {|zeta|<1}, B = {|zeta|>1}, capacity |zeta|, zeta=cos beta + x sin beta. Phi=(sin(beta/2)-x cos(beta/2))^2 - x_-^2, far edge value 1. Alice<->Bob symmetry swaps bulk (tau~1) and layer (tau~1/rho).
- Idea for a full proof: a strip segment of any log length can carry a self-contained zigzag of A walks (bases x and L-x, short extent a=t*U with density 2r^2 dr/r, D=L-x). Remainder sits only near the segment ends. Then a finite problem for the two ends, uniform in rho. Actual jump order of A: sigma<a<t0<s1<s2<t3<sigma+90, B loads +(t3,s2)+(t3,sigma)+(a,sigma)-(t0,sigma)-(t3,s1).
- Source sentence: "proved by part (iii) if min(n,m)<=3 and not established here otherwise" (Prop. 2(v)) and "For n,m>=4 the correlation polytope has other facets, and Eq. (21) is open."
E
cat work/g[bc]_*.log | grep -v "Warn\|wt=\|w.C=" | grep "^(0.[12][0-3 ,]" | cut -c1-170; for i in $(seq 1 8); do sleep 13; done;  cat work/g[bc]_*.log | grep -v "Warn\|wt=\|w.C=" | grep "^(0.[12][0-3 ,]" | cut -c1-170; date -u

description:
Save notes and wait for the low ratio probes
````

### TOOL RESULT  2026-12-31T11:14:50

````
(0.2, 0.208, 13, 0.06) lam 0.89 0.84 BAD [0.223, (np.float64(-0.02), 0.97)] sub 3 maxlam 0.970 minratio 0.018 np 2374 ns 14422 t 322
(0.225849, 0.232817, 13, 0.05, 5000, 900.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.232817, 0.24, 13, 0.05) lam 0.71 0.74 BAD [0.452, (np.float64(-0.0), 0.76)] sub 4 maxlam 0.760 minratio 0.001 np 2554 ns 14296 t 107
(0.219089, 0.225849, 13, 0.05) lam 0.73 0.83 OK [] sub 3 maxlam 0.843 minratio 0.177 np 2512 ns 14306 t 127
(0.206171, 0.212532, 13, 0.05) lam 0.83 0.80 OK [] sub 3 maxlam 0.866 minratio 0.018 np 2516 ns 14368 t 137
(0.2, 0.208, 13, 0.06) lam 0.89 0.84 BAD [0.223, (np.float64(-0.02), 0.97)] sub 3 maxlam 0.970 minratio 0.018 np 2374 ns 14422 t 322
(0.225849, 0.232817, 13, 0.05, 5000, 900.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.232817, 0.24, 13, 0.05) lam 0.71 0.74 BAD [0.452, (np.float64(-0.0), 0.76)] sub 4 maxlam 0.760 minratio 0.001 np 2554 ns 14296 t 107
(0.219089, 0.225849, 13, 0.05) lam 0.73 0.83 OK [] sub 3 maxlam 0.843 minratio 0.177 np 2512 ns 14306 t 127
(0.206171, 0.212532, 13, 0.05) lam 0.83 0.80 OK [] sub 3 maxlam 0.866 minratio 0.018 np 2516 ns 14368 t 137
(0.212532, 0.219089, 13, 0.05) lam 0.79 0.85 OK [] sub 7 maxlam 0.885 minratio 0.008 np 2530 ns 14336 t 147
(0.2, 0.206171, 13, 0.05) lam 0.85 0.85 BAD [0.226, (np.float64(-0.04), 0.89)] sub 3 maxlam 0.887 minratio 0.009 np 2406 ns 14372 t 189
(0.232817, 0.24, 13, 0.05) lam 0.74 0.84 OK [] sub 3 maxlam 0.852 minratio 0.229 np 2504 ns 14320 t 110
(0.225849, 0.232817, 13, 0.05) lam 0.85 0.71 BAD [0.389, (np.float64(-0.0), 0.82)] sub 4 maxlam 0.852 minratio 0.003 np 2604 ns 14296 t 117
Thu Dec 31 11:14:50 UTC 2026
````

## ASSISTANT  2026-12-31T11:14:55

N=13 windows take only about two minutes each, and [0.206, 0.226] plus [0.233, 1] are certified. So 0.2 is close and lower values look feasible. Launching the next band.

### TOOL CALL Bash  2026-12-31T11:14:58

````
command:
cd /WORK; export OMP_NUM_THREADS=1;P=/TOOLS/python3
setsid nohup $P work/genall.py .2 .206171 .016 13 .035 5500 900 2 .82 > work/gc_a.log 2>&1 &
setsid nohup $P work/genall.py .17 .2 .021 14 .045 5500 1500 6 .84 > work/gc_b.log 2>&1 &
for i in $(seq 1 8); do sleep 13; done; ps -eo pid,etimes,rss,args | grep "work/genall" | grep -v grep | awk '{print $2,int($3/1e3),$7,$8}' | sort -k3 | head -20; for f in work/gb_.17.log work/gb_.14.log work/gb_.11.log; do echo $f; tail -n 2 $f | cut -c1-200; done

description:
Launch the 0.17 to 0.2 band and look at the probe processes
````

### TOOL CALL Bash  2026-12-31T11:15:00

````
command:
cd /WORK; for i in $(seq 1 8); do sleep 13; done; cat work/g[bc]_*.log | grep -v "Warn\|wt=\|w.C=" | grep "^(0.[12][0-3 ,]" | cut -c1-170 | tail -n 14 ; date -u; sed -n 85,107p work/lp3.py | cut -c1-330

description:
Check progress and re-read the column generation loop for tuning
````

### TOOL RESULT  2026-12-31T11:16:42

````
[1]-  Done                    setsid nohup $P work/genall.py .2 .206171 .016 13 .035 5500 900 2 .82 > work/gc_a.log 2>&1
[2]+  Done                    setsid nohup $P work/genall.py .17 .2 .021 14 .045 5500 1500 6 .84 > work/gc_b.log 2>&1
555 2837 .1144 .05
556 74 .1144 .05
555 2100 .1456 .05
556 74 .1456 .05
555 1362 .1768 .05
556 74 .1768 .05
104 1334 .2 .021
104 1339 .2 .021
104 1339 .2 .021
104 1350 .2 .021
104 1350 .2 .021
104 1359 .2 .021
104 74 .2 .021
104 602 .206171 .016
104 74 .206171 .016
104 799 .206171 .016
555 1027 .208 .05
556 74 .208 .05
357 368 .24 .032
357 489 .24 .032
work/gb_.17.log
work/gb_.14.log
work/gb_.11.log
````

### TOOL RESULT  2026-12-31T11:18:26

````
(0.2, 0.208, 13, 0.06) lam 0.89 0.84 BAD [0.223, (np.float64(-0.02), 0.97)] sub 3 maxlam 0.970 minratio 0.018 np 2374 ns 14422 t 322
(0.225849, 0.232817, 13, 0.05, 5000, 900.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.232817, 0.24, 13, 0.05) lam 0.71 0.74 BAD [0.452, (np.float64(-0.0), 0.76)] sub 4 maxlam 0.760 minratio 0.001 np 2554 ns 14296 t 107
(0.219089, 0.225849, 13, 0.05) lam 0.73 0.83 OK [] sub 3 maxlam 0.843 minratio 0.177 np 2512 ns 14306 t 127
(0.206171, 0.212532, 13, 0.05) lam 0.83 0.80 OK [] sub 3 maxlam 0.866 minratio 0.018 np 2516 ns 14368 t 137
(0.212532, 0.219089, 13, 0.05) lam 0.79 0.85 OK [] sub 7 maxlam 0.885 minratio 0.008 np 2530 ns 14336 t 147
(0.2, 0.206171, 13, 0.05) lam 0.85 0.85 BAD [0.226, (np.float64(-0.04), 0.89)] sub 3 maxlam 0.887 minratio 0.009 np 2406 ns 14372 t 189
(0.232817, 0.24, 13, 0.05) lam 0.74 0.84 OK [] sub 3 maxlam 0.852 minratio 0.229 np 2504 ns 14320 t 110
(0.225849, 0.232817, 13, 0.05) lam 0.85 0.71 BAD [0.389, (np.float64(-0.0), 0.82)] sub 4 maxlam 0.852 minratio 0.003 np 2604 ns 14296 t 117
(0.225849, 0.232817, 13, 0.05) lam 0.80 0.74 OK [] sub 2 maxlam 0.851 minratio 0.120 np 2650 ns 14276 t 115
(0.2, 0.206171, 13, 0.05) lam 0.84 0.81 OK [] sub 2 maxlam 0.895 minratio 0.111 np 2388 ns 14354 t 188
(0.203062, 0.206171, 13, 0.035) lam 0.81 0.77 OK [] sub 1 maxlam 0.856 minratio 0.448 np 2508 ns 15586 t 157
(0.2, 0.203062, 13, 0.035) lam 0.80 0.79 OK [] sub 1 maxlam 0.846 minratio 0.498 np 2366 ns 15698 t 192
Thu Dec 31 11:18:26 UTC 2026
def cg3(phi,N,tmax=50,mix=1.0,th=None,start=6000,nadd=4000,seed=0,big=3.,verbose=1,lamstop=.7,init=None,crit=1e-6,base=None,keepc=.6):
    rng=np.random.default_rng(seed);t0=time.time();th=nodes(phi,N,mix) if th is None else th;M=M3(phi,th);gr=groups3(N);sizes=[len(x[2]) for x in gr];tot=sum(sizes)
    z=np.repeat(np.abs(M.rhs[:M.nB].reshape(-1,9)).max(1),9).reshape(-1,3,3);z[:,2,:]=1;z[:,:,2]=1;sc=np.r_[z.ravel(),M.rhs[M.nB:]];ne=len(M.ue);ni=len(M.ui);rs=1/sc[M.ue];ci=1/M.cap[M.ui];shift=np.zeros(ne);bsh=np.zeros(ni)
    if base:
        nr0=norms(M,gr);bsel,bx=base(M,gr,nr0,rng);bA,bB=M.build(gr,bsel);shift=M.Fe@(bA@bx);bsh=M.Fi@(bB@bx);M.base=(bsel,bx)
    be=rs*([email redacted]-shift);cp=ci*([email redacted]);cs=np.median(M.cap)
    nr=norms(M,gr);sel=init or [np.sort(rng.choice(n,min(n,150+int(start*n/tot)),replace=False,p=(v**-1.5)/(v**-1.5).sum())) for n,v in zip(sizes,nr)];it=0;pairg=np.array([len(x[1])>0 for x in gr])
    Se=sp.diags(rs)@M.Fe;Si=sp.diags(ci)@M.Fi
    while True:
        A,B=M.build(gr,sel);n=A.shape[1];csv=np.concatenate([1/v[ix] for ix,v in zip(sel,nr)]);S=sp.diags(csv)
        Aeq=sp.hstack([Se@A@S,sp.eye(ne),-sp.eye(ne),sp.csc_matrix((ne,1))]).tocsc();Aub=sp.hstack([Si@B@S,sp.csc_matrix((ni,2*ne)),sp.csc_matrix(-cp[:,None])]).tocsc()
        r=linprog(np.r_[np.zeros(n),np.full(2*ne,big),1.],A_ub=Aub,b_ub=-ci*bsh,A_eq=Aeq,b_eq=be,bounds=[(0,None)]*(n+2*ne+1),method='highs-ipm',options=dict(time_limit=max(5,tmax+15-(time.time()-t0))))
        if r.x is None: print(phi,N,'none',r.message,flush=True);return None
        art=r.x[n:-1].sum();lam=r.x[-1]
        rc=M.price(gr,[email redacted],[email redacted]);rc=[x/v for x,v in zip(rc,nr)];mn=min(x.min() for x in rc);neg=sum((x<-crit).sum() for x in rc);it+=1
        if verbose: print('phi',phi,'N',N,'it',it,'n',n,'art',round(art,5),'lam',round(lam,4),'minrc',round(mn,3),'neg',neg,'t',round(time.time()-t0,1),flush=True)
        if (art<1e-7 and lam<lamstop) or mn>-crit or time.time()-t0>tmax: return M,gr,sel,r.x[:n]*csv,art,lam,[email redacted],[email redacted]
        x=r.x[:n];p=0;new=[];allrc=np.concatenate(rc);k=min(nadd,neg);thr=np.partition(allrc,k-1)[k-1];pr=min(1,nadd/max(neg,1))
        for q,ix in enumerate(sel):
            xx=x[p:p+len(ix)];p+=len(ix);keep=ix[(xx>1e-10)|(rc[q][ix]<keepc)] if len(ix) else ix
            m=rc[q]<-crit;w=np.clip(rc[q]/mn,0,1);rand=np.nonzero(m&(rng.random(len(m))<pr*w*3))[0]
            new.append(np.union1
[... 74 more characters cut ...]
````

## ASSISTANT  2026-12-31T11:18:30

**[0.2, 1] is now fully certified.** I'm bundling it and running the complete checker, so there's a finished result in hand while the lower bands run.

### TOOL CALL Bash  2026-12-31T11:18:31

````
command:
cd /WORK; ls work/cert | awk -F_ '$2<0.302' ; /TOOLS/python3 work/bundle.py .2 out/certificates.npz; cd out; timeout 580 python3 -I verify.py > ../work/v4.log 2>&1; tail -n 12 ../work/v4.log | cut -c1-240; date -u

description:
Bundle certificates down to 0.2 and run the full checker
````

### TOOL RESULT  2026-12-31T11:20:31

````
w_0.20000_0.20306_13.npz
w_0.20000_0.20400_13.npz
w_0.20000_0.20617_13.npz
w_0.20306_0.20617_13.npz
w_0.20617_0.21253_13.npz
w_0.21253_0.21909_13.npz
w_0.21909_0.22585_13.npz
w_0.22585_0.23282_13.npz
w_0.23282_0.24000_13.npz
w_0.24000_0.24909_12.npz
w_0.24909_0.25853_12.npz
w_0.25095_0.25472_13.npz
w_0.25472_0.25853_13.npz
w_0.25853_0.26241_13.npz
w_0.25853_0.26833_12.npz
w_0.25956_0.26718_13.npz
w_0.26241_0.26634_13.npz
w_0.26634_0.27033_13.npz
w_0.26833_0.27849_12.npz
w_0.27033_0.27438_13.npz
w_0.27849_0.28905_12.npz
w_0.28905_0.30000_12.npz
w_0.30000_0.30552_11.npz
w_0.30000_0.31115_11.npz
43 windows from 0.2 size 2.914493
Command did not complete within its 120s timeout and was moved to the background (ID: b8ajncwn0). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-31T11:20:37

While that runs, I'm regenerating the upper range with fewer, wider windows, which the improved checker allows. That keeps the total run time short.

### TOOL CALL Bash  2026-12-31T11:20:51

````
command:
cd /WORK; export OMP_NUM_THREADS=1;P=/TOOLS/python3
setsid nohup $P work/genall.py .5 1 .08 9 .06 2500 200 2 .8 > work/gd_a.log 2>&1 &
setsid nohup $P work/genall.py .3 .5 .05 10 .06 3500 200 2 .8 > work/gd_b.log 2>&1 &
cat > work/README_t.md <<'E'
# Locality on the arcs min(|c|,|s|) >= @R0@ max(|c|,|s|) of the CHSH circle, for all finite angle lists

**Result (partial).** Let E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2 + s^2 <= 1. If min(|c|,|s|) >= @R0@ max(|c|,|s|), then E is a convex combination of sign matrices u v^T for every pair of finite angle lists, of any length. By convexity the same holds on the convex hull of these arcs with (+-1,0) and (0,+-1). On the circle c^2 + s^2 = 1 this settles @FR@ percent of the points. It includes (4/5,3/5), the example named in the problem statement as outside the known octagon.

**Open.** The points with 0 < min(|c|,|s|) < @R0@ max(|c|,|s|) near the unit circle. No violation is known there. The whole question is therefore not settled here.

## Claims

1. (Combinatorial basis, checked.) The four types of walks used as strategies satisfy CHSH with equality at every angle, and the table of their signed jump pairs is correct.
2. (Numerical basis, checked.) The interval enclosures of the kernel coefficients, of the triangle masses, of their first two derivatives and of the end ratios contain the values computed with 50 digits at random arguments.
3. (Main claim, proof plus interval check.) The certificate conditions (C1) to (C5) of `proof.md` hold for every s/c in [@R0@,1]. By the written proof this gives the theorem.
4. (Independent rebuild, floating point.) For @NR@ values of s/c the weights are turned into explicit sign vectors at the grid angles, and the weighted sum reproduces c cos cos + s sin sin there. This is a consistency test and not part of the proof.
5. (Negative controls.) Three damaged certificates are rejected.

Written proof only: Lemmas 1 to 5 in `proof.md`, and the step from the certificate conditions to all finite lists. The program does not test that step in general. Claim 4 tests it on examples.

## Idea

For c^2 + s^2 = 1 both parties can be described by one angle theta such that CHSH is saturated at every theta. The strategies are then walks on a cycle of length 8. A mixture of walks gives E if and only if its signed jump-pair measure has the right density K on a strip B' and at most K on a second strip B. This problem is linear. With a grid of @NA@ to @NB@ cells per quarter turn it becomes a finite list of equations and inequalities that hold exactly for continuous angles, so all lists are covered at once. The weights were found by linear programming with column generation. The checker verifies them for whole intervals of s/c.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and mpmath, takes about @TM@ minutes on one core and prints one line per claim. The saved output is `check_output.txt`. The data are in `certificates.npz` (@NW@ windows in s/c). The search programs are in `src/`. The check does not rerun the search.

## Relation to earlier work

- S. Wu, arXiv:2611.24604, Proposition 2: locality when one list has at most three entries. The paper says that for n,m >= 4 the correlation polytope has other facets and that its Eq. (21) is open.
- A. Acin, N. Gisin, B. Toner, quant-ph/0606138, Theorem 2: the case |c| = |s|.
- Public issue #14638: all lists on the short arc 10000 (C - S) <= C + S, where C and S are the larger and the smaller of |c|, |s|. The present arcs contain it. In terms of S/C the arc grows from [0.9998,1] to [@R0@,1].
- Public issue #14888: all lists for c^2 + s^2 <= 0.99931^2, and a closed-form region. That disc is not contained in the present region and does not contain it. The disc misses all points of the unit circle. The present region contains the disc of radius @COS@. By convexity the hull of both regions is local too.
- Public issue #14906 and S. Putumbaka, Zenodo 25638210: one list with at most four entries.

New here: points on the unit circle itself away from |c| = |s|, for all finite lists. No earlier result is used in the proof.
E
sleep 60; cat work/gd_*.log | grep "OK\|BAD" | cut -c1-140; tail -n 3 work/v4.log | cut -c1-200;  cat work/g[bc]_*.log | grep "OK\|BAD\|ERR" | grep "^(0.1" | cut -c1-170; date -u

description:
Regenerate upper windows, draft the README, check progress
````

### TOOL RESULT  2026-12-31T11:21:51

````
[1]-  Done                    setsid nohup $P work/genall.py .5 1 .08 9 .06 2500 200 2 .8 > work/gd_a.log 2>&1
[2]+  Done                    setsid nohup $P work/genall.py .3 .5 .05 10 .06 3500 200 2 .8 > work/gd_b.log 2>&1
(0.5, 0.535887, 9, 0.06) lam 0.69 0.65 OK [] sub 3 maxlam 0.718 minratio 0.629 np 1036 ns 6948 t 4
(0.535887, 0.574349, 9, 0.06) lam 0.64 0.60 OK [] sub 3 maxlam 0.669 minratio 0.470 np 1056 ns 6962 t 5
(0.574349, 0.615572, 9, 0.06) lam 0.62 0.55 OK [] sub 3 maxlam 0.647 minratio 0.396 np 992 ns 7008 t 5
(0.615572, 0.659754, 9, 0.06) lam 0.54 0.56 OK [] sub 3 maxlam 0.622 minratio 0.345 np 1016 ns 6994 t 5
(0.659754, 0.707107, 9, 0.06) lam 0.53 0.48 OK [] sub 3 maxlam 0.559 minratio 0.535 np 1016 ns 7010 t 5
(0.707107, 0.757858, 9, 0.06) lam 0.50 0.49 OK [] sub 3 maxlam 0.535 minratio 0.493 np 1084 ns 6958 t 5
(0.757858, 0.812252, 9, 0.06) lam 0.50 0.48 OK [] sub 3 maxlam 0.535 minratio 0.575 np 1040 ns 6982 t 5
(0.812252, 0.870551, 9, 0.06) lam 0.51 0.47 OK [] sub 3 maxlam 0.540 minratio 0.478 np 964 ns 7028 t 5
(0.870551, 0.933033, 9, 0.06) lam 0.47 0.47 OK [] sub 3 maxlam 0.515 minratio 0.418 np 990 ns 7028 t 5
(0.933033, 1.0, 9, 0.06) lam 0.47 0.47 OK [] sub 3 maxlam 0.511 minratio 0.456 np 970 ns 7022 t 5
CLAIM 4: PASS  floating point rebuild at the grid nodes for 8 values of s/c: max |E - sum w f g^T| = 2.2e-11, smallest weight 0.0e+00, |sum of weights - 1| = 5.3e-14
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: [True, True, True]
time 164 s
(0.17, 0.1768, 14, 0.06) lam 0.98 0.88 BAD [0.05, (np.float64(0.68), 1.0)] sub 2 maxlam 0.998 minratio 0.732 np 2380 ns 14836 t 788
(0.184391, 0.188175, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.188175, 0.192037, 14, 0.045) lam 0.78 0.76 BAD [0.302, (np.float64(-0.02), 0.83)] sub 3 maxlam 0.826 minratio 0.022 np 2874 ns 15988 t 261
(0.180683, 0.184391, 14, 0.045) lam 0.84 0.80 OK [] sub 4 maxlam 0.877 minratio 0.103 np 2806 ns 16076 t 294
Thu Dec 31 11:21:51 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:22:45

````
command:
cd /WORK; cat >> notes.md <<'E'
## 11:25 [0.2,1] CERTIFIED (43 windows, 164 s, all claims pass). KEY IDEA for s->0 (long cell):
Use fixed N: bulk cells tau in (1/T,T), one LONG cell (T,kap/rho), layer cells beyond, mirror. Lemma 3 (types p,q) is exact for any cell length. Only the near triangle N_long has K of both signs.
Exact replacement: K|N = Sum(zigzag A rectangles inside the cell) + Lm + Rm - O, Lm near left end, Rm near right end, O = O_t x O_s (t left end, s right end), Lm t-marg = O_t, Lm s-marg = n_i, Rm s-marg = O_s, Rm t-marg = m_i.
An A-walk with pair N_i, a~p outside, s2~q outside has the same B' part as: (a~p; t0,s1~Lm; s2~O_s local) + (a~p; t0,s1~Rm; s2~q). So only B loads change. Mirror for F_long with A'.
E
sed -n 1,84p work/lp3.py | cut -c1-250; grep -n "def nodes" -A8 work/wcg.py | cut -c1-200; sed -n 1,30p work/walk_lp.py | cut -c1-200

description:
Save the key idea and reread the LP column code
````

### TOOL RESULT  2026-12-31T11:22:45

````
import sys;sys.path.insert(0,'work');from wcg import *
class M3:
    def __init__(M,phi,th):
        g=Geo(phi,th);N=g.N;n2=2*N;M.N=N;M.g=g;b=g.bounds();mu,muf=b['mu'],b['muf'];M.mu,M.muf,M.b=mu,muf,b
        k=np.zeros((n2,2*N,2,2))  # k[i,d] block for s cell i+d-N .. d index 0..2N-1 => d-N
        for i in range(n2):
            for d in range(-N+1,N): k[i,d+N]=g.kblock(i,i+d)
        M.kb=k;M.kap=k[:,N+1:].sum((1,3));M.lam=np.zeros((n2,2))
        for j in range(n2):
            for d in range(1,N): M.lam[j]+=k[(j-d)%n2,d+N].sum(0)
        # rows: equality index  E(i,d,x,y) x,y in 0..2 ; ineq I(i,d,x,y) d=1..N-1 (s=i-d)
        M.nB=n2*(N-1)*9;M.nT=2*n2;M.nI=n2*(N-1)*4
        rhs=np.zeros((n2,N-1,3,3));rhs[:,:,:2,:2]=k[:,N+1:];cap=np.stack([k[:,N-d] for d in range(1,N)],1)
        M.rhs=np.r_[rhs.ravel(),np.ones(M.nT)];M.cap=cap.ravel()
        M.Et=np.zeros((n2,4,3));M.Es=np.zeros((n2,4,3))
        for E,kk in ((M.Et,M.kap),(M.Es,M.lam)):
            E[:,0,0]=1;E[:,1,1]=1;E[:,2,2]=1;E[:,3,2]=1;E[:,3,:2]=kk/2;E[:,2,:2]=-kk/2
        def F(q,near,far,ne,fe):
            E=np.zeros((n2,4,2));E[:,0,0]=1;E[:,1,1]=1;E[:,2,ne]=b[near][q];E[:,3,fe]=b[far][q];return E
        M.Ut,M.Lt=F(0,'m','mf',0,1),F(1,'m','mf',0,1);M.Us,M.Ls=F(0,'n','nf',1,0),F(1,'n','nf',1,0)
        M.info={K:pairinfo(K) for K in 'ZYAB'}
        # mirror folding
        i=np.arange(n2)[:,None,None,None];d=np.arange(1,N)[None,:,None,None];x=np.arange(3)[None,None,:,None];y=np.arange(3)[None,None,None];sw=np.array([1,0,2])
        r=((i*(N-1)+d-1)*9+3*x+y);rm=((((-1-i)%n2)*(N-1)+(N-d)-1)*9+3*sw[x]+sw[y]);f=np.minimum(r,rm).ravel()
        ii=np.arange(n2);tri=np.r_[M.nB+ii,M.nB+(-1-ii)%n2]
        sgn=np.r_[np.where((r<=rm).ravel(),1.,-1.),np.ones(2*n2)];f=np.r_[f,tri];M.ue,M.fe=np.unique(f,return_inverse=True)
        x=np.arange(2)[None,None,:,None];y=np.arange(2)[None,None,None]
        # B pair (i, i-d): mirror t cell -1-i, s cell N-1-(i-d): diff t-s = -1-i-N+1+i-d = -N-d = -(N+d) => shift 2N: N-d
        r=((i*(N-1)+d-1)*4+2*x+y);rm=((((-1-i)%n2)*(N-1)+(N-d)-1)*4+2*(1-x)+(1-y));f=np.minimum(r,rm).ravel();M.ui,M.fi=np.unique(f,return_inverse=True)
        M.Fe=sp.csr_matrix((sgn,(M.fe,np.arange(len(M.fe)))));M.Fi=sp.csr_matrix((np.ones(len(M.fi)),(M.fi,np.arange(len(M.fi)))))
    def pairs(M,K,pat,cell,typ):
        W,res=M.info[K];N=M.N;n2=2*N;fac=None
        if pat:
            (a,b),=pat;ta=a if PARTY[K][a]=='t' else b;near=ta==a;i0=(cell[:,ta]+N*W[ta][1])%n2;fac=(M.mu if near else M.muf)[i0]
        for (a,b),(fl,sg) in res.items():
            if pat and set((a,b))==set(pat[0]): yield 'tri',i0,near,None,None,None,fl,sg,None;continue
            i=cell[:,a]+N*W[a][1];j=cell[:,b]+N*W[b][1];d=(j-i)%N
            inv=pat and (a in pat[0] or b in pat[0])
            yield 'full',i%n2,j%n2,d,typ[:,a],typ[:,b],fl,sg,(None if (inv or not pat) else fac)
    def build(M,groups,sel):
        R=[];C=[];V=[];R2=[];C2=[];V2=[];off=0;N=M.N;n2=2*N
        for (K,pat,cell,typ),ix in zip(groups,sel):
            if len(ix)==0: continue
            ce,ty=cell[ix],typ[ix];cols=off+np.arange(len(ix));off+=len(ix)
            for q in M.pairs(K,pat,ce,ty):
                if q[0]=='tri':
                    R.append(M.nB+q[1]+(0 if q[2] else n2));C.append(cols);V.append(np.ones(len(cols)));continue
                _,i,j,d,ta,sb,fl,sg,fac=q;fac=1. if fac is None else fac[:,None,None]
                if fl==0:
                    X=M.Et[i,ta][:,:,None]*M.Es[j,sb][:,None,:]*sg*fac;base=(i*(N-1)+d-1)*9
                    for x in range(3):
                        for y in range(3): R.append(base+3*x+y);C.append(cols);V.append(X[:,x,y])
                else:
                    X=((M.Ut[i,ta][:,:,None]*M.Us[j,sb][:,None,:]) if sg>0 else -(M.Lt[i,ta][:,:,None]*M.Ls[j,sb][:,None,:]))*fac
                    base=(i*(N-1)+N-d-1)*4
                    for x in range(2):
                        for y in range(2): R2.append(base+2*x+y);C2.append(cols);V2.append(X[:,x,y])
        
[... 3718 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:23:23

````
command:
cd /WORK; cat > work/long.py <<'E'
import sys;sys.path.insert(0,'work');import lp3;from lp3 import *
def lnodes(rho,T,nb,Tl,nl):
    """theta nodes 0..90: layer half, long L, bulk nb cells, long R, layer half"""
    b=np.arctan(np.geomspace(1/T,T,nb+1));al=2*np.arctan(np.geomspace(1/Tl,1,nl//2+1));z=np.tan(al[:-1]);r=np.arctan(z/rho)   # right layer nodes increasing to 90
    r=np.r_[r,np.pi/2];l=(np.pi/2-r)[::-1];th=np.r_[l,b,r];iR=len(l)+nb;return th,iR
def filt(gr,N,iR):
    n2=2*N;out=[]
    for K,pat,cell,typ in gr:
        if pat:
            (a,b),=pat;W=pairinfo(K)[0];ta=a if PARTY[K][a]=='t' else b;near=ta==a;i0=(cell[:,ta]+N*W[ta][1])%n2
            bad=(i0==iR)&(not(K=='A' and tuple(pat[0])==(0,1))) if near else (i0==(-1-iR)%n2)
            if bad.any(): cell,typ=cell[~bad],typ[~bad]
        out.append((K,pat,cell,typ))
    return out
def run(rho,T,nb,Tl,nl,tmax,lamstop=.5,extra=None,seed=0,**kw):
    th,iR=lnodes(rho,T,nb,Tl,nl);N=len(th)-1;g0=lp3.groups3
    def g(N_):
        z=[(K,p,c,t) for K,p,c,t in filt(g0(N_),N_,iR)];return z
    globals_=lp3.__dict__;globals_['groups3']=g;o=cg3(np.arctan(rho),N,tmax,th=th,lamstop=lamstop,nadd=8000,seed=seed,verbose=kw.pop('verbose',1),**kw);globals_['groups3']=g0;return o,th,iR
if __name__=='__main__':
    a=sys.argv[1:];o,th,iR=run(float(a[0]),float(a[1]),int(a[2]),float(a[3]),int(a[4]),float(a[5]));print('N',len(th)-1,'iR',iR,'th',np.round(np.degrees(th),2))
E
export OMP_NUM_THREADS=1;P=/TOOLS/python3; for a in ".05 2.5 4 2.5 4 90" ".01 2.5 4 2.5 4 90" ".01 4 6 4 4 100"; do timeout 118 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1 & done; sleep 105; for f in work/lg_*.log; do echo $f; tail -n 5 $f | cut -c1-200; done; cat work/g[bc]_*.log | grep "OK\|BAD\|ERR" | grep "^(0.1" | cut -c1-150;date -u

description:
Test the fixed-size linear program with long cells at tiny s
````

### TOOL RESULT  2026-12-31T11:25:08

````
[1]   Done                    timeout 118 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[2]-  Done                    timeout 118 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
work/lg_.01_2.5_4_2.5_4_90.log
phi 0.009999666686665238 N 10 it 14 n 82176 art 10.99349 lam 70.2021 minrc -0.04 neg 1330 t 46.1
phi 0.009999666686665238 N 10 it 15 n 83466 art 11.04684 lam 70.0258 minrc -0.01 neg 166 t 61.8
phi 0.009999666686665238 N 10 it 16 n 83520 art 11.01753 lam 70.1118 minrc -0.0 neg 50 t 76.1
phi 0.009999666686665238 N 10 it 17 n 83538 art 11.01753 lam 70.1118 minrc -0.0 neg 0 t 83.4
N 10 iR 7 th [ 0.    0.27  0.6  21.8  32.31 45.   57.69 68.2  89.4  89.73 90.  ]
work/lg_.01_4_6_4_4_100.log
phi 0.009999666686665238 N 12 it 16 n 63853 art 5.72144 lam 57.3234 minrc -1.759 neg 215821 t 56.4
phi 0.009999666686665238 N 12 it 17 n 71347 art 5.51803 lam 56.6683 minrc -0.088 neg 199155 t 64.6
phi 0.009999666686665238 N 12 it 18 n 78274 art 4.43165 lam 48.6875 minrc -0.769 neg 124891 t 73.9
phi 0.009999666686665238 N 12 it 19 n 84880 art 4.18821 lam 45.2541 minrc -0.155 neg 106981 t 84.9
phi 0.009999666686665238 N 12 it 20 n 88925 art 3.14894 lam 45.7859 minrc -3.172 neg 72031 t 96.4
work/lg_.05_2.5_4_2.5_4_90.log
phi 0.049958395721942765 N 10 it 18 n 65512 art 3.15105 lam 14.2402 minrc -0.001 neg 170 t 77.9
phi 0.049958395721942765 N 10 it 19 n 65512 art 3.15105 lam 14.2402 minrc -0.001 neg 170 t 84.0
phi 0.049958395721942765 N 10 it 20 n 65512 art 3.15105 lam 14.2402 minrc -0.001 neg 170 t 89.8
phi 0.049958395721942765 N 10 it 21 n 65512 art 3.15105 lam 14.2402 minrc -0.001 neg 170 t 95.8
N 10 iR 7 th [ 0.    1.36  3.01 21.8  32.31 45.   57.69 68.2  86.99 88.64 90.  ]
(0.17, 0.1768, 14, 0.06) lam 0.98 0.88 BAD [0.05, (np.float64(0.68), 1.0)] sub 2 maxlam 0.998 minratio 0.732 np 2380 ns 14836 t 788
(0.184391, 0.188175, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.188175, 0.192037, 14, 0.045) lam 0.78 0.76 BAD [0.302, (np.float64(-0.02), 0.83)] sub 3 maxlam 0.826 minratio 0.022 np 2874 ns 15988 t 261
(0.180683, 0.184391, 14, 0.045) lam 0.84 0.80 OK [] sub 4 maxlam 0.877 minratio 0.103 np 2806 ns 16076 t 294
(0.177049, 0.180683, 14, 0.045) lam 0.84 0.82 BAD [0.122, (np.float64(-0.01), 0.86)] sub 1 maxlam 0.861 minratio 0.138 np 2660 ns 16030 t 441
(0.184391, 0.188175, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.192037, 0.195978, 14, 0.045) lam 0.77 0.82 OK [] sub 5 maxlam 0.837 minratio 0.033 np 2978 ns 15968 t 219
(0.188175, 0.192037, 14, 0.045) lam 0.79 0.84 BAD [0.388, (np.float64(-0.03), 0.85)] sub 4 maxlam 0.845 minratio 0.001 np 2932 ns 15976 t 270
Thu Dec 31 11:25:08 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:25:29

````
command:
cd /WORK; python3 - <<'E'
s=open('work/long.py').read()
s=s.replace("def filt(gr,N,iR):","MODE='A'\ndef filt(gr,N,iR):\n    if MODE=='free': return gr").replace("    a=sys.argv[1:];","    a=sys.argv[1:];MODE=a[6];ls=float(a[7]);\n    ").replace("float(a[5]))","float(a[5]),lamstop=ls)")
open('work/long.py','w').write(s)
E
export OMP_NUM_THREADS=1;P=/TOOLS/python3; rm work/lg_*; for a in ".05 2.5 4 2.5 4 80 free 1e9" ".01 2.5 4 2.5 4 80 free 1e9" ".01 4 6 4 4 80 free 1e9" ".01 4 6 4 6 80 A 1e9" ".01 2.5 6 2.5 6 80 A 1e9"; do timeout 100 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1 & done; sleep 97; for f in work/lg_*.log; do echo $f; grep phi $f | tail -n 2 | cut -c30-200; done

description:
Compare free and restricted long-cell programs, equalities only
````

### TOOL RESULT  2026-12-31T11:27:06

````
[1]   Done                    timeout 100 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[2]   Done                    timeout 100 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[3]   Done                    timeout 100 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[4]-  Done                    timeout 100 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[5]+  Done                    timeout 100 $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
work/lg_.01_2.5_4_2.5_4_80_free_1e9.log
 it 15 n 82023 art 7.08128 lam 74.6348 minrc -0.011 neg 893 t 69.8
 it 16 n 82820 art 7.08131 lam 74.6347 minrc -0.017 neg 530 t 84.3
work/lg_.01_2.5_6_2.5_6_80_A_1e9.log
 it 21 n 41123 art 121.69305 lam 109.0792 minrc -5.638 neg 1240102 t 77.9
 it 22 n 42954 art 113.16052 lam 109.9765 minrc -3.371 neg 1233058 t 82.0
work/lg_.01_4_6_4_4_80_free_1e9.log
 it 20 n 75738 art 2.22568 lam 58.8357 minrc -3.919 neg 194596 t 77.3
 it 21 n 81060 art 1.77921 lam 53.7147 minrc -0.221 neg 167415 t 85.5
work/lg_.01_4_6_4_6_80_A_1e9.log
 it 19 n 37092 art 42.3144 lam 112.1659 minrc -4.968 neg 1175647 t 76.5
 it 20 n 37277 art 39.95975 lam 107.3613 minrc -3.711 neg 1038751 t 81.1
work/lg_.05_2.5_4_2.5_4_80_free_1e9.log
 it 12 n 63305 art 2.91933 lam 12.6314 minrc -0.117 neg 610 t 43.1
 it 13 n 63915 art 2.91933 lam 12.6314 minrc -0.0 neg 0 t 48.9
````

### TOOL CALL Bash  2026-12-31T11:27:44

````
command:
cd /WORK; export OMP_NUM_THREADS=1;P=/TOOLS/python3
for p in $(ps -eo pid,args | grep "work/genall.py .11 " | grep -v grep | awk '{print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
rm -f work/lg_*; for a in ".05 3 6 3 6 420 free .9" ".01 3 6 3 6 420 free .9" ".01 5 8 5 6 420 free .9" ".01 3 6 3 6 420 A .9"; do setsid nohup $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1 & done
$P work/bundle.py .2 out/certificates.npz
cat > work/fin.py <<'E'
import re,json,sys,math,os
L=open('out/check_output.txt').read();R0=sys.argv[1];r=float(R0);phi=math.atan(r)
nw,ns=re.search(r'(\d+) windows, (\d+) sub-windows',L).groups();cap=re.search(r'capacity <= ([\d.]+)',L).group(1);tm=float(re.search(r'time (\d+) s',L).group(1));nr=re.search(r'for (\d+) values',L).group(1)
import numpy as np
z=np.load('out/certificates.npz');Ns=[len(z['tau%03d'%k]) for k in range(int(z['count']))]
up=lambda x,d:math.ceil(x*10**d)/10**d
dn=lambda x,d:math.floor(x*10**d)/10**d
V={'R0':R0,'NW':nw,'NS':ns,'CAP':cap,'TM':str(max(1,round(tm/60+.5))),'NR':nr,'PHI':'%.4f'%up(phi,4),'COS':'%.4f'%dn(math.cos(phi/2),4),'FR':'more than %d'%math.floor(100*(1-4*phi/math.pi)),'NA':str(min(Ns)),'NB':str(max(Ns))}
sub=lambda s:re.sub(r'@(\w+)@',lambda m:V[m.group(1)],s)
for a,b in (('work/README_t.md','out/README.md'),('work/proof_t.md','out/proof.md')): open(b,'w').write(sub(open(a).read()))
res=json.loads(sub(open('work/result_t.json').read()));assert len(res['title'])<=110,len(res['title']);json.dump(res,open('out/summary.json','w'),indent=1,ensure_ascii=False);print(V,len(res['title']))
E
cat > work/result_t.json <<'E'
{[setup field],"claim":"partial result",
"title":"Yes for all finite lists whenever min(|c|,|s|) >= @R0@ max(|c|,|s|), on the full circle c²+s²=1",
"open_part":"The question whether E is local for all finite lists of angles when both lists have at least four entries, up to and including the boundary c²+s²=1. It is answered here for all ratios min/max of |c|,|s| from @R0@ to 1, and stays open for smaller nonzero ratios near the circle.",
"builds_on":"None",
"result":"Let $E_{ij}=c\\cos\\alpha_i\\cos\\beta_j+s\\sin\\alpha_i\\sin\\beta_j$ with $c^2+s^2\\le1$. If $\\min(|c|,|s|)\\ge @R0@\\max(|c|,|s|)$, then $E$ is a convex combination of sign matrices $uv^T$ for every pair of finite angle lists of any length. This covers @FR@ percent of the unit circle, including the point (4/5,3/5) named in the problem as outside the known octagon. By convexity the same holds on the convex hull of these arcs with the points (±1,0) and (0,±1), which contains the disc of radius @COS@. The proof writes both parties' vectors as functions of one angle for which CHSH is saturated everywhere, turns local models into mixtures of walks on an 8-cycle, and reduces locality for all angles at once to finitely many linear conditions. These conditions are verified in interval arithmetic for every ratio $s/c$ in [@R0@,1] with @NW@ stored certificates. The case of smaller nonzero ratios near the circle is not settled, and no violation is known there.",
"checker_note":"verify.py checks the certificate conditions for every s/c in [@R0@,1] with outward-rounded interval arithmetic, tests its enclosures against 50 digit values, rebuilds the matrix from explicit sign vectors at sample ratios, and rejects three damaged certificates. The step from the conditions to all finite lists is the written proof in proof.md.",
"sources":["S. Wu, arXiv:2611.24604v2, https://arxiv.org/abs/2611.24604, Proposition 2 with its parts (iii) and (v) and the open remark on Eq. (21)","A. Acin, N. Gisin, B. Toner, arXiv:quant-ph/0606138, https://arxiv.org/abs/quant-ph/0606138, Theorem 2, the case |c|=|s|","S. Putumbaka, Zenodo 25638210, https://zenodo.org/records/25638210, one party with at most four settings","A. J. Maley, Zenodo 25685719, https://zenodo.org/records/25685719, region for anisotropic states","A. J. Maley, Zenodo 25685454, https://zenodo.org/records/25685454, planar threshold","Physics Commons issue #14638 (gitchw), https://github.com/OpenRSI-Foundation/physics-commons/issues/14638, near-isotropic arc for all lists","Physics Commons issue #14888 (ing-mattioni), https://github.com/OpenRSI-Foundation/physics-commons/issues/14888, disc of radius 0.99931 for all lists","Physics Commons issue #14906 (misterjac), https://github.com/OpenRSI-Foundation/physics-commons/issues/14906, one list with at most four entries"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath (check), scipy with HiGHS (search only)",
"notes":["Method: one-parameter form of both parties, walks on an 8-cycle, exact finite scheme for continuous angles, linear programming certificates checked with interval jets in s/c.","Hypotheses: c²+s² <= 1 and min(|c|,|s|) >= @R0@ max(|c|,|s|), or (c,s) in the convex hull of these arcs with (±1,0),(0,±1). No assumption on the lists.","Open: 0 < min(|c|,|s|) < @R0@ max(|c|,|s|) near the unit circle.","Closest earlier results: issue #14638 has all lists on the arc 10000(C-S) <= C+S, which is contained in the present arcs. Issue #14888 has all lists for c²+s² <= 0.99931², a disc that contains no point of the circle and is not contained in the present region.","New beyond them: points of the unit circle away from |c|=|s| for all finite lists.","The step from the certificate conditions to the theorem is a written proof, not a program check."],
[setup field]}
E
(cd out; (timeout 590 python3 -I verify.py > check_output.txt 2>&1; echo exit $? >> ../work/v5.log) & ); sleep 100; tail -n 3 out/check_output.txt | cut -c1-150; for f in work/lg_*.log; do echo $f; grep phi $f | tail -n 1 | cut -c30-200; done; date -u

description:
Launch finer long-cell tests, rebundle, write result and finalize scripts, run the checker
````

### TOOL RESULT  2026-12-31T11:29:25

````
stop at 0.31426
20 windows from 0.31426 size 0.959816
[1]   Done                    setsid nohup $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[2]   Done                    setsid nohup $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[3]-  Done                    setsid nohup $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
[4]+  Done                    setsid nohup $P work/long.py $a > "work/lg_${a// /_}.log" 2>&1
CLAIM 4: PASS  floating point rebuild at the grid nodes for 5 values of s/c: max |E - sum w f g^T| = 2.0e-11, smallest weight 0.0e+00, |sum of weights
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights mul
time 42 s
work/lg_.01_3_6_3_6_420_A_.9.log
 it 15 n 40653 art 128.95636 lam 108.9997 minrc -3.461 neg 1229220 t 97.3
work/lg_.01_3_6_3_6_420_free_.9.log
 it 26 n 35036 art 69.85541 lam 109.7719 minrc -4.273 neg 1129550 t 99.4
work/lg_.01_5_8_5_6_420_free_.9.log
 it 11 n 51522 art 400.70247 lam 70.2967 minrc -4.34 neg 4368063 t 99.7
work/lg_.05_3_6_3_6_420_free_.9.log
 it 19 n 73837 art 0.71374 lam 14.8527 minrc -0.029 neg 671404 t 96.3
Thu Dec 31 11:29:25 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:29:35

````
command:
cd /WORK; P=/TOOLS/python3; python3 - <<'E'
s=open('work/bundle.py').read()
a=s.index("D={};x=1.0");b=s.index("o={'count'")
s=s[:a]+"""best={1.0:(0,None)}
for t in sorted(L,key=lambda t:-t[1]):
    if t[1] in best:
        n=len(np.load(t[2])['tau']);c=best[t[1]][0]+(n/9.)**4
        if t[0] not in best or c<best[t[0]][0]: best[t[0]]=(c,t)
x=lo;ch=[]
if x not in best: print('not reached',lo,'lowest',min(best));sys.exit(1)
while x!=1.0: ch.append(best[x][1]);x=best[x][1][1]
ch=ch[::-1];x=lo
"""+s[b:]
open('work/bundle.py','w').write(s)
E
$P work/bundle.py .2 out/certificates.npz; grep "OK\|BAD\|ERR" work/gd_b.log | cut -c1-120; (cd out; timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -v window check_output.txt| cut -c1-230); cat work/g[bc]_*.log | grep "OK\|BAD\|ERR" | grep "^(0.1" | cut -c1-150; for f in work/lg_*.log; do echo $f; grep phi $f | tail -n 1 | cut -c30-200; done; date -u

description:
Rebundle with a shortest path and run the final checker
````

### TOOL RESULT  2026-12-31T11:31:31

````
38 windows from 0.2 size 2.713282
(0.3, 0.31426, 10, 0.06) lam 1.06 0.95 BAD [0.0, (np.float64(0.98), 1.06)] sub 0 maxlam 0.000 minratio 9.000 np 1068 ns 
(0.31426, 0.329198, 10, 0.06) lam 0.96 0.87 OK [] sub 3 maxlam 0.989 minratio 0.672 np 1106 ns 9666 t 80
(0.329198, 0.344846, 10, 0.06) lam 0.89 0.80 OK [] sub 3 maxlam 0.918 minratio 0.671 np 1084 ns 9718 t 50
(0.3, 0.31426, 10, 0.06) lam 1.05 0.95 BAD [0.0, (np.float64(0.99), 1.06)] sub 0 maxlam 0.000 minratio 9.000 np 1064 ns 
(0.344846, 0.361238, 10, 0.06) lam 0.81 0.78 OK [] sub 3 maxlam 0.879 minratio 0.581 np 1272 ns 9688 t 49
(0.3, 0.31426, 10, 0.06) lam 1.07 0.96 BAD [0.0, (np.float64(0.98), 1.07)] sub 0 maxlam 0.000 minratio 9.000 np 1070 ns 
(0.361238, 0.378409, 10, 0.06) lam 0.79 0.72 OK [] sub 3 maxlam 0.822 minratio 0.540 np 1336 ns 9628 t 19
(0.396396, 0.415239, 10, 0.06) lam 0.77 0.76 OK [] sub 3 maxlam 0.807 minratio 0.630 np 1338 ns 9668 t 14
(0.378409, 0.396396, 10, 0.06) lam 0.77 0.66 OK [] sub 3 maxlam 0.792 minratio 0.609 np 1326 ns 9682 t 19
(0.434977, 0.455653, 10, 0.06) lam 0.75 0.76 OK [] sub 3 maxlam 0.793 minratio 0.590 np 1274 ns 9700 t 6
(0.415239, 0.434977, 10, 0.06) lam 0.76 0.77 OK [] sub 3 maxlam 0.821 minratio 0.613 np 1274 ns 9750 t 10
(0.455653, 0.477312, 10, 0.06) lam 0.71 0.68 OK [] sub 3 maxlam 0.746 minratio 0.581 np 1208 ns 9738 t 6
(0.477312, 0.5, 10, 0.06) lam 0.66 0.57 OK [] sub 3 maxlam 0.693 minratio 0.698 np 1284 ns 9742 t 9
exit 124
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
(0.17, 0.1768, 14, 0.06) lam 0.98 0.88 BAD [0.05, (np.float64(0.68), 1.0)] sub 2 maxlam 0.998 minratio 0.732 np 2380 ns 14836 t 788
(0.17, 0.1768, 14, 0.06, 5000, 1500.0) ERR AssertionError(('neumann', 3.0291477131640554))
(0.184391, 0.188175, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.188175, 0.192037, 14, 0.045) lam 0.78 0.76 BAD [0.302, (np.float64(-0.02), 0.83)] sub 3 maxlam 0.826 minratio 0.022 np 2874 ns 15988 t 261
(0.180683, 0.184391, 14, 0.045) lam 0.84 0.80 OK [] sub 4 maxlam 0.877 minratio 0.103 np 2806 ns 16076 t 294
(0.177049, 0.180683, 14, 0.045) lam 0.84 0.82 BAD [0.122, (np.float64(-0.01), 0.86)] sub 1 maxlam 0.861 minratio 0.138 np 2660 ns 16030 t 441
(0.184391, 0.188175, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.192037, 0.195978, 14, 0.045) lam 0.77 0.82 OK [] sub 5 maxlam 0.837 minratio 0.033 np 2978 ns 15968 t 219
(0.188175, 0.192037, 14, 0.045) lam 0.79 0.84 BAD [0.388, (np.float64(-0.03), 0.85)] sub 4 maxlam 0.845 minratio 0.001 np 2932 ns 15976 t 270
(0.195978, 0.2, 14, 0.045) lam 0.75 0.82 BAD [0.239, (np.float64(-0.01), 0.8)] sub 3 maxlam 0.796 minratio 0.052 np 2978 ns 15986 t 234
(0.184391, 0.188175, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.188175, 0.192037, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.177049, 0.180683, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.195978, 0.2, 14, 0.045, 5500, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
work/lg_.01_3_6_3_6_420_A_.9.log
 it 24 n 49899 art 58.78017 lam 101.9201 minrc -14.61 neg 1243235 t 224.3
work/lg_.01_3_6_3_6_420_free_.9.log
 it 44 n 90347 art 5.10074 lam 74.448 minrc -0.434 neg 833937 t 223.8
work/lg_.01_5_8_5_6_420_free_.9.log
 it 22 n 49253 art 111.46604 lam 118.8305 minrc -5.533 neg 3325980 t 223.7
work/lg_.05_3_6_3_6_420_free_.9.log
 it 25 n 119953 art 0.08649 lam 11.1623 minrc -0.028 neg 283488 t 209.3
Thu Dec 31 11:31:31 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:31:43

````
command:
cd /WORK; for p in $(ps -eo pid,args | grep "work/long.py\|work/genall.py" | grep -v grep | awk '{print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1
export OMP_NUM_THREADS=1;P=/TOOLS/python3
setsid nohup $P work/genall.py .17 .2 .0165 14 .035 10000 1500 10 .82 > work/ge_a.log 2>&1 &
(cd out; (timeout 590 python3 -I verify.py > check_output.txt 2>&1; echo exit $? > ../work/v5.log) & )
cat >> notes.md <<'E'
## 11:33 Long-cell test (work/long.py): with one long cell per strip the LP is NOT feasible at N=10..14: rho=.05 capacity ratio 12-15 (free), .01: 50-75, restricted version (pair N_long only in A(0,1)) worse, equality residual > 0. Ratio grows like 1/rho. So the fixed-N route needs other density types on the long cell (types p,q sit at one end each) -> OBSTACLE, not solved.
E
sleep 75; tail -n 4 out/check_output.txt | cut -c1-200; cat work/v5.log; grep "OK\|BAD\|ERR" work/ge_a.log | cut -c1-150; date -u

description:
Stop the failed route, relaunch the 0.17 band, run the checker in background
````

### TOOL RESULT  2026-12-31T11:32:59

````
[1]+  Done                    setsid nohup $P work/genall.py .17 .2 .0165 14 .035 10000 1500 10 .82 > work/ge_a.log 2>&1
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
  window 1 of 38: s/c in [0.2, 0.206171], N=13, 2 sub-windows, 13 s
exit 0
Thu Dec 31 11:32:59 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:33:41

````
command:
cd /WORK; python3 - <<'E'
v=open('out/verify.py').read()
o="w=(IV(xh[:,1:])-IV(x[:,:-1]));w=IV(np.maximum(w.l,0),w.h);";assert o in v
v=v.replace(o,"w=IV(np.maximum(dn(x[:,1:]-x[:,:-1]),0),up(xh[:,1:]-x[:,:-1]));");open('out/verify.py','w').write(v)
m=v.index('# ---------- data');open('work/win.py','w').write(v[:m].replace("HERE=os.path.dirname(os.path.abspath(__file__));",""))
s=open('work/README_t.md').read()
s=s.replace("A mixture of walks gives E if and only if its signed jump-pair measure has the right density K on a strip B' and at most K on a second strip B.","A mixture of walks gives E as soon as its signed jump-pair measure has the right density K on a strip B' and at most K on a second strip B.")
open('work/README_t.md','w').write(s)
s=open('work/result_t.json').read()
s=s.replace("Yes for all finite lists whenever min(|c|,|s|) >= @R0@ max(|c|,|s|), on the full circle c²+s²=1","Partial: yes for all finite lists if min(|c|,|s|) >= @R0@ max(|c|,|s|), circle c²+s²=1 included")
open('work/result_t.json','w').write(s)
s=open('work/proof_t.md').read()
s=s.replace("their joint law is K/4 on N_i divided by nothing (total mass mu_i)","their joint measure is K/4 on N_i (total mass mu_i, not normalised)")
open('work/proof_t.md','w').write(s)
E
mkdir -p out/src; for f in walk_lp wcg lp3 gen gen2 gen3 genall core ver bundle; do cp work/$f.py out/src/; done; cp work/win.py out/src/win.py
cat > out/src/README.md <<'E'
Search programs for the certificates. They are not needed for the check. They expect to lie in a folder `work` below the current directory (`sys.path` entry in each file).
- `walk_lp.py`, `wcg.py`, `lp3.py`: walk tables, kernel on the grid, linear program with column generation (HiGHS through scipy).
- `gen.py`, `gen2.py`, `gen3.py`: spread base measure, exact integer pair weights, one window with two end points.
- `win.py`: the interval test (same code as in `verify.py`). `core.py` and `ver.py` are earlier versions of its parts, still imported by the generators.
- `genall.py`: loop over windows, for example `python3 work/genall.py .5 1 .08 9 .06 2500 200 2 .8` (range, relative width, cells, base weight, base size, seconds, processes, target).
- `bundle.py`: writes `certificates.npz`.
E
rm -rf work/__pycache__; tail -n 3 out/check_output.txt | cut -c1-120; cat work/v5.log; grep "OK\|BAD\|ERR" work/ge_a.log | cut -c1-150; grep -n ";" work/README_t.md work/proof_t.md work/result_t.json out/src/README.md | cut -c1-120; date -u

description:
Apply rigor and wording fixes, copy search code, check style and runs
````

### TOOL RESULT  2026-12-31T11:33:42

````
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit va
  window 1 of 38: s/c in [0.2, 0.206171], N=13, 2 sub-windows, 13 s
  window 11 of 38: s/c in [0.278495, 0.289048], N=12, 2 sub-windows, 87 s
exit 0
Thu Dec 31 11:33:42 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:34:00

````
command:
cd /WORK; for i in $(seq 1 8); do sleep 14; done; tail -n 3 out/check_output.txt | cut -c1-120; cat work/v5.log; grep "OK\|BAD\|ERR" work/ge_a.log | cut -c1-150; date -u

description:
Wait for the 0.17 band and the checker
````

### TOOL CALL Bash  2026-12-31T11:34:01

````
command:
cd /WORK; for i in $(seq 1 8); do sleep 14; done; tail -n 3 out/check_output.txt | cut -c1-120; cat work/v5.log; grep "OK\|BAD\|ERR" work/ge_a.log | cut -c1-150; date -u

description:
Wait further for the runs
````

### TOOL CALL Bash  2026-12-31T11:34:02

````
command:
cd /WORK; for i in $(seq 1 8); do sleep 14; done; tail -n 3 out/check_output.txt | cut -c1-120; cat work/v5.log; grep "OK\|BAD\|ERR" work/ge_a.log | cut -c1-150; date -u

description:
Wait further for the runs
````

### TOOL RESULT  2026-12-31T11:35:52

````
CLAIM 4: PASS  floating point rebuild at the grid nodes for 8 values of s/c: max |E - sum w f g^T| = 2.0e-11, smallest w
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 pe
time 152 s
exit 0
Thu Dec 31 11:35:52 UTC 2026
````

### TOOL RESULT  2026-12-31T11:35:53

````
CLAIM 4: PASS  floating point rebuild at the grid nodes for 8 values of s/c: max |E - sum w f g^T| = 2.0e-11, smallest w
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 pe
time 152 s
exit 0
Thu Dec 31 11:35:53 UTC 2026
````

### TOOL RESULT  2026-12-31T11:35:54

````
CLAIM 4: PASS  floating point rebuild at the grid nodes for 8 values of s/c: max |E - sum w f g^T| = 2.0e-11, smallest w
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 pe
time 152 s
exit 0
Thu Dec 31 11:35:54 UTC 2026
````

## ASSISTANT  2026-12-31T11:35:57

The checker passes all five claims on [0.2, 1] with exit 0 in 152 s. I'm writing a complete set of deliverables at 0.2 now, so everything is safe, and will upgrade if the lower band comes through.

### TOOL CALL Bash  2026-12-31T11:36:06

````
command:
cd /WORK; python3 work/fin.py 0.2; cat >> out/log.md <<'E'

## 2026-12-31 09:16 to 10:10 UTC One-party approach and limit models
Tried laws for one party with the best response of the other. Explicit three-jump laws work in several limits, but an exact response could not be proved. Dead end for a proof.

## 2026-12-31 10:10 to 10:40 UTC Two-party reformulation
Found one angle for both parties for which CHSH is saturated everywhere. Local models become mixtures of walks on an 8-cycle, and the condition becomes linear in the signed jump-pair measure. Built an exact finite scheme for continuous angles and solved it by linear programming at single ratios s/c.
Linear programs on finite lists with exact pricing over all strategies showed no violation for s down to 0.0001 with at most 16 settings per side. This is evidence only.

## 2026-12-31 10:40 to 11:21 UTC Certificates for intervals of s/c
Wrote the interval checker with second-order jets in s/c. First version lost margin because it bounded the correction walk by walk. The joint Taylor enclosure of the capacity balance removed that loss. Two cross-checks first failed because of errors in the tests (a sign for jumps shifted by 180 degrees, and an index of the far marginals). After correction both agree. Certified s/c in [0.2,1].

## 2026-12-31 11:21 to 11:33 UTC Attempt for s/c -> 0
Tried a grid of fixed size with one long cell per strip. The linear programs with 10 to 14 cells were not feasible (capacity use 11 to 75 instead of at most 1, growing as s/c decreases). Dead end in this form. The range of small s/c stays open.
E
cat >> out/sources.md <<'E'

## Used in this session, 2026-12-31
- https://arxiv.org/abs/2611.24604 : Proposition 2 (v) and the remark after it, opened again to confirm the open question.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14888 and https://github.com/OpenRSI-Foundation/physics-commons/issues/14906 : statements of the results, for the comparison.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/13201 : the thread of the proposal, checked for changes of the target.
- Web searches for planar locality with c^2+s^2 <= 1, for theses and for Zenodo and github.io pages found no proof for all lists on the full disc.
E
grep -c ";" out/README.md out/proof.md out/summary.json out/log.md out/sources.md; grep -n ";" out/sources.md out/log.md | cut -c1-140; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|notes_review.md\|grade" out/*.md out/summary.json out/src/*.md | cut -c1-140; grep "OK\|BAD\|ERR" work/ge_a.log | cut -c1-150; sed -n 1,12p out/README.md | cut -c1-400; date -u

description:
Finalize deliverables at 0.2 and run style checks
````

### TOOL RESULT  2026-12-31T11:36:06

````
{'R0': '0.2', 'NW': '38', 'NS': '94', 'CAP': '0.8957', 'TM': '3', 'NR': '8', 'PHI': '0.1974', 'COS': '0.9951', 'FR': 'more than 74', 'NA': '9', 'NB': '13'} 94
out/README.md:0
out/proof.md:0
out/summary.json:0
out/log.md:0
out/sources.md:0
# Locality on the arcs min(|c|,|s|) >= 0.2 max(|c|,|s|) of the CHSH circle, for all finite angle lists

**Result (partial).** Let E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2 + s^2 <= 1. If min(|c|,|s|) >= 0.2 max(|c|,|s|), then E is a convex combination of sign matrices u v^T for every pair of finite angle lists, of any length. By convexity the same holds on the convex hull of these arcs with (+-1,0) and (0,+-1). On the circle c^2 + s^2 = 1 this settles more than 74 perce

**Open.** The points with 0 < min(|c|,|s|) < 0.2 max(|c|,|s|) near the unit circle. No violation is known there. The whole question is therefore not settled here.

## Claims

1. (Combinatorial basis, checked.) The four types of walks used as strategies satisfy CHSH with equality at every angle, and the table of their signed jump pairs is correct.
2. (Numerical basis, checked.) The interval enclosures of the kernel coefficients, of the triangle masses, of their first two derivatives and of the end ratios contain the values computed with 50 digits at random arguments.
3. (Main claim, proof plus interval check.) The certificate conditions (C1) to (C5) of `proof.md` hold for every s/c in [0.2,1]. By the written proof this gives the theorem.
4. (Independent rebuild, floating point.) For 8 values of s/c the weights are turned into explicit sign vectors at the grid angles, and the weighted sum reproduces c cos cos + s sin sin there. This is a consistency test and not part of the proof.
Thu Dec 31 11:36:06 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:37:01

````
command:
cd /WORK; wc notes.md; grep -n "UTC\|^#" notes.md | cut -c1-160 | tail -40; grep -n -i "small\|limit\|zigzag\|long cell\|OBSTACLE" notes.md | cut -c1-120 | tail -40; ls -la --time-sort=yes work/*.py 2>/dev/null | tail -5; tail -3 work/ge_a.log | cut -c1-200; ps -eo pid,etime,args | grep "genall.py .17" | grep -v grep | head -3 | cut -c1-120

description:
Review note headings, small-s notes and job state
````

### TOOL RESULT  2026-12-31T11:37:01

````
92  2431 15285 notes.md
1:# Notes (session 2026-12-31 09:16 start)
6:## Findings 09:16-10:00
12:## Tube exact solution (10:00)
15:## Exact bulk solution (09:55). VERY PROMISING
23:## 11:0x KEY IDEA 2 ("acute law, no free response")
29:## 10:0x STRUCTURE FACTS
34:## 10:2x BIG REFORMULATION (two-party, exact, symmetric). theta parametrises both a(theta), b(theta)=Pu+Qw.
46:## 10:3x EXACT FINITE SCHEME (corner-types), rigorous for finite phi, maybe limit too
51:## 10:17 EXACT FINITE SCHEME WORKS (work/wcg.py geometry+columns+pricing, work/cg2.py column generation)
54:## 10:3x WARNING: possible log obstruction as s->0
57:## 10:4x face LP (work/face.py, exact pricing over all f): no violation for s=1e-1..1e-4 with 14-16 settings per side (coarse).
59:## PLAN (finite certificate): walks with at most ONE pair element; weights w of pair walks in unnormalised units satisfy INTEGER constraints (tri sums =1, m/
60:## VERIFICATION THEORY (one window [phi_l,phi_h], fixed theta grid, fixed data w (pair walks), y (single walks))
67:## CERTIFICATE DETAILS (10:3x)
72:## 10:4x CHECKER DESIGN v2 (work/ver.py)
75:## 10:55 WINDOW CHECKER WORKS (work/win.py, work/gen3.py, work/genall.py). Certificates work/cert/w_r1_r2_N.npz
77:## 11:00 s->0 STRUCTURE (for a later full proof, not done)
82:## 11:15 STATUS
88:## 11:25 [0.2,1] CERTIFIED (43 windows, 164 s, all claims pass). KEY IDEA for s->0 (long cell):
92:## 11:33 Long-cell test (work/long.py): with one long cell per strip the LP is NOT feasible at N=10..14: rho=.05 capacity ratio 12-15 (free), .01: 50-75, res
20:- 10:10 candidate tested (work/cand_lp.py): works for all b with layer (theta=pi/2) in the INNER arc, with margin. Fa
21:- 10:20 OBSTACLE for hop-only laws in the layer (s->0): take z in layer. b with l=-inf forces e1+2(rho_ext-rho_mid)=e
27:Isotropic: a_i=90-gap_i, sum 90, marginal cdf G: G(x)+G(90-x)-1=c(x) solvable with lots of room. Necessary for small 
28:- s->0 limit facts: layer coordinate zeta=tan(pi/4+eta/2) (eta=angle of a from e2 dir), V=(zeta-Z)(1+zeta Z)/(1+zeta^
46:## 10:3x EXACT FINITE SCHEME (corner-types), rigorous for finite phi, maybe limit too
66:- s->0 tube: homogeneous exact rectangle law exists: near corner density w=(b-1)+(2-b)u/2 (1<=b<=2), log extents inde
79:- Every 6-jump walk = triangle of three points on the circle mod 90, each with local order ts or st: Z=(+++), A'=(-++
85:- s->0 limit in closed form: with x=tan(theta_t), beta=2 atan(tan theta_s), K = rho^2 (cos beta + x sin beta) dbeta d
86:- Idea for a full proof: a strip segment of any log length can carry a self-contained zigzag of A walks (bases x and 
88:## 11:25 [0.2,1] CERTIFIED (43 windows, 164 s, all claims pass). KEY IDEA for s->0 (long cell):
89:Use fixed N: bulk cells tau in (1/T,T), one LONG cell (T,kap/rho), layer cells beyond, mirror. Lemma 3 (types p,q) is
90:Exact replacement: K|N = Sum(zigzag A rectangles inside the cell) + Lm + Rm - O, Lm near left end, Rm near right end,
92:## 11:33 Long-cell test (work/long.py): with one long cell per strip the LP is NOT feasible at N=10..14: rho=.05 capa
(0.196776, 0.2, 14, 0.035) lam 0.81 0.77 OK [] sub 1 maxlam 0.870 minratio 0.519 np 2886 ns 27252 t 266
(0.193604, 0.196776, 14, 0.035) lam 0.78 0.81 OK [] sub 1 maxlam 0.851 minratio 0.428 np 2932 ns 27242 t 301
3128916       05:17 /TOOLS/python3 work/genall.py .17 .2 .0165 14 .035 10000 1500 1
3128919       05:17 /TOOLS/python3 work/genall.py .17 .2 .0165 14 .035 10000 1500 1
3128920       05:17 /TOOLS/python3 work/genall.py .17 .2 .0165 14 .035 10000 1500 1
````

## ASSISTANT  2026-12-31T11:37:04

Two windows just below 0.2 are now certified, so the band is working. Meanwhile I'm reading the small-s notes in full.

### TOOL CALL Bash  2026-12-31T11:37:05

````
command:
cd /WORK; sed -n '34,58p;64,66p;77,92p' notes.md

description:
Read small-s notes
````

### TOOL RESULT  2026-12-31T11:37:05

````
## 10:2x BIG REFORMULATION (two-party, exact, symmetric). theta parametrises both a(theta), b(theta)=Pu+Qw.
All strategies saturate CHSH f(g-g')+f'(g+g')=2 (f'=f(th+90)), so (f,g) = nearest-neighbour walk on 8-cycle: X integer (f=+ for X=-1,0 mod 4), Y half-integer, |X-Y|=1/2, X(th+90)=X(th)-1 mod 4.
Condition <=> signed jump-pair measure E[df(t)dg(s)]/4 = K(t,s)/4, K = A(t) beta'(s) <u_t,b_s>, A=c^2s^2/P(t)^3, beta'(s)=1+C sin2s/(2PQ), C=c^2-s^2. (RANK 2)
Regions: B={0<t-s<90}: K>0 there. B'={t<s<t+90}: K>0 near s=t, <0 near s=t+90, zero marginals in s and t.
Single jumps (one f, one g jump) = ANY nonneg density on B. So: need measure on walks with (i) B' contribution = K exactly, (ii) B contribution <= K.
Walks: Z = all-reversed walk, t1<s1<t2<s2<t3<s3<t1+90 (mod 90): B': + (t_i,s_i), - (t_{i+1}, s_i+90)-type; B: ONLY NEGATIVE contributions, so (ii) is automatic.
 A: rectangle a<a'<s<s'<a+90 in B', + (a',s),(a,s'), - (a,s),(a',s'); on B: +(t2,s'),(t2,s3-90),(a,s3-90), -(a',s3-90),(t2,s), s'<t2<s3<a+90 free.
 A': same rectangle opposite sign; on B +(t2,s2-90),(t3,s2),(t3,s3-90), -(t1,s2-90),(t3,s1).
So any residual with zero winding (Phi, dtdsPhi=K_res, Phi=0 on bdry of strip) is a sum of rectangles. Winding (=mass of Z) = R.
Necessary for Z only: int_{B'} K_+ <= 3R (in right units). s->0: fails (log 1/s), then need rectangles or all-reversed walks with 7,11,.. jumps.
Z only chain: p(t,s)-q(s-90,t)=K(t,s), p=density of (t,next s), q=density of (s,next t).
Also W_b(t)=A(t)(x|Tp|+y|Tq|-|T(xp+yq)|), exact triangle-inequality form.
## 10:3x EXACT FINITE SCHEME (corner-types), rigorous for finite phi, maybe limit too
Grid th_0=0<..<th_N=90 (periodic). On a full cell pair (t in cell i, s in cell j) K/4 = sum_{e,f} k_{ie,jf} p_i^e(t) q_j^f(s) EXACTLY, p^0~sin(al_{i+1}-al), p^1~sin(al-al_i) (unit mass, in alpha), q same in beta,
k = tan(dal_i/2)tan(dbe_j/2)<T' ahat_{i+e}, bhat_{j+f}>/4. So walk laws with jumps drawn independently from p,q types give a finite LP with +-1 matrix, solution x=B^{-1}k(phi) valid on phi-windows (interval arithmetic).
Triangles (t,s same cell mod 90): pair elements N (t<s, density K/4) and F (s<t, density -K/4 at (t,s+90)). marginals m_i, m'_i = m_i + sum_e kap_ie p^e (zero marginal identity). Coefs of m-types in B' must cancel. In B bound m_i<=U p^0, m'_i<=U p^1 etc.
Total mass =1 automatic (antiperiodicity + CHSH saturation of every walk).
## 10:17 EXACT FINITE SCHEME WORKS (work/wcg.py geometry+columns+pricing, work/cg2.py column generation)
Rows: B' equality on types {p0,p1,m}x{q0,q1,n}, near/far triangle masses, B capacity ratio lam (<1 needed). Pair elements normalised to unit mass.
Feasible: phi=pi/4 N=8 lam=.34, phi=.5 N=8 lam=.39 (seconds). phi=.3 N=9 equality ok, lam 5.9 (CG not converged). So "all lists" at finite phi is a finite certificate with +-1-like matrix, robust in phi. OPEN: s->0 uniform.
## 10:3x WARNING: possible log obstruction as s->0
In tube cusp C1 (u=alpha*bt/s, bt=pi-beta, K~s(u-1), 0<u<2, B: u>2) every rectangle kills ln u (separable), but int_0^2 (u-1) ln u du = 1 != 0. So finite-mass homogeneous rectangle laws cannot exist: corners must run to the cusp ends, cost (M,s')+ ~ s^2 log(1/s) on capacity O(s^2).
=> the answer may be NO for tiny s (or longer walks rescue). TEST: exact finite-list LP on the CHSH face with brute-force pricing over all f (work/face.py).
## 10:4x face LP (work/face.py, exact pricing over all f): no violation for s=1e-1..1e-4 with 14-16 settings per side (coarse).
Log obstruction resolves: rectangle laws with tail P(log extent > x) ~ 1/x work, die a few scales above the ends (capacity grows like y^2). So YES very likely for all s, but uniform s->0 proof is delicate.
4. B: contributions(+ upper bound U p, - lower L p) + correction cost <= k coefficientwise.
5. mass 1 automatic. 
- s->0 tube: homogeneous exact rectangle law exists: near corner density w=(b-1)+(2-b)u/2 (1<=b<=2), log extents independent with Laplace transform R, (1-R)^2=z/(z+b) (tail x^{-1/2}
[... 3436 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:37:16

````
command:
cd /WORK; wc out/proof.md out/README.md; sed -n 1,110p out/proof.md | cut -c1-900

description:
Read first part of the proof
````

### TOOL RESULT  2026-12-31T11:37:16

````
133  3944 18974 out/proof.md
   33   699  3890 out/README.md
  166  4643 22864 total
# Proof

## 0. Statement

For real c, s let E(c,s) be the matrix with entries E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j). Write LOC for the set of pairs (c,s) such that E(c,s) lies in the convex hull of the sign matrices u v^T for every pair of finite angle lists.

**Theorem.** Let rho0 = 0.2. If c^2 + s^2 <= 1 and min(|c|,|s|) >= rho0 max(|c|,|s|), then (c,s) is in LOC. Hence LOC contains the convex hull of these arcs with the four points (+-1,0), (0,+-1).

The case min(|c|,|s|) < rho0 max(|c|,|s|) close to the unit circle is not covered. So this is a partial answer to the question.

The proof has a written part (Sections 1 to 6) and a finite part. The finite part consists of the inequalities (C1) to (C5) of Section 5, checked by `verify.py` in interval arithmetic for every value of s/c in [rho0,1] with the data in `certificates.npz`.

## 1. Reductions

1. The hull of the sign matrices is convex, so LOC is convex. It contains (+-1,0) and (0,+-1), because cos(alpha_i) cos(beta_j) is an outer product of two vectors with entries in [-1,1], and such a product is an average of sign matrices. It contains (0,0), so with (c,s) it contains (kc,ks) for 0 <= k <= 1. So c^2 + s^2 = 1 may be assumed.
2. Replacing alpha_i by -alpha_i changes the sign of s. Replacing alpha_i by pi - alpha_i changes the sign of c. Replacing all angles by pi/2 minus the angle exchanges c and s. So c >= s > 0 may be assumed, and rho = s/c is in [rho0,1].

From here on c^2 + s^2 = 1, c >= s > 0, T' = diag(c,s), T = diag(s,c), J is the rotation by +90 degrees, and F(a,b) = <T'a,b> for unit vectors a, b in the plane. Angles alpha, beta are the polar angles of a, b. The entries are E_ij = F(a_i,b_j).

## 2. One parameter for both parties

For real theta put u = (cos theta, sin theta), w = Ju, and

P = sqrt(c^2 cos^2 theta + s^2 sin^2 theta), Q = P(theta + 90 deg) = sqrt(s^2 cos^2 theta + c^2 sin^2 theta), h = (c^2 - s^2) sin theta cos theta.

Then P^2 + Q^2 = 1. Define a(theta) = T'u/P and b(theta) = P u + Q w. Both are unit vectors, and both change sign under theta -> theta + 180 deg.

**Lemma 1.** With ' for d/dtheta:
(i) a' = (cs/P^2) Ja and b' = (1 + h/(PQ)) Jb, with 1 + h/(PQ) > 0. So theta -> a(theta) and theta -> b(theta) are both bijections from the circle to the circle.
(ii) K(t,s) := d/dt d/ds F(a(t),b(s)) = A(t) B(s) <u_t,b(s)> with A = c^2 s^2/P^3, B = 1 + h/(PQ), and <u_t,b(s)> = P(s) cos(t-s) + Q(s) sin(t-s).
(iii) d/dt F(a(t),b(s)) = A(t) <w_t,b(s)>. This equals A(t) Q(t) at s = t and at s = t + 90 deg.
(iv) <T'a(t),Jb(t)> = -|T^2 b(t)| = -(PQ + h)(t), and <T'a(t), Jb(t+90 deg)> = -(PQ - h)(t) = -|T^2 b(t+90 deg)|.

Proof. (i) For a = T'u/P the polar angle has derivative det(T'u,T'w)/P^2 = cs/P^2. From P^2 = c^2 cos^2 + s^2 sin^2 one gets PP' = -h and QQ' = h. For b the derivative of the angle is <b',Jb> with b' = (P' - Q)u + (P + Q')w and Jb = Pw - Qu. This gives P^2 + Q^2 + PQ' - QP' = 1 + Ph/Q + Qh/P = 1 + h/(PQ). Next PQ + h > 0 holds because P^2 Q^2 - h^2 = c^2 s^2 (direct expansion: P^2Q^2 = c^2 s^2 (cos^4 + sin^4) + (c^4 + s^4) sin^2 cos^2, and h^2 = (c^4 + s^4 - 2c^2s^2) sin^2 cos^2). (ii) T'Ja = T'JT'u/P = cs Ju/P = cs w/P, so T'a' = A w. Then <w_t, b'(s)> = B(s) <Ju_t,Jb(s)> = B(s) <u_t,b(s)>. The last formula follows from <u_t,u_s> = cos(t-s) and <u_t,w_s> = sin(t-s). (iii) The first sentence is T'a' = Aw. At s = t we have <w,Pu+Qw> = Q. At s = t + 90 deg we have b = Qw - Pu, because u -> w, w -> -u, P -> Q, Q -> P, and again <w,b> = Q. (iv) T'a = T'^2u/P = Pu - (h/P) w, since <T'^2u,u> =

Two regions matter: B' = {t < s < t + 90 deg} and B = {t - 90 deg < s < t}. On B we have K > 0, because sin(t-s) and cos(t-s) are positive. By Lemma 1 (iii) the integral of K(t,s) over s in (t,t+90) is 0 for every t. By (iv) the integral of K(t,s) over t in (s-90,s) is B(s)(<T'a(s),Jb(s)> - <T'a(s-90),Jb(s)>) = B(s)(-|T^2b(s)| + |T^2b(s)|) = 0.

## 3
[... 9589 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:37:17

````
command:
cd /WORK; sed -n '111,260p' out/proof.md | cut -c1-900

description:
Read second part of the proof
````

### TOOL RESULT  2026-12-31T11:37:17

````
(C1) is a statement about integers when the W are integers in units of 2^-40. It does not involve rho.

**Windows.** [rho0,1] is divided into windows [r1,r2]. A window has one grid and two weight sets (W1,y1), (W2,y2) on the same walks. For rho = (1-x) r1 + x r2 take W = (1-x) W1 + x W2 and y = (1-x) y1 + x y2 + g(rho), where g(rho) corrects (C2). (C1) is linear with right side 1 and 0, so it holds for W.

**Lemma 5 (correction).** Let R be the matrix of the contributions of the single walks to the coefficients in (C2), with entries sums of +-1. Let r = r(rho) be the residual of (C2) before the correction. Let C and Y be any real matrices, V the matrix that maps a coefficient vector on B' to its sums over all partners for each (i,e) and for each (j,f), and Z = (RC - I)(I - V^T Y V). If the maximal absolute row sum of Z is at most d < 1, then there is g with Rg = r and |g - Cr| <= rowsum|C| d/(1-d) max|r| in every coordinate, and g is zero in each coordinate in which the row of C is zero.

Proof. Every jump of every walk has total sign zero in B', and the total K-marginals on B' vanish. The near and far triangles are matched exactly by (C1). So the remaining function sum r p q has zero t-marginals and zero s-marginals. Since p_i^0 and p_i^1 are linearly independent, Vr = 0. The columns of R satisfy VR = 0 for the same reason. So for v with Vv = 0 we have RCv = v + Zv and VZv = V(RCv - v) = 0. The series g = C(r - Zr + Z^2 r - ...) converges, and Rg = r. The bound is the geometric series. QED

`verify.py` takes for C a floating-point weighted pseudo-inverse. Nothing about C is assumed. The row sum of Z is bounded by its computed value plus a forward error bound for the products.

**Sub-windows.** r is affine in the vector z(rho) = (k on B', mu), because mu' = mu + sum kap, and it is affine in x. On a sub-window [ra,rb] with centre rm and half width H the program encloses Cr(rho) by Cr(rm) + [-H,H] (Cr)'(rm) + [0,H^2/2] (Cr)''([ra,rb]). The derivatives of z are computed with interval jets of order two in rho, and those of x are 1/(r2-r1) and 0. This gives an interval for g valid for every rho in the sub-window. (C5) is checked with the lower end of g and the smaller of the two end values of the affine part. For (C4) let T(rho) be the upper bound of the coefficients on B (with U and L in place of the ratios) minus k. It is affine in the vector of k, mu, mu', U, L with coefficients that are affine in x, and the contribution of Cr(rho) enters through the matrix product of C with the table of the single walks on B. So T is one function of rho with interval jets, and i

The masses are enclosed in two ways. mu_i is the integral of (m_i/p_i^0) p_i^0, and by monotonicity the integral over each of M pieces lies between the end values of the ratio times the p_i^0 mass of the piece. For the derivatives the integral of m_i in the variable tan d is enclosed piece by piece with interval jets.

**Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [0.2,1], with 38 windows and 94 sub-windows. With Section 3 this proves the theorem for c >= s > 0, c^2 + s^2 = 1, and with Section 1 in general. QED

## 6. The convex region

By Section 1, LOC contains the convex hull of (+-1,0), (0,+-1) and the arcs. In the first quadrant the arc runs from polar angle phi0 = arctan(0.2) to 90 deg - phi0, with phi0 < 0.1974 rad. The part of the disc that is missing is cut off by the chords from (1,0) to (cos phi0, sin phi0) and their mirror images. The distance of these chords from the origin is cos(phi0/2) > 0.9951. So the disc of radius 0.9951 is contained in LOC by this proof alone.

## 7. What is not proved

For s/c -> 0 the positive part of K near t = s spreads over about log(c/s) scales, and any finite grid of this method fails for small enough s/c. No violation is known there. The question for the thin remaining part min(|c|,|s|) < 0.2 max(|c|,|s|) near the unit circle stays open here.
````

## ASSISTANT  2026-12-31T11:37:32

The written proof holds up on this pass, with one sentence in Section 7 to make exact. Now the constants item of the self-check: every decimal and allowance in the checker.

### TOOL CALL Bash  2026-12-31T11:37:34

````
command:
cd /WORK; wc -l out/verify.py; grep -n "[0-9]\.[0-9]*e-\|1e-\|2e-\|np\.pi\|np\.radians\|deg2rad\|math\.pi\|eps\|EPS\|2\*\*-" out/verify.py | cut -c1-190 | head -50; grep -n "OK\|BAD\|ERR" work/ge_a.log | cut -c1-60; sed -n 14,33p out/README.md | cut -c1-600

description:
List constants in the checker and rest of README
````

### TOOL RESULT  2026-12-31T11:37:34

````
417 out/verify.py
11:E16=2.3e-16       # larger than the unit roundoff 2^-53 by a factor of two
36:        n=a.l.shape[ax];m=np.maximum(np.abs(a.l),np.abs(a.h)).sum(ax)*((n+4)*E16)+1e-300;return IV(dn(a.l.sum(ax)-m),up(a.h.sum(ax)+m))
100:        x=np.linspace(0,1,M+1)[None]*(tn.l*(1-1e-15))[:,None];xh=x.copy();x[:,-1]=tn.l;xh[:,-1]=tn.h
188:    mid=(v.l+v.h)/2;rad=up(np.maximum(v.h-mid,mid-v.l));Ma=np.abs(M) if Ma is None else Ma;y=M@mid;e=(M.shape[1]+8)*E16;r=(Ma@(rad+np.abs(mid)*e))*(1+4*e)*(1+1e-12)+1e-300;return IV(dn(y
210:        wt=np.minimum(*w.y);wt=np.where(wt>1e-3*np.median(wt[wt>0]),wt,0);w.act=wt>0;D=wt**2;sc=1/np.sqrt((w.A**2)@D);G=(w.A*D)@w.A.T*sc[:,None]*sc[None];lam,Uu=np.linalg.eigh(G);k=lam>1
215:        w.Cs=np.abs(w.C).sum(1)*(1+1e-10);w.CL=[w.C@L for L in w.L];w.CM=[w.C@M for M in w.M];w.aC=np.abs(w.C);w.aCL=[np.abs(z) for z in w.CL];w.aCM=[np.abs(z) for z in w.CM];w.aA=np.abs
221:        x=mv(w.CL[a],k,w.aCL[a])-mv(w.CM[a],m,w.aCM[a]);e=(2*w.E+20)*E16*2*(w.aC@(np.abs(w.L[a])@k.abs()+np.abs(w.M[a])@m.abs()))*(1+1e-10);return IV(dn(x.l-e),up(x.h+e))
224:        x=mv(w.BCL[a],k,w.aBCL[a])-mv(w.BCM[a],m,w.aBCM[a]);e=(3*w.E+w.A.shape[1]+30)*E16*2*(w.aBC@(np.abs(w.L[a])@k.abs()+np.abs(w.M[a])@m.abs()))*(1+1e-10);return IV(dn(x.l-e),up(x.h+e
244:        T=T0+hI*T1+IV(0.,up(H*H/2))*T2;eB=up((w.aB@e)*(1+1e-10));top=up(T.h+eB);cap=capix(q.kb.v+hI*q.kb.d+IV(0.,up(H*H/2))*qw.kb.e);assert np.all(cap.l>0);w.lam=float(1+(top/cap.h).max(
255:def cover(w,r1,r2,h=1e-2,hmin=1e-4):
262:        if ok: lam=max(lam,w.lam);neg=min(neg,w.neg);x=y;n+=1;h=min(1.3*h,1.5e-2)
352:            i=int(rng.integers(0,2*N));u=mp.mpf(float(rng.choice([1e-9,1e-4,.5,.9999,1-1e-9]) if rng.random()<.5 else rng.random()));t=node(i)+u*(node(i+1)-node(i))
403:    claim(4,e1<1e-6 and e2<1e-6 and mn>-1e-9 and e3<1e-6,'floating point rebuild at the grid nodes for %d values of s/c: max |E - sum w f g^T| = %.1e, smallest weight %.1e, |sum of weigh
1:(0.196776, 0.2, 14, 0.035) lam 0.81 0.77 OK [] sub 1 maxla
2:(0.193604, 0.196776, 14, 0.035) lam 0.78 0.81 OK [] sub 1 
3:(0.190483, 0.193604, 14, 0.035) lam 0.78 0.79 OK [] sub 1 
4:(0.187412, 0.190483, 14, 0.035, 10000, 1500.0) ERR Floatin

Written proof only: Lemmas 1 to 5 in `proof.md`, and the step from the certificate conditions to all finite lists. The program does not test that step in general. Claim 4 tests it on examples.

## Idea

For c^2 + s^2 = 1 both parties can be described by one angle theta such that CHSH is saturated at every theta. The strategies are then walks on a cycle of length 8. A mixture of walks gives E as soon as its signed jump-pair measure has the right density K on a strip B' and at most K on a second strip B. This problem is linear. With a grid of 9 to 13 cells per quarter turn it becomes a finite list of equations and inequalities that hold exactly for continuous angles, so all lists are covered at once. The weights were found by linear programming with column generation. The checker verifies them 

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and mpmath, takes about 3 minutes on one core and prints one line per claim. The saved output is `check_output.txt`. The data are in `certificates.npz` (38 windows in s/c). The search programs are in `src/`. The check does not rerun the search.

## Relation to earlier work

- S. Wu, arXiv:2611.24604, Proposition 2: locality when one list has at most three entries. The paper says that for n,m >= 4 the correlation polytope has other facets and that its Eq. (21) is open.
- A. Acin, N. Gisin, B. Toner, quant-ph/0606138, Theorem 2: the case |c| = |s|.
- Public issue #14638: all lists on the short arc 10000 (C - S) <= C + S, where C and S are the larger and the smaller of |c|, |s|. The present arcs contain it. In terms of S/C the arc grows from [0.9998,1] to [0.2,1].
- Public issue #14888: all lists for c^2 + s^2 <= 0.99931^2, and a closed-form region. That disc is not contained in the present region and does not 
[... 385 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:37:34

````
command:
cd /WORK; grep -n "def " out/verify.py | cut -c1-120; cat out/check_output.txt | cut -c1-330 | tail -22

description:
List checker functions and current output
````

### TOOL RESULT  2026-12-31T11:37:35

````
14:def dn(x): return np.nextafter(x,-np.inf)
15:def up(x): return np.nextafter(x,np.inf)
18:    def __init__(s,l,h=None): s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
19:    def __add__(a,b): b=iv(b);return IV(dn(a.l+b.l),up(a.h+b.h))
21:    def __neg__(a): return IV(-a.h,-a.l)
22:    def __sub__(a,b): return a+(-iv(b))
23:    def __rsub__(a,b): return iv(b)+(-a)
24:    def __mul__(a,b):
28:    def inv(a):
30:    def __truediv__(a,b): return a*iv(b).inv()
31:    def __rtruediv__(a,b): return iv(b)*a.inv()
32:    def sqrt(a): assert np.all(a.l>=0);return IV(np.maximum(dn(np.sqrt(a.l)),0),up(np.sqrt(a.h)))
33:    def sq(a): b=a*a;return IV(np.maximum(b.l,0),b.h)
34:    def __getitem__(a,k): return IV(a.l[k],a.h[k])
35:    def sum(a,ax):
37:    def abs(a): return np.maximum(np.abs(a.l),np.abs(a.h))
38:def iv(x): return x if isinstance(x,IV) else IV(x)
42:    def __init__(s,v,d=0.,e=0.): s.v,s.d,s.e=iv(v),iv(d),iv(e)
43:    def __add__(a,b): b=jt(b);return J(a.v+b.v,a.d+b.d,a.e+b.e)
45:    def __neg__(a): return J(-a.v,-a.d,-a.e)
46:    def __sub__(a,b): return a+(-jt(b))
47:    def __rsub__(a,b): return jt(b)+(-a)
48:    def __mul__(a,b):
52:    def inv(a): i=a.v.inv();i2=i*i;d=-(a.d*i2);return J(i,d,-(a.e*i2)+2.*(a.d.sq()*(i2*i)))
53:    def __truediv__(a,b): return a*(b.inv() if isinstance(b,J) else iv(b).inv())
54:    def __rtruediv__(a,b): return jt(b)*a.inv()
55:    def sqrt(a): s=a.v.sqrt();h=(2.*s).inv();d=a.d*h;return J(s,d,(a.e-2.*d.sq())*h)
56:    def sq(a): return J(a.v.sq(),2.*(a.v*a.d),2.*(a.d.sq()+a.v*a.e))
57:    def __getitem__(a,k): return J(a.v[k],a.d[k],a.e[k])
58:    def sum(a,ax): return J(a.v.sum(ax),a.d.sum(ax),a.e.sum(ax))
59:def jt(x): return x if isinstance(x,J) else J(x,np.zeros(np.shape(iv(x).l)),np.zeros(np.shape(iv(x).l)))
60:def full(x,shape):
65:    def __init__(q,tau):
71:    def cosab(q,a,b): return q.co[a]*q.co[b]+q.si[a]*q.si[b]
72:    def sinab(q,a,b): return q.si[a]*q.co[b]-q.co[a]*q.si[b]
75:    def __init__(q,g,r0,r1,M):
89:        def rat(p0,q0,h0,qe,pref): return pref*(p0+h0/q0),pref*(p0+(q0*cd-qe)/sd)
97:    def tri(q,k,jets):
111:def z_(x): return x
113:def add(a,b): return dn(a[0]+b[0]),up(a[1]+b[1])
114:def I(x): x=np.asarray(x,float);return (x,x)
115:def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
118:def walktable(kind):
136:    def __init__(q,N,kind,pair,cell,typ,wt):
173:    def exact_ok(q,W1):
175:    def dB(q,z):
177:    def B(q,z):
181:        def acc(ix,t): u=IV(l[ix],h[ix])+t;l[ix],h[ix]=u.l,u.h
186:def mv(M,v,Ma=None):
190:    def __init__(w,ce):
219:    def u(w,a,k,m):
222:    def ub(w,a,k,m):
225:    def test(w,ra,rb,Mv=800,Mj=300,Mw=40):
239:        def zz(Q,mjet,part,val=None):
247:def load(fn):
255:def cover(w,r1,r2,h=1e-2,hmin=1e-4):
268:def signs(kind,cell,n2):
281:def claim1():
315:def mptest(tau,rho,seed):
319:    def geo(r):
326:    def gap(u,v): return mp.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1])
327:    def kij(r,i,j,e,f):
330:    def mt(r,k,i,t):   # t marginal density of |K|/4 on the near (k=0) or far (k=1) triangle of cell i
334:    def pt(r,k,i,t):
336:    def ms(r,k,i,s0): # s marginal: near s in cell i, far s=s0+90 with s0 in cell i, stored under the s cell i+N
339:    def qs(r,k,i,s0):
342:    def chk(iv_,x): 
356:def direct(w,rho):
383:def main():
385:    def claim(n,ok,txt):
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
  window 1 of 38: s/c in [0.2, 0.206171], N=13, 2 sub-windows, 13 s
  window 11 of 38: s/c in [0.278495, 0.289048], N=12, 2 sub-windows, 87 s
  window 21 of 38: s/c in [0.387298, 0.401691], N=11, 2 sub-windows, 120 s
  window 31 of 38: s/c in [0.574349, 0.615572], N=9, 3 sub-windows, 141 s
CLAIM 3: PASS  certificate conditions (C1
[... 461 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:37:46

````
command:
cd /WORK; sed -n 247,266p out/verify.py | cut -c1-420; sed -n 383,401p out/verify.py | cut -c1-420; sed -n 406,417p out/verify.py | cut -c1-300; cat work/ge_a.log | cut -c1-260; cat work/bundle.py | head -40 | cut -c1-200; cat work/genall.py | cut -c1-220; ls work/cert | sort | head -20; date -u

description:
Inspect range handling, bundle and generator scripts
````

### TOOL RESULT  2026-12-31T11:37:46

````
def load(fn):
    z=np.load(fn,allow_pickle=False);W=[]
    for k in range(int(z['count'])):
        g=lambda s:z['%s%03d'%(s,k)]
        P=(g('Pk').astype(int),g('Pp').astype(int),g('Pc').astype(int),g('Pt').astype(int),g('PV').astype(np.int64),g('PW').astype(np.int64))
        n=len(g('Sk'));S=(g('Sk').astype(int),-np.ones(n,int),g('Sc').astype(int),g('St').astype(int),g('SV').astype(float),g('SW').astype(float))
        r=g('r');tau=g('tau');W.append(dict(N=len(tau),tau=tau,r1=float(r[0]),r2=float(r[1]),P=P,S=S))
    return W
def cover(w,r1,r2,h=1e-2,hmin=1e-4):
    """cover [r1,r2] by sub-windows on which Window.test succeeds"""
    x=r1;n=0;lam=0.;neg=9.
    while x<r2:
        y=min(x*(1+2*h),r2);ok=False
        try: ok=w.test(x,y)
        except AssertionError: pass
        if ok: lam=max(lam,w.lam);neg=min(neg,w.neg);x=y;n+=1;h=min(1.3*h,1.5e-2)
        else:
            h/=2
            if h<hmin: return False,n,lam,neg,x
    return True,n,lam,neg,x
def main():
    fn=os.path.join(HERE,'certificates.npz');CE=load(fn);CE.sort(key=lambda z:z['r1']);allok=True
    def claim(n,ok,txt):
        nonlocal allok;allok&=bool(ok);print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',txt),flush=True)
    claim(1,claim1(),'jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B\'')
    bad=n=0
    for k in sorted({0,len(CE)//2,len(CE)-1}):
        b,m=mptest(CE[k]['tau'],(CE[k]['r1']*CE[k]['r2'])**.5,k);bad+=b;n+=m
    claim(2,bad==0,'interval enclosures of k, mu, mu\', their first two derivatives and the end ratios contain the 50 digit values (%d of %d tests)'%(n-bad,n))
    ok=CE[-1]['r2']==1. and all(CE[k]['r2']==CE[k+1]['r1'] for k in range(len(CE)-1));lam=0.;neg=9.;ns=0;keep=[];rng=np.random.default_rng(5);res=[]
    for k,ce in enumerate(CE):
        try: w=Window(ce);o,m,l,g,x=cover(w,ce['r1'],ce['r2'])
        except AssertionError as e: o,m,l,g,x=False,0,0,0,str(e)
        ok&=o;lam=max(lam,l);neg=min(neg,g);ns+=m
        if not o: print('  window',k,ce['r1'],ce['r2'],'failed at',x,flush=True)
        elif k%6==0 or k==len(CE)-1: res.append((ce['N'],)+direct(w,ce['r1']+(ce['r2']-ce['r1'])*float(rng.random())))
        if k%10==0: print('  window %d of %d: s/c in [%.6g, %.6g], N=%d, %d sub-windows, %.0f s'%(k+1,len(CE),ce['r1'],ce['r2'],ce['N'],m,time.time()-T0),flush=True)
        if k==len(CE)-1: keep=[w]
    claim(3,ok,'certificate conditions (C1)-(C5) hold for every s/c in [%.6g, 1]: %d windows, %d sub-windows, largest use of capacity <= %.4f'%(CE[0]['r1'],len(CE),ns,np.ceil(lam*1e4)/1e4))
    P=list(ce['P']);W=P[4].copy();W[np.argmax(W)]+=1;P[4]=W;c2=dict(ce);c2['P']=tuple(P)
    try: Window(c2);ctl.append(False)
    except AssertionError as e: ctl.append('integer' in str(e))
    c3=dict(ce);c3['r1'],c3['r2']=ce['r1']*.7,ce['r2']*.7
    try: w3=Window(c3);ctl.append(not w3.test(c3['r1']*1.001,c3['r1']*1.002))
    except AssertionError: ctl.append(True)
    c4=dict(ce);S=list(ce['S']);S[4]=S[4]*40.;S[5]=S[5]*40.;c4['S']=tuple(S);x=.5*(ce['r1']+ce['r2'])
    try: w4=Window(c4);ctl.append(not w4.test(x,x*1.0001))
    except AssertionError: ctl.append(True)
    claim(5,all(ctl),'negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: %s'%ctl)
    print('time %.0f s'%(time.time()-T0));return 0 if allok else 1
if __name__=='__main__': sys.exit(main())
(0.196776, 0.2, 14, 0.035) lam 0.81 0.77 OK [] sub 1 maxlam 0.870 minratio 0.519 np 2886 ns 27252 t 266
(0.193604, 0.196776, 14, 0.035) lam 0.78 0.81 OK [] sub 1 maxlam 0.851 minratio 0.428 np 2932 ns 27242 t 301
(0.190483, 0.193604, 14, 0.035) lam 0.78 0.79 OK [] sub 1 maxlam 0.845 minratio 0.383 np 2926 ns 27178 t 320
(0.187412, 0.190483, 14, 0.035, 10000, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
import sys,glob,numpy as np
def rnd(y,b=11):
    m,e=np.frexp(y);return n
[... 3436 more characters cut ...]
````

## ASSISTANT  2026-12-31T11:37:52

The chain currently reaches 0.190483. I'm making the checker test the exact rational endpoint stated in the theorem and tightening the Section 7 sentence, then waiting for the remaining windows.

### TOOL CALL Bash  2026-12-31T11:37:56

````
command:
cd /WORK; python3 - <<'E'
p='out/verify.py';s=open(p).read()
a="ok=CE[-1]['r2']==1. and all("
assert s.count(a)==1
s=s.replace(a,"ok=CE[-1]['r2']==1. and Fraction(CE[0]['r1'])<=RHO0 and all(")
a="for every s/c in [%.6g, 1]: %d windows"
assert s.count(a)==1
s=s.replace(a,"for every s/c in [%s, 1]: %d windows").replace("%(CE[0]['r1'],len(CE),ns,","%(RHO0S,len(CE),ns,")
a="E16=2.3e-16"
s=s.replace(a,"RHO0S='0.191';RHO0=Fraction(RHO0S)   # lower end in the theorem, an exact decimal fraction\n"+a,1)
s=s.replace("import ","from fractions import Fraction\nimport ",1) if "Fraction" not in s.split("RHO0S")[0] else s
open(p,'w').write(s)
p='work/proof_t.md';s=open(p).read()
a="and any finite grid of this method fails for small enough s/c."
assert s.count(a)==1
s=s.replace(a,"at least in the numerical solutions. A fixed grid violates condition (3) once s/c is below the tangent of the width of its last cell, because P(90 deg) = s and Q(90 deg) = c. So more cells are needed as s/c decreases, and no finite set of certificates of this kind reaches s/c = 0.")
s=s.replace("spreads over about log(c/s) scales, at least","spreads over about log(c/s) scales, at least")
open(p,'w').write(s)
E
sed -n 1,13p out/verify.py | cut -c1-160; grep -n "0\.2\b" work/*_t.* | cut -c1-200; cat work/fin.py | cut -c1-240 | head -40

description:
Patch endpoint test and proof template
````

### TOOL RESULT  2026-12-31T11:37:56

````
"""Checker for: every matrix E_ij = c cos(alpha_i) cos(beta_j) + s sin(alpha_i) sin(beta_j) with c^2+s^2 <= 1 and
min(|c|,|s|) >= RHO0 max(|c|,|s|) (and the convex hull of these arcs with the points (+-1,0),(0,+-1)) is a convex combination of
sign matrices, for all finite lists of angles.  Notation and proofs: proof.md.  Data: certificates.npz.
Run: python3 -I verify.py   (numpy and mpmath, one core)"""
from fractions import Fraction
import os
for _v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_v,'1')
import sys,time,itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));T0=time.time()
UNIT=2.0**40      # pair weights are integers in units of 2^-40
RHO0S='0.191';RHO0=Fraction(RHO0S)   # lower end in the theorem, an exact decimal fraction
E16=2.3e-16       # larger than the unit roundoff 2^-53 by a factor of two
import re,json,sys,math,os
L=open('out/check_output.txt').read();R0=sys.argv[1];r=float(R0);phi=math.atan(r)
nw,ns=re.search(r'(\d+) windows, (\d+) sub-windows',L).groups();cap=re.search(r'capacity <= ([\d.]+)',L).group(1);tm=float(re.search(r'time (\d+) s',L).group(1));nr=re.search(r'for (\d+) values',L).group(1)
import numpy as np
z=np.load('out/certificates.npz');Ns=[len(z['tau%03d'%k]) for k in range(int(z['count']))]
up=lambda x,d:math.ceil(x*10**d)/10**d
dn=lambda x,d:math.floor(x*10**d)/10**d
V={'R0':R0,'NW':nw,'NS':ns,'CAP':cap,'TM':str(max(1,round(tm/60+.5))),'NR':nr,'PHI':'%.4f'%up(phi,4),'COS':'%.4f'%dn(math.cos(phi/2),4),'FR':'more than %d'%math.floor(100*(1-4*phi/math.pi)),'NA':str(min(Ns)),'NB':str(max(Ns))}
sub=lambda s:re.sub(r'@(\w+)@',lambda m:V[m.group(1)],s)
for a,b in (('work/README_t.md','out/README.md'),('work/proof_t.md','out/proof.md')): open(b,'w').write(sub(open(a).read()))
res=json.loads(sub(open('work/result_t.json').read()));assert len(res['title'])<=110,len(res['title']);json.dump(res,open('out/summary.json','w'),indent=1,ensure_ascii=False);print(V,len(res['title']))
````

### TOOL CALL Bash  2026-12-31T11:37:58

````
command:
cd /WORK; for i in $(seq 1 11); do sleep 50; n=$(grep -c "OK\|ERR\|BAD\|none" work/ge_a.log); [ $n -ge 9 ] && break; done; cut -c1-110 work/ge_a.log; date -u

description:
Wait for the lower-band windows

timeout:
600000
````

### TOOL RESULT  2026-12-31T11:47:08

````
(0.196776, 0.2, 14, 0.035) lam 0.81 0.77 OK [] sub 1 maxlam 0.870 minratio 0.519 np 2886 ns 27252 t 266
(0.193604, 0.196776, 14, 0.035) lam 0.78 0.81 OK [] sub 1 maxlam 0.851 minratio 0.428 np 2932 ns 27242 t 301
(0.190483, 0.193604, 14, 0.035) lam 0.78 0.79 OK [] sub 1 maxlam 0.845 minratio 0.383 np 2926 ns 27178 t 320
(0.187412, 0.190483, 14, 0.035, 10000, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.184391, 0.187412, 14, 0.035) lam 0.83 0.81 OK [] sub 1 maxlam 0.881 minratio 0.411 np 2600 ns 27318 t 543
(0.187412, 0.190483, 14, 0.035) lam 0.81 0.81 OK [] sub 1 maxlam 0.868 minratio 0.541 np 2744 ns 27246 t 350
(0.181418, 0.184391, 14, 0.035) lam 0.86 0.82 OK [] sub 1 maxlam 0.921 minratio 0.392 np 2296 ns 27334 t 701
(0.178494, 0.181418, 14, 0.035) lam 0.89 0.86 OK [] sub 1 maxlam 0.955 minratio 0.228 np 2286 ns 27326 t 898
(0.172785, 0.175616, 14, 0.035) lam 0.97 0.93 OK [] sub 7 maxlam 0.998 minratio 0.011 np 2294 ns 27362 t 923
Thu Dec 31 11:47:08 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:47:22

````
command:
cd /WORK; ps -eo pid,pcpu,etime,args | grep "genall.py .17" | grep -v grep | awk '$2>50' | wc -l; free -g | sed -n 2p; P=/TOOLS/python3; OMP_NUM_THREADS=1 setsid nohup $P work/genall.py .15 .172785 .0165 16 .035 13000 1500 9 .85 > work/ge_b.log 2>&1 & echo $! > /WORK/work/ge_b.pid
cd /WORK; python3 -I /TOOLS/list_citing.py quant-ph/0606138 --grep local,Bell,planar,CHSH > work/citing_agt.log 2>&1; wc -l work/citing_agt.log; grep -i "planar\|circle\|CHSH\|correlation matri\|Grothendieck" work/citing_agt.log | cut -c1-170 | head -30
cat >> notes.md <<'E'
## 11:47 SELF-CHECK LIST (each point with its answer)
- Direction of bounds: B uses U for + terms and L for - terms, k and capacity on the lower side (cap.l>0, top uses .h). mu' = mu + sum kap by jets. Allowances E16 factor: gamma_n bound with n+const terms, unit roundoff 1.11e-16 < 2.3e-16. OK.
- Stored constants: only E16, 1e-300 (underflow pad), (1+1e-10..12) pads for the summation of absolute values. No stored pi or decimals. Grid tau are doubles taken as exact tangents/angles data.
- Endpoint: float(0.2) > 1/5 by 1.1e-17. FIXED: theorem endpoint is an exact Fraction RHO0 strictly inside the first window, tested in claim 3.
- Printed numbers: capacity is rounded up, cos(phi0/2) down, phi0 up, share of circle down.
- PASS meaning: claim 3 = certificate conditions only, step to all lists = written proof (said in README). Claim 4 floating, called consistency test.
- Lemmas at ends: rho=1 (h=0, a=b=u rotation) fine, p,q at cell ends fine, d->0 limits in Lemma 4 are finite.
- Model: same E as in the question, hull over all sign vectors, any lists.
- Claim type: partial result. s/c<R0 open.
- Closest earlier: #14638 (arc, all lists), #14888 (disc .99931), quant-ph/0606138 Thm 2, Wu Prop 2, Putumbaka and #14906.
E
date -u

description:
Launch finer band, check citing papers, write self-check list
````

### TOOL RESULT  2026-12-31T11:47:24

````
7
Mem:            1007         230         530           0         246         770
[1]+  Done                    OMP_NUM_THREADS=1 setsid nohup $P work/genall.py .15 .172785 .0165 16 .035 13000 1500 9 .85 > work/ge_b.log 2>&1
52 work/citing_agt.log
  #7141 2026-12-25  [PC-5544] Solution: Improved certified order-three Grothendieck bound K_G(3) < 1.445134973191 and two-qubit balanced binary Bell v  type:solution,no-c
  #187 2026-12-04  [PC-279] Solution: Sharp four-setting Grothendieck bound with unrestricted Bob settings and its equality cases  type:solution,checker-passed,accepted
== papers that cite quant-ph/0606138: 185, 102 with local/bell/planar/chsh
  2026  Spherical Profiles for Grothendieck Constants of Orders Three and Four and a Cubic Local Model for Two-Qubit Werner States  10.5281/zenodo.25418785
  2024-09-05  Better bounds on finite-order Grothendieck constants with applications to Bell nonlocality  2409.03739
Thu Dec 31 11:47:24 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:47:28

````
command:
cd /WORK; tail -5 work/ge_b.log | cut -c1-300; cat work/ge_b.pid; ps -eo pid,ppid,etime,args | grep "genall.py" | grep "PC-91359\|.17" | grep -v grep | cut -c1-130 | awk '{print $1,$2,$3,$6,$7}' | head -30; pwd; date -u; python3 -c "
import time;print(time.time())"

description:
Check why the second band ended
````

### TOOL RESULT  2026-12-31T11:47:28

````
3162453
3128916 1 15:44 .17 .2
3128919 3128916 15:44 .17 .2
3128920 3128916 15:44 .17 .2
3128921 3128916 15:44 .17 .2
3128922 3128916 15:44 .17 .2
3128923 3128916 15:44 .17 .2
3128924 3128916 15:44 .17 .2
3128925 3128916 15:44 .17 .2
3128926 3128916 15:44 .17 .2
3128927 3128916 15:44 .17 .2
3128928 3128916 15:44 .17 .2
3162455 1 00:06 .15 .172785
3162459 3162455 00:06 .15 .172785
3162460 3162455 00:06 .15 .172785
3162461 3162455 00:06 .15 .172785
3162462 3162455 00:06 .15 .172785
3162463 3162455 00:06 .15 .172785
3162464 3162455 00:06 .15 .172785
3162465 3162455 00:06 .15 .172785
3162466 3162455 00:06 .15 .172785
3162467 3162455 00:06 .15 .172785
/WORK
Thu Dec 31 11:47:28 UTC 2026
1798717648.2480304
````

## ASSISTANT  2026-12-31T11:47:30

Both bands are running (the launcher just detached). Waiting on the last two windows of the first band.

### TOOL CALL Bash  2026-12-31T11:47:32

````
command:
cd /WORK; for i in $(seq 1 11); do sleep 52; n=$(grep -c "0.178494, 14\|0.172785, 14" work/ge_a.log); [ $n -ge 2 ] && break; done; tail -n +9 work/ge_a.log | cut -c1-150; echo; cut -c1-150 work/ge_b.log; date -u

description:
Wait for the last windows of the first band

timeout:
600000
````

### TOOL RESULT  2026-12-31T11:57:04

````
(0.172785, 0.175616, 14, 0.035) lam 0.97 0.93 OK [] sub 7 maxlam 0.998 minratio 0.011 np 2294 ns 27362 t 923
(0.175616, 0.178494, 14, 0.035) lam 0.93 0.89 OK [] sub 1 maxlam 0.982 minratio 0.384 np 2296 ns 27310 t 1282
(0.17, 0.172785, 14, 0.035) lam 1.01 0.97 BAD [0.0, (np.float64(0.92), 1.01)] sub 0 maxlam 0.000 minratio 9.000 np 2330 ns 27326 t 1496

Thu Dec 31 11:57:04 UTC 2026
````

## ASSISTANT  2026-12-31T11:57:08

The certified chain now reaches 0.172785. I'm stopping the first band (only my own process ids), rebundling, and running the full checker with the exact endpoint 0.173 while the N=16 band continues.

### TOOL CALL Bash  2026-12-31T11:57:11

````
command:
cd /WORK; for p in $(ps -eo pid,ppid | awk '$1==3128916||$2==3128916{print $1}'); do grep -qa "genall.py" /proc/$p/cmdline && kill $p; done
P=/TOOLS/python3; cp out/certificates.npz work/cert_020.npz; $P work/bundle.py .172785 out/certificates.npz; sed -i "s/^RHO0S='0.191'/RHO0S='0.173'/" out/verify.py; cd out; (time timeout 590 python3 -I verify.py) > ../work/check173.txt 2>&1; echo exit $?; tail -14 ../work/check173.txt | cut -c1-260; cut -c1-130 ../work/ge_b.log; ls; date -u

description:
Rebundle to 0.173 and run the full checker

timeout:
600000
````

### TOOL RESULT  2026-12-31T12:02:40

````
47 windows from 0.172785 size 4.364119
exit 0
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
  window 1 of 47: s/c in [0.172785, 0.175616], N=14, 8 sub-windows, 28 s
  window 11 of 47: s/c in [0.206171, 0.212532], N=13, 5 sub-windows, 200 s
  window 21 of 47: s/c in [0.289048, 0.3], N=12, 2 sub-windows, 270 s
  window 31 of 47: s/c in [0.401691, 0.416618], N=11, 2 sub-windows, 299 s
  window 41 of 47: s/c in [0.615572, 0.659754], N=9, 3 sub-windows, 318 s
CLAIM 3: PASS  certificate conditions (C1)-(C5) hold for every s/c in [0.173, 1]: 47 windows, 110 sub-windows, largest use of capacity <= 0.9990
CLAIM 4: PASS  floating point rebuild at the grid nodes for 9 values of s/c: max |E - sum w f g^T| = 1.5e-11, smallest weight 0.0e+00, |sum of weights - 1| = 2.8e-14
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: [True, True, True]
time 327 s

real	5m27.266s
user	5m17.622s
sys	0m9.391s
(0.170091, 0.172785, 16, 0.035, 13000, 1500.0) ERR AssertionError(('neumann', 1436641.4758097383))
(0.164829, 0.16744, 16, 0.035, 13000, 1500.0) ERR FloatingPointError('divide by zero encountered in divide')
(0.16744, 0.170091, 16, 0.035, 13000, 1500.0) ERR AssertionError(('neumann', 983269.9112717774))
(0.16226, 0.164829, 16, 0.035, 13000, 1500.0) ERR AssertionError(('neumann', 1857099.2332951985))
(0.15973, 0.16226, 16, 0.035, 13000, 1500.0) ERR AssertionError(('neumann', 1395652.227307048))
(0.15724, 0.15973, 16, 0.035, 13000, 1500.0) ERR AssertionError(('neumann', 1825375.3766015933))
README.md
__pycache__
certificates.npz
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
Thu Dec 31 12:02:40 UTC 2026
````

### TOOL CALL Bash  2026-12-31T12:02:50

````
command:
cd /WORK; for p in $(ps -eo pid,ppid | awk '$1==3162455||$2==3162455{print $1}'); do grep -qa "genall.py" /proc/$p/cmdline && kill $p; done
grep -v "^real\|^user\|^sys\|^$" work/check173.txt > out/check_output.txt; rm -r out/__pycache__; rmdir out/runs; python3 work/fin.py 0.173
cp out/log.md work/log_old.md; cat >> out/log.md <<'E'

## 2026-12-31 11:33 to 12:03 UTC Extension of the range and review of the proof
Reread the written proof line by line. Found one edge case: the double 0.2 is larger than 1/5 by about 1e-17, so the end point 1/5 itself was not covered. The end point of the theorem is now an exact fraction that lies inside the first window, and CLAIM 3 tests this.
Windows with 14 cells extended the certified range from 0.2 to 0.172785. The window from 0.17 failed (capacity use 1.01 in the linear program). A grid with 16 cells failed because the starting basis was degenerate. Stated range: s/c in [0.173,1].
Final run of the checker: 47 windows, all five claims pass, exit code 0, 327 s.
E
for t in "" "--comments 13201"; do python3 -I /TOOLS/list_issues.py PC-91359 $t 2>&1 | cut -c1-200 | tail -12; echo ==; done
for f in out/src/*.py; do cmp -s $f work/$(basename $f) || echo differ $f; done
cat out/summary.json | cut -c1-1500; sed -n 1,8p out/README.md; grep -c ";" out/*.md out/summary.json out/src/README.md; grep -n "0\.2\b\|38 \|0\.1974\|\.9951\|@" out/README.md out/proof.md out/summary.json out/src/README.md | cut -c1-160; date -u

description:
Finalize deliverables, update log, recheck public issues
````

### TOOL RESULT  2026-12-31T12:02:52

````
{'R0': '0.173', 'NW': '47', 'NS': '110', 'CAP': '0.9990', 'TM': '6', 'NR': '9', 'PHI': '0.1714', 'COS': '0.9963', 'FR': 'more than 78', 'NA': '9', 'NB': '14'} 96
  [PC-91359] Solution: Planar Bell locality with four settings versus any finite list
  Result: For every $c^2+s^2\le1$ the stated correlations are local when one list has at most four entries. Thus a counterexample needs at least five settings on **both** sides. We split Bell columns 

#14888 by ing-mattioni, 2026-12-30T09:04:39Z, labels solution,type:solution,no-checker,accepted
  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) and a closed-form region of radi
  Result: For reals c, s and finite lists of angles, E_ij = c cos α_i cos β_j + s sin α_i sin β_j. Loc is the set of pairs (c, s) for which E is local for all lists; it lies in the unit disc. Know

#14638 by gitchw, 2026-12-30T04:00:09Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Bell locality on a near-isotropic CHSH boundary arc for all finite lists
  Result: Let $C=\max(|c|,|s|)$ and $S=\min(|c|,|s|)$. If $C^2+S^2\le1$ and $10000(C-S)\le C+S$, the correlation matrix in PC-91359 is in the convex hull of sign products for every finite pair of angl

3 issue(s) name PC-91359
==
  [PC-91359] Solution: Planar Bell locality with four settings versus any finite list
  Result: For every $c^2+s^2\le1$ the stated correlations are local when one list has at most four entries. Thus a counterexample needs at least five settings on **both** sides. We split Bell columns 

#14888 by ing-mattioni, 2026-12-30T09:04:39Z, labels solution,type:solution,no-checker,accepted
  [PC-91359] Solution: partial result: locality for c² + s² ≤ 0.99931² (exact computer-assisted proof, without Krivine's theorem) and a closed-form region of radi
  Result: For reals c, s and finite lists of angles, E_ij = c cos α_i cos β_j + s sin α_i sin β_j. Loc is the set of pairs (c, s) for which E is local for all lists; it lies in the unit disc. Know

#14638 by gitchw, 2026-12-30T04:00:09Z, labels type:solution,no-checker,accepted
  [PC-91359] Solution: Bell locality on a near-isotropic CHSH boundary arc for all finite lists
  Result: Let $C=\max(|c|,|s|)$ and $S=\min(|c|,|s|)$. If $C^2+S^2\le1$ and $10000(C-S)\le C+S$, the correlation matrix in PC-91359 is in the convex hull of sign products for every finite pair of angl

3 issue(s) name PC-91359
==
{
 [setup field],
 "claim": "partial result",
 "title": "Partial: yes for all finite lists if min(|c|,|s|) >= 0.173 max(|c|,|s|), circle c²+s²=1 included",
 "open_part": "The question whether E is local for all finite lists of angles when both lists have at least four entries, up to and including the boundary c²+s²=1. It is answered here for all ratios min/max of |c|,|s| from 0.173 to 1, and stays open for smaller nonzero ratios near the circle.",
 "builds_on": "None",
 "result": "Let $E_{ij}=c\\cos\\alpha_i\\cos\\beta_j+s\\sin\\alpha_i\\sin\\beta_j$ with $c^2+s^2\\le1$. If $\\min(|c|,|s|)\\ge 0.173\\max(|c|,|s|)$, then $E$ is a convex combination of sign matrices $uv^T$ for every pair of finite angle lists of any length. This covers more than 78 percent of the unit circle, including the point (4/5,3/5) named in the problem as outside the known octagon. By convexity the same holds on the convex hull of these arcs with the points (±1,0) and (0,±1), which contains the disc of radius 0.9963. The proof writes both parties' vectors as functions of one angle for which CHSH is saturated everywhere, turns local models into mixtures of walks on an 8-cycle, and reduces locality for all angles at once to finitely many linear conditions. These conditions are verified in interval arithmetic for every ratio $s/c$ in [0.173,1] with 47 stored certificates. The case of smaller nonzero ratios near the circle is not settled, and no violation is known there.",
 "checker_note": "verify.py checks the certificate co
[... 3589 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:03:00

````
command:
cd /WORK; v=$(python3 -c "import mpmath;print(mpmath.__version__)"); s=$(/TOOLS/python3 -c "import scipy;print(scipy.__version__)"); sed -i "s/mpmath (check), scipy with HiGHS (search only)/mpmath $v (check), scipy $s with HiGHS (search only)/" out/summary.json; python3 -c "
import json;r=json.load(open('out/summary.json'));print(r['software'],len(r['title']),r['setup field'])"; sed -n '/^## 6/,$p' out/proof.md | cut -c1-700; grep -n "minutes\|cells" out/README.md | cut -c1-200; du -sh out; grep -rn -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|list_issues\.py\|[setup file]\|/DISK\|user" out --include=*.md --include=*.py --include=*.json --include=*.txt | head -5; grep "CLAIM" out/check_output.txt | cut -c1-14; echo "## 12:04 FINAL: R0=0.173, 47 windows, all claims pass, deliverables written, partial result." >> notes.md; ls *.json job.* 2>/dev/null

description:
Final consistency checks on deliverables
````

### TOOL RESULT  2026-12-31T12:03:00

````
Exit code 2
Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (check), scipy 1.18.1 with HiGHS (search only) 96 [setup value]
## 6. The convex region

By Section 1, LOC contains the convex hull of (+-1,0), (0,+-1) and the arcs. In the first quadrant the arc runs from polar angle phi0 = arctan(0.173) to 90 deg - phi0, with phi0 < 0.1714 rad. The part of the disc that is missing is cut off by the chords from (1,0) to (cos phi0, sin phi0) and their mirror images. The distance of these chords from the origin is cos(phi0/2) > 0.9963. So the disc of radius 0.9963 is contained in LOC by this proof alone.

## 7. What is not proved

For s/c -> 0 the positive part of K near t = s spreads over about log(c/s) scales, at least in the numerical solutions. A fixed grid violates condition (3) once s/c is below the tangent of the width of its last cell, because P(90 deg) = s and Q(90 deg) = c. So more cells are needed as s/c decreases, and no finite set of certificates of this kind reaches s/c = 0. No violation is known there. The question for the thin remaining part min(|c|,|s|) < 0.173 max(|c|,|s|) near the unit circle stays open here.
19:For c^2 + s^2 = 1 both parties can be described by one angle theta such that CHSH is saturated at every theta. The strategies are then walks on a cycle of length 8. A mixture of walks gives E as so
23:`python3 -I verify.py` inside this folder. It needs numpy and mpmath, takes about 6 minutes on one core and prints one line per claim. The saved output is `check_output.txt`. The data are in `certi
4.4M	out
CLAIM 1: PASS 
CLAIM 2: PASS 
CLAIM 3: PASS 
CLAIM 4: PASS 
CLAIM 5: PASS 
````

## ASSISTANT  2026-12-31T12:03:02

Done.

## USER  2026-12-31T12:21:34

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T12:21:38

````
command:
cd /WORK; date -u; ls -la --time-style=full-iso . out | cut -c1-150 | head -60; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review and folder state
````

### TOOL RESULT  2026-12-31T12:21:38

````
Thu Dec 31 12:21:38 UTC 2026
.:
total 252
drwxrwxr-x    8 user user  4096 2026-12-31 12:21:34.584055107 +0000 .
drwxrwxr-x 1903 user user 69632 2026-12-31 12:21:34.520054660 +0000 ..
drwxrwxr-x    2 user user  4096 2026-12-29 22:38:15.903575627 +0000 __pycache__
-rw-rw-r--    1 user user  6560 2026-12-31 09:06:05.936339702 +0000 notes_statement.md
-rw-rw-r--    1 user user  1699 2026-12-29 22:43:02.683788520 +0000 circ.py
-rw-rw-r--    1 user user  1894 2026-12-29 22:43:35.636253384 +0000 classes.py
-rw-rw-r--    1 user user 11303 2026-12-31 09:11:05.759922995 +0000 code_search.md
drwxrwxr-x   14 user user  4096 2026-12-31 09:16:29.559803154 +0000 dl
drwxrwxr-x    2 user user  4096 2026-12-29 22:36:17.829724705 +0000 input
-rw-rw-r--    1 user user  2013 2026-12-29 22:38:59.324236506 +0000 iso.py
-rw-rw-r--    1 user user  3718 2026-12-29 22:42:17.307142898 +0000 margin.py
-rw-rw-r--    1 user user 16607 2026-12-31 12:03:00.884727064 +0000 notes.md
drwxrwxr-x    3 user user  4096 2026-12-31 12:03:00.840726523 +0000 out
-rw-rw-r--    1 user user  4384 2026-12-29 22:44:29.497006581 +0000 notes_plan.md
-rw-rw-r--    1 user user  5528 2026-12-31 09:16:07.739544318 +0000 notes_literature.md
-rw-rw-r--    1 user user  1700 2026-12-29 22:37:21.902739501 +0000 quadlp.py
-rw-rw-r--    1 user user 11185 2026-12-31 12:21:34.584055107 +0000 notes_review.md
drwxrwxr-x    2 user user  4096 2026-12-31 09:15:06.490816050 +0000 runs
-rw-rw-r--    1 user user  1578 2026-12-29 22:38:15.847574768 +0000 simple.py
-rw-rw-r--    1 user user     0 2026-12-31 12:21:34.584055107 +0000 setup_record.json.lock
drwxrwxr-x    4 user user 12288 2026-12-31 12:02:50.960604820 +0000 work

out:
total 4348
drwxrwxr-x 3 user user    4096 2026-12-31 12:03:00.840726523 +0000 .
drwxrwxr-x 8 user user    4096 2026-12-31 12:21:34.584055107 +0000 ..
-rw-rw-r-- 1 user user    3900 2026-12-31 12:02:50.948604672 +0000 README.md
-rw-rw-r-- 1 user user 4364119 2026-12-31 11:57:13.036401084 +0000 certificates.npz
-rw-rw-r-- 1 user user    1174 2026-12-31 12:02:50.868603687 +0000 check_output.txt
-rw-rw-r-- 1 user user    2971 2026-12-31 12:02:50.960604820 +0000 log.md
-rw-rw-r-- 1 user user   19202 2026-12-31 12:02:50.948604672 +0000 proof.md
-rw-rw-r-- 1 user user    3899 2026-12-31 12:03:00.840726523 +0000 summary.json
-rw-rw-r-- 1 user user    2906 2026-12-31 11:36:06.287878675 +0000 sources.md
drwxrwxr-x 2 user user    4096 2026-12-31 11:33:42.070190583 +0000 src
-rw-rw-r-- 1 user user   31710 2026-12-31 11:57:13.056401336 +0
[... 11226 more characters cut ...]
````

## ASSISTANT  2026-12-31T12:21:41

Five points, all text or checker hygiene. I'm reading the relevant code, the #14638 method text and the affected passages before changing anything.

### TOOL CALL Bash  2026-12-31T12:21:42

````
command:
cd /WORK; sed -n 116,246p out/verify.py

description:
Read checker core
````

### TOOL RESULT  2026-12-31T12:21:42

````
def I(x): x=np.asarray(x,float);return (x,x)
def cat(a,b): return np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]])
# ---------- walks ----------
SEQ=['UUUUUU','UUUUUU','UUDDDD','UUDDDD'];PARTY=['tststs','ststst','tsstst','sttsts']
def walktable(kind):
    X,Y=0,0.5
    if PARTY[kind][0]=='s': Y=-0.5
    W=[]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1 if d=='U' else -1
        if p=='t': W.append((X if s>0 else X-1,s));X+=s
        else: W.append((int(round(Y+.5 if s>0 else Y-.5))-1,s));Y+=s
        assert abs(X-Y)==.5
    res=[]
    for a in range(6):
        for b in range(6):
            if PARTY[kind][a]=='t' and PARTY[kind][b]=='s':
                fl=(0 if b>a else -1)+W[b][0]-W[a][0];k=(fl+1)//2;res.append((a,b,W[a][0],W[b][0],fl-2*k,W[a][1]*W[b][1]*(1-2*(k%2))))
    return res   # (t index, s index, shifts, 0: region B' / -1: region B, sign)
TAB=[walktable(k) for k in range(4)]
class Flat:
    """contributions of a list of walks: kind[n], pair[n] (index of the first jump of the pair element or -1), cell[n,6], typ[n,6] (0,1 end types; pair jumps ignored), wt[n]"""
    def __init__(q,N,kind,pair,cell,typ,wt):
        n2=2*N;q.N=N
        assert np.all(np.diff(cell,axis=1)>=0) and np.all(cell[:,5]-cell[:,0]<N) and np.all(cell[:,0]>=0) and np.all(wt>=0)
        eqs=np.diff(cell,axis=1)==0;assert np.all(eqs.sum(1)==(pair>=0));pp=pair>=0;assert np.all(eqs[np.nonzero(pp)[0],pair[pp]])
        q.tri=np.zeros(2*n2);sh=(n2,N,2,2);G=2*n2
        L={k:[] for k in ('R0','R2','T','S','B0p','B2p','BT','BS')};cT=[];cS=[]
        for k in range(4):
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                sel=np.nonzero(kind==k)[0]
                if len(sel)==0: continue
                c=cell[sel];p=pair[sel];w=wt[sel];ia=(c[:,a]+N*sa);jb=(c[:,b]+N*sb);d=(jb-ia)%N;i=ia%n2;j=jb%n2;lo,hi=min(a,b),max(a,b)
                own=(p==lo)&(hi==lo+1);tp=(p>=0)&((p==a)|(p+1==a))&~own;sp_=(p>=0)&((p==b)|(p+1==b))&~own;oth=~own&~tp&~sp_
                if own.any():
                    near=a<b;assert fl==0 and sg==(1 if near else -1);np.add.at(q.tri,i[own]+(0 if near else n2),w[own])
                assert np.all(d[~own]>0)
                te,se=typ[sel,a],typ[sel,b]
                # nearness of the pair element and its factor index (t cell of the pair)
                pi=np.where(p>=0,p,0);first=np.array([ch=='t' for ch in PARTY[k]])[pi];ta=np.where(first,pi,np.minimum(pi+1,5))
                shift=np.zeros(6,int)
                for (a2,b2,sa2,sb2,_,_) in TAB[k]: shift[a2]=sa2
                gi=(c[np.arange(len(sel)),ta]+N*shift[ta])%n2+np.where(first,0,n2)
                D=d if fl==0 else N-d      # B' : s=i+D ; B : s=i-D
                key='R' if fl==0 else 'B'
                m=oth&(p<0);L[key+'0'+('' if fl==0 else 'p')].append((((i*N+D)*4+2*te+se)[m],None,sg*w[m]))
                m=oth&(p>=0);L[key+'2'+('' if fl==0 else 'p')].append((((i*N+D)*4+2*te+se)[m],gi[m],sg*w[m]))
                L['T' if fl==0 else 'BT'].append((((i*N+D)*2+se)[tp],np.where(first,0,1)[tp],sg*w[tp]))
                L['S' if fl==0 else 'BS'].append((((j*N+D)*2+te)[sp_],np.where(first,0,1)[sp_],sg*w[sp_]))
        cc=lambda l:[np.concatenate([x[z] for x in l]) if l and l[0][z] is not None else None for z in range(3)]
        nr=n2*N*4
        a=cc(L['R0']);q.R0=np.bincount(a[0],a[2],nr) if a[0] is not None else np.zeros(nr)
        a=cc(L['B0p']);q.B0=np.bincount(a[0],a[2],nr) if a[0] is not None else np.zeros(nr)
        for nm,ky in (('R2','R2'),('B2','B2p')):
            a=cc(L[ky]);M_=np.zeros((nr,G)) if a[0] is None else np.bincount(a[0]*G+a[1],a[2],nr*G).reshape(nr,G);setattr(q,nm,M_)
        # t (s) in a pair: arrays [near/far][i,D,end type of the partner]
        for nm in ('T','S'):
            a=cc(L[nm]);setattr(q,nm,np.bincount(a[1]*n2*N*2+a[0],a[2],2*n2*N*2).reshape(2,n2,N,2))
            a=cc(L['B'+nm]);w=a[2];ps=lambda s:np.bincount(a[1]*n2*N*2+a[0],np.maximum(s*w,0),2*n2*N*2).reshape(2,n2,N,2);setattr(q,'B'+nm+'p',ps(1));se
[... 7741 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:21:44

````
command:
cd /WORK; ls input dl/g14638; python3 -I - <<'E'
import json
d=json.load(open('input/related_issues.json'))
L=d if isinstance(d,list) else d.get('issues',list(d.values()))
for x in L:
    if isinstance(x,dict) and x.get('number')==14638: print(x.get('created_at'),x['body'][:7000])
E
head -12 out/log.md; ls -la --time-style=full-iso out/src | cut -c30-120; cat work/result_t.json | grep -n "at least four\|New beyond\|Closest"

description:
Read issue 14638 body and log head
````

### TOOL RESULT  2026-12-31T12:21:44

````
dl/g14638:
README.md
proof.md

input:
accepted_results.json
problem.json
proposal_comments.md
proposal_issue.md
related_index.md
related_issues.json
# Log
- 2026-12-29 22:36 UTC. Started. Read the problem entry, the proposal and the source passages.
- 2026-12-29 22:43 UTC. Linear programs over CHSH-saturating strategies done (up to five quadruples per party). No counterexample. Found the walk description of these strategies. First isotropic run was wrong (one sign class missing) and was fixed.
- 2026-12-29 22:44 UTC. Wrote the plan.

## 2026-12-31 09:16 UTC Prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and the web. No public proof of the full disk for all lists was found. Partial results are public: an arc near c=s, the disc of radius 0.99931, and all cases with one list of at most four entries. Three theses (Hirsch, Bowles, Toner) could not be read.

## 2026-12-31 09:16 to 10:10 UTC One-party approach and limit models
Tried laws for one party with the best response of the other. Explicit three-jump laws work in several limits, but an exact response could not be proved. Dead end for a proof.

## 2026-12-31 10:10 to 10:40 UTC Two-party reformulation

096 2026-12-31 11:33:42.070190583 +0000 .
096 2026-12-31 12:03:00.840726523 +0000 ..
796 2026-12-31 11:33:42.070190583 +0000 README.md
342 2026-12-31 11:33:42.066190536 +0000 bundle.py
611 2026-12-31 11:33:42.062190490 +0000 core.py
021 2026-12-31 11:33:42.050190348 +0000 gen.py
090 2026-12-31 11:33:42.054190395 +0000 gen2.py
397 2026-12-31 11:33:42.058190443 +0000 gen3.py
654 2026-12-31 11:33:42.058190443 +0000 genall.py
353 2026-12-31 11:33:42.046190302 +0000 lp3.py
746 2026-12-31 11:33:42.062190490 +0000 ver.py
713 2026-12-31 11:33:42.042190255 +0000 walk_lp.py
730 2026-12-31 11:33:42.046190302 +0000 wcg.py
500 2026-12-31 11:33:42.066190536 +0000 win.py
3:"open_part":"The question whether E is local for all finite lists of angles when both lists have at least four entries, up to and including the boundary c²+s²=1. It is answered here for all ratios min/max of |c|,|s| from @R0@ to 1, and stays open for smaller nonzero ratios near the circle.",
9:"notes":["Method: one-parameter form of both parties, walks on an 8-cycle, exact finite scheme for continuous angles, linear programming certificates checked with interval jets in s/c.","Hypotheses: c²+s² <= 1 and min(|c|,|s|) >= @R0@ max(|c|,|s|), or (c,s) in the convex hull of these arcs with (±1,0),(0,±1). No assumption on the lists.","Open: 0 < min(|c|,|s|) < @R0@ max(|c|,|s|) near the unit circle.","Closest earlier results: issue #14638 has all lists on the arc 10000(C-S) <= C+S, which is contained in the present arcs. Issue #14888 has all lists for c²+s² <= 0.99931², a disc that contains no point of the circle and is not contained in the present region.","New beyond them: points of the unit circle away from |c|=|s| for all finite lists.","The step from the certificate conditions to the theorem is a written proof, not a program check."],
````

### TOOL CALL Bash  2026-12-31T12:22:22

````
command:
cd /WORK; sed -n 246,247p out/verify.py | cut -c1-600; sed -n 279,316p out/verify.py | cut -c1-260; wc dl/g14638/*; grep -n -i "jump\|kernel\|coupl\|spacing\|pattern\|CHSH" dl/g14638/README.md dl/g14638/proof.md | cut -c1-330 | head -45

description:
Read claim 1 code and method of issue 14638
````

### TOOL RESULT  2026-12-31T12:22:22

````
T=T0+hI*T1+IV(0.,up(H*H/2))*T2;eB=up((w.aB@e)*(1+1e-10));top=up(T.h+eB);cap=capix(q.kb.v+hI*q.kb.d+IV(0.,up(H*H/2))*qw.kb.e);assert np.all(cap.l>0);w.lam=float(1+(top/cap.h).max())
        return ok1 and bool(np.all(top<=0))
    for i in range(c0,c0+n2):
        k=(i-c0)//N;m=sum(1 for c in cell if c+1<=i-k*N);x,y=st[m][0]-k,st[m][1]-k
        a=1 if (x%4) in (0.,3.) else -1;b=1 if (y%4) in (.5,3.5) else -1;q=-1 if i>=n2 else 1;f[i%n2]=q*a;g[i%n2]=q*b
    return f,g,st
def claim1():
    ok=True
    # (a) CHSH expression equals 2 at all eight states, (b) net winding -1 mod 4 per 90 degrees
    F=lambda x:1 if (x%4) in (0.,3.) else -1
    G=lambda y:1 if (y%4) in (.5,3.5) else -1
    for x in range(4):
        for y in (x+.5,x-.5): ok&=F(x)*(G(y)-G(y-1))+F(x-1)*(G(y)+G(y-1))==2
    # (c) jump table against jumps read off from f and g on random cells, N=9
    rng=np.random.default_rng(1);N=9;n2=2*N
    for k in range(4):
        X=Y=0
        for d,p in zip(SEQ[k],PARTY[k]):
            if p=='t': X+=1 if d=='U' else -1
            else: Y+=1 if d=='U' else -1
        ok&=(X+1)%4==0 and (Y+1)%4==0
        for _ in range(40):
            c=np.sort(rng.choice(N,6,replace=False))+int(rng.integers(0,n2));f,g,st=signs(k,c,n2);ok&=all(abs(x-y)==.5 for x,y in st)
            df=np.array([(f[(i+1)%n2]*(-1 if i==n2-1 else 1)-f[i])//2 for i in range(n2)]);dg=np.array([(g[(i+1)%n2]*(-1 if i==n2-1 else 1)-g[i])//2 for i in range(n2)])
            E=lambda v,i:v[i%n2]*(-1 if (i//n2)%2 else 1)
            Bp={};B={}
            for i in range(n2):
                for d in range(1,N):
                    v=E(df,i)*E(dg,i+d)
                    if v: Bp[i,d]=v
                    v=E(df,i)*E(dg,i-d)
                    if v: B[i,d]=v
            Tp={};Tb={}
            for (a,b,sa,sb,fl,sg) in TAB[k]:
                i=c[a]+N*sa;d=(c[b]+N*sb-i)%N;key=(int(i%n2),int(d if fl==0 else N-d));dd=Tp if fl==0 else Tb;ok&=key not in dd;dd[key]=sg
            ok&=Tp==Bp and Tb==B
            for a in range(6):   # every jump has zero net weight in B'
                ok&=sum(sg for (x,y,_,_,fl,sg) in TAB[k] if fl==0 and a in (x,y))==0
    return ok
# ---------- enclosures against 50 digit values ----------
   33   509  3867 dl/g14638/README.md
  269  2534 18277 dl/g14638/proof.md
  302  3043 22144 total
dl/g14638/README.md:11:This includes a continuous arc of unequal strengths on the CHSH boundary. The unit vector parallel to $(10001,9999)$ is an endpoint. A shared fair sign gives the required unbiased marginals. The case $(4/5,3/5)$ and the general disk remain unresolved here.
dl/g14638/README.md:15:[The proof](proof.md) uses angular coordinates adapted to the CHSH extrema. It matches a derivative of the desired correlation using sign responses with one, three or nine jumps per half-turn. The uniform distribution on six spacings of fixed sum supplies a small part of the model in which Bob can change h
dl/g14638/README.md:23:[Expected output](check_output.txt) includes exact rational inequalities and switch counts, floating-point spot checks and four negative controls. An enlarged radius failing a sufficient estimate gives no evidence of nonlocality. These checks do not certify the functional identities or the existence of the
dl/g14638/proof.md:11:the kernel $c\cos\alpha\cos\beta+s\sin\alpha\sin\beta$ is local on every finite pair of lists, with unbiased binary outcomes. In this sector the disk condition is also necessary for locality on *all* lists.
dl/g14638/proof.md:19:For necessity, the sum and difference of Bob's unit directions are orthogonal with lengths $2\cos\delta,2\sin\delta$ for $0\le\delta\le\pi/2$. Aligning Alice's two directions with their images under $D=\operatorname{diag}(c,s)$ and optimizing $\delta$ gives $2\sqrt{c^2+s^2}$ by the sum of squared lengths of
dl/g14638/proof.md:21:We will represent the **negative first derivative** of the kernel. A sign function on Alice's side with one jump per half-turn can supply this derivative if the 
[... 5170 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:22:25

````
command:
cd /WORK; diff <(python3 -c "
import re;s=open('work/proof_t.md').read();print(s,end='')") out/proof.md | head -40 | cut -c1-160; grep -n "Section 3\|six jump\|Single walks\|Pair walks\|In B' the contribution\|For each type\|unit densit" work/proof_t.md | cut -c1-200; grep -n "No earlier result\|smallest\|claim 3\|(C5)" work/README_t.md work/proof_t.md | cut -c1-200; cat out/src/README.md | head -20; tail -8 out/sources.md; python3 -c "import mpmath,numpy;print(mpmath.__version__,numpy.__version__)"

description:
Locate the passages to change
````

### TOOL RESULT  2026-12-31T12:22:25

````
7c7
< **Theorem.** Let rho0 = @R0@. If c^2 + s^2 <= 1 and min(|c|,|s|) >= rho0 max(|c|,|s|), then (c,s) is in LOC. Hence LOC contains the convex hull of these arcs 
---
> **Theorem.** Let rho0 = 0.173. If c^2 + s^2 <= 1 and min(|c|,|s|) >= rho0 max(|c|,|s|), then (c,s) is in LOC. Hence LOC contains the convex hull of these arcs
125c125
< **Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [@R0@,1], with @NW@ windows and @NS@ sub-windows. With Section 3 this proves 
---
> **Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [0.173,1], with 47 windows and 110 sub-windows. With Section 3 this proves th
129c129
< By Section 1, LOC contains the convex hull of (+-1,0), (0,+-1) and the arcs. In the first quadrant the arc runs from polar angle phi0 = arctan(@R0@) to 90 deg
---
> By Section 1, LOC contains the convex hull of (+-1,0), (0,+-1) and the arcs. In the first quadrant the arc runs from polar angle phi0 = arctan(0.173) to 90 de
133c133
< For s/c -> 0 the positive part of K near t = s spreads over about log(c/s) scales, at least in the numerical solutions. A fixed grid violates condition (3) on
---
> For s/c -> 0 the positive part of K near t = s spreads over about log(c/s) scales, at least in the numerical solutions. A fixed grid violates condition (3) on
40:Let (X,Y) be a state with X an integer, Y a half-integer, |X - Y| = 1/2, both taken mod 4. Put f = +1 for X in {-1,0} and f = -1 for X in {1,2}. Put g = +1 for Y in {-1/2,1/2} and g = -1 for Y in {
63:For each type, the list of pairs (jump of f, jump of g), their region and the sign of df dg/4 is computed in `verify.py` (function `walktable`). CLAIM 1 compares this table with the jumps of the fu
67:Fix a grid 0 = theta_0 < theta_1 < ... < theta_N = 90 deg, extended by theta_{i+N} = theta_i + 90. Cell i is (theta_i,theta_{i+1}). Indices of cells are taken mod 2N for the pair (t,s) up to the co
97:**Single walks.** A type in {Z,Y,A,A'}, six different increasing cells c_0 < ... < c_5 with c_5 - c_0 < N and six end types e_0,...,e_5. The jumps are independent, with density p^{e} (jumps of f) o
99:**Pair walks.** The same, except that two consecutive jumps of different letters lie in the same cell. If f jumps first, their joint measure is K/4 on N_i (total mass mu_i, not normalised). If g ju
101:In B' the contribution of a walk to E[df dg]/4 is a sum of signed products of the marginals. A product of two unpaired jumps gives +-W mu p^e q^f. A paired f-jump with an unpaired g-jump gives +-W
125:**Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [@R0@,1], with @NW@ windows and @NS@ sub-windows. With Section 3 this proves the theorem for c >= s > 0, c^2 + s^2 
work/README_t.md:11:3. (Main claim, proof plus interval check.) The certificate conditions (C1) to (C5) of `proof.md` hold for every s/c in [@R0@,1]. By the written proof this gives the theorem.
work/README_t.md:33:New here: points on the unit circle itself away from |c| = |s|, for all finite lists. No earlier result is used in the proof.
work/proof_t.md:11:The proof has a written part (Sections 1 to 6) and a finite part. The finite part consists of the inequalities (C1) to (C5) of Section 5, checked by `verify.py` in interval arithmet
work/proof_t.md:109:(C5) all weights W and y are nonnegative.
work/proof_t.md:121:**Sub-windows.** r is affine in the vector z(rho) = (k on B', mu), because mu' = mu + sum kap, and it is affine in x. On a sub-window [ra,rb] with centre rm and half width H the pr
work/proof_t.md:125:**Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [@R0@,1], with @NW@ windows and @NS@ sub-windows. With Section 3 this proves the theorem for c >= s
Search programs for the certificates. They are not needed for the check. They expect to lie in a folder `work` below the current directory (`sys.path` entry in each file).
- `walk_lp.py`, `wcg.py`, `lp3.py`: walk tables, kernel on the grid, linear program
[... 1553 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:23:08

````
command:
cd /WORK; cp -r out work/out_before_review; python3 - <<'E'
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/verify.py',[
("W=P[a];assert W.dtype==np.int64 and W.min()>=0 and W.max()<2**44\n",
 "W=P[a];assert W.dtype==np.int64 and W.min()>=0 and W.max()<2**44\n            assert 9*sum(int(x) for x in W)<2**53   # a walk has 9 jump pairs: every partial sum in Flat is a multiple of the unit below 2^53 units, so R2,T,S,B2,BT,BS,tri are exact\n"),
("w.L.append(L);w.M.append(R2[:,:n2]+R2[:,n2:])",
 "w.L.append(L);w.M.append(R2[:,:n2]+R2[:,n2:])\n            assert 1.+(np.abs(R2).sum(1)).max()+np.abs(f.T).max()+np.abs(f.S).max()<2.**12   # all partial sums in L and M are multiples of 2^-40 below 2^13, so L and M are exact"),
("rn=max((np.abs(w.L[a])@kw+np.abs(w.M[a])@mm+w.As[a].abs()).max() for a in (0,1))*2",
 "rn=max((np.abs(w.L[a])@kw+np.abs(w.M[a])@mm+w.As[a].abs()).max() for a in (0,1));rn=float(up(rn*(1+(w.E+2*n2+10)*2*E16)))   # outward: sums of at most E+2*n2+1 nonnegative products"),
("w.neg=((c.l+ymin)[ac]/ymin[ac]).min()","w.neg=float(dn(dn(dn(c.l+ymin)[ac])/ymin[ac]).min())"),
("w.lam=float(1+(top/cap.h).max())","w.lam=float(up(1+up(top/cap.h).max()))"),
("lam=0.;neg=9.;ns=0;keep=[]","lam=0.;neg=9.;dl=0.;ns=0;keep=[]"),
("neg=min(neg,g);ns+=m\n","neg=min(neg,g);ns+=m;dl=max(dl,w.del_) if o else 9.\n"),
("largest use of capacity <= %.4f'%(","largest use of capacity <= %.4f, every corrected single walk weight >= %.4f times its uncorrected value, Neumann constant d <= %.1e'%("),
("np.ceil(lam*1e4)/1e4))","np.ceil(lam*1e4)/1e4,np.floor(neg*1e4)/1e4,up2(dl)))"),
("def main():\n","def up2(x):\n    \"\"\"x rounded up to two significant digits\"\"\"\n    u=10.**(math.floor(math.log10(x))-1);return (math.floor(x/u)+1)*u\ndef main():\n"),
("import sys,time,itertools\n","import sys,time,math,itertools\n"),
])
ed('work/proof_t.md',[
("A walk is a choice of six jump positions in one window of length 90 deg and an order of steps +-1 of X (jump of f, letter t) and of Y (jump of g, letter s)",
 "A walk is a choice of six step positions in one window of length 90 deg and an order of steps +-1 of X (letter t) and of Y (letter s)"),
("In all four cases X and Y change by -1 mod 4 over the window, so the extension is consistent.",
 "In all four cases X and Y change by -1 mod 4 over the window, so the extension is consistent.\n\n**From steps to jumps.** A step of X is a jump of f only in every second quarter turn. Suppose X steps between L and L + 1 (up or down) at the position t of the window. At t + 90 m it steps between L - m and L - m + 1. The value of f changes between 0 and 1 and between 2 and 3, and it does not change between -1 and 0 or between 1 and 2. So f jumps at t + 90 L and at its translates by 180 deg, and it does not jump at t + 90 (L + 1). In the same way, if Y steps between M + 1/2 and M + 3/2 at the position s of the window, then g jumps at s + 90 M and at its translates by 180 deg, and nowhere else at s mod 90. We call L and M the shifts of the steps. So each step gives exactly one jump per half turn, and each pair (step of X, step of Y) gives exactly one pair of jumps in B' or B, up to a common translation by 180 deg.\n\n"),
("For each type, the list of pairs (jump of f, jump of g), their region","For each type, the list of pairs (jump of f, jump of g), the shifts L and M, the region of each pair"),
("**Single walks.** A type in {Z,Y,A,A'}, six different increasing cells c_0 < ... < c_5 with c_5 - c_0 < N and six end types e_0,...,e_5. The jumps are independent, with density p^{e} (jumps of f) or q^{e} (jumps of g) in their cells.",
 "**Where the densities are taken.** The cells c_0,...,c_5 of a walk are the cells of its steps. The jump that belongs to step k sits in cell c_k + N L_k (step of X with shift L_k) or c_k + N M_k (step of Y with shift M_k), with indices mod 2N. The law of a walk is prescribed for these jumps. So the density is p_i^e with i = c_k + N L_k, or q_j^e with j = c_k + N M_k. The position of the step is the position of the jump moved back by 90 L_k or 90 M_k degrees. This matters, because p_{i+N}^e is not the translate of p_i^e by 90 deg. The order of the steps depends only on their cells, and for a pair element only on which of the two comes first, so it is not affected.\n\n**Single walks.** A type in {Z,Y,A,A'}, six different increasing cells c_0 < ... < c_5 with c_5 - c_0 < N and six end types e_0,...,e_5. The jumps are independent, with density p^{e} (jumps of f) or q^{e} (jumps of g) in the cells where they sit."),
("**Pair walks.** The same, except that two consecutive jumps of different letters lie in the same cell. If f jumps first, their joint measure is K/4 on N_i (total mass mu_i, not normalised). If g jumps first, it is -K/4 on F_i (total mass mu'_i).",
 "**Pair walks.** The same, except that two consecutive steps of different letters lie in the same cell c. Put i = c + N L with the shift L of the step of X. If X steps first, then by the table the shifts L and M agree mod 2, so the two jumps form a point of N_i up to a translation by 180 deg, and their joint measure is K/4 on N_i (total mass mu_i, not normalised). If Y steps first, then L and M differ by an odd number, the two jumps form a point of F_i, and their joint measure is -K/4 on F_i (total mass mu'_i)."),
("Consecutive jumps of different letters with f first have sign + in B' (near), with g first sign - in B' (far), by the table.",
 "Consecutive steps of different letters with X first give a pair of sign + in B' (near), with Y first a pair of sign - in B' (far), by the table. The program asserts this for every pair element."),
("**Windows.**","The matrices of these conditions have entries that are sums of at most nine signed weights per walk. The weights are multiples of 2^-40. The program asserts that all partial sums stay below 2^53 units, so these matrices are exact in double precision.\n\n**Windows.**"),
])
s=open('work/proof_t.md').read()
i=s.index("**Result of the check.**");j=s.index("With Section 3 this proves",i)
s=s[:j]+"The largest use of capacity in (C4) is at most @CAP@ of k. Every single walk weight that is corrected stays at least @NEG@ times its uncorrected value, so (C5) holds with this margin. The constant d of Lemma 5 is at most @DEL@. "+s[j:]
open('work/proof_t.md','w').write(s)
ed('work/README_t.md',[("No earlier result is used in the proof.",
"No earlier result is used in the proof.\n\nOverlap of method with issue #14638: that proof also uses coordinates adapted to the CHSH extrema, matches a derivative of the correlation, and uses sign patterns with one, three or nine jumps per half turn, with a coupling of six spacings. The strategies used here (one or three jumps of each party per half turn) are of the same kind. The difference is the way the measure is found and checked. Here it is a mixture on a finite grid, with pair elements that carry the exact kernel near the diagonal and with stored certificates for intervals of s/c. This works far from |c| = |s|, where the explicit laws of #14638 are not claimed to work.")])
ed('work/result_t.json',[("when both lists have at least four entries","when both lists have at least five entries (one list with at most four entries is covered by Zenodo 25638210 and issue #14906)"),
('"New beyond them: points','"Overlap of method: issue #14638 also uses coordinates adapted to CHSH, a derivative of the kernel and sign patterns with few jumps per half turn. New in the method are the finite grid with exact pair elements and the certificates for intervals of s/c, which work far from |c|=|s|.","New beyond them: points'),
])
ed('work/fin.py',[("import numpy as np\n","neg=re.search(r'weight >= ([\\d.]+) times',L).group(1);dl=re.search(r'Neumann constant d <= (\\S+)',L).group(1)\nimport numpy as np\n"),("V={'R0':R0,","V={'NEG':neg,'DEL':dl,'R0':R0,")])
ed('out/src/README.md',[("the interval test (same code as in `verify.py`)","the interval test used during the search (an earlier copy of the one in `verify.py`)")])
E
sed -i 's/mpmath (check), scipy with HiGHS/mpmath 1.4.1 (check), scipy 1.18.1 with HiGHS/' work/result_t.json
grep -n "four entries\|four settings" work/README_t.md | cut -c1-160
cd out; nohup python3 -I verify.py > ../work/check_rev.txt 2>&1; echo exit $?; cut -c1-420 ../work/check_rev.txt; date -u

description:
Apply all review fixes and rerun the full checker

timeout:
600000
````

### TOOL RESULT  2026-12-31T12:28:30

````
31:- Public issue #14906 and S. Putumbaka, Zenodo 25638210: one list with at most four entries.
exit 0
CLAIM 1: PASS  jump table of the four walk types agrees with directly built sign functions, CHSH expression is 2 at all states, zero net of every jump in B'
CLAIM 2: PASS  interval enclosures of k, mu, mu', their first two derivatives and the end ratios contain the 50 digit values (324 of 324 tests)
  window 1 of 47: s/c in [0.172785, 0.175616], N=14, 7 sub-windows, 27 s
  window 11 of 47: s/c in [0.206171, 0.212532], N=13, 5 sub-windows, 196 s
  window 21 of 47: s/c in [0.289048, 0.3], N=12, 2 sub-windows, 265 s
  window 31 of 47: s/c in [0.401691, 0.416618], N=11, 2 sub-windows, 294 s
  window 41 of 47: s/c in [0.615572, 0.659754], N=9, 3 sub-windows, 313 s
CLAIM 3: PASS  certificate conditions (C1)-(C5) hold for every s/c in [0.173, 1]: 47 windows, 109 sub-windows, largest use of capacity <= 0.9985, every corrected single walk weight >= 0.0001 times its uncorrected value, Neumann constant d <= 5.8e-08
CLAIM 4: PASS  floating point rebuild at the grid nodes for 9 values of s/c: max |E - sum w f g^T| = 1.5e-11, smallest weight 0.0e+00, |sum of weights - 1| = 2.8e-14
CLAIM 5: PASS  negative controls rejected: one pair weight changed by 2^-40, certificate used for s/c too small by 30 percent, single walk weights multiplied by 40: [True, True, True]
time 322 s
Thu Dec 31 12:28:30 UTC 2026
````

## ASSISTANT  2026-12-31T12:28:35

All five claims pass with exit code 0, and the new exactness assertions hold for all 47 windows. Now regenerating the deliverables, logging the revision and repeating the public issue check.

### TOOL CALL Bash  2026-12-31T12:28:43

````
command:
cd /WORK; cp work/check_rev.txt out/check_output.txt; rm -rf out/__pycache__ ; python3 work/fin.py 0.173
cat >> out/log.md <<'E'

## 2026-12-31 12:21 to 12:29 UTC Revision after an independent review
The review found no error in the theorem. All points it listed were changed.
1. The proof did not say that a step of X or Y is a jump of f or g only in every second quarter turn, and that the density is taken in the cell where the jump sits. Sections 3 and 5 now define the shifts and say this. The program already worked this way, so no certificate changed.
2. The overlap of method with public issue #14638 is now named in the README and in the result file.
3. The open part is stated for lists with at least five entries on both sides, because one list with at most four entries is covered by earlier results.
4. The checker now asserts that the matrices built from the dyadic weights are exact, rounds the residual bound of Lemma 5 outward, and prints the margin of (C5) and the Neumann constant.
5. The README keeps the statement that the region is incomparable with the disc of issue #14888 and that the whole question stays open.
Rerun of the checker: 47 windows, 109 sub-windows, all five claims pass, exit code 0, 322 s.
E
sed -i 's#^- \(https://github.com/OpenRSI-Foundation/physics-commons/issues/14888 and .*\)$#- \1\n- https://github.com/OpenRSI-Foundation/physics-commons/issues/14638 : README and proof text read again for the comparison of the method (coordinates, sign patterns, coupling of six spacings).#' out/sources.md
echo "## 12:29 REVISION after review: all 5 points fixed, checker rerun, all pass. Old version in work/out_before_review." >> notes.md
python3 -I /TOOLS/list_issues.py PC-91359 --comments 13201 2>&1 | grep -c "^#1"; python3 -I /TOOLS/list_issues.py PC-91359 2>&1 | grep "^#\|name PC" | cut -c1-120
python3 - <<'E'
import json,re
r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),r['software']);print(r['open_part']);print(len(re.findall(r'[.!?](?:\s|$)',r['result'])))
E
grep -c ";" out/*.md out/summary.json out/src/README.md; grep -n "@[A-Z]" out/*.md out/summary.json; grep -n -i "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|grade" -r out --include=*.md --include=*.json --include=*.py | head; grep -n "14638" out/sources.md | cut -c1-140; grep -n "From steps\|Where the dens\|Result of the check" out/proof.md | cut -c1-420; ls out

description:
Regenerate deliverables and run final consistency checks
````

### TOOL RESULT  2026-12-31T12:28:45

````
{'NEG': '0.0001', 'DEL': '5.8e-08', 'R0': '0.173', 'NW': '47', 'NS': '109', 'CAP': '0.9985', 'TM': '6', 'NR': '9', 'PHI': '0.1714', 'COS': '0.9963', 'FR': 'more than 78', 'NA': '9', 'NB': '14'} 96
3
#14906 by misterjac, 2026-12-30T09:43:00Z, labels type:solution,no-checker,accepted
#14888 by ing-mattioni, 2026-12-30T09:04:39Z, labels solution,type:solution,no-checker,accepted
#14638 by gitchw, 2026-12-30T04:00:09Z, labels type:solution,no-checker,accepted
3 issue(s) name PC-91359
[setup value] partial result 96 Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (check), scipy 1.18.1 with HiGHS (search only)
The question whether E is local for all finite lists of angles when both lists have at least five entries (one list with at most four entries is covered by Zenodo 25638210 and issue #14906), up to and including the boundary c²+s²=1. It is answered here for all ratios min/max of |c|,|s| from 0.173 to 1, and stays open for smaller nonzero ratios near the circle.
7
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
out/summary.json:0
out/src/README.md:0
14:- https://github.com/OpenRSI-Foundation/physics-commons/issues/14638 with https://github.com/gitchw/physics-commons-contributions/tree/47
23:- https://github.com/OpenRSI-Foundation/physics-commons/issues/14638 : README and proof text read again for the comparison of the method 
49:**From steps to jumps.** A step of X is a jump of f only in every second quarter turn. Suppose X steps between L and L + 1 (up or down) at the position t of the window. At t + 90 m it steps between L - m and L - m + 1. The value of f changes between 0 and 1 and between 2 and 3, and it does not change between -1 and 0 or between 1 and 2. So f jumps at t + 90 L and at its translates by 180 deg, and it does not jump 
101:**Where the densities are taken.** The cells c_0,...,c_5 of a walk are the cells of its steps. The jump that belongs to step k sits in cell c_k + N L_k (step of X with shift L_k) or c_k + N M_k (step of Y with shift M_k), with indices mod 2N. The law of a walk is prescribed for these jumps. So the density is p_i^e with i = c_k + N L_k, or q_j^e with j = c_k + N M_k. The position of the step is the position of the
133:**Result of the check.** CLAIM 3 reports that (C1) to (C5) hold for every rho in [0.173,1], with 47 windows and 109 sub-windows. The largest use of capacity in (C4) is at most 0.9985 of k. Every single walk weight that is corrected stays at least 0.0001 times its uncorrected value, so (C5) holds with this margin. The constant d of Lemma 5 is at most 5.8e-08. With Section 3 this proves the theorem for c >= s > 0, 
README.md
certificates.npz
check_output.txt
log.md
proof.md
summary.json
sources.md
src
verify.py
````

## ASSISTANT  2026-12-31T12:28:49

Done.
