# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91163. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T10:19:31 to 2026-12-27T10:41:41.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T10:19:32

[Instruction text removed. It starts the work on PC-91163 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T10:19:34

````
command:
cd /WORK/PC-9010416; date -u; ls -la . input out 2>/dev/null | head -50; wc *.md input/*; cat notes_plan.md | head -150; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-27T10:19:34

````
Sun Dec 27 10:19:34 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 10:19 .
drwxrwxr-x 823 user user 36864 Dec 27 10:18 ..
-rw-rw-r--   1 user user  7348 Dec 27 09:58 notes_statement.md
-rw-rw-r--   1 user user 10300 Dec 27 10:15 code_search.md
drwxrwxr-x   8 user user  4096 Dec 27 10:19 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:50 input
drwxrwxr-x   2 user user  4096 Dec 27 09:58 out
-rw-rw-r--   1 user user  4104 Dec 27 09:58 notes_plan.md
-rw-rw-r--   1 user user  5361 Dec 27 10:19 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 10:17 runs
drwxrwxr-x   3 user user  4096 Dec 27 10:19 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 09:50 .
drwxrwxr-x 7 user user 4096 Dec 27 10:19 ..
-rw-rw-r-- 1 user user    2 Dec 27 09:50 accepted_results.json
-rw-rw-r-- 1 user user 6498 Dec 27 09:50 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 09:50 proposal_comments.md
-rw-rw-r-- 1 user user 6311 Dec 27 09:50 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 09:50 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 09:50 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 09:58 .
drwxrwxr-x 7 user user 4096 Dec 27 10:19 ..
-rw-rw-r-- 1 user user 1160 Dec 27 10:19 log.md
-rw-rw-r-- 1 user user 1440 Dec 27 10:19 sources.md
   71  1226  7348 notes_statement.md
   67   254 10300 code_search.md
   54   713  4104 notes_plan.md
   34   874  5361 notes_literature.md
    0     1     2 input/accepted_results.json
    8   669  6498 input/problem.json
   14   140   856 input/proposal_comments.md
   81   705  6311 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  474  6721 53790 total
[setup line removed]

## Main target
Theorem. s_c = (sqrt3-1)/sqrt2 =: s0. So the answer to the "in particular" question is yes.
(a) s(P) <= s0 implies Delta_k >= 1/|P_{M-1}-P_0| > 0 for all k, all v, all t > 0 (in the proposers' note, to be re-proved in our text with credit).
(b) NEW: for every s > s0 there is a finite chain with s(P) < s, gates v_i = -1/2 sum_j w_ij and small t > 0 with Delta_{M/2} < 0.

## What counts as settled
A written proof of (b), a checked proof of (a), and a fast script that checks the coefficient identities and the constants.
The problem asks for "a universal inequality and examples approaching its endpoint". (a) and (b) are exactly that.

## Routes
Route 1 (best). Periodic two-slope chain, long centre bond. Full proof sketch in notes_statement.md. Steps:
1. Lower bound (a): known (note, sections 3 to 7). I read it line by line and found no gap.
2. Rewrite energy as sum over bond pairs a_{ll'} (h_l-h_l')^2 with height parity: routine (identity checked numerically).
3. Signs of a_{ll'}: only active-active pairs across the centre can be negative: routine, asymptotics worked out.
4. Every balanced occupation costs more than the reference: argument found (two cases), routine to write.
5. End charge terms are O(1/N), so N to infinity at fixed eps removes them: routine.
6. Small positive hopping: known (continuity of eigenvalues).
No open step remains that I can see. Work left is explicit constants and careful writing.
Route 2. Hierarchical chain as in the 110-site array, with a transfer certificate at every scale. Open: uniform certificate. Not needed.
Route 3. A better universal bound above s0. Ruled out by Route 1.

## Probe
- scripts/probe_pe
[... 2372 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:19:35

````
command:
cd /WORK/PC-9010416; python3 -I /TOOLS/list_issues.py PC-9010416 | head -40
````

### TOOL RESULT  2026-12-27T10:19:35

````
0 issue(s) name PC-9010416
````

### TOOL CALL Bash  2026-12-27T10:19:38

````
command:
cd /WORK/PC-9010416; cat notes_statement.md; echo =======; cat notes_literature.md
````

### TOOL RESULT  2026-12-27T10:19:38

````
# Brief: prove s_c = s0 = (sqrt3-1)/sqrt2 = 0.5176380902

## Exact statement
M>=2 planar sites P_i=(x_i,y_i), i=0..M-1, x_{i+1}>x_i. s(P)=max_i |y_{i+1}-y_i|/(x_{i+1}-x_i). w_ij=1/|P_i-P_j| (chord distance, prefactor 1).
H = -sum t_i(c_i^+ c_{i+1}+h.c.) + sum v_i n_i + sum_{i<j} w_ij n_i n_j, spinless, v_i any real, t_i > 0 any. No minimum spacing.
E_k = lowest energy with k particles, E_0=0. Delta_k=E_{k-1}+E_{k+1}-2E_k, 1<=k<M. s_c = inf of s(P) over all data with some Delta_k<0.
"Determine s_c. In particular, is s_c=(sqrt3-1)/sqrt2?" Success = universal inequality plus examples approaching the same endpoint.

## Bar
s0 <= s_c < 0.519355 (input/proposal_issue.md, and dl/note/proof.md section 7 for the lower side, 9 to 15 for the 110-site upper side).
Openness quotes: proof.md section 1 "We do not know if it is sharp.", section 17 "The open issue is whether one can push a strict counterexample down
to every slope budget above $s_0$, or prove a stronger universal bound".

## Lower side (known, re-prove shortly with credit to the note)
s0=tan(th0), 2 th0=arctan sqrt2. Pad w by zero outside. a_ij=w_ij-w_{i-1,j}-w_{i,j+1}+w_{i-1,j+1}. Interior a_ij = integral over the bond before i and the
bond after j of (3(u.e)(v.e)-u.v)/r^3 = cos A cos B (2-tan A tan B)/r^3 with |A|,|B|<=2 th0, so a_ij>=0. One-sided differences are >=0 (acute angle).
Pair energy = sum a_ij C(N_ij,2). Heights h (k-1) and q (k+1): u=min(h+1,q), v=max(h,q-1). Sorting lowers sums of squares and of |differences|, and the full
interval saves one unit w_{0,M-1}. Four functions theorem on all time slices of Tr K^p gives Z_{k-1}Z_{k+1} <= exp(-beta w_{0,M-1}) Z_k^2.
Hence Delta_k >= w_{0,M-1} > 0. Read in full, no gap found. Transfer device from arXiv:2611.40980 section 2.2.

## Upper side (NEW, our proof)
Reduction. t=0, v_i=-1/2 sum_j w_ij, sigma=2n-1: energy = (1/4) sum_{i<j} w sigma sigma + const. M even, k=M/2 means sum sigma=0. States with sum sigma=+-2
have equal energy under flip. If some sigma_ref with sum 2 has lower energy than EVERY sigma with sum 0, then Delta_{M/2}<0 at t=0, and by continuity for small t>0.

Height form. Bonds l=0..M (l=0 and l=M are the two outer half-lines). h_l = sum of sigma over sites before l, so |h_{l+1}-h_l|=1.
With a_{ll'} the double difference above (coefficient of the interval between bonds l<l', only l'-l>=2), sum_{i<j} w sigma sigma = (1/2) sum_{l<l'} a_{ll'} (h_l-h_l')^2 + const.
(sum over i<j. Checked numerically in scripts/probe_full.py.) Let E(h) = sum a (h_l-h_l')^2.

Geometry. th slightly above th0. v=(cos th, sin th), u=(cos th,-sin th). Inactive bonds = v (length 1). Active bonds = eps*u. Centre bond = inactive, length 2,
centred at 0. Each side: active, inactive, active, inactive, ... , N active and N inactive bonds, then the outer half-line, which counts as active.
M=4N+2. All slopes are +-tan th. Period omega=v+eps u. th is FIXED BY 3(u.omega/|omega|)^2-1 = kappa = C eps^2, C=3/2.
Then th -> th0 from above as eps -> 0: tan th = s0 + 0.516 eps + ..., (numbers: eps .1 -> .5669, .05 -> .5429, .02 -> .5279, .01 -> .5228, .005 -> .52022).

Reference: h=0 on inactive bonds, h=-1 on active left bonds, +1 on active right bonds (outer half-lines included). Sum sigma = 2.
E(ref) = S_AI + 4 X, S_AI = sum of all active-inactive a, X = sum of a over active pairs across the centre.

Signs. AI and II coefficients are all positive (AI: tan A tan B <= tan^2 th < 2. Adjacent II = 1/eps - 2/|eps u+v| + 1/|eps u+2v|, about 1/eps, the corner part of
the integrand is negative but the integral is positive. Farther II are clear.) Half-line with a same-side bond: positive, first difference of 1/r.
Same-side active pairs n periods apart: a(n)=eps^2[kappa/(n|om|)^3 + (eps^2/12) d_u^4(1/r) + ...], d_u^4(1/r)=24 P4(cos)/r^5 = -9.33/r^5 at cos^2=1/3.
So a(n) >= c eps^4/n^3 > 0 for C=3/2 (since 9.33/12=0.78), and J = min nearest same-side active coupling = 0.72 eps^4 (the one with the half-line is ~eps, larger).
Cross active pairs (k-th left, l-
[... 8716 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:19:39

````
command:
cd /WORK/PC-9010416; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',v)
"; echo ====; cat input/proposal_issue.md input/proposal_comments.md; cat out/log.md out/sources.md; ls -R dl scripts runs | head -60; head -40 code_search.md
````

### TOOL RESULT  2026-12-27T10:19:39

````
## no : 9010416
## id : PC-9010416
## title : [Newly posed problem] How far can a spinless Coulomb chain bend before a negative addition gap becomes possible?
## type : pending proposal
## proposal_issue : 10416
## note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
## statement : ### Origin

Newly posed from my own research

### Field

Condensed matter — electron addition and charge skipping in an open array.

### Statement

Take $M\ge2$ sites $P_i=(x_i,y_i)$ in a plane, numbered from $0$ with $x_{i+1}>x_i$. Define
$$
 s(P)=\max_{0\le i<M-1}\frac{|y_{i+1}-y_i|}{x_{i+1}-x_i}.
$$
Use spinless fermion operators, $n_i=c_i^\dagger c_i$, and Coulomb prefactor one. Let
$$
 H=-\sum_{i=0}^{M-2} t_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)
       +\sum_i v_i n_i+\sum_{i<j}\frac{n_i n_j}{|P_i-P_j|}.
$$
The $v_i$ are arbitrary real site energies and $t_i$ arbitrary strictly positive hopping amplitudes, independent of geometry. The open-chain order controls hopping; the **chord distance** controls every pair repulsion. There is no fixed minimum spacing.

Let $E_k$ be the lowest energy in the $k$-particle sector with $E_0=0$. Define $s_c$ as the infimum of $s(P)$ over all these arrays and parameters with
$$
 \Delta_k=E_{k-1}+E_{k+1}-2E_k<0
$$
for at least one $1\le k<M$.

**Determine $s_c$. In particular, is $s_c=(\sqrt3-1)/\sqrt2$?**

### Best known result

Our accompanying note for review gives
$$
    (\sqrt3-1)/\sqrt2\ \le\ s_c\ <\ 0.519355 .
$$
Up to the lower endpoint we obtain $\Delta_k\ge 1/|P_{M-1}-P_0|$, extending the straight-chain comparison of [Carvalho Corso, §2](https://arxiv.org/abs/2611.40980v1). At the upper end we give integer coordinate data for 110 sites. With $v_i=-\tfrac12\sum_{j\ne i}|P_i-P_j|^{-1}$ and all $t_i=10^{-11}$ in the specified units, the 55-electron state lies strictly above the mean of the 54- and 56-electron energies.

### What has been tried

Decomposing the interaction over consecutive intervals gives a sufficient angular condition. We combine it with shifted sorting of occupation heights and a trace comparison. A coefficient can turn negative immediately beyond the stated endpoint, but that alone does not give a negative spectral gap. On the construction side we varied bond lengths and slopes starting from the [six-site geometry of Di Marino, Lewin and Nenna](https://arxiv.org/abs/2409.08632v3). Testing prefix comparisons alone did not certify the larger examples. A symmetric pair reduction and a bound covering all cuts do certify one, but do not give a sequence approaching the lower endpoint.

### Why it matters

For $\Delta_k<0$, no chemical potential makes $k$ a ground-state count. The threshold would quantify how much geometric bending is needed for repulsion alone to permit this failure of sequential charging in a gated path. This differs from [PC-582](https://openrsi.foundation/openrsi-physics/commons/p/PC-000582/) and [PC-1320](https://openrsi.foundation/openrsi-physics/commons/p/PC-001320/), which address continuum systems.

### How an answer can be checked

A determination needs a universal inequality and examples approaching its endpoint. A solver could give certified bounds with a common limit. The note includes an integer verifier using 5,995 Coulomb weights and an independent 384-bit check by minimum cuts. The hopping estimate compares the sector energies by operator norm. Changed slopes and incorrect transfer values are negative tests. The general geometric and quantum inequalities need expert review.

### Sources

[Di Marino, Lewin and Nenna, §4](https://doi.org/10.1021/acs.jpca.4c06345) · [Grand-canonical optimal transport, §5](https://arxiv.org/abs/2201.06859v4) · [Carvalho Corso, Theorem 2.1](https://arxiv.org/abs/2611.40980v1) · [Ahlswede and Daykin](https://doi.org/10.1007/BF00536201) · [Goel, preprint v4, §3.1 on site energies](https://doi.org/10.5281/zenodo.25451942). The slope threshold is newly pos
[... 18513 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:19:42

````
command:
cd /WORK/PC-9010416; grep -n "^#" dl/note/proof.md | head -40; n=$(grep -n "^## 9\|^# 9\|9\. " dl/note/proof.md | head -1 | cut -d: -f1); echo $n; sed -n '1,330p' dl/note/proof.md | cut -c1-1500
````

### TOOL RESULT  2026-12-27T10:19:43

````
1:# How straight must a Coulomb array be?
6:## 1. A threshold for charge skipping
22:## 2. Definition
44:## 3. Electrostatic energy on consecutive intervals
70:## 4. A comparison with a strict surplus
92:## 5. Summing a pointwise inequality
110:## 6. Nearest-neighbor hopping
127:## 7. A uniform charging gap
151:## 8. Where the interval argument breaks
168:## 9. Gates and an integer array
194:## 10. Certified weight arithmetic
217:## 11. Opposite signs within close pairs
238:## 12. The reduced signs
266:## 13. The energy of a disagreement set
287:## 14. One certificate for all nonempty cuts
318:## 15. A strictly positive hopping example
335:## 16. Independent verification
347:## 17. What remains to be proved
359:## 18. Related work
168
# How straight must a Coulomb array be?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. Newly posed question on electron addition. Partial results for review.

## 1. A threshold for charge skipping

Consider an open chain of spinless fermion sites embedded in a plane. Hopping is between successive sites only; electrostatic repulsion uses the ordinary **chord** distance between every pair. How narrow a cone must contain all forward bonds to guarantee convexity of the lowest energy as a function of particle number, for every choice of site energies and positive hopping amplitudes?

We measure bending by the maximum absolute slope in a coordinate frame with positive horizontal bond increments. For the threshold $s_c$ defined in §2 our results are
$$
       \frac{\sqrt{3}-1}{\sqrt 2}\ \le\ s_c\ <\ 0.519355 .
$$
The left side is about $0.517638$. We do not know if it is sharp.

On the positive side we obtain a lower bound on the addition gap even with nonuniform hopping, by a decomposition over consecutive intervals followed by a comparison of paths in occupation space. On the negative side we supply integer data for a symmetric 110-site array and verify the energetics for **all** occupations without listing $2^{110}$ vectors. The nonconvexity survives strictly positive hopping.

This model isolates the role of geometry in an ordered array. The construction has a large range of distances, and our hopping parameters and gates are independent controls. It is not a prediction about the equilibrium geometry or ionization energies of a particular molecule.

\newpage

## 2. Definition

Take $M\ge2$ sites $P_i=(x_i,y_i)$, indexed from $0$ to $M-1$, with $x_{i+1}>x_i$. Set
$$
 s(P)=\max_{0\le i<M-1}\frac{|y_{i+1}-y_i|}{x_{i+1}-x_i},
 \qquad w_{ij}=|P_j-P_i|^{-1}\quad (i\ne j).
$$
Use the standard spinless fermionic creation and annihilation operators and $n_i=c_i^\dagger c_i$. In units with Coulomb prefactor one take
$$
 H=-\sum_{i=0}^{M-2} t_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)
       +\sum_i v_i n_i+\sum_{i<j} w_{ij}n_i n_j ,
$$
where $t_i>0$ and $v_i\in\mathbb R$. Denote the ground energy in the $k$-particle sector by $E_k$; $E_0=0$. For $1\le k<M$ let
$$
            \Delta_k=E_{k-1}+E_{k+1}-2E_k .
$$
Define $s_c$ as the infimum of $s(P)$ over all finite arrays and choices above with some $\Delta_k<0$. **Determine $s_c$.** In particular, is it the lower endpoint in §1?

If $\Delta_k<0$, no chemical potential can make $k$ minimize $E_l-\mu l$ even against just its two neighbors. We focus on this strict failure, not a tie. The set of slope budgets permitting failure is upward closed. By continuity of finite matrix eigenvalues, a strict failure at positive slope persists after a sufficiently small uniform vertical compression. Thus a positive infimum, if finite, does not admit a strict failure at the endpoint itself.

\newpage

## 3. Electrostatic energy on consecutive intervals

Put $s_0=(\sqrt3-1)/\sqrt2=\tan(\tfrac12\arctan\sqrt2)$. Suppose $s(P)\le s_0$. Pad the weights by $w_{-1,j}=w_{i,M}=0$, including the corner. For $0\le i<j<M$ define
$$
         a_{ij}= w_{ij}-w_{i-1,j}-w_{i,j+1}+w_{i-1,j+1}.
$$
We claim $a_{ij}\ge0$. The one-sided differences are no
[... 18410 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:19:43

````
command:
cd /WORK/PC-9010416; ls -la scripts runs; cat scripts/probe_full.py | head -150; cat runs/probe_full.log | head -40
````

### TOOL RESULT  2026-12-27T10:19:43

````
runs:
total 80
drwxrwxr-x 2 user user 4096 Dec 27 10:17 .
drwxrwxr-x 7 user user 4096 Dec 27 10:19 ..
-rw-rw-r-- 1 user user  686 Dec 27 10:16 c_2201.06859.log
-rw-rw-r-- 1 user user  840 Dec 27 10:16 c_2409.08632.log
-rw-rw-r-- 1 user user  139 Dec 27 10:16 c_2611.40980.log
-rw-rw-r-- 1 user user  841 Dec 27 10:16 p_com.log
-rw-rw-r-- 1 user user   27 Dec 27 10:16 p_iss.log
-rw-rw-r-- 1 user user 5364 Dec 27 10:16 pp_2201.06859.log
-rw-rw-r-- 1 user user 1803 Dec 27 10:16 pp_2409.08632.log
-rw-rw-r-- 1 user user 2545 Dec 27 10:16 pp_2611.40980.log
-rw-rw-r-- 1 user user 3142 Dec 27 10:16 pp_2612.log
-rw-rw-r-- 1 user user 1367 Dec 27 09:56 probe.log
-rw-rw-r-- 1 user user 1324 Dec 27 09:57 probe_full.log
-rw-rw-r-- 1 user user 3196 Dec 27 10:16 t_1.log
-rw-rw-r-- 1 user user 3196 Dec 27 10:16 t_2.log
-rw-rw-r-- 1 user user 2946 Dec 27 10:16 t_3.log
-rw-rw-r-- 1 user user 2877 Dec 27 10:16 t_4.log
-rw-rw-r-- 1 user user 2692 Dec 27 10:17 t_5.log
-rw-rw-r-- 1 user user 3297 Dec 27 10:17 t_6.log

scripts:
total 28
drwxrwxr-x 3 user user 4096 Dec 27 10:19 .
drwxrwxr-x 7 user user 4096 Dec 27 10:19 ..
drwxrwxr-x 2 user user 4096 Dec 27 09:56 __pycache__
-rw-rw-r-- 1 user user 4454 Dec 27 09:56 probe_full.py
-rw-rw-r-- 1 user user 3240 Dec 27 09:55 probe_periodic.py
-rw-rw-r-- 1 user user  608 Dec 27 10:19 rot_slope.py
import numpy as np, sys, itertools
sys.path.insert(0,sys.argv[1]); from probe_periodic import *
def amat(p):
    M=len(p); W=np.zeros((M+2,M+2)); d=np.sqrt(((p[:,None]-p[None])**2).sum(-1)); np.fill_diagonal(d,1); w=1/d; np.fill_diagonal(w,0); W[1:-1,1:-1]=w
    # bond l (0..M) lies between site l-1 and site l ; a[l,l'] (l<l') = w(l,l'-1)-w(l-1,l'-1)-w(l,l')+w(l-1,l')
    a=np.zeros((M+1,M+1)); L,R=np.triu_indices(M+1,1)
    g=lambda i,j:np.where(i<j,W[np.clip(i+1,0,M+1),np.clip(j+1,0,M+1)],0.)
    ok=R-L>=2; L,R=L[ok],R[ok]; a[L,R]=g(L,R-1)-g(L-1,R-1)-g(L,R)+g(L-1,R)
    return a,w
rng=np.random.default_rng(1)
# (1) small eps rows: only n up to 2e6 with float cubes; end terms bounded by their 1/N size
for eps in (.05,.02,.01,.005):
    th,v,u=geom(eps,1.5); om=v+eps*u; n=np.arange(1,2000001.)[:,None]; a=coup(n*om,eps,u);b=coup(v+n*om,eps,u);nn=n[:,0]
    neg=(nn*np.minimum(b,0)).sum();pos=(nn*np.maximum(b,0)).sum(); tail=1.5*eps**4/2e6
    print('eps',eps,'s',np.tan(th),'min a n^3/eps^4',(a*nn**3).min()/eps**4,'Xneg/eps^3',neg/eps**3,'(Xpos+tail)/eps^5',(pos+tail)/eps**5,'J/eps^4',a[0]/eps**4)
# (2) full matrix check
eps,N=.3,700; th=geom(eps,1.5)[0]; p=sites(eps,th,N); a,w=amat(p); M=len(p); mid=M//2
par=np.arange(M+1)%2; act=(np.abs(np.arange(M+1)-mid)%2==1); side=np.sign(np.arange(M+1)-mid)
hr=np.where(act,side,0); sg=np.diff(hr)
E=lambda h:(a*(h[:,None]-h[None])**2).sum()
dirE=lambda s:(s@w@s)/2
hs=rng.integers(0,2,M)*2-1; hh=np.r_[0,np.cumsum(hs)]
print('M',M,'slope',np.tan(th),'ends active',act[0],act[-1],'identity: E_h/2 - E_sigma const',E(hr)/2-dirE(sg),E(hh)/2-dirE(hs))
AA=np.outer(act,act); cross=np.outer(side<0,side>0); T=np.triu(np.ones_like(a),2).astype(bool)
other=T&~(AA&cross); print('min coeff outside cross-active',a[other].min(),' cross-active neg',a[T&AA&cross].clip(max=0).sum(),'pos',a[T&AA&cross].clip(min=0).sum())
xt=a[AA&cross].sum(); I=np.where(act)[0]; J=min(a[I[i],I[i+1]] for i in range(len(I)-1) if side[I[i]]==side[I[i+1]])
In=np.where(~act)[0]; aII=min(a[In[i],In[i+1]] for i in range(len(In)-1))
ng=np.where(T&AA&cross,np.minimum(a,0),0); steps=(np.arange(M+1)[None]-np.arange(M+1)[:,None])//2
print('Xtot',xt,'min nn same-side J',J,'J-Xpos',J-a[T&AA&cross].clip(min=0).sum(),'aII',aII,'3 sum n|b-|',-3*(ng*steps).sum())
ha=np.where(act,1,0); print('E_ref-E_alt (h units)',E(hr)-E(ha),'4Xtot',4*xt)
# greedy + pair-swap descent among balanced states, from random and domain starts
Wz=w; best=1e9
for t in range(30):
    if t<20:
        tau=np.where(act,1,0); 
        for c in np.sort(rng.integers(0,
[... 3213 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:22:39

````
command:
cd /WORK/PC-9010416; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (PC-9010416)
## 10:30 Clean version of the construction (route 1), all constants explicit
Choose p=cos2th=u.v by 3p^2+4 p eps-1=0 (i.e. 3(u.om)^2-|om|^2=2eps^2, om=v+eps u). Then exact:
 same side D=n om: G=3(u.D)^2-|D|^2=2 eps^2 n^2.  cross D=v+n om: G=2eps^2 n^2-4p eps(n+1).
 F(D)=f(D-eps u)+f(D+eps u)-2f(D)=(2/|D|) sum_{m>=1} P_{2m}(c) (eps/|D|)^{2m}.
For 0<eps<=1/10, N+1>=2 eps^-4: A(n)>=.83eps^4/n^3, B(1)<=-.086eps^3, X+int<=2.043eps^5, mono<=.7/(N+1)<=.35eps^4, Y<=1.57eps^3, a_II>=1/eps-2.
Case 1: E-Eref>=4(J-X+). alt: -4X. Case 2: V(a_II-3Y)-4X+, V>=4, cross pair n has n-1 inactive steps.
Energy D = E/8 + const. gap(E)>=1.1 eps^4. Slope <= s0+.52 eps.
Generalisation: r^-alpha, any alpha>0: s_c=tan(1/2 arctan sqrt(1+alpha)), choose (al+2)p^2+2(al+1)eps p-1=0,
 G=(al+1)(eps^2 n^2 - 2 eps p (n+1)), same-side limit constant al(al+1)(5al+6)/(6(al+2))>0. Same proof with O().
E
cat > /tmp/ex.py <<'E'
import numpy as np
def run(eps,al,C=None):
    lam=al+2; C=al+1 if C is None else C
    # lam p^2-1+2(lam-1)eps p+(lam-1)eps^2=C eps^2
    b=2*(lam-1)*eps; c=-1+(lam-1-C)*eps**2
    p=(-b+np.sqrt(b*b-4*lam*c))/(2*lam)
    th=np.arccos(p)/2; v=np.array([np.cos(th),np.sin(th)]);u=v*[1,-1]; om=v+eps*u
    from mpmath import mp
    n=np.arange(1,400001,dtype=np.longdouble)
    def F(ax,ay):
        g=lambda x,y:(x*x+y*y)**(-np.longdouble(al)/2)
        return g(ax-eps*u[0],ay-eps*u[1])+g(ax+eps*u[0],ay+eps*u[1])-2*g(ax,ay)
    A=F(n*om[0],n*om[1]);B=F(v[0]+n*om[0],v[1]+n*om[1])
    Xm=(n*np.minimum(B,0)).sum();Xp=(n*np.maximum(B,0)).sum();Y=-(n*(n-1)*np.minimum(B,0)).sum()
    J=min(A[0],1-np.hypot(*om)**-al)
    # smallest N by sufficient test
    best=None
    for N in np.unique(np.logspace(.5,5,400).astype(int)):
        m=np.minimum(n[:2*N-1],2*N-n[:2*N-1]); xm=(m*np.minimum(B[:2*N-1],0)).sum();xp=(m*np.maximum(B[:2*N-1],0)).sum()
        E=v+N*om; mono=np.hypot(*(2*E))**-al
        k=np.arange(1,N+1)[:,None]; d=2*v+(N+k-1)*om; mono+=2*(np.hypot(*d.T)**-al-np.hypot(*(d+eps*u).T)**-al).sum()
        if xm+xp+mono<0 and J>xp+mono: best=N;break
    print(f"eps{eps} al{al} C{C:.2f} slope {np.tan(th):.5f} minA n^(al+2)/e4 {float((A*n**(al+2))[:2000].min())/eps**4:.4f} lim {al*(al+1)*(5*al+6)/(6*(al+2)):.4f} X-/e3 {float(Xm)/eps**3:.4f} X+/e^(4+al) {float(Xp)/eps**(4+al):.4f} Y/e3 {float(Y)/eps**3:.4f} J {float(J):.3g} aII {eps**-al-2:.3g} N {best}")
for e in (.05,.1,.2,.3,.4,.5,.6): run(e,1)
for e in (.3,.4,.5,.6,.8): run(e,1,3);run(e,1,5)
for al in (.5,2,3,6): run(.05,al);run(.02,al)
E
python3 /tmp/ex.py
````

### TOOL RESULT  2026-12-27T10:23:09

````
eps0.05 al1 C2.00 slope 0.54269 minA n^(al+2)/e4 1.0627 lim 1.2222 X-/e3 -0.2208 X+/e^(4+al) 0.7232 Y/e3 0.2278 J 6.64e-06 aII 18 N 81240
eps0.1 al1 C2.00 slope 0.56617 minA n^(al+2)/e4 0.9309 lim 1.2222 X-/e3 -0.1780 X+/e^(4+al) 0.6119 Y/e3 0.1319 J 9.31e-05 aII 8 N 6052
eps0.2 al1 C2.00 slope 0.60877 minA n^(al+2)/e4 0.7259 lim 1.2222 X-/e3 -0.1185 X+/e^(4+al) 0.4514 Y/e3 0.0494 J 0.00116 aII 3 N 683
eps0.3 al1 C2.00 slope 0.64608 minA n^(al+2)/e4 0.5738 lim 1.2222 X-/e3 -0.0807 X+/e^(4+al) 0.3414 Y/e3 0.0191 J 0.00465 aII 1.33 N 428
eps0.4 al1 C2.00 slope 0.67868 minA n^(al+2)/e4 0.4575 lim 1.2222 X-/e3 -0.0558 X+/e^(4+al) 0.2622 Y/e3 0.0070 J 0.0117 aII 0.5 N 648
eps0.5 al1 C2.00 slope 0.70711 minA n^(al+2)/e4 0.3669 lim 1.2222 X-/e3 -0.0385 X+/e^(4+al) 0.2008 Y/e3 0.0015 J 0.0229 aII 0 N None
eps0.6 al1 C2.00 slope 0.73188 minA n^(al+2)/e4 0.2956 lim 1.2222 X-/e3 -0.0274 X+/e^(4+al) 0.1580 Y/e3 -0.0000 J 0.0383 aII -0.333 N None
eps0.3 al1 C3.00 slope 0.62741 minA n^(al+2)/e4 1.0199 lim 1.2222 X-/e3 -0.0431 X+/e^(4+al) 0.7147 Y/e3 0.0018 J 0.00826 aII 1.33 N None
eps0.3 al1 C5.00 slope 0.59222 minA n^(al+2)/e4 1.8584 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 1.7363 Y/e3 -0.0000 J 0.0151 aII 1.33 N None
eps0.4 al1 C3.00 slope 0.64693 minA n^(al+2)/e4 0.7959 lim 1.2222 X-/e3 -0.0229 X+/e^(4+al) 0.5379 Y/e3 -0.0000 J 0.0204 aII 0.5 N None
eps0.4 al1 C5.00 slope 0.58918 minA n^(al+2)/e4 1.3986 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 1.2639 Y/e3 -0.0000 J 0.0358 aII 0.5 N None
eps0.5 al1 C3.00 slope 0.66000 minA n^(al+2)/e4 0.6215 lim 1.2222 X-/e3 -0.0091 X+/e^(4+al) 0.3922 Y/e3 -0.0000 J 0.0388 aII 0 N None
eps0.5 al1 C5.00 slope 0.57735 minA n^(al+2)/e4 1.0479 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 0.8794 Y/e3 -0.0000 J 0.0655 aII 0 N None
eps0.6 al1 C3.00 slope 0.66781 minA n^(al+2)/e4 0.4861 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 0.2854 Y/e3 -0.0000 J 0.063 aII -0.333 N None
eps0.6 al1 C5.00 slope 0.55905 minA n^(al+2)/e4 0.7854 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 0.6074 Y/e3 -0.0000 J 0.102 aII -0.333 N None
eps0.8 al1 C3.00 slope 0.67160 minA n^(al+2)/e4 0.3006 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 0.1678 Y/e3 -0.0000 J 0.123 aII -0.75 N None
eps0.8 al1 C5.00 slope 0.50922 minA n^(al+2)/e4 0.4487 lim 1.2222 X-/e3 0.0000 X+/e^(4+al) 0.2944 Y/e3 -0.0000 J 0.184 aII -0.75 N None
eps0.05 al0.5 C1.50 slope 0.49752 minA n^(al+2)/e4 0.3703 lim 0.4250 X-/e3 -0.1567 X+/e^(4+al) 0.7487 Y/e3 0.2456 J 2.31e-06 aII 2.47 N None
eps0.02 al0.5 C1.50 slope 0.48387 minA n^(al+2)/e4 0.4018 lim 0.4250 X-/e3 -0.1824 X+/e^(4+al) 0.8170 Y/e3 0.3996 J 6.43e-08 aII 5.07 N None
eps0.05 al2 C3.00 slope 0.60515 minA n^(al+2)/e4 3.4581 lim 4.0000 X-/e3 -0.2218 X+/e^(4+al) 0.8056 Y/e3 0.1105 J 2.16e-05 aII 398 N 113
eps0.02 al2 C3.00 slope 0.58873 minA n^(al+2)/e4 3.7699 lim 4.0000 X-/e3 -0.2508 X+/e^(4+al) 0.9153 Y/e3 0.1450 J 6.03e-07 aII 2.5e+03 N 665
eps0.05 al3 C4.00 slope 0.64765 minA n^(al+2)/e4 7.2151 lim 8.4000 X-/e3 -0.1707 X+/e^(4+al) 1.0892 Y/e3 0.0456 J 4.51e-05 aII 8e+03 N 19
eps0.02 al3 C4.00 slope 0.63019 minA n^(al+2)/e4 7.8964 lim 8.4000 X-/e3 -0.1933 X+/e^(4+al) 1.2623 Y/e3 0.0576 J 1.26e-06 aII 1.25e+05 N 47
eps0.05 al6 C7.00 slope 0.72375 minA n^(al+2)/e4 26.5199 lim 31.5000 X-/e3 -0.0482 X+/e^(4+al) 5.7280 Y/e3 0.0027 J 0.000166 aII 6.4e+07 N 4
eps0.02 al6 C7.00 slope 0.70460 minA n^(al+2)/e4 29.3754 lim 31.5000 X-/e3 -0.0557 X+/e^(4+al) 6.9973 Y/e3 0.0034 J 4.7e-06 aII 1.56e+10 N 6
````

### TOOL CALL Bash  2026-12-27T10:25:05

````
command:
cd /WORK/PC-9010416; which python3; python3 -I -c "
import numpy,sympy,mpmath,scipy,sys;print(sys.version,numpy.__version__,sympy.__version__,mpmath.__version__,scipy.__version__)"
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for "s_c = (sqrt3-1)/sqrt2". Run: python3 -I verify.py   (needs numpy, sympy)
Exact parts use integers and fractions. Inverse distances are enclosed as [W, W+1]/S with W an integer.
Parts marked (float) are independent numerical tests and are not used in the proof."""
import itertools, random, sys, time
from fractions import Fraction as Fr
from math import isqrt, comb
import numpy as np
import sympy as sp

T0 = time.time()
RES = {}
def check(claim, name, ok, info=""):
    RES.setdefault(claim, []).append(bool(ok))
    print(f"  [{'ok' if ok else 'BAD'}] {claim}: {name} {info}", flush=True)

S = 10**60                      # scale of the weight enclosures
rnd = random.Random(20261227)
rng = np.random.default_rng(20261227)
S0 = (3**.5 - 1) / 2**.5

# ---------------------------------------------------------------- the chain, exactly
class Chain:
    """p = cos(2 theta) = pn/pd, eps from (al+2)p^2 + 2(al+1) eps p = 1. Vectors are a*v + k*eps*u, a,k integers."""
    def __init__(s, pn, pd, al=1, centre=2):
        s.al, s.p, s.centre = al, Fr(pn, pd), centre
        s.eps = (1 - (al + 2) * s.p**2) / (2 * (al + 1) * s.p)
        assert 0 < s.p < 1 and s.eps > 0
        e2, ep = s.eps**2, 2 * s.eps * s.p
        s.L = e2.denominator * ep.denominator
        s.c2, s.c1 = int(e2 * s.L), int(ep * s.L)
    def R(s, a, k):             # L * |a v + k eps u|^2, an integer
        return a * a * s.L + k * k * s.c2 + a * k * s.c1
    def w(s, a, k):             # floor(S / |a v + k eps u|^al), true value in [W, W+1]
        r = s.R(a, k)
        return isqrt(S * S * s.L**s.al // r**s.al)
    def slope2(s): return (1 - s.p) / (1 + s.p)          # tan(theta)^2
    def coords(s, N):           # integer pairs (a,k) of the 4N+2 sites, centre bond from -v to v (doubled if centre=1)
        out = []; a, k = 1, 0
        for j in range(N):
            out.append((a, k)); k += 1; out.append((a, k)); a += 1
        out.append((a, k))
        sh = 2 - s.centre       # length of the centre bond is s.centre
        left = [(-x, -y) for x, y in reversed(out)]
        return [(x + sh, y) for x, y in left] + out

def second(ch, a, k):           # enclosure of f(D-eps u)+f(D+eps u)-2f(D), D = a v + k eps u, in units 1/S
    x = ch.w(a, k - 1) + ch.w(a, k + 1) - 2 * ch.w(a, k)
    return x - 2, x + 2

def criterion(ch, N):
    """Enclosures of the numbers J, X-, X+, Y, a_II of the proof for the chain with N periods per side (units 1/S)."""
    Alo = min(second(ch, n, n)[0] for n in range(1, N)) if N > 1 else S
    A1 = second(ch, 1, 1)[0] if N > 1 else S
    J = min(A1, S - ch.w(1, 1) - 1)
    Xmlo = Xmhi = Xphi = Yhi = 0; kk = ch.centre - 1       # cross separation (centre-1) v + n omega
    for n in range(1, 2 * N):
        m = min(n, 2 * N - n); lo, hi = second(ch, kk + n, n)
        Xmlo += m * min(lo, 0); Xmhi += m * min(hi, 0); Xphi += m * max(hi, 0); Yhi += m * (n - 1) * max(-lo, 0)
    mono = ch.w(ch.centre + 2 * N, 2 * N) + 1
    for k in range(1, N + 1):
        a, b = ch.centre + N + k - 1, N + k - 1
        mono += 2 * (ch.w(a, b) - ch.w(a, b + 1) + 1)
    if ch.al == 1:              # a_II >= 1/eps - 2, rounded down
        aII = int(S / ch.eps) - 2 * S
    else:
        aII = ch.w(0, 1) - 2 * S
    return dict(Amin=Alo, J=J, Xmlo=Xmlo, Xmhi=Xmhi, Xp=Xphi + mono, Y=Yhi, aII=aII)

def certified(c):               # the four sufficient conditions, returns (ok, lower bound for the gap of E)
    alt = -4 * (c['Xmhi'] + c['Xp']); one = 4 * (c['J'] - c['Xp'])
    two = 4 * (c['aII'] - 3 * c['Y'] - c['Xp'])
    return c['Amin'] > 0 and min(alt, one, two) > 0, Fr(min(alt, one, two), S)

def heights(sig): return np.concatenate([[0], np.cumsum(sig)])
def reference(M):               # spins of the reference state, from its heights
    mid = M // 2
    h = [0 if (l - mid) % 2 == 0 else (1 if l > mid else -1) for l in range(M + 1)]
    return [h[l + 1] - h[l] for l in range(M)]

def coeffs(W, M):               # double differences for all pairs of bonds l' - l >= 2, W a function of sites with zero padding
    g = lambda i, j: W(i, j) if 0 <= i and j < M else 0
    return {(l, r): g(l, r - 1) - g(l - 1, r - 1) - g(l, r) + g(l - 1, r) for l in range(M + 1) for r in range(l + 2, M + 1)}

# ================================================================ CLAIM 1
print("CLAIM 1 checks: slopes <= s0 give Delta_k >= 1/|P_end - P_0|")
A, B = sp.symbols('A B', real=True); al = sp.symbols('alpha', positive=True)
expr = (al + 2) * sp.cos(A) * sp.cos(B) - sp.cos(A - B) - sp.cos(A) * sp.cos(B) * (al + 1 - sp.tan(A) * sp.tan(B))
check(1, "kernel (al+2)cosA cosB - cos(A-B) = cosA cosB (al+1 - tanA tanB)", sp.simplify(sp.expand_trig(expr)) == 0)
t = (sp.sqrt(3) - 1) / sp.sqrt(2)
check(1, "tan(2 arctan s0) = sqrt2", sp.simplify(2 * t / (1 - t**2) - sp.sqrt(2)) == 0)

def random_chain(M, slope, spread=1.5):
    dx = 10**rng.uniform(-spread, spread, M - 1)
    dy = dx * slope * np.where(rng.random(M - 1) < .8, rng.choice([-1, 1], M - 1), rng.uniform(-1, 1, M - 1))
    return np.vstack([[0, 0], np.cumsum(np.c_[dx, dy], 0)])
def rational_chain(M, top):     # exact slopes +- top or smaller
    x = y = Fr(0); P = [(x, y)]
    for _ in range(M - 1):
        d = Fr(rnd.randint(1, 1000), 10**rnd.randint(0, 3)); x += d; y += d * top * rnd.choice([-1, 1, 1, -1, Fr(rnd.randint(-9, 9), 10)]); P.append((x, y))
    return P
def frac_w(P):
    def W(i, j):
        r = (P[i][0] - P[j][0])**2 + (P[i][1] - P[j][1])**2
        return isqrt(S * S * r.denominator // r.numerator)
    return W
low = Fr(5176380902, 10**10)    # below s0 = 0.51763809020...
bad = tot = 0
for _ in range(60):
    P = rational_chain(12, low); a = coeffs(frac_w(P), 12); tot += len(a); bad += sum(x < -4 for x in a.values())
check(1, "all interval coefficients nonnegative at slope 0.5176380902, exact enclosures", bad == 0, f"({tot} coefficients)")
# pointwise height inequality, exact, with arbitrary nonnegative coefficients
ok = True
for _ in range(3000):
    M = rnd.randint(2, 9); k = rnd.randint(1, M - 1)
    a = {(l, r): rnd.randint(0, 9) for l in range(M + 1) for r in range(l + 2, M + 1)}
    def path(n):
        occ = set(rnd.sample(range(M), n)); h = [0]
        for i in range(M): h.append(h[-1] + (i in occ))
        return h
    D = lambda h: sum(c * comb(h[r] - h[l], 2) for (l, r), c in a.items())
    h, q = path(k - 1), path(k + 1)
    u = [min(x + 1, y) for x, y in zip(h, q)]; v = [max(x, y - 1) for x, y in zip(h, q)]
    good = all(z[0] == 0 and z[-1] == k and all(z[i + 1] - z[i] in (0, 1) for i in range(M)) for z in (u, v))
    ok &= good and D(h) + D(q) >= D(u) + D(v) + a[(0, M)]
check(1, "D(h)+D(q) >= D(u)+D(v)+w_{0,M-1} on 3000 random integer instances", ok)

def spectrum(P, alpha, v, tt):  # (float) sector ground energies by exact diagonalisation
    M = len(P); d = np.sqrt(((P[:, None] - P[None])**2).sum(-1)) + np.eye(M); W = d**-alpha; np.fill_diagonal(W, 0)
    if v is None: v = -W.sum(1) / 2
    E = [0.]
    for k in range(1, M + 1):
        st = [sum(1 << i for i in c) for c in itertools.combinations(range(M), k)]; ix = {x: i for i, x in enumerate(st)}
        occ = np.array([[(x >> i) & 1 for i in range(M)] for x in st], float); H = np.diag(((occ @ W) * occ).sum(1) / 2 + occ @ v)
        for x in st:
            for i in range(M - 1):
                if ((x >> i) & 1) != ((x >> (i + 1)) & 1): H[ix[x], ix[x ^ (3 << i)]] = -tt[i]
        E.append(np.linalg.eigvalsh(H)[0])
    return np.array(E), W[0, -1]
for alpha in (1, .5, 3):
    sl = np.tan(np.arctan(np.sqrt(alpha + 1)) / 2); mn = 9
    for _ in range(40):
        P = random_chain(8, sl, .8); v = None if rng.random() < .6 else rng.normal(size=8)
        E, w = spectrum(P, alpha, v, 10**rng.uniform(-3, 1, 7)); mn = min(mn, ((E[:-2] + E[2:] - 2 * E[1:-1]) / w).min())
    check(1 if alpha == 1 else 6, f"(float) 40 random 8-site quantum chains, exponent {alpha}, slope {sl:.4f}: min Delta_k/w_end >= 1", mn > 1 - 1e-7, f"({mn:.4f})")
# control: above s0 the coefficients do not stay nonnegative
P = [(Fr(0), Fr(0))]
for dx, sg in ((Fr(1, 100), -1), (Fr(1), 1), (Fr(1, 100), -1)): P.append((P[-1][0] + dx, P[-1][1] + sg * dx * Fr(53, 100)))
check(1, "negative control: slope 0.53 has a negative coefficient", min(coeffs(frac_w(P), 4).values()) < -4)

# ================================================================ CLAIM 2
print("CLAIM 2 checks: exact structure of the chain")
ok = True
for _ in range(200):
    M = 2 * rnd.randint(1, 6); W = [[0] * M for _ in range(M)]
    for i in range(M):
        for j in range(i + 1, M): W[i][j] = rnd.randint(-50, 50)
    a = coeffs(lambda i, j: W[i][j], M); s = [rnd.choice([-1, 1]) for _ in range(M)]; h = [0]
    for x in s: h.append(h[-1] + x)
    lhs = 2 * sum(W[i][j] * s[i] * s[j] for i in range(M) for j in range(i + 1, M))
    ok &= lhs == sum(c * ((h[r] - h[l])**2 - (r - l)) for (l, r), c in a.items())
check(2, "2 sum w s s' = sum a (h-h')^2 - const, random integer weights", ok)
e, p, n = sp.symbols('epsilon p n', positive=True)
def dot(x, y): return sp.expand(x[0] * y[0] + x[1] * y[1] + p * (x[0] * y[1] + x[1] * y[0]))   # basis v, u
u_, om = (0, 1), (1, e)
rel = sp.solve((al + 2) * p**2 + 2 * (al + 1) * e * p - 1, al)[0]
def G(D): return (al + 2) * dot(u_, D)**2 - dot(D, D)
g1 = G((n, n * e)) - (al + 1) * e**2 * n**2
g2 = G((1 + n, n * e)) - (al + 1) * (e**2 * n**2 - 2 * e * p * (n + 1))
check(2, "G(n omega) = (al+1) eps^2 n^2 and G(v+n omega) = (al+1)(eps^2 n^2 - 2 eps p (n+1))",
      sp.simplify(g1.subs(al, rel)) == 0 and sp.simplify(g2.subs(al, rel)) == 0)
x, d = sp.symbols('x d')
ser = sp.series((1 - 2 * x * d + d**2)**(-sp.Rational(1, 2)), d, 0, 5).removeO()
check(2, "Legendre: second difference = 2(P2 d^2 + P4 d^4 + ...), min P4 = -3/7",
      sp.expand(ser + ser.subs(d, -d) - 2 - 2 * (sp.legendre(2, x) * d**2 + sp.legendre(4, x) * d**4)) == 0
      and sp.simplify(sp.legendre(4, x).subs(x, sp.sqrt(sp.Rational(3, 7)))) == -sp.Rational(3, 7)
      and sp.expand(sp.legendre(4, x) + sp.Rational(3, 7) - sp.Rational(35, 8) * (x**2 - sp.Rational(3, 7))**2) == 0)
def signs(ch, N):
    P = ch.coords(N); M = len(P); a = coeffs(lambda i, j: ch.w(P[j][0] - P[i][0], P[j][1] - P[i][1]), M)
    mid = M // 2; good = True; aII = None
    for (l, r), c in a.items():
        act = ((l - mid) % 2 != 0, (r - mid) % 2 != 0); cross = l < mid < r and all(act)
        if not cross or l == 0 or r == M: good &= c > 4
        if not any(act) and r - l == 2: aII = c if aII is None else min(aII, c)
        if cross and 0 < l and r < M:
            nn = (mid - l + 1) // 2 + (r - mid + 1) // 2 - 1; lo, hi = second(ch, 1 + nn, nn); good &= lo - 4 <= c <= hi + 4
        if all(act) and not (l < mid < r) and 0 < l and r < M:
            nn = (r - l) // 2; lo, hi = second(ch, nn, nn); good &= lo - 4 <= c <= hi + 4
    good &= aII >= int(S / ch.eps) - 2 * S - 4
    return good
good = all(signs(Chain(pn, 1000), N) for pn, N in ((574, 9), (560, 9), (540, 8), (5146 // 10, 10), (450, 8), (410, 9)))
check(2, "every coefficient outside the active cross pairs is positive, a_II >= 1/eps-2, translation formulas (6 chains, exact)", good)
sl = Chain(5146, 10000); P = sl.coords(3); th = np.arccos(float(sl.p)) / 2
XY = np.array([[(a_ + k * float(sl.eps)) * np.cos(th), (a_ - k * float(sl.eps)) * np.sin(th)] for a_, k in P]); dd = np.diff(XY, axis=0)
check(2, "(float) coordinates: increasing x, all slopes +-tan(theta), M = 4N+2",
      len(P) == 14 and (dd[:, 0] > 0).all() and np.allclose(abs(dd[:, 1] / dd[:, 0]), float(sl.slope2())**.5))

# ================================================================ CLAIM 3
print("CLAIM 3 checks: uniform constants for 0 < eps <= 1/10 and N+1 >= 2/eps^4")
E = Fr(1, 10); plo, phi = Fr(5145, 10000), Fr(57736, 100000)
check(3, "0.5145 < p < 0.57736 (p decreases from 1/sqrt3 to its value at eps = 1/10)", 3 * plo**2 + 4 * plo * E < 1 and 3 * phi**2 > 1)
om2 = 1 + 2 * E * phi + E**2
check(3, "|omega|^2 <= 1.1255 and |omega|^5 <= 1.344", om2 <= Fr(11255, 10000) and Fr(11255, 10000)**5 <= Fr(1344, 1000)**2)
ca = (Fr(8, 7) - 2 * E**2 / (1 - E**2)) / Fr(1344, 1000)
check(3, "A(n) >= 0.83 eps^4/n^3", ca >= Fr(83, 100), f"({float(ca):.4f})")
check(3, "half-line coupling 1-1/|omega| >= 0.48 eps >= 0.83 eps^4", plo / (1 + E * phi) >= Fr(48, 100) and Fr(48, 100) >= Fr(83, 100) * E**3)
rn = 1 + (E**2 / 4) / (1 - E**2 / 4)
check(3, "|r_n| <= 1.003 eps", rn <= Fr(1003, 1000))
b1 = 2 * (4 * plo - (1 + Fr(1003, 1000)) * E) / (32 * Fr(1344, 1000))
check(3, "B(1) <= -0.086 eps^3", b1 >= Fr(86, 1000), f"({float(b1):.5f})")
xp = 2 / (2 * plo - E / 2)
check(3, "X+ (inner) <= 2.05 eps^5", xp <= Fr(205, 100), f"({float(xp):.4f})")
check(3, "half-line cross terms <= 0.7/(N+1) <= 0.35 eps^4", Fr(1, 2) + 2 * E <= Fr(7, 10))
XP = Fr(205, 100) * E + Fr(35, 100)
gaps = (4 * (Fr(86, 1000) / E - XP), 4 * (Fr(83, 100) - XP))
Yc = 2 * (2 * phi + Fr(1003, 1000) * E / 2) * Fr(645, 1000)
g3 = 4 * (1 / E - 2 - 3 * Yc * E**3 - XP * E**4)
check(3, "all three gaps of E are >= 1.1 eps^4", min(gaps) >= Fr(11, 10) and g3 >= Fr(11, 10) * E**4, f"({float(gaps[0]):.3f} eps^4, {float(gaps[1]):.3f} eps^4, {float(g3):.3f})")
# sampled test of the bounds with exact enclosures
ok = True; cnt = 0
for _ in range(400):
    pn = rnd.randint(51460000, 57734000); ch = Chain(pn, 10**8); ep = ch.eps
    if ep > E: continue
    n_ = rnd.choice([1, 2, 3, rnd.randint(1, 50), rnd.randint(1, 5000)]); cnt += 1
    ok &= Fr(second(ch, n_, n_)[0], S) >= Fr(83, 100) * ep**4 / n_**3
    lo, hi = second(ch, n_ + 1, n_)
    ok &= Fr(second(ch, 2, 1)[1], S) <= -Fr(86, 1000) * ep**3 and Fr(-lo, S) <= Fr(242, 100) * ep**3 / (n_ + 1)**4
    ok &= n_ * Fr(hi, S) <= 2 * ep**4 / (n_ + 1)**2 + Fr(n_, 10**50) and (hi <= 4 or (n_ + 1) * ep > 2 * ch.p)
check(3, "bounds for A(n), B(n) at random eps, n (exact enclosures)", ok and cnt > 300, f"({cnt} samples)")

# ================================================================ CLAIM 4
print("CLAIM 4 checks: explicit finite chains")
for pn, pd, N in ((5146, 10000, 20113), (41, 100, 800)):
    ch = Chain(pn, pd); c = criterion(ch, N); okc, gap = certified(c); f = lambda z: float(Fr(z, S))
    check(4, f"p={pn}/{pd}, eps={float(ch.eps):.5f}, N={N}, M={4*N+2}, slope {float(ch.slope2())**.5:.5f}: criterion", okc,
          f"(J={f(c['J']):.3e}, X- in [{f(c['Xmlo']):.3e},{f(c['Xmhi']):.3e}], X+<={f(c['Xp']):.3e}, 3Y<={3*f(c['Y']):.3e}, a_II>={f(c['aII']):.2f}, gap of E >= {float(gap):.3e})")
    if N > 5000: check(4, "this N satisfies N+1 >= 2/eps^4 and eps <= 1/10, slope < 0.5662", (N + 1) * ch.eps**4 >= 2 and ch.eps <= E and ch.slope2() < Fr(5662, 10000)**2)
# (float) independent direct test on the 3202-site chain, from coordinates
def direct(ch, N, tries):
    P = ch.coords(N); M = len(P); th = np.arccos(float(ch.p)) / 2; ee = float(ch.eps)
    XY = np.array([[(a_ + k * ee) * np.cos(th), (a_ - k * ee) * np.sin(th)] for a_, k in P])
    W = np.sqrt((XY[:, None, 0] - XY[None, :, 0])**2 + (XY[:, None, 1] - XY[None, :, 1])**2); np.fill_diagonal(W, 1); W = 1 / W; np.fill_diagonal(W, 0)
    en = lambda s: s @ (W @ s) / 2
    ref = np.array(reference(M), float); assert ref.sum() == 2; Er = en(ref); best = 1e9
    mid = M // 2; act = (np.arange(M + 1) - mid) % 2 != 0
    def dom(cuts):              # active heights +-1 with sign changes at the cuts, equal at both ends
        tau = np.where(act, 1, 0)
        for c_ in cuts: tau[c_:] *= -1
        return np.diff(tau).astype(float)
    cand = [dom([])] + [dom([mid - i, mid]) for i in (1, 3, 5, 9, 41, 401)] + [dom([mid - i, mid + j]) for i in (1, 3, 9, 101) for j in (1, 3, 9, 101)]
    cand += [dom(sorted(rng.integers(1, M, 2))) for _ in range(tries)]
    for t_ in range(tries):     # random balanced states and random local damage of good states
        s = np.ones(M); s[rng.permutation(M)[:M // 2]] = -1; cand.append(s)
        s = dom([]); q = rng.permutation(M); up = q[s[q] > 0][:3]; dn = q[s[q] < 0][:3]; s[up] = -1; s[dn] = 1; cand.append(s)
    for s in cand:
        assert s.sum() == 0; f = W @ s
        for it in range(3000):  # steepest descent by exchanges: best single pair and all neighbour pairs
            ip, im = np.where(s > 0)[0], np.where(s < 0)[0]; i, j = ip[np.argmax(f[ip])], im[np.argmin(f[im])]
            k = np.where(s[:-1] * s[1:] < 0)[0]; a_ = np.where(s[k] > 0, k, k + 1); b_ = 2 * k + 1 - a_
            a_, b_ = np.append(a_, i), np.append(b_, j); de = -2 * f[a_] + 2 * f[b_] - 4 * W[a_, b_]; m = np.argmin(de)
            if de[m] > -1e-10: break
            i, j = a_[m], b_[m]; f += 2 * (W[j] - W[i]); s[i], s[j] = -1, 1
        best = min(best, en(s) - Er)
    return best, en(dom([])) - Er
best, alt = direct(Chain(41, 100), 800, 12)
check(4, "(float) descent over balanced states of the 3202-site chain stays above the reference", best > 1e-5, f"(best {best:.3e}, alternating state {alt:.3e})")
check(4, "negative control: same chain with centre bond of length 1 fails the criterion", not certified(criterion(Chain(41, 100, centre=1), 800))[0])
check(4, "negative control: 10 periods per side fail the criterion", not certified(criterion(Chain(41, 100), 10))[0])

# ================================================================ CLAIM 5
print("CLAIM 5 checks: slopes tend to s0")
z = sp.symbols('z', positive=True)
check(5, "tan(theta)^2 = (1-p)/(1+p) equals s0^2 at p = 1/sqrt3", sp.simplify((1 - 1 / sp.sqrt(3)) / (1 + 1 / sp.sqrt(3)) - t**2) == 0)
check(5, "slope <= s0 + 0.514 eps", (Fr(2, 3))**2 <= Fr(514, 1000)**2 * (1 + plo)**2 * (1 - plo**2))
s0hi = Fr(51763809021, 10**11); s0lo = Fr(51763809020, 10**11)      # s0^2 = 2 - sqrt3
in_ = lambda q: (2 - q * q)**2 - 3                                  # decreasing in q near s0, zero at s0
check(5, "0.51763809020 < s0 < 0.51763809021", in_(s0lo) > 0 > in_(s0hi))
okk = True
for q in (10, 20, 50, 100, 300, 1000, 10**5):
    ep = Fr(1, q); r = isqrt((3 + 4 * ep**2).numerator * 10**60 // (3 + 4 * ep**2).denominator)
    p_lo = (Fr(r, 10**30) - 2 * ep) / 3; okk &= (1 - p_lo) / (1 + p_lo) <= (s0lo + Fr(514, 1000) * ep)**2
    if q == 300: rec = (1 - p_lo) / (1 + p_lo) < Fr(519352, 10**6)**2; Mrec = 4 * (2 * q**4) - 2
check(5, "slope bound at eps = 1/10 ... 1/100000", okk)
check(5, "eps = 1/300 gives slope < 0.519352 < 0.519355", rec, f"(M = {Mrec} sites suffice)")
check(5, "sites: 8/eps^4 + 2 with eps = delta/0.514 is at most 0.56/delta^4 + 2", 8 * Fr(514, 1000)**4 <= Fr(56, 100))

# ================================================================ CLAIM 6
print("CLAIM 6 checks: repulsion r^(-alpha), threshold tan(arctan(sqrt(1+alpha))/2)")
mu = al / 2; c_ = 1 / sp.sqrt(al + 2)
C4 = sp.Rational(2, 3) * mu * (mu + 1) * (mu + 2) * (mu + 3) * x**4 - 2 * mu * (mu + 1) * (mu + 2) * x**2 + mu * (mu + 1) / 2
ser = sp.series((1 - 2 * x * d + d**2)**(-mu), d, 0, 5).removeO()
check(6, "Gegenbauer coefficients C2, C4", sp.simplify(sp.expand(ser.coeff(d, 4) - C4)) == 0 and sp.simplify(sp.expand(ser.coeff(d, 2) - mu * ((al + 2) * x**2 - 1))) == 0)
check(6, "limit of A(1)/eps^4 = al(al+1)(5al+6)/(6(al+2)) > 0", sp.simplify(al * (al + 1) + 2 * C4.subs(x, c_) - al * (al + 1) * (5 * al + 6) / (6 * (al + 2))) == 0)
check(6, "tan^2(2 theta) = 1+al at cos(2 theta) = 1/sqrt(al+2)", sp.simplify((1 - c_**2) / c_**2 - 1 - al) == 0)
for a_, pn, pd, N in ((2, 43, 100, 400), (6, 31, 100, 6)):
    ch = Chain(pn, pd, a_); okc, gap = certified(criterion(ch, N))
    check(6, f"exponent {a_}, eps={float(ch.eps):.4f}, M={4*N+2}, slope {float(ch.slope2())**.5:.4f} (threshold {np.tan(np.arctan((1+a_)**.5)/2):.4f}): criterion", okc, f"(gap of E >= {float(gap):.2e})")
def brute(ch, N, ref_only=False):  # exact enumeration of all balanced states, integer weights
    P = ch.coords(N); M = len(P); m = M // 2; W = [[0] * M for _ in range(M)]
    for i in range(M):
        for j in range(i + 1, M): W[i][j] = W[j][i] = ch.w(P[j][0] - P[i][0], P[j][1] - P[i][1])
    ref = reference(M); Er = sum(W[i][j] * ref[i] * ref[j] for i in range(M) for j in range(i))
    half = lambda off: [(s, sum(W[off + i][off + j] * s[i] * s[j] for i in range(m) for j in range(i))) for s in itertools.product((1, -1), repeat=m)]
    Rt = {}
    for s, en in half(m): Rt.setdefault(sum(s), []).append((s, en))
    best = None; cnt = 0
    for s, en in half(0):
        if s[0] < 0: continue      # global flip symmetry
        F = [sum(W[i][m + j] * s[i] for i in range(m)) for j in range(m)]
        for s2, e2 in Rt.get(-sum(s), ()):
            v_ = en + e2 + sum(map(int.__mul__, F, s2)); cnt += 1
            if best is None or v_ < best: best = v_
    return best - Er, cnt, M
g, cnt, M = brute(Chain(33, 100, 6), 4)
print("    brute force p=33/100", float(Fr(g, S)))
g, cnt, M = brute(Chain(31, 100, 6), 4)
check(6, f"exponent 6: exact enumeration of all balanced states, M={M}, minimum above the reference", g > M * M, f"(difference {float(Fr(g, S)):.3e}, {cnt} states up to a flip)")
g2, _, _ = brute(Chain(31, 100, 6, centre=1), 4)
check(6, "negative control: centre bond of length 1, a balanced state is below the reference", g2 < -M * M, f"({float(Fr(g2, S)):.3e})")

print(f"time {time.time()-T0:.1f} s")
allok = True
TXT = {1: "slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0", 2: "height form and signs of the couplings of the two-slope chain",
       3: "Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4", 4: "explicit chains with 80454 and 3202 sites have Delta_{M/2} < 0",
       5: "slopes tend to s0, so s_c = (sqrt3-1)/sqrt2", 6: "for r^(-alpha) the threshold is tan(arctan(sqrt(1+alpha))/2)"}
for c in sorted(TXT):
    okc = c in RES and all(RES[c]); allok &= okc; print(f"CLAIM {c}: {'PASS' if okc else 'FAIL'}  {TXT[c]}")
sys.exit(0 if allok else 1)
E
cd out && (time timeout 300 python3 -I verify.py) > runs/first.log 2>&1; cut -c1-330 runs/first.log | tail -75
````

### TOOL RESULT  2026-12-27T10:25:08

````
/PYTHON/bin/python3
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.14.0 1.4.1 1.16.3
CLAIM 1 checks: slopes <= s0 give Delta_k >= 1/|P_end - P_0|
  [ok] 1: kernel (al+2)cosA cosB - cos(A-B) = cosA cosB (al+1 - tanA tanB) 
  [ok] 1: tan(2 arctan s0) = sqrt2 
  [ok] 1: all interval coefficients nonnegative at slope 0.5176380902, exact enclosures (3960 coefficients)
  [ok] 1: D(h)+D(q) >= D(u)+D(v)+w_{0,M-1} on 3000 random integer instances 
  [ok] 1: (float) 40 random 8-site quantum chains, exponent 1, slope 0.5176: min Delta_k/w_end >= 1 (1.2433)
  [ok] 6: (float) 40 random 8-site quantum chains, exponent 0.5, slope 0.4745: min Delta_k/w_end >= 1 (1.0942)
  [ok] 6: (float) 40 random 8-site quantum chains, exponent 3, slope 0.6180: min Delta_k/w_end >= 1 (1.0167)
  [ok] 1: negative control: slope 0.53 has a negative coefficient 
CLAIM 2 checks: exact structure of the chain
  [ok] 2: 2 sum w s s' = sum a (h-h')^2 - const, random integer weights 
  [ok] 2: G(n omega) = (al+1) eps^2 n^2 and G(v+n omega) = (al+1)(eps^2 n^2 - 2 eps p (n+1)) 
  [ok] 2: Legendre: second difference = 2(P2 d^2 + P4 d^4 + ...), min P4 = -3/7 
  [ok] 2: every coefficient outside the active cross pairs is positive, a_II >= 1/eps-2, translation formulas (6 chains, exact) 
  [ok] 2: (float) coordinates: increasing x, all slopes +-tan(theta), M = 4N+2 
CLAIM 3 checks: uniform constants for 0 < eps <= 1/10 and N+1 >= 2/eps^4
  [ok] 3: 0.5145 < p < 0.57736 (p decreases from 1/sqrt3 to its value at eps = 1/10) 
  [ok] 3: |omega|^2 <= 1.1255 and |omega|^5 <= 1.344 
  [ok] 3: A(n) >= 0.83 eps^4/n^3 (0.8353)
  [ok] 3: half-line coupling 1-1/|omega| >= 0.48 eps >= 0.83 eps^4 
  [ok] 3: |r_n| <= 1.003 eps 
  [ok] 3: B(1) <= -0.086 eps^3 (0.08639)
  [ok] 3: X+ (inner) <= 2.05 eps^5 (2.0429)
  [ok] 3: half-line cross terms <= 0.7/(N+1) <= 0.35 eps^4 
  [ok] 3: all three gaps of E are >= 1.1 eps^4 (1.220 eps^4, 1.100 eps^4, 31.981)
  [ok] 3: bounds for A(n), B(n) at random eps, n (exact enclosures) (400 samples)
CLAIM 4 checks: explicit finite chains
  [ok] 4: p=5146/10000, eps=0.09986, N=20113, M=80454, slope 0.56611: criterion (J=9.262e-05, X- in [-1.774e-04,-1.774e-04], X+<=3.224e-05, 3Y<=3.945e-04, a_II>=8.01, gap of E >= 2.415e-04)
  [ok] 4: this N satisfies N+1 >= 2/eps^4 and eps <= 1/10, slope < 0.5662 
  [ok] 4: p=41/100, eps=0.30226, N=800, M=3202, slope 0.64687: criterion (J=4.765e-03, X- in [-2.209e-03,-2.209e-03], X+<=1.561e-03, 3Y<=1.548e-03, a_II>=1.31, gap of E >= 2.591e-03)
  [ok] 4: (float) descent over balanced states of the 3202-site chain stays above the reference (best 1.296e-03, alternating state 1.296e-03)
  [ok] 4: negative control: same chain with centre bond of length 1 fails the criterion 
  [ok] 4: negative control: 10 periods per side fail the criterion 
CLAIM 5 checks: slopes tend to s0
  [ok] 5: tan(theta)^2 = (1-p)/(1+p) equals s0^2 at p = 1/sqrt3 
  [ok] 5: slope <= s0 + 0.514 eps 
  [ok] 5: 0.51763809020 < s0 < 0.51763809021 
  [BAD] 5: slope bound at eps = 1/10 ... 1/100000 
  [BAD] 5: eps = 1/300 gives slope < 0.519352 < 0.519355 (M = 64799999998 sites suffice)
  [ok] 5: sites: 8/eps^4 + 2 with eps = delta/0.514 is at most 0.56/delta^4 + 2 
CLAIM 6 checks: repulsion r^(-alpha), threshold tan(arctan(sqrt(1+alpha))/2)
  [ok] 6: Gegenbauer coefficients C2, C4 
  [ok] 6: limit of A(1)/eps^4 = al(al+1)(5al+6)/(6(al+2)) > 0 
  [ok] 6: tan^2(2 theta) = 1+al at cos(2 theta) = 1/sqrt(al+2) 
  [ok] 6: exponent 2, eps=0.1009, M=1602, slope 0.6313 (threshold 0.5774): criterion (gap of E >= 7.31e-04)
  [ok] 6: exponent 6, eps=0.0533, M=26, slope 0.7258 (threshold 0.6911): criterion (gap of E >= 2.75e-05)
    brute force p=33/100 -8.006424911744259e-07
  [ok] 6: exponent 6: exact enumeration of all balanced states, M=18, minimum above the reference (difference 1.030e-05, 24310 states up to a flip)
  [ok] 6: negative control: centre bond of length 1, a balanced state is below the reference (-4.3
[... 485 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:25:40

````
command:
cd /WORK/PC-9010416/out
cat > /tmp/fix.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''check(5, "slope <= s0 + 0.514 eps", (Fr(2, 3))**2 <= Fr(514, 1000)**2 * (1 + plo)**2 * (1 - plo**2))
''','''q_ = 1 / sp.sqrt(3)
check(5, "(2/3) / ((1+p) sqrt(1-p^2)) = s0 at p = 1/sqrt3, and (1+p)^3 (1-p) decreases for p > 1/2",
      sp.simplify(sp.Rational(4, 9) / ((1 + q_)**2 * (1 - q_**2)) - t**2) == 0
      and sp.simplify(sp.diff((1 + z)**3 * (1 - z), z) - 2 * (1 + z)**2 * (1 - 2 * z)) == 0)
''')
r("for q in (10, 20, 50, 100, 300, 1000, 10**5):","for q in (10, 20, 50, 100, 302, 1000, 10**5):")
r("okk &= (1 - p_lo) / (1 + p_lo) <= (s0lo + Fr(514, 1000) * ep)**2","okk &= (1 - p_lo) / (1 + p_lo) < (s0lo * (1 + ep))**2")
r("if q == 300: rec = (1 - p_lo) / (1 + p_lo) < Fr(519352, 10**6)**2","if q == 302: rec = (1 - p_lo) / (1 + p_lo) < Fr(519353, 10**6)**2")
r('"slope bound at eps = 1/10 ... 1/100000"','"slope < s0 (1+eps) at eps = 1/10 ... 1/100000"')
r('"eps = 1/300 gives slope < 0.519352 < 0.519355"','"eps = 1/302 gives slope < 0.519353 < 0.519355"')
r('''"sites: 8/eps^4 + 2 with eps = delta/0.514 is at most 0.56/delta^4 + 2", 8 * Fr(514, 1000)**4 <= Fr(56, 100))''','''"sites: 8/eps^4 + 2 with eps = delta/s0 is at most 0.58/delta^4 + 2", 8 * s0hi**4 <= Fr(58, 100))''')
r('''g, cnt, M = brute(Chain(33, 100, 6), 4)
print("    brute force p=33/100", float(Fr(g, S)))
''','')
r('''import sympy as sp
''','''import sympy as sp
import mpmath as mp
''')
r("(needs numpy, sympy)","(needs numpy, sympy, mpmath)")
r('''sl = Chain(5146, 10000); P = sl.coords(3)''','''mp.mp.dps = 90; ok = True
for _ in range(600):
    ch = Chain(rnd.randint(300, 577), 1000, rnd.choice([1, 2, 6])) if rnd.random() < .5 else Chain(rnd.randint(51460000, 57735026), 10**8)
    if ch.al == 1: a_, k = rnd.choice([(0, 1), (1, 0), (1, 1), (rnd.randint(1, 10**6), rnd.randint(0, 10**6)), (rnd.randint(1, 99), rnd.randint(0, 99))])
    else: a_, k = rnd.randint(1, 50), rnd.randint(0, 50)
    ep, pp = mp.mpf(ch.eps.numerator) / ch.eps.denominator, mp.mpf(ch.p.numerator) / ch.p.denominator
    if not (0 < pp**2 * (ch.al + 2) < 1): continue
    val = mp.mpf(S) * (a_**2 + (k * ep)**2 + 2 * a_ * k * ep * pp)**(-mp.mpf(ch.al) / 2)
    ok &= ch.w(a_, k) <= val + mp.mpf(10)**-15 and val <= ch.w(a_, k) + 1 + mp.mpf(10)**-15
check(2, "weight enclosures [W, W+1]/10^60 against mpmath with 90 digits", ok)
sl = Chain(5146, 10000); P = sl.coords(3)''')
r('''class Chain:
''','''class Chain:
''')
open(f,'w').write(s)
E
python3 -I /tmp/fix.py verify.py; timeout 300 python3 -I verify.py > runs/second.log 2>&1; echo exit $?; grep -n "BAD\|Error\|Trace\|CLAIM .*: \| 5: \|mpmath\|time" runs/second.log | cut -c1-200; tail -3 runs/second.log
````

### TOOL RESULT  2026-12-27T10:25:41

````
exit 1
1:CLAIM 1 checks: slopes <= s0 give Delta_k >= 1/|P_end - P_0|
10:CLAIM 2 checks: exact structure of the chain
15:Traceback (most recent call last):
22:AssertionError
    assert 0 < s.p < 1 and s.eps > 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
````

### TOOL CALL Bash  2026-12-27T10:25:44

````
command:
cd /WORK/PC-9010416; T=/TOOLS
(python3 -I $T/list_issues.py PC-9010416 | head -5) & (python3 -I $T/list_issues.py --comments 10416 2>&1 | tail -15 | cut -c1-300) &
(python3 -I $T/list_citing.py 2611.40980 --grep bent,slope,chain,convex 2>&1 | tail -12 | cut -c1-250) & (python3 -I $T/list_citing.py 2409.08632 --grep bent,slope,chain,planar 2>&1 | tail -12| cut -c1-250) &
(curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/commits?per_page=5" | grep -E '"sha"|"date"|"message"' | head -12) & 
(python3 -I $T/read_paper.py 2611.40980 --grep "Theorem 2.1" | head -20 | cut -c1-400) &
(python3 -I $T/read_paper.py 2409.08632 --grep "six" | head -14 | cut -c1-300) & wait
````

### TOOL CALL WebSearch  2026-12-27T10:25:45

````
query:
bent chain Coulomb repulsion ground state energy convexity in particle number planar path slope threshold magic angle negative addition energy

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:25:45

````
query:
doctoral thesis convexity of energy in number of electrons classical Coulomb lattice counterexample planar configuration Riesz potential discrete convexity

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:25:46

````
query:
github.io OR zenodo "Coulomb" chain sites "charge skipping" OR "negative addition gap" zigzag array convexity proof power-law repulsion 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:25:47

````
query:
Monge array inequality pair interaction convex sequence k-subset minimum energy "convex in k" points on a line power law general theorem M-natural convexity

mode:
standard
````

### TOOL RESULT  2026-12-27T10:26:00

````
139: ###### Theorem 2.1 (Ground-state energy convexity on the lattice) .
  149: For the proof of Theorem 2.1 , it will be convenient to work with the representation of canonical lattice determinants in terms of height functions. Hence, let us introduce the necessary notation.
  206: We now need two lemmas to prove Theorem 2.1 . The first lemma is due to Di Marino, Lewin, and Nenna [ 7 ] , and shows that the sum of the interaction energies of the averaged configurations is not larger than the sum of the interaction energies of the initial configurations.
  249: With these estimates at hand, we can now proceed with the proof of Theorem 2.1 .
  251: ###### Proof of Theorem 2.1 .
  369: We start by passing the results of Theorem 2.1 to the continuum limit on a bounded interval and assuming continuous and bounded external and interaction potentials.
  511: By Theorem 2.1 , we already have the convexity of the ground-state energy $E_{n,\delta}(v,w)$ of the discrete system. Therefore, it suffices to show that
    7: We provide the first counterexample showing that the ground state energy of electrons in an external Coulomb potential is not always a convex function of the number of electrons. This convexity has been conjectured for decades and plays an important role in quantum chemistry. Our counterexamp
   23: We provide the first counterexample showing that the ground state energy of electrons in an external Coulomb potential is not always a convex function of the number of electrons. This convexity has been conjectured for decades and plays an important role in quantum chemistry. Our counterexamp
  415: We conclude this section with two remarks. First, one can add to the six nuclei any number of even smaller charges placed very far away to obtain a counterexample for $N=3$ and any $K\geqslant 6$. By this procedure, one can also ensure that the total nuclear charge is an integer. Second, in o
[{"sha":"3cef8f19d365b82dfdd85e40f9882b118857f41d","node_id":"C_kwDOWjW9MdoAKDNjZWY4ZjE5ZDM2NWI4MmRmZGQ4NWU0MGY5ODgyYjExODg1N2Y0MWQ","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T07:43:10Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T07:43:10Z"},"message":"Bound the critical slope for negative addition gaps in a bent Coulomb chain","tree":{"sha":"11931786375f6e28b4295456de6a95ebcec5ec41","url":"https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/git/trees/11931786375f6e28b4295456de6a95ebcec5ec41"},"url":"https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/git/commits/3cef8f19d365b82dfdd85e40f9882b118857f41d","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/commits/3cef8f19d365b82dfdd85e40f9882b118857f41d","html_url":"https://github.com/DelicateNorman/bent-coulomb-arrays/commit/3cef8f19d365b82dfdd85e40f9882b118857f41d","comments_url":"https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/commits/3cef8f19d365b82dfdd85e40f9882b118857f41d/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/p
[... 2832 more characters cut ...]
````

### TOOL RESULT  2026-12-27T10:26:05

````
Web search results for query: "doctoral thesis convexity of energy in number of electrons classical Coulomb lattice counterexample planar configuration Riesz potential discrete convexity"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2409.08632v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2409.08632v3"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2409.08632v1"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2409.08632"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2409.08632"},{"title":"Mathematical Physics","url":"https://pdf.arxiv.org/abs/2409.08632"},{"title":"Ground state energy is not always convex in the number of electrons","url":"https://arxiv.org/pdf/2409.08632"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2409.08632"},{"title":"convexity in N v03","url":"https://cvgmt.sns.it/media/doc/paper/6783/convexity-in-N_v03.pdf"},{"title":"The Ground State Energy is not Always Convex in the Number of Electrons","url":"https://secure.math.ubc.ca/Links/ProbSeminar/seminar2023/Nenna.html"}]

I didn't find a doctoral thesis matching your query. The closest match is a 2024 arXiv paper by Di Marino, Lewin, and Nenna, which gives a counterexample to convexity of ground-state energy in the electron count for Coulomb systems.

- **Main result:** The paper reports the ground state energy of 3 electrons is shown to be higher than the average of the energies for 2 and 4 electrons. Its counterexample involves six nuclei with small fractional charges placed far apart.
- **Method:** The authors start with classical electrons hopping on finitely many sites, following Lieb's approach, and then extend the result to the quantum case by a perturbation argument (Similarly as for Lieb's counterexample,11 we first consider classical electrons hopping on finitely many sites. Then we extend the counterexample to the quantum case by a perturbation argument.).
- **Prior work:** Lieb provided a counterexample for N = 2, with classical hard spheres hopping on 4 sites in space. Lieb's construction was recently generalized by Ayers to Coulomb interaction.
- **Open questions:** The authors note that this article raises the question of whether the energy convexity really holds for all possible molecules (with nuclei of integer charge). The counterexample uses non-integer charges, so the integer-charge case remains open.

I found nothing in these results about a planar configuration or a Riesz-potential discrete convexity framework, so those parts of your query are unconfirmed. A targeted search for the thesis itself, or for Ayers' Coulomb generalization, would be the next step.


````

### TOOL RESULT  2026-12-27T10:26:05

````
Web search results for query: "bent chain Coulomb repulsion ground state energy convexity in particle number planar path slope threshold magic angle negative addition energy"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2409.08632"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2409.08632"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2409.08632v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2409.08632v3"},{"title":"arxiv.org","url":"https://arxiv.org/html/2409.08632v2"},{"title":"Electrostatic bending response of a charged helix","url":"https://arxiv.org/pdf/1712.05772"},{"title":"Ground state, vibrational spectrum and deterministic transport of a chain of charged particles","url":"https://arxiv.org/pdf/cond-mat/0305355"},{"title":"Ground state energy is not always convex in the number of electrons","url":"https://arxiv.org/pdf/2409.08632"},{"title":"Correlation and confinement induced itinerant ferromagnetism in chain structures","url":"https://arxiv.org/pdf/0906.0520"},{"title":"Devil's staircase phase diagram of the fractional quantum Hall effect in the thin-torus limit","url":"https://arxiv.org/pdf/1508.04414"}]

The search turned up a clear result on the convexity question, but nothing on the bent-chain, planar-path, or magic-angle parts of your query.

**Convexity in electron number:** A 2024 paper by Di Marino, Lewin, and Nenna reports a counterexample to the conjectured convexity of ground state energy in electron number for Coulomb systems. Their example uses six nuclei with small fractional charges placed far apart. The ground state energy of 3 electrons is higher than the average of the energies for 2 and 4 electrons. The authors also show that the nuclei can bind 2 or 4 electrons, but not 3. The result is for fractional nuclear charges; the conjecture remains open for real nuclei with integer charges. Before this, the property was rigorously known only in a few special cases, such as N=1, since after removing the Coulomb repulsion between two electrons we obtain E[V,2] ⩾ 2E[V,1].

**Bent chains:** The results on bent or helical charge chains were less directly relevant. One paper studies how bending a linear chain of charges raises the interparticle distances and potential energies, which makes bending unfavorable in the small-bending limit. That paper is about helical geometry and electrostatic bending response, not the energy-versus-particle-number convexity you asked about.

**Not found:** I found no sources on planar-path slope thresholds, magic angles, or negative addition energy in bent Coulomb chains. A more specific search, or a look at the 2024 paper's full text, would be needed for those.


````

### TOOL RESULT  2026-12-27T10:26:05

````
Web search results for query: "github.io OR zenodo "Coulomb" chain sites "charge skipping" OR "negative addition gap" zigzag array convexity proof power-law repulsion 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1804.05743.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1804.05743"},{"title":"Note on Crystallization for Alternating Particle Chains","url":"https://pubmed.ncbi.nlm.nih.gov/33087987/"},{"title":"Symmetry breaking in quasi-1D Coulomb systems","url":"https://ar5iv.arxiv.org/html/1008.3678"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevB.77.064111"},{"title":"Ground state energy is not always convex in the number of electrons","url":"https://arxiv.org/pdf/2409.08632"},{"title":"Note on crystallization for alternating particle chains","url":"https://ar5iv.labs.arxiv.org/html/1804.05743"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1008.3678"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0710.1831"},{"title":"Note on crystallization for alternating particle chains","url":"https://ar5iv.arxiv.org/html/1804.05743"}]

I ran one search and found no sources matching the specific combination (github.io/zenodo, "charge skipping," "negative addition gap"). The closest results are general literature on Coulomb and power-law chains:

- **Alternating chains and crystallization (Bétermin, Knüpfer, Nolte, 2020):** This paper, published in J Stat Phys, proves the crystallization at any scale for neutral and non-neutral systems with inverse power laws interactions, including the three-dimensional Coulomb potential. It is the most relevant hit for the convexity and power-law repulsion angle. It also derives a necessary condition for crystallization at high density based on the positivity of the Fourier transform of the interaction potentials sum.
- **Zigzag transition in ion chains (Phys. Rev. B 77, 064111, and arXiv 0710.1831):** These works describe a confined single-charge chain that exhibits a sudden transition to a zigzag configuration when the radial potential reaches a critical value, depending on the particle number. The arXiv version treats this as a phase transition of second order, whose order parameter is the crystal displacement from the chain axis.
- **Classical electrons on finite site sets (arXiv 2409.08632):** This paper studies Coulomb energies for classical electrons hopping on a finite set of sites, and constructs a counterexample to a convexity property. It is related to site-based Coulomb problems but does not mention charge skipping.

Nothing I found addresses "charge skipping" or a "negative addition gap" directly, and no github.io or Zenodo pages appeared. A narrower search, such as "Zenodo Coulomb chain code" or "charge skipping ion chain," may find those.


````

### TOOL RESULT  2026-12-27T10:26:06

````
Web search results for query: "Monge array inequality pair interaction convex sequence k-subset minimum energy "convex in k" points on a line power law general theorem M-natural convexity"

Links: [{"title":"Mathematics > Analysis of PDEs","url":"https://arxiv.org/abs/1808.04318v1"},{"title":"Polynomial-Time Riesz-Energy Subset Selection for Ordered Point Sets on Lines and $\\ell_1$-Staircases","url":"https://arxiv.org/pdf/2606.16946"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10065785"},{"title":"Exact and Fast Subset Selection Algorithms for the Bi-objective Integral R2 Indicator","url":"https://arxiv.org/pdf/2606.23365"},{"title":"On the global minimum of the classical potential energy for clusters bound by many-body forces","url":"https://ar5iv.labs.arxiv.org/html/2312.00988"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1507.08522"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2401.07880"},{"title":"Monge array","url":"https://en.wikipedia.com/wiki/Monge_array"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2312.00988"},{"title":"The structure and normalized volume of Monge polytopes","url":"https://arxiv.org/pdf/2311.07522"}]

The search turned up nothing that states the general theorem you're describing. It did surface a few related papers.

- **Closest match:** A 2026 arXiv preprint on Riesz-energy subset selection for ordered points on a line. It proves a Monge inequality for the pair terms of a power-law energy, with h(t) = t^{-s} and s > 0. It also notes that the Riesz objective is exactly a sum over pairs, with no triple terms or other global terms. That is the structure your query describes, though I didn't see a general convexity-in-k theorem stated.
- **Related subset-selection paper:** A second 2026 arXiv preprint applies the same Monge-to-lattice-to-min-cut strategy to a bi-objective indicator. It credits the one-dimensional Riesz-energy subset-selection work of Emmerich for that approach.
- **Definition:** Wikipedia's Monge array page gives the defining 2×2 submatrix condition and notes that every Monge array is totally monotone.
- **Energy monotonicity:** Kiessling and Wales (arXiv 2312.00988) prove monotonicity in N of the optimal average K-body energy for clusters with irreducible K-body interactions. That is an N-direction result, not a k-subset convexity result.
- **Not a match:** The Monge-transport papers I found (arXiv 1808.04318 and 2401.07880) concern optimal transport, not the k-subset energy problem.

I did not find a paper that explicitly proves M-natural convexity or convexity in k for this problem. The 2026 preprints may be the best starting point, and a more targeted search on "M-natural convexity" or "discrete convexity subset energy" might turn up the general theorem.


````

### TOOL CALL Bash  2026-12-27T10:26:12

````
command:
cd /WORK/PC-9010416; T=/TOOLS
cat > /tmp/fix2.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''Chain(rnd.randint(300, 577), 1000, rnd.choice([1, 2, 6])) if rnd''','''Chain(rnd.randint(200, 353), 1000, rnd.choice([1, 2, 6])) if rnd''')
r('''    if not (0 < pp**2 * (ch.al + 2) < 1): continue
''','')
open(f,'w').write(s)
E
python3 -I /tmp/fix2.py out/verify.py; (cd out; timeout 300 python3 -I verify.py > runs/second.log 2>&1; echo exit $?; grep -n "BAD\|Error\|Trace\|^CLAIM .*: P\|^CLAIM .*: F\| 5: \|mpmath\|time" runs/second.log | cut -c1-200) &
(python3 -I $T/read_paper.py 2606.16946 | head -60 | cut -c1-900; python3 -I $T/read_paper.py 2606.16946 --grep "convex" | head -20 | cut -c1-300) & wait
````

### TOOL RESULT  2026-12-27T10:26:16

````
cache file: /PAPERS/2606.16946.txt (1373 lines)
# Polynomial-Time Riesz-Energy Subset Selection for Ordered Point Sets on Lines and $\ell_1$-Staircases

arXiv:2606.16946 (fetched 2026-12-27)

## Abstract

We study efficient algorithms for one-dimensional fixed-cardinality minimum Riesz $s$-energy subset selection on ordered real-line point sets and propose and test a polynomial-time exact s-t cut-based algorithm for this problem. Given $x_1<\cdots<x_n$, an exponent $s>0$, and a cardinality $k$, the task is to choose $1\leq i_1<\cdots<i_k\leq n$ minimizing $E_s(i_1,\ldots,i_k)=\sum_{1\leq p<q\leq k}(x_{i_q}-x_{i_p})^{-s}$. We prove that the one-dimensional Riesz interaction satisfies a Monge inequality. When feasible subsets are encoded as increasing index vectors, this property implies submodularity on a finite distributive lattice and yields polynomial-time solvability by submodular minimization over such lattices. The structural reduction holds for every real $s>0$. We also derive an explicit minimum $S$--$T$ cut formulation with $k(n-k)$ threshold variables and $O(k^2(n-k)^2)$ finite p

Full text source: arxiv html

section headings:
   11: # Polynomial-Time Riesz-Energy Subset Selection for Ordered Point Sets on Lines and $\ell_{1}$-Staircases
   19: ###### Abstract
   34: ## 1 Introduction
   50: ###### Example 1 (Ten equally spaced points) .
   96: ## 2 Related work
  143: ## 3 The lattice of feasible index vectors
  172: ## 4 The Monge inequality
  176: ###### Lemma 1 (One-dimensional Riesz interaction is Monge) .
  186: ###### Proof.
  211: ###### Proposition 1 (Submodularity on the fixed-cardinality lattice) .
  219: ###### Proof.
  289: ## 5 Threshold variables, triangular expansion, and an explicit min-cut formulation
  333: ###### Lemma 2 (Triangular threshold expansion) .
  360: ###### Proof.
  441: ## 6 Algorithm
  495: ## 7 Correctness
  497: ###### Theorem 1 .
  501: ###### Proof.
  538: ## 8 Complexity
  620: ### 8.1 Empirical Runtime Efficiency
  726: ## 9 Small verification examples
  764: ## 10 Relation to submodular minimization
  772: ## 11 $\ell_{1}$-staircase Pareto front example
  849: ## 12 Conclusions and Outlook
  884: ## Appendix A Appendix: A simple guide to order ideals, distributive lattices, and cuts
  890: ### A.1 Partial orders and order ideals
  907: ### A.2 A small order ideal of feasible vectors
  957: ### A.3 From feasible vectors to ideals and back
  983: ### A.4 Why this is a distributive lattice
 1010: ### A.5 Why submodularity gives a lattice reduction
 1023: ### A.6 Why a minimum cut enforces order ideals
 1048: ### A.7 Two elementary cuts in a weighted directed graph
 1071: ### A.8 Min-cut examples for $k$-subset selection
 1169: ### A.9 How the energy is encoded by finite cut arcs
 1208: ### Reproducibility note
 1214: ### Declaration on the use of generative AI
 1222: ### Acknowledgment
 1226: ## References
exit 0
15:  [ok] 2: weight enclosures [W, W+1]/10^60 against mpmath with 90 digits 
36:  [ok] 5: tan(theta)^2 = (1-p)/(1+p) equals s0^2 at p = 1/sqrt3 
37:  [ok] 5: (2/3) / ((1+p) sqrt(1-p^2)) = s0 at p = 1/sqrt3, and (1+p)^3 (1-p) decreases for p > 1/2 
38:  [ok] 5: 0.51763809020 < s0 < 0.51763809021 
39:  [ok] 5: slope < s0 (1+eps) at eps = 1/10 ... 1/100000 
40:  [ok] 5: eps = 1/302 gives slope < 0.519353 < 0.519355 (M = 66545356926 sites suffice)
41:  [ok] 5: sites: 8/eps^4 + 2 with eps = delta/s0 is at most 0.58/delta^4 + 2 
50:time 3.1 s
51:CLAIM 1: PASS  slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0
52:CLAIM 2: PASS  height form and signs of the couplings of the two-slope chain
53:CLAIM 3: PASS  Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4
54:CLAIM 4: PASS  explicit chains with 80454 and 3202 sites have Delta_{M/2} < 0
55:CLAIM 5: PASS  slopes tend to s0, so s_c = (sqrt3-1)/sqrt2
56:CLAIM 6: PASS  for r^(-alpha) the threshold is tan(arctan(sqrt(1+alpha))/2)
[1]-  Done                    ( cd out; timeout 300 python3 -I verify.py > runs/seco
[... 303 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:28:34

````
command:
cd /WORK/PC-9010416/out; date -u
cat > proof.md <<'E'
# The slope threshold of a bent Coulomb chain is $(\sqrt3-1)/\sqrt2$

## 0. Statement

Sites $P_0,\dots,P_{M-1}$ lie in the plane with strictly increasing $x$-coordinates. The largest absolute bond slope is $s(P)$. The pair weights are $w_{ij}=1/|P_i-P_j|$. The Hamiltonian is
$$H=-\sum_i t_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)+\sum_i v_in_i+\sum_{i<j}w_{ij}n_in_j ,\qquad t_i>0,\ v_i\in\mathbb R,$$
for spinless fermions. $E_k$ is the lowest energy with $k$ particles, $E_0=0$, and $\Delta_k=E_{k-1}+E_{k+1}-2E_k$ for $1\le k<M$. The number $s_c$ is the infimum of $s(P)$ over all data with some $\Delta_k<0$. Put
$$s_0=\frac{\sqrt3-1}{\sqrt2}=0.517638\ldots,\qquad s_0=\tan\theta_0,\quad \tan2\theta_0=\sqrt2,\quad \cos2\theta_0=1/\sqrt3 .$$

**Theorem 1.** $s_c=s_0$. More precisely:

- (A) If $s(P)\le s_0$, then $\Delta_k\ge 1/|P_{M-1}-P_0|>0$ for all $k$, all $v_i$ and all $t_i>0$.
- (B) Let $0<\varepsilon\le1/10$ and let $N$ be an integer with $N+1\ge2\varepsilon^{-4}$. The chain of Section 2 has $M=4N+2$ sites and $s_0<s(P)<s_0(1+\varepsilon)$. With $v_i=-\frac12\sum_{j\ne i}w_{ij}$ and any $t_i>0$ with $\sum t_i\le0.0375\,\varepsilon^4$ it has $\Delta_{M/2}\le-0.2\,\varepsilon^4<0$.

Consequently for each $0<\delta\le s_0/10$ there is a chain with $s(P)<s_0+\delta$, with at most $0.58\,\delta^{-4}+2$ sites, and with $\Delta_{M/2}<0$. The infimum is not attained, by (A).

**Theorem 2.** Replace the repulsion by $w_{ij}=|P_i-P_j|^{-\alpha}$ with a fixed $\alpha>0$. Then the threshold is
$$s_c(\alpha)=\tan\left(\tfrac12\arctan\sqrt{1+\alpha}\right),$$
and $\Delta_k\ge|P_{M-1}-P_0|^{-\alpha}$ whenever $s(P)\le s_c(\alpha)$.

**What is known and what is new.** Part (A) is the result of X. Zhang and Z. Cui (note *How straight must a Coulomb array be?*, repository DelicateNorman/bent-coulomb-arrays, commit 3cef8f1, Sections 3 to 7). It extends the straight-chain argument of Carvalho Corso (arXiv:2611.40980, Section 2). Section 1 below gives a full proof along their lines, so that the text is complete. The same note proves $s_c<0.519355$ with a 110-site array and states in Section 17 as open "whether one can push a strict counterexample down to every slope budget above $s_0$". Part (B), the equality $s_c=s_0$, and Theorem 2 are new.

**Bond notation.** There are $M+1$ bonds $l=0,\dots,M$. Bond $l$ joins site $l-1$ to site $l$. Bonds $0$ and $M$ are the two outer half-lines. For $0\le l$, $l+2\le l'\le M$ define
$$a_{ll'}=w_{l,l'-1}-w_{l-1,l'-1}-w_{l,l'}+w_{l-1,l'},\tag{0.1}$$
where a weight is $0$ if one of its indices is $-1$ or $M$. The pair $(l,l')$ stands for the interval of sites $l,\dots,l'-1$, which has at least two sites. For $i<j$ the sum of $a_{ll'}$ over all intervals containing both $i$ and $j$ (that is $l\le i$, $l'\ge j+1$) telescopes to $w_{ij}$. Therefore, for any numbers $z_i$,
$$\sum_{i<j}w_{ij}z_iz_j=\sum_{l<l'}a_{ll'}\sum_{l\le i<j<l'}z_iz_j .\tag{0.2}$$

**Mixed difference formula.** Let $f(D)=|D|^{-\alpha}$. Let a first segment have start $A$ and displacement $a$, and a second segment start $C$ and displacement $b$, at positive distance from each other. Then with $X=A+sa$, $Y=C+tb$, $D=Y-X$, $r=|D|$, $e=D/r$,
$$f(C-A-a)-f(C-A)-f(C+b-A-a)+f(C+b-A)=\int_0^1\!\!\int_0^1 \frac{\alpha}{r^{\alpha+2}}\big[(\alpha+2)(a\cdot e)(b\cdot e)-a\cdot b\big]\,ds\,dt .\tag{0.3}$$
Indeed the left side is $-\int\!\!\int\partial_s\partial_tf(Y-X)$, and $-\partial_s\partial_tf(Y-X)=a\cdot(\nabla^2f)(D)\,b$. If $a$, $b$ make signed angles $A',B'$ with $e$, the bracket equals $|a||b|$ times
$$(\alpha+2)\cos A'\cos B'-\cos(A'-B')=\cos A'\cos B'\,(\alpha+1-\tan A'\tan B').\tag{0.4}$$

## 1. The lower bound (part A, and the lower half of Theorem 2)

Let $\alpha>0$, let $\theta_\alpha=\frac12\arctan\sqrt{1+\alpha}<\pi/4$ and assume $s(P)\le\tan\theta_\alpha$. For $\alpha=1$ this is $s(P)\le s_0$.

**Lemma 1.1.** All $a_{ll'}\ge0$, and $a_{0M}=w_{0,M-1}>0$.

*Proof.* Every bond makes an angle at most $\theta_\alpha$ in absolute value with the $x$-axis. A chord between two points of the path, taken in the direction of increasing $x$, is a positive combination of bond directions, so it lies in the same cone. Two vectors in this cone make an angle at most $2\theta_\alpha<\pi/2$. For $1\le l$, $l'\le M-1$ use (0.3) for bonds $l$ and $l'$. They are separated by at least one bond, so by a positive horizontal gap. The angles satisfy $|A'|,|B'|\le2\theta_\alpha$, so the cosines are positive and $\tan A'\tan B'\le\tan^22\theta_\alpha=1+\alpha$. By (0.4) the integrand is nonnegative. For $l=0<l'<M$ we have $a_{0l'}=w_{0,l'-1}-w_{0,l'}$. The chord from $P_0$ to $P_{l'}$ is the chord from $P_0$ to $P_{l'-1}$ plus a vector at an acute angle to it, so it is longer and $a_{0l'}>0$. The case $l>0$, $l'=M$ is the mirror image. Finally $a_{0M}=w_{0,M-1}$. $\square$

For an occupation $n$ let $h_l=\sum_{i<l}n_i$, $0\le l\le M$. Heights start at $h_0=0$, have steps in $\{0,1\}$ and end at the particle number. By (0.2) the diagonal energy is
$$D(h)=\sum_iv_in_i+\sum_{l<l'}a_{ll'}\binom{h_{l'}-h_l}{2}.$$

**Lemma 1.2.** Let $h$ have $k-1$ and $q$ have $k+1$ particles. Put $u=\min(h+1,q)$ and $u'=\max(h,q-1)$ coordinatewise. Both are height vectors with $k$ particles, and $D(h)+D(q)\ge D(u)+D(u')+w_{0,M-1}$.

*Proof.* If two integer sequences have steps in $\{0,1\}$, so do their minimum and their maximum. The end values are $u_0=\min(1,0)=0$, $u_M=k$, $u'_0=\max(0,-1)=0$, $u'_M=k$. Since $u+u'=h+q$, the terms with $v_i$ agree on both sides. At each coordinate, $(u,u'+1)$ is the sorted version of $(h+1,q)$. For real numbers $a\le b$, $c\le d$ we have $(a-c)^2+(b-d)^2\le(a-d)^2+(b-c)^2$, because the difference of the two sides is $2(b-a)(d-c)$. Hence for each $l<l'$ the pair of counts $(u_{l'}-u_l,\,u'_{l'}-u'_l)$ has the same sum as $(h_{l'}-h_l,\,q_{l'}-q_l)$ and no larger sum of squares, so no larger sum of $\binom{\cdot}{2}$. With $a_{ll'}\ge0$ every interval contributes with the right sign. For $(l,l')=(0,M)$ the gain is $\binom{k-1}2+\binom{k+1}2-2\binom k2=1$, which is worth $a_{0M}=w_{0,M-1}$. $\square$

**Lemma 1.3 (four functions).** Let $F,G,H,I\ge0$ be finitely supported on $\mathbb Z^r$ with $F(x)G(y)\le H(\min(x,y))\,I(\max(x,y))$ for all $x,y$. Then $\sum F\sum G\le\sum H\sum I$. (This is a form of the theorem of Ahlswede and Daykin.)

*Proof.* All supports lie in a box. Encode a coordinate with $m+1$ possible values by $m$ bits, the value $j$ being $1^j0^{m-j}$. This respects minimum and maximum. Extend the functions by zero to all bit strings. The hypothesis stays true, because the set of codes is closed under both operations. So assume the domain is $\{0,1\}^d$. Sum over the last bit in all four functions. For fixed remaining bits $x,y$ write $F_i,G_i$ for the values at $x,y$ with last bit $i$, and $H_i,I_i$ for those at $\min(x,y),\max(x,y)$. Then $F_0G_0\le H_0I_0$, $F_1G_1\le H_1I_1$, and $a=F_0G_1$, $b=F_1G_0$ are both at most $P=H_0I_1$. Also $ab\le PQ$ with $Q=H_1I_0$. If $P=0$ then $a+b=0$. If $P>0$ then $(P-a)(P-b)\ge0$ gives $a+b\le P+ab/P\le P+Q$. Adding up, $(F_0+F_1)(G_0+G_1)\le(H_0+H_1)(I_0+I_1)$. So the hypothesis survives the summation of one bit, and $d$ steps give the claim. $\square$

*Proof of (A).* Order the creation operators by site. A hop between neighbouring sites passes no other particle, so in the occupation basis $H$ has diagonal $D(h)$ and off-diagonal entry $-t_{l-1}$ between two height vectors that differ by $1$ at the single coordinate $l$, $1\le l\le M-1$. For $a>0$ let, in each particle sector,
$$K_a(h,g)=e^{-aD(h)}\prod_{l=1}^{M-1}(a\,t_{l-1})^{|h_l-g_l|}.$$
Then $K_a=1-aH+O(a^2)$, so for fixed $\beta>0$ and $a=\beta/p$ we get $\operatorname{Tr}K_a^p\to Z_k(\beta)=\operatorname{Tr}_ke^{-\beta H}$ as $p\to\infty$. The trace is a sum over cyclic sequences $h^{(1)},\dots,h^{(p)}$ of height vectors, with weight $\Omega_k(h^{(\cdot)})$ equal to the product of the entries. Let $p$ be so large that $a\,t_i\le1$ for all $i$. Take a sequence $h^{(\cdot)}$ with $k-1$ and a sequence $q^{(\cdot)}$ with $k+1$ particles and form $u^{(\tau)},u'^{(\tau)}$ in every slice. By Lemma 1.2 the diagonal factors satisfy $e^{-a\sum(D(h)+D(q))}\le e^{-\beta w_{0,M-1}}e^{-a\sum(D(u)+D(u'))}$. For $a\le b$, $c\le d$ also $|a-c|+|b-d|\le|a-d|+|b-c|$. (The function $x\mapsto|x-c|-|x-d|$ is nondecreasing for $c\le d$.) So for each $l$ and each time step the sum of the two exponents of $a\,t_{l-1}\le1$ does not increase when $(h+1,q)$ is sorted. Together
$$\Omega_{k-1}(h^{(\cdot)})\,\Omega_{k+1}(q^{(\cdot)})\le e^{-\beta w_{0,M-1}}\,\Omega_k(u^{(\cdot)})\,\Omega_k(u'^{(\cdot)}).$$
Apply Lemma 1.3 on $\mathbb Z^{(M+1)p}$ with $F(x)=\Omega_{k-1}(x-1)$, $G(y)=\Omega_{k+1}(y)$, $H(z)=e^{-\beta w_{0,M-1}}\Omega_k(z)$, $I(z)=\Omega_k(z-1)$, where the weights are $0$ outside the admissible sequences. Since $\min(h+1,q)=u$ and $\max(h+1,q)=u'+1$, the hypothesis is the last display. The result is $\operatorname{Tr}_{k-1}K_a^p\operatorname{Tr}_{k+1}K_a^p\le e^{-\beta w_{0,M-1}}(\operatorname{Tr}_kK_a^p)^2$. Let $p\to\infty$, take logarithms, divide by $-\beta$ and let $\beta\to\infty$. This gives $E_{k-1}+E_{k+1}\ge2E_k+w_{0,M-1}$. $\square$

So $s_c\ge s_0$, and no array with $s(P)\le s_0$ has a negative gap.

## 2. The chain

Now $\alpha=1$ until Section 6. Let $0<\varepsilon\le1/10$. Let $p>0$ be the positive root of
$$3p^2+4\varepsilon p=1,\qquad p=\frac{\sqrt{3+4\varepsilon^2}-2\varepsilon}{3},\tag{2.1}$$
and $\theta\in(0,\pi/4)$ with $\cos2\theta=p$. Put
$$v=(\cos\theta,\sin\theta),\quad u=(\cos\theta,-\sin\theta),\quad v\cdot u=p,\qquad \omega=v+\varepsilon u .$$
The chain has a central bond from $-v$ to $v$. The right half has the sites
$$v+j\omega\ (0\le j\le N),\qquad v+j\omega+\varepsilon u\ (0\le j\le N-1),$$
in the order $v,\ v+\varepsilon u,\ v+\omega,\ v+\omega+\varepsilon u,\dots,v+N\omega$. The left half is the image under $P\mapsto-P$. There are $M=2(2N+1)=4N+2$ sites, the $x$-coordinates increase, and every bond has slope $\pm\tan\theta$. The bonds are named as follows.

- Inactive bonds are parallel to $v$: the central bond $I_0$ (length $2$), $I_j$ from $v+(j-1)\omega+\varepsilon u$ to $v+j\omega$ for $1\le j\le N$, and their mirror images $I_{-j}$.
- Active bonds are $R_k$ from $v+(k-1)\omega$ to $v+(k-1)\omega+\varepsilon u$ for $1\le k\le N$, their mirror images $L_k$, and the two outer half-lines $R_{N+1}$, $L_{N+1}$.

From left to right active and inactive bonds alternate, starting and ending with a half-line. Bonds of the same kind have indices of equal parity, and bonds of different kinds have indices of different parity.

**Lemma 2.1.** $0.5145<p<1/\sqrt3<0.57736$, $\ 1+\varepsilon p\le|\omega|$, $\ |\omega|^2\le1.1255$, $\ |\omega|^5\le1.344$, and $s_0<\tan\theta<s_0(1+\varepsilon)$.

*Proof.* By (2.1) $p$ decreases in $\varepsilon$ and $p<1/\sqrt3$. At $\varepsilon=0.1$ the value $0.5145$ gives $3p^2+4\varepsilon p<1$, so the root is larger. $|\omega|^2=1+2\varepsilon p+\varepsilon^2$ lies between $(1+\varepsilon p)^2$ and $1+0.2\cdot0.57736+0.01<1.1255$, and $1.1255^5<1.344^2$. Next, $\tan\theta=g(p)$ with $g(x)=\sqrt{(1-x)/(1+x)}$, and $g(1/\sqrt3)=s_0$ since $\cos2\theta_0=1/\sqrt3$. As $g$ decreases, $\tan\theta>s_0$. Further $-g'(x)=\big((1+x)^3(1-x)\big)^{-1/2}$, and $(1+x)^3(1-x)$ has derivative $2(1+x)^2(1-2x)<0$ for $x>1/2$. So on $[p,1/\sqrt3]$ we have $-g'\le-g'(1/\sqrt3)=\frac{3}{\sqrt2(\sqrt3+1)}=\frac32s_0$. By (2.1) $1/\sqrt3-p=\frac{2\varepsilon-(\sqrt{3+4\varepsilon^2}-\sqrt3)}{3}<\frac23\varepsilon$. Hence $\tan\theta-s_0<\varepsilon s_0$. $\square$

## 3. Couplings of the chain

Let $f(D)=1/|D|$ and $F(D)=f(D-\varepsilon u)+f(D+\varepsilon u)-2f(D)$. If two active bonds with displacement $\varepsilon u$ have starting points at separation $D$, then (0.1) gives the coupling $F(D)$. Every $D$ below is $v+n\omega$ or $n\omega$ with $n\ge1$. For such $D$ we have $D\cdot v\ge1$, so $|D|\ge1$. Let $c=u\cdot D/|D|$ and $\delta=\varepsilon/|D|\le1/10$. The Legendre expansion of $|D\pm\varepsilon u|^{-1}$ gives
$$F(D)=\frac2{|D|}\sum_{m\ge1}P_{2m}(c)\,\delta^{2m}=\frac{\varepsilon^2G(D)}{|D|^5}+\frac{2\varepsilon^4P_4(c)}{|D|^5}+\frac{2\rho}{|D|},\qquad G(D)=3(u\cdot D)^2-|D|^2,\quad|\rho|\le\frac{\delta^6}{1-\delta^2}.\tag{3.1}$$
Here $2P_2(c)=3c^2-1$ and $|P_{2m}|\le1$. Also $P_4(c)=\frac{35}{8}(c^2-\frac37)^2-\frac37\ge-\frac37$.

**Lemma 3.1.** $G(n\omega)=2\varepsilon^2n^2$ and $G(v+n\omega)=2\varepsilon^2n^2-4\varepsilon p(n+1)$.

*Proof.* We have $u\cdot\omega=p+\varepsilon$ and $v\cdot\omega=1+\varepsilon p$. By (2.1), $3p^2-1=-4\varepsilon p$. So $G(\omega)=3(p+\varepsilon)^2-(1+2\varepsilon p+\varepsilon^2)=3p^2-1+4\varepsilon p+2\varepsilon^2=2\varepsilon^2$. The mixed term is $3p(p+\varepsilon)-(1+\varepsilon p)=3p^2-1+2\varepsilon p=-2\varepsilon p$, and $G(v)=3p^2-1=-4\varepsilon p$. Therefore $G(v+n\omega)=-4\varepsilon p-4n\varepsilon p+2n^2\varepsilon^2$. $\square$

**Lemma 3.2 (same side).** The coupling of $R_k$ and $R_{k+n}$ with $n\ge1$, $k+n\le N$, is $A(n)=F(n\omega)\ge0.83\,\varepsilon^4/n^3>0$. The coupling of $R_N$ with the half-line $R_{N+1}$ is $1-1/|\omega|\ge0.83\,\varepsilon^4$. The same holds on the left.

*Proof.* Here $|D|=n|\omega|\ge n$. By (3.1) and Lemma 3.1
$$A(n)\ge\frac{\varepsilon^4}{n^3|\omega|^5}\Big(2-\frac{6}{7n^2}-\frac{2\varepsilon^2}{n^4|\omega|^2(1-\varepsilon^2)}\Big)\ge\frac{\varepsilon^4}{1.344\,n^3}\Big(\frac87-\frac{2\varepsilon^2}{1-\varepsilon^2}\Big)\ge\frac{0.83\,\varepsilon^4}{n^3}.$$
For the half-line, $a_{lM}=w_{l,M-1}-w_{l-1,M-1}$. The last site is at distance $|v|=1$ from the end of $R_N$ and at distance $|\omega|$ from its start. Finally $1-1/|\omega|\ge\varepsilon p/(1+\varepsilon p)\ge0.48\,\varepsilon\ge0.83\,\varepsilon^4$. $\square$

**Lemma 3.3 (across the centre).** For $1\le k,l\le N$ the coupling of $L_k$ and $R_l$ is $B(n)=F(v+n\omega)$ with $n=k+l-1$. We have
$$B(n)=\frac{2\varepsilon^3}{|D|^5}\big[\varepsilon n^2-2p(n+1)+r_n\big],\qquad|r_n|\le1.003\,\varepsilon,\qquad n+1\le|D|\le(n+1)|\omega| .\tag{3.2}$$
Consequently, with $B^+=\max(B,0)$ and $B^-=\min(B,0)$,

1. $B(1)\le-0.086\,\varepsilon^3$,
2. $\sum_{n\ge1}n\,B^+(n)\le2.05\,\varepsilon^5$,
3. $\sum_{n\ge1}n(n-1)|B^-(n)|\le1.6\,\varepsilon^3$.

*Proof.* $L_k$ starts at $-(v+(k-1)\omega+\varepsilon u)$ and $R_l$ starts at $v+(l-1)\omega$. The separation is $2v+(k+l-2)\omega+\varepsilon u=v+(k+l-1)\omega$. Now $D\cdot v=1+n(1+\varepsilon p)\ge n+1$ and $|D|\le1+n|\omega|\le(n+1)|\omega|$. Formula (3.2) is (3.1) with Lemma 3.1 and $r_n=\varepsilon P_4(c)+|D|^4\rho/\varepsilon^3$. Since $|D|\ge2$, $|r_n|\le\varepsilon\big(1+\frac{\varepsilon^2/4}{1-\varepsilon^2/4}\big)\le1.003\,\varepsilon$.

(1) For $n=1$ the bracket is at most $2.003\,\varepsilon-4p\le0.2003-2.058<0$, and $|D|^5\le32\cdot1.344$. So $B(1)\le-\frac{2\cdot1.8577}{43.008}\varepsilon^3\le-0.086\,\varepsilon^3$.

(2) If $B(n)>0$, then $\varepsilon(n^2+1.003)>2p(n+1)$. As $n^2+1.003\le(n+1)^2$, this gives $n+1>2p/\varepsilon\ge1.029/\varepsilon$. For these $n$, $n\,B^+(n)\le2\varepsilon^4\frac{n(n^2+1.003)}{(n+1)^5}\le\frac{2\varepsilon^4}{(n+1)^2}$. From $\frac1{m^2}\le\frac1{m-1/2}-\frac1{m+1/2}$ we get $\sum_{m>z}m^{-2}\le\frac1{z-1/2}$ for $z>1/2$. So the sum is at most $2\varepsilon^4\cdot\frac{\varepsilon}{1.029-\varepsilon/2}\le2.05\,\varepsilon^5$.

(3) $|B^-(n)|\le\frac{2\varepsilon^3}{(n+1)^5}\big(2p(n+1)+1.003\,\varepsilon\big)\le\frac{2.42\,\varepsilon^3}{(n+1)^4}$, because $2p\le1.15472$ and $1.003\,\varepsilon/(n+1)\le0.0502$. Then $\sum n(n-1)(n+1)^{-4}\le\sum(n+1)^{-2}=\pi^2/6-1<0.645$, and $2.42\cdot0.645<1.6$. $\square$

**Lemma 3.4 (half-lines).** A half-line has a positive coupling with every bond that is not next to it. The sum of the couplings of $R_{N+1}$ with $L_1,\dots,L_N$, of $L_{N+1}$ with $R_1,\dots,R_N$, and of $L_{N+1}$ with $R_{N+1}$ is at most $0.7/(N+1)$.

*Proof.* The coupling of bond $l\ge1$ with $R_{N+1}$ is $w_{l,M-1}-w_{l-1,M-1}$. It is positive by the acute angle argument of Lemma 1.1, which needs only $\theta<\pi/4$. The last site is $v+N\omega$. Its separations from the end and the start of $L_k$ are $2v+(N+k-1)\omega$ and this vector plus $\varepsilon u$. Both have length at least $N+k+1$, as the scalar product with $v$ shows, and the lengths differ by at most $\varepsilon$. So the coupling is at most $\varepsilon/(N+k+1)^2$. The sum over $k\ge1$ is at most $\varepsilon/(N+1)$. The mirror image gives the same. The coupling of the two half-lines is $1/|2v+2N\omega|\le\frac1{2(N+1)}$. The total is at most $(\frac12+2\varepsilon)/(N+1)$. $\square$

**Lemma 3.5 (active with inactive).** Every coupling of an active and an inactive bond is positive.

*Proof.* For half-lines this is Lemma 3.4. Otherwise the two bonds have indices of different parity that differ by at least $2$, so by at least $3$, and they are separated by a positive horizontal gap. Use (0.3) with directions $v$ and $u$. The unit chord $e$ has an angle $\varphi\in[-\theta,\theta]$. The angles of $v$ and $u$ relative to $e$ are $\theta-\varphi\ge0$ and $-\theta-\varphi\le0$, both of absolute value at most $2\theta<\pi/2$. The product of their tangents is at most $0$, so (0.4) is positive. $\square$

**Lemma 3.6 (inactive pairs).** Every coupling of two inactive bonds is positive. For two consecutive inactive bonds it is at least $1/\varepsilon-2$.

*Proof.* Let $I_i$, $I_j$ with $i<j$ and $j-i=n\ge2$. Between them there are $n$ active bonds and $n-1$ other inactive bonds, each of length at least $1$. So the separation of a point of $I_i$ and a point of $I_j$ is $D=\sigma v+n\varepsilon u$ with $\sigma\ge n-1$. Then $D\cdot v\ge\sigma$ and the component of $D$ orthogonal to $v$ is at most $n\varepsilon$. The angle $\gamma$ of $v$ and $D$ satisfies $\tan\gamma\le\frac{n\varepsilon}{n-1}\le2\varepsilon\le0.2$, so $3\cos^2\gamma-1>0$ and (0.3) is positive. For $n=1$ the four distances in (0.1) are $\varepsilon$ between the near ends (positive sign), two distances of vectors $\sigma v+\varepsilon u$ with $\sigma\ge1$ (negative sign), and one further distance (positive sign). The two negative terms are each at least $-1$. So the coupling is at least $1/\varepsilon-2\ge8$. $\square$

**Summary.** The only couplings that can be negative are $B(k+l-1)$ between $L_k$ and $R_l$ with $1\le k,l\le N$. Let
$$X^-=\sum_{1\le k,l\le N}B^-(k+l-1),\quad X^+=\sum_{1\le k,l\le N}B^+(k+l-1)+(\text{the sum in Lemma 3.4}),\quad Y=\sum_{1\le k,l\le N}(k+l-2)\,|B^-(k+l-1)|,$$
$$J=\min\{A(1),\,1-1/|\omega|\},\qquad a_*=1/\varepsilon-2 .$$
At most $n$ pairs $(k,l)$ have $k+l-1=n$, and exactly one has $n=1$. With $N+1\ge2\varepsilon^{-4}$ and $\varepsilon\le0.1$ the lemmas give
$$J\ge0.83\,\varepsilon^4,\quad X^-\le-0.086\,\varepsilon^3\le-0.86\,\varepsilon^4,\quad X^+\le(2.05\,\varepsilon+0.35)\,\varepsilon^4\le0.555\,\varepsilon^4,\quad Y\le1.6\,\varepsilon^3,\quad a_*\ge8.\tag{3.3}$$

## 4. The energy of all balanced states

With $\sigma_i=2n_i-1$ and $v_i=-\frac12\sum_{j\ne i}w_{ij}$ one gets by expansion
$$D(n)=\frac14\sum_{i<j}w_{ij}\sigma_i\sigma_j-\frac14\sum_{i<j}w_{ij}.\tag{4.1}$$
Let $h_0$ be any number and $h_{l+1}=h_l+\sigma_l$. Then $\sum_{l\le i<j<l'}\sigma_i\sigma_j=\frac12\big((h_{l'}-h_l)^2-(l'-l)\big)$, and (0.2) gives
$$2\sum_{i<j}w_{ij}\sigma_i\sigma_j=\mathcal E(h)-\text{const},\qquad\mathcal E(h)=\sum_{l<l'}a_{ll'}(h_l-h_{l'})^2,\qquad D=\tfrac18\mathcal E+\text{const}.\tag{4.2}$$
The constant does not depend on $\sigma$. Heights on bonds of the same kind differ by even numbers, and heights on bonds of different kinds by odd numbers.

**Reference state.** Let $h=0$ on all inactive bonds, $h=-1$ on $L_1,\dots,L_{N+1}$ and $h=1$ on $R_1,\dots,R_{N+1}$. All steps are $\pm1$, so this is a spin state. It has $\sum\sigma=h_M-h_0=2$, so $M/2+1$ particles. Let $S$ be the sum of all couplings between active and inactive bonds. Then
$$\mathcal E_{\rm ref}=S+4(X^-+X^+).\tag{4.3}$$

**Proposition 4.1.** Every state with $\sum\sigma=0$ satisfies $\mathcal E(h)\ge\mathcal E_{\rm ref}+1.1\,\varepsilon^4$.

*Proof.* Shift $h$ by a constant so that it is even on inactive bonds and odd on active bonds. Now $h_0=h_M$, so the two half-lines carry the same height. By Lemma 3.5 the active-inactive pairs contribute at least $S$, because each squared difference is at least $1$. All other couplings except the cross couplings $B$ are nonnegative.

*Case 1: $h$ is constant on the inactive bonds.* Shift by an even number so that this constant is $0$. Then $h=\pm1$ on each active bond. After a change of the global sign $h=1$ on both half-lines.

If $h=1$ on all active bonds, then $\mathcal E(h)=S$ and $\mathcal E(h)-\mathcal E_{\rm ref}=-4(X^-+X^+)\ge4(0.86-0.555)\varepsilon^4>1.1\,\varepsilon^4$.

Otherwise $h=-1$ on some active bond, say on the right. Going outwards from it we reach the half-line with $h=1$, so two consecutive active bonds $R_k,R_{k+1}$ have different signs. They contribute at least $4J$ by Lemma 3.2. The other same-side pairs contribute at least $0$. Every cross pair has $(h-h')^2\in\{0,4\}$, so these pairs contribute at least $4X^-$. Hence $\mathcal E(h)-\mathcal E_{\rm ref}\ge4(J-X^+)\ge4(0.83-0.555)\varepsilon^4=1.1\,\varepsilon^4$. The left side is the same.

*Case 2: $h$ is not constant on the inactive bonds.* Let $V=\sum_{j=-N}^{N-1}\big(h(I_{j+1})-h(I_j)\big)^2$. The steps are even and not all zero, so $V\ge4$. By Lemma 3.6 the inactive pairs contribute at least $a_*V$. Take a cross pair $L_k,R_l$ with $k,l\le N$ and $n=k+l-1$. The bond $R_l$ is adjacent to $I_{l-1}$ and $L_k$ is adjacent to $I_{-(k-1)}$. So $|h(R_l)-h(L_k)|\le2+x$ with $x=|h(I_{l-1})-h(I_{-(k-1)})|$, an even number. The two inactive bonds are $n-1$ steps apart, so $x^2\le(n-1)V$ by the Cauchy-Schwarz inequality. Since $x=0$ or $x\ge2$, we have $4x\le2x^2$ and $(2+x)^2\le4+3x^2\le4+3(n-1)V$. The cross pairs with negative coupling therefore contribute at least $4X^--3VY$. The cross pairs with positive coupling and those with a half-line contribute at least $0$. So
$$\mathcal E(h)-\mathcal E_{\rm ref}\ge V(a_*-3Y)-4X^+\ge4(a_*-3Y-X^+)\ge4(8-0.0048-0.0001)>1.1\,\varepsilon^4.\qquad\square$$

## 5. Proof of (B) and of $s_c=s_0$

Let $k=M/2$. By (4.2) and Proposition 4.1 every state with $k$ particles has $D\ge D_{\rm ref}+0.1375\,\varepsilon^4$. The reference state has $k+1$ particles. Its flip $\sigma\mapsto-\sigma$ has $k-1$ particles and by (4.1) the same energy $D_{\rm ref}$. Each hopping term $t_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)$ has operator norm $t_i$, and it has zero diagonal in the occupation basis. So $E_k\ge D_{\rm ref}+0.1375\,\varepsilon^4-\sum t_i$. The two reference states as trial states give $E_{k\pm1}\le D_{\rm ref}$. Therefore
$$\Delta_{M/2}\le-2\big(0.1375\,\varepsilon^4-\textstyle\sum_it_i\big)\le-0.2\,\varepsilon^4\qquad\text{if}\quad\textstyle\sum_it_i\le0.0375\,\varepsilon^4 .$$
The slope bound is Lemma 2.1. This proves (B). For $0<\delta\le s_0/10$ take $\varepsilon=\delta/s_0$ and $N+1=\lceil2\varepsilon^{-4}\rceil$. Then $s(P)<s_0+\delta$ and $M=4(N+1)-2\le8\varepsilon^{-4}+2=8s_0^4\delta^{-4}+2\le0.58\,\delta^{-4}+2$. So $s_c\le s_0$, and with (A) $s_c=s_0$. This proves Theorem 1. $\square$

**Remark (finite certificates).** For one given chain the proof of Proposition 4.1 needs only $A(n)>0$ for $1\le n\le N-1$, the positivity statements of Lemmas 3.4 to 3.6, and
$$X^-+X^+<0,\qquad J>X^+,\qquad a_*>3Y+X^+ .\tag{5.1}$$
The gap of $\mathcal E$ is then at least $4\min\{-X^--X^+,\,J-X^+,\,a_*-3Y-X^+\}$. The proofs of Lemmas 3.4 and 3.5 (signs only) hold for all $\varepsilon>0$, and that of Lemma 3.6 (positivity) holds whenever $2\varepsilon<\sqrt2$. The bound $a_*$ of Lemma 3.6 holds for every $\varepsilon>0$. The program checks (5.1) with integer arithmetic for $\varepsilon\approx0.09986$, $M=80454$, and for $\varepsilon\approx0.3023$, $M=3202$.

## 6. Power-law repulsion (upper half of Theorem 2)

Fix $\alpha>0$ and let $f(D)=|D|^{-\alpha}$. Section 1 gives $s_c(\alpha)\ge\tan\theta_\alpha$ and the bound for $\Delta_k$. For the upper bound use the chain of Section 2 with $p>0$ defined by
$$(\alpha+2)p^2+2(\alpha+1)\varepsilon p=1 .\tag{6.1}$$
Then $p<1/\sqrt{\alpha+2}$ and $p\to1/\sqrt{\alpha+2}$ as $\varepsilon\to0$. If $\cos2\theta=1/\sqrt{\alpha+2}$ then $\tan^22\theta=\alpha+1$. So the slopes tend to $\tan\theta_\alpha$ from above. In this section $K$ denotes positive constants that depend only on $\alpha$ and may change from line to line, and $\varepsilon$ is small depending on $\alpha$. We show that (5.1) holds for small $\varepsilon$ and then large $N$, with the quantities formed with the new $f$, with $J=\min\{A(1),1-|\omega|^{-\alpha}\}$ and $a_*=\varepsilon^{-\alpha}-2$. Section 4 uses only the signs of the couplings and (5.1), so it applies without change, and Section 5 then gives $\Delta_{M/2}<0$ for small hopping.

*Expansion.* Let $\mu=\alpha/2$ and let $C_{j}^{(\mu)}$ be the Gegenbauer polynomials, $(1-2c\delta+\delta^2)^{-\mu}=\sum_jC_j^{(\mu)}(c)\delta^j$. For $\mu>0$ and $|c|\le1$ one has $|C_j^{(\mu)}(c)|\le C_j^{(\mu)}(1)$, and $\sum_jC_j^{(\mu)}(1)\delta^j=(1-\delta)^{-2\mu}$ converges for $\delta<1$. As $2C_2^{(\mu)}(c)=\alpha\big((\alpha+2)c^2-1\big)$, for $|D|\ge1$ and $\varepsilon\le1/2$
$$F(D)=\frac{\alpha\varepsilon^2G_\alpha(D)}{|D|^{\alpha+4}}+\frac{2\varepsilon^4C_4^{(\mu)}(c)}{|D|^{\alpha+4}}+O\Big(\frac{\varepsilon^6}{|D|^{\alpha+6}}\Big),\qquad G_\alpha(D)=(\alpha+2)(u\cdot D)^2-|D|^2 ,$$
with a constant in $O$ that depends only on $\alpha$. By (6.1) $(\alpha+2)p^2-1=-2(\alpha+1)\varepsilon p$. As in Lemma 3.1, $G_\alpha(v)=-2(\alpha+1)\varepsilon p$, the mixed term is $(\alpha+2)p(p+\varepsilon)-(1+\varepsilon p)=-(\alpha+1)\varepsilon p$, and $G_\alpha(\omega)=(\alpha+1)\varepsilon^2$. So
$$G_\alpha(n\omega)=(\alpha+1)\varepsilon^2n^2,\qquad G_\alpha(v+n\omega)=(\alpha+1)\big[\varepsilon^2n^2-2\varepsilon p(n+1)\big].$$

*Same side.* For $D=n\omega$ the cosine $c$ does not depend on $n$, and $c^2=\big(1+(\alpha+1)\varepsilon^2/|\omega|^2\big)/(\alpha+2)\to1/(\alpha+2)$. Since $|\omega|\to1$, uniformly in $n\ge1$
$$\frac{n^{\alpha+2}A(n)}{\varepsilon^4}=\alpha(\alpha+1)+\frac{2C_4^{(\mu)}(1/\sqrt{\alpha+2})}{n^2}+o(1)\qquad(\varepsilon\to0).$$
From $C_4^{(\mu)}(c)=\frac23\mu(\mu+1)(\mu+2)(\mu+3)c^4-2\mu(\mu+1)(\mu+2)c^2+\frac12\mu(\mu+1)$ one computes
$$\alpha(\alpha+1)+2C_4^{(\mu)}(1/\sqrt{\alpha+2})=\frac{\alpha(\alpha+1)(5\alpha+6)}{6(\alpha+2)}>0 .$$
The main term is monotone in $n$, so it lies between this positive number (at $n=1$) and $\alpha(\alpha+1)>0$ (as $n\to\infty$). So $A(n)>0$ for all $n$ and $A(1)\ge\varepsilon^4/K$. Also $1-|\omega|^{-\alpha}\ge\varepsilon/K$. Hence $J\ge\varepsilon^4/K$.

*Across the centre.* For $D=v+n\omega$ again $n+1\le|D|\le(n+1)|\omega|$ and
$$B(n)=\frac{\alpha(\alpha+1)\varepsilon^3}{|D|^{\alpha+4}}\big[\varepsilon n^2-2p(n+1)+r_n\big],\qquad|r_n|\le K\varepsilon .$$
So $X^-\le B(1)\le-\varepsilon^3/K$. If $B(n)>0$ then $K\varepsilon(n+1)^2>2p(n+1)$, so $n+1>1/(K\varepsilon)$, and then $nB^+(n)\le K\varepsilon^4(n+1)^{-\alpha-1}$. The sum over these $n$ is at most $K\varepsilon^{4+\alpha}$. Further $|B^-(n)|\le K\varepsilon^3(n+1)^{-\alpha-3}$, so $Y\le K\varepsilon^3\sum_n(n+1)^{-\alpha-1}\le K\varepsilon^3$.

*Half-lines.* Their couplings are positive, since $f$ decreases with distance. As in Lemma 3.4 the sum of those across the centre is at most $2\sum_{k\ge1}\alpha\varepsilon(N+k+1)^{-\alpha-1}+(2N+2)^{-\alpha}\le KN^{-\alpha}$. Hence $X^+\le K\varepsilon^{4+\alpha}+KN^{-\alpha}$.

*Other signs.* Lemma 3.5 holds since (0.4) is positive when the product of the tangents is at most $0$. In Lemma 3.6 the condition is $(\alpha+2)\cos^2\gamma>1$, which holds since $\cos^2\gamma\ge1/(1+4\varepsilon^2)$. For consecutive inactive bonds the coupling is at least $\varepsilon^{-\alpha}-2=a_*$, by the same four terms, and $a_*\to\infty$ as $\varepsilon\to0$.

*Conclusion.* Choose $\varepsilon$ so small that $K\varepsilon^{4+\alpha}$ is less than one third of the lower bounds for $-X^-$ and $J$ and that $a_*>3Y+1$. Then choose $N$ so large that $KN^{-\alpha}$ is also less than one third of these bounds and $X^+<1$. Then (5.1) holds. Since the slopes tend to $\tan\theta_\alpha$ as $\varepsilon\to0$, $s_c(\alpha)\le\tan\theta_\alpha$. $\square$

For $\alpha=1$ this is Theorem 1 again. The threshold increases from $\sqrt2-1$ (limit $\alpha\to0$) to $1$ (limit $\alpha\to\infty$).

## 7. What stays open

Theorem 1 answers the question as posed. We do not claim that the number of sites is of the best order in $\delta$, and Theorem 2 has no explicit constants. Slopes are measured in a frame in which the $x$-coordinates increase, as in the statement of the problem.
E
grep -n ";" proof.md | head; grep -n "2(b-a)(d-c)" proof.md | head -2
````

### TOOL RESULT  2026-12-27T10:28:34

````
Sun Dec 27 10:28:34 UTC 2026
46:*Proof.* If two integer sequences have steps in $\{0,1\}$, so do their minimum and their maximum. The end values are $u_0=\min(1,0)=0$, $u_M=k$, $u'_0=\max(0,-1)=0$, $u'_M=k$. Since $u+u'=h+q$, the terms with $v_i$ agree on both sides. At each coordinate, $(u,u'+1)$ is the sorted version of $(h+1,q)$. For real numbers $a\le b$, $c\le d$ we have $(a-c)^2+(b-d)^2\le(a-d)^2+(b-c)^2$, because the difference of the two sides is $2(b-a)(d-c)$. Hence for each $l<l'$ the pair of counts $(u_{l'}-u_l,\,u'_{l'}-u'_l)$ has the same sum as $(h_{l'}-h_l,\,q_{l'}-q_l)$ and no larger sum of squares, so no larger sum of $\binom{\cdot}{2}$. With $a_{ll'}\ge0$ every interval contributes with the right sign. For $(l,l')=(0,M)$ the gain is $\binom{k-1}2+\binom{k+1}2-2\binom k2=1$, which is worth $a_{0M}=w_{0,M-1}$. $\square$
````

### TOOL CALL Bash  2026-12-27T10:29:29

````
command:
cd /WORK/PC-9010416/out
sed 's/^    from mpmath import mp$//' /tmp/ex.py | sed '/^$/d' | sed '1i """Exploration in extended floats: scaled constants of the chain and the smallest N that passes the sufficient test. Not part of the proof."""' > src/explore.py
rm runs/first.log runs/second.log
(timeout 110 python3 -I src/explore.py > runs/explore.log 2>&1; echo explore $?) & (timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo verify $?; tail -7 check_output.txt) & wait
cat > README.md <<'E'
# The slope threshold for charge skipping in a bent Coulomb chain is $(\sqrt3-1)/\sqrt2$

**Result.** $s_c=(\sqrt3-1)/\sqrt2=0.517638\ldots$, so the answer to the question of the problem is yes. Up to this slope every addition gap satisfies $\Delta_k\ge1/|P_{M-1}-P_0|>0$. For every larger slope budget there is an explicit chain with $\Delta_{M/2}<0$ and strictly positive hopping. The same method gives the threshold $\tan(\frac12\arctan\sqrt{1+\alpha})$ for the repulsion $r^{-\alpha}$, for every $\alpha>0$.

**The chain.** For $0<\varepsilon\le1/10$ let $3p^2+4\varepsilon p=1$, $\cos2\theta=p$. Bonds of length $1$ at angle $+\theta$ alternate with short bonds of length $\varepsilon$ at angle $-\theta$. There are $N$ periods on each side of one central bond of length $2$ at angle $+\theta$. The slopes are below $s_0(1+\varepsilon)$ with $s_0=(\sqrt3-1)/\sqrt2$.

## Claims

1. If $s(P)\le s_0$ then $\Delta_k\ge1/|P_{M-1}-P_0|$ for all $k$, all site energies and all hopping. This is the result of the proposers' note. A full proof is included for completeness.
2. For the chain above the energy of a spin state is a weighted sum of squared height differences. All weights are positive except some between short bonds on opposite sides of the centre, and these have a closed leading form.
3. For all $0<\varepsilon\le1/10$, $N+1\ge2\varepsilon^{-4}$, half-degree gates $v_i=-\frac12\sum_jw_{ij}$ and $\sum t_i\le0.0375\,\varepsilon^4$, the chain with $M=4N+2$ sites has $\Delta_{M/2}\le-0.2\,\varepsilon^4<0$.
4. Two explicit chains are certified with integer arithmetic: $M=80454$ at slope below $0.5662$, and $M=3202$ at slope about $0.6469$.
5. The slopes in claim 3 tend to $s_0$. Hence $s_c=s_0$, and at most $0.58\,\delta^{-4}+2$ sites suffice for slope below $s_0+\delta$ when $\delta\le s_0/10$. The infimum is not attained.
6. For the repulsion $r^{-\alpha}$ with any fixed $\alpha>0$ the threshold is $\tan(\frac12\arctan\sqrt{1+\alpha})$.

New here: claims 2 to 6, and the equality $s_c=s_0$. Known before: claim 1 and $s_c<0.519355$ (Zhang and Cui, note in the repository DelicateNorman/bent-coulomb-arrays, commit 3cef8f1).

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy, sympy and mpmath, takes a few seconds, and prints one PASS or FAIL line per claim. The output is saved in `check_output.txt`. The general statements are proved in `proof.md`. The program checks the identities, the constants, the finite chains and random instances. It includes negative controls (slope above the threshold, a central bond of length $1$, too few periods). `src/explore.py` is the numerical exploration and is not part of the proof.

## What stays open

The question itself is settled. We do not claim that the number of sites has the best order in $\delta$. Claim 6 has no explicit constants.
E
cat > sources.md <<'E'
# Sources opened

Used in the proof or for the comparison:

- https://github.com/DelicateNorman/bent-coulomb-arrays/blob/3cef8f19d365b82dfdd85e40f9882b118857f41d/proof.md (X. Zhang, Z. Cui, How straight must a Coulomb array be?): definitions, lower bound (sections 3 to 7), sign change of a coefficient (section 8), 110-site upper bound 0.519355 (sections 9 to 15), open question (section 17). Claim 1 follows sections 3 to 7.
- https://arxiv.org/abs/2611.40980 (Carvalho Corso), section 2, Theorem 2.1: lattice convexity for a straight chain with height functions and a trace comparison.
- https://arxiv.org/abs/2409.08632 (Di Marino, Lewin, Nenna), section 4.3: six planar sites with a nonconvex energy.
- https://doi.org/10.5281/zenodo.25451942 (Goel), section 3.1, equation (10) and Lemma 3.1: half-degree site energies and a planar backbone with satellites.

Opened in the prior-work search, not used in the proof:

- https://arxiv.org/abs/2201.06859 : abstract, section list and Theorem 5.1 on the one-dimensional problem.
- https://arxiv.org/abs/2612.19320 : section II.1, a planar six-molecule complex with nonconvex energy.
- https://doi.org/10.5802/crphys.249 : section 2.1.3, Open Problem 2 on convexity in the electron number.
- https://hexagonmath.org/2612.01926 : equation (1.4) and Theorem 1.1, nine planar protons with nonconvex energy.
- https://arxiv.org/abs/2606.16946 : abstract and section list. Monge inequality for Riesz energies of points on a line at fixed cardinality. No statement on convexity in the cardinality and no bent chains with chord distance.
- https://zenodo.org/records/25157262 , https://zenodo.org/records/25156117 , https://zenodo.org/records/25634171 : descriptions only, neutral proton clusters and atoms.
- https://dauphine.psl.eu/formations/doctorat/soutenances/soutenance/sur-les-gaz-de-coulomb-et-le-transport-optimal-multimarge : thesis abstract only.
E
D=$(date -u +"%Y-%m-%d %H:%M UTC")
cat >> log.md <<E
- 2026-12-27 10:21 UTC. Public issue search: no issue on this problem.
- 2026-12-27 10:24 UTC. Found the parametrisation 3p^2+4 eps p=1. It makes the leading term of every coupling between short bonds an exact polynomial in the period number. Wrote all constants for eps up to 1/10. Found that the argument works for every power-law repulsion.
- 2026-12-27 10:26 UTC. First run of the checker. It rejected the stated slope bound s0+0.514 eps, because a derivative had been bounded at the wrong end of an interval. The corrected bound is s0(1+eps). An exponent-6 chain with 18 sites at p=0.33 was not a counterexample (too few periods for that eps). The one at p=0.31 is, by exact enumeration.
- 2026-12-27 10:28 UTC. Repeated the prior-work search (issues, proposal thread, the proposers' repository, citing papers, four web searches). Nothing new on examples approaching the endpoint.
- $D. Wrote and reread the proof, the checker output and the summary files.
E
cat > /tmp/mk.py <<'E'
import json,sys
d=dict([setup field],claim="full solution",
title="The slope threshold is exactly s_c = (sqrt3-1)/sqrt2, with explicit chains approaching it",
open_part="The problem asks to determine s_c and in particular whether s_c = (sqrt3-1)/sqrt2. The accompanying note left open whether counterexamples exist for every slope budget above this value. They do, so the equality holds.",
builds_on="None (no earlier submissions on this problem). The lower bound is from the proposers' note linked in the proposal #10416.",
result=("The threshold is $s_c=s_0=(\\sqrt3-1)/\\sqrt2=0.517638...$, so the answer to the question is yes. "
"The lower bound $s_c\\ge s_0$, with $\\Delta_k\\ge1/|P_{M-1}-P_0|$, is due to the proposers and is proved again in full. "
"New is the matching family. For $0<\\varepsilon\\le1/10$ take $3p^2+4\\varepsilon p=1$ and $\\cos2\\theta=p$, alternate bonds of length $1$ at angle $+\\theta$ with bonds of length $\\varepsilon$ at angle $-\\theta$, and put $N$ periods on each side of one central bond of length $2$ at angle $+\\theta$. "
"All slopes are below $s_0(1+\\varepsilon)$. "
"If $N+1\\ge2\\varepsilon^{-4}$, $v_i=-\\frac12\\sum_jw_{ij}$ and $\\sum t_i\\le0.0375\\varepsilon^4$ with all $t_i>0$, then the chain with $M=4N+2$ sites has $\\Delta_{M/2}\\le-0.2\\varepsilon^4<0$. "
"So for $\\delta\\le s_0/10$ at most $0.58\\delta^{-4}+2$ sites suffice for a negative gap at slope below $s_0+\\delta$, and the infimum is not attained. "
"The same proof gives the threshold $\\tan(\\frac12\\arctan\\sqrt{1+\\alpha})$ for the repulsion $r^{-\\alpha}$ with any fixed $\\alpha>0$."),
checker_note="verify.py checks the identities symbolically, the constants with fractions, and two finite chains (80454 and 3202 sites) with integer enclosures. It also enumerates all balanced states of an 18-site chain with exponent 6 exactly, tests the lower bound on random quantum chains, and runs negative controls.",
sources=[
"X. Zhang and Z. Cui, How straight must a Coulomb array be?, https://github.com/DelicateNorman/bent-coulomb-arrays/blob/3cef8f19d365b82dfdd85e40f9882b118857f41d/proof.md, lower bound (sections 3 to 7), bound 0.519355 (sections 9 to 15), open question (section 17)",
"Carvalho Corso, arXiv:2611.40980, https://arxiv.org/abs/2611.40980, section 2, convexity for a straight chain by height functions and trace comparison",
"Di Marino, Lewin and Nenna, arXiv:2409.08632, https://arxiv.org/abs/2409.08632, section 4.3, six planar sites with nonconvex energy",
"Goel, Zenodo preprint v4, https://doi.org/10.5281/zenodo.25451942, section 3.1, half-degree site energies",
"arXiv:2606.16946, https://arxiv.org/abs/2606.16946, abstract and section list, Monge inequality for Riesz energies on a line (comparison only)"],
software="Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: write the energy as a weighted sum of squared height differences, choose the angle so that the couplings of short bonds on the same side are positive of order eps^4 while the sum across the longer central bond is negative of order eps^3, then exclude all balanced states in two cases.",
"Hypotheses: exactly those of the problem (chord distance, any real site energies, strictly positive hopping, no minimum spacing).",
"Closest earlier result: the proposers' note, which has the lower bound and a single 110-site array giving s_c < 0.519355. New beyond it: a family for every slope above s_0, the value of s_c, a size bound, and the threshold for every power-law repulsion.",
"Open: the best order of the number of sites as the slope approaches the threshold. The power-law theorem has no explicit constants."],
[setup field])
assert len(d["title"])<=110
s=json.dumps(d,ensure_ascii=False)
def walk(x):
    if isinstance(x,str):
        assert ';' not in x and '\\,' not in x and '\\\\' not in x,x
    elif isinstance(x,(list,tuple)): [walk(y) for y in x]
walk(list(d.values()))
json.dump(d,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/mk.py summary.json; grep -n ";" README.md proof.md sources.md log.md | head; grep -nil "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]\|user" *; ls -R . | head -20; tail -3 runs/explore.log | cut -c1-200
echo "## $D done: proof.md, verify.py all pass, README/result written. Left: final issue check." >> ../notes.md
python3 -I /TOOLS/list_issues.py PC-9010416 | head -3; python3 -I /TOOLS/list_issues.py --comments 10416 | tail -2 | cut -c1-120
````

### TOOL RESULT  2026-12-27T10:30:01

````
verify 0
time 3.2 s
CLAIM 1: PASS  slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0
CLAIM 2: PASS  height form and signs of the couplings of the two-slope chain
CLAIM 3: PASS  Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4
CLAIM 4: PASS  explicit chains with 80454 and 3202 sites have Delta_{M/2} < 0
CLAIM 5: PASS  slopes tend to s0, so s_c = (sqrt3-1)/sqrt2
CLAIM 6: PASS  for r^(-alpha) the threshold is tan(arctan(sqrt(1+alpha))/2)
explore 0
[1]-  Done                    ( timeout 110 python3 -I src/explore.py > runs/explore.log 2>&1; echo explore $? )
[2]+  Done                    ( timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo verify $?; tail -7 check_output.txt )
grep: runs: Is a directory
grep: src: Is a directory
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
explore.log

./src:
explore.py
eps0.02 al3 C4.00 slope 0.63019 minA n^(al+2)/e4 7.8964 lim 8.4000 X-/e3 -0.1933 X+/e^(4+al) 1.2623 Y/e3 0.0576 J 1.26e-06 aII 1.25e+05 N 47
eps0.05 al6 C7.00 slope 0.72375 minA n^(al+2)/e4 26.5199 lim 31.5000 X-/e3 -0.0482 X+/e^(4+al) 5.7280 Y/e3 0.0027 J 0.000166 aII 6.4e+07 N 4
eps0.02 al6 C7.00 slope 0.70460 minA n^(al+2)/e4 29.3754 lim 31.5000 X-/e3 -0.0557 X+/e^(4+al) 6.9973 Y/e3 0.0034 J 4.7e-06 aII 1.56e+10 N 6
0 issue(s) name PC-9010416

1 comment(s) on #10416
````

## ASSISTANT  2026-12-27T10:30:05

Done.

## USER  2026-12-27T10:40:42

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T10:40:45

````
command:
cd /WORK/PC-9010416; date -u; ls -la . out | head -50; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-27T10:40:45

````
Sun Dec 27 10:40:45 UTC 2026
.:
total 152
drwxrwxr-x   7 user user  4096 Dec 27 10:40 .
drwxrwxr-x 826 user user 36864 Dec 27 10:39 ..
-rw-rw-r--   1 user user  7348 Dec 27 09:58 notes_statement.md
-rw-rw-r--   1 user user 10300 Dec 27 10:15 code_search.md
drwxrwxr-x   8 user user  4096 Dec 27 10:19 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:50 input
-rw-rw-r--   1 user user  1005 Dec 27 10:29 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 10:29 out
-rw-rw-r--   1 user user  4104 Dec 27 09:58 notes_plan.md
-rw-rw-r--   1 user user  5361 Dec 27 10:19 notes_literature.md
-rw-rw-r--   1 user user 11047 Dec 27 10:40 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 10:17 runs
drwxrwxr-x   3 user user  4096 Dec 27 10:19 scripts

out:
total 96
drwxrwxr-x 4 user user  4096 Dec 27 10:29 .
drwxrwxr-x 7 user user  4096 Dec 27 10:40 ..
-rw-rw-r-- 1 user user  2829 Dec 27 10:29 README.md
-rw-rw-r-- 1 user user  4396 Dec 27 10:29 check_output.txt
-rw-rw-r-- 1 user user  2140 Dec 27 10:29 log.md
-rw-rw-r-- 1 user user 28779 Dec 27 10:28 proof.md
-rw-rw-r-- 1 user user  3709 Dec 27 10:29 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 10:29 runs
-rw-rw-r-- 1 user user  1901 Dec 27 10:29 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 10:29 src
-rw-rw-r-- 1 user user 22566 Dec 27 10:26 verify.py
   86  1871 11047 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, "How straight must a Coulomb array be?", github.com/DelicateNorman/bent-coulomb-arrays, proof.md at commit 3cef8f1: s0 <= s_c < 0.519355 with s0=(sqrt3-1)/sqrt2, and Section 17 states the approach to s0 as open
[setup line removed]

Review run 2026-12-27, 10:30 to 10:41 UTC. My code is in ref/ (mycheck.py, big.py, qcheck.py, prop41.py), logs in runs/.

## Does it settle the whole question?

Question (input/problem.json): "Determine s_c. In particular, is s_c=(sqrt3-1)/sqrt2?"

- "Determine s_c": settled. Theorem 1: s_c = s0 = (sqrt3-1)/sqrt2. Part (A) gives s_c >= s0 (all Delta_k >= 1/|P_{M-1}-P_0| when s(P) <= s0). Part (B) gives, for every 0 < eps <= 1/10, a chain with s0 < s(P) < s0(1+eps) and Delta_{M/2} <= -0.2 eps^4.
- "Is s_c=(sqrt3-1)/sqrt2?": settled, yes.
- Nothing narrowed. Same model (spinless, chord distance, prefactor one, no minimum spacing), same s(P), same Delta_k, 1 <= k < M. Part (A) holds for all real v_i and all t_i > 0. Part (B) uses one choice of v_i and small t_i > 0, which is allowed because s_c is an infimum over all parameters. The problem's own test ("a universal inequality and examples approaching its endpoint") is met.
- Extra, beyond the question: Theorem 2 (repulsion r^-alpha), a size bound 0.58 delta^-4 + 2, two certified finite chains.

## What I checked

### Proof, line by line (proof.md, 194 lines, all read)

- (0.1) to (0.4): telescoping, mixed difference integral, Hessian of r^-alpha, the trigonometric identity. Rederived by hand. Correct.
- Lemma 1.1, 1.2, 1.3 and the proof of (A): cone argument, sorting inequalities for squares and absolute values, end values of u and u', four functions step (a+b <= P+Q), the kernel K_a, the limit. No gap found. It follows the note's Sections 3 to 7, and is credited to it.
- Lemma 2.1: p formula, g', the bound 1/sqrt3 - p < 2 eps/3, hence tan(theta)
[... 9065 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:41:02

````
command:
cd /WORK/PC-9010416; T=/TOOLS; UA="Mozilla/5.0 (compatible; generic-research-client)"
mkdir -p dl/rev1; cd dl/rev1
curl -sL -m 40 -A "$UA" https://link.springer.com/article/10.1007/BF00536201 -o ad.html -w "ad %{http_code} %{url_effective}\n" &
curl -s -m 30 -A "$UA" https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/branches -o br.json -w "br %{http_code}\n" &
curl -s -m 30 -A "$UA" "https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays" -o repo.json -w "repo %{http_code}\n" &
(python3 -I $T/list_issues.py PC-9010416 | head -3; python3 -I $T/list_issues.py --comments 10416 | tail -3 | cut -c1-250) & wait
date -u
python3 -I - ad.html br.json repo.json <<'E'
import sys,re,json,html
s=open(sys.argv[1],errors='ignore').read()
print(re.findall(r'<title>(.*?)</title>',s,re.S)[:1])
m=re.search(r'id="Abs1-content".*?</div>',s,re.S); print(html.unescape(re.sub('<[^>]+>',' ',m.group(0)))[:900] if m else 'no abstract')
for k in ('citation_title','citation_author','citation_journal_title','citation_volume','citation_firstpage','citation_lastpage','citation_publication_date'): print(k,re.findall(r'name="%s" content="([^"]*)"'%k,s))
print([(b['name'],b['commit']['sha'][:7]) for b in json.load(open(sys.argv[2]))]); r=json.load(open(sys.argv[3])); print(r['pushed_at'],r['forks_count'],r['open_issues_count'])
E
ls -la --time-sync 2>/dev/null; ls -la --time-style=full-iso /PAPERS/2606.16946.txt | cut -c30-120; cat ../../out/log.md | tail -6; head -4 ../../notes.md
````

### TOOL RESULT  2026-12-27T10:41:03

````
ad 503 https://link.springer.com/article/10.1007/BF00536201
[1]   Done                    curl -sL -m 40 -A "$UA" https://link.springer.com/article/10.1007/BF00536201 -o ad.html -w "ad %{http_code} %{url_effective}\n"
0 issue(s) name PC-9010416
br 200
[2]   Done                    curl -s -m 30 -A "$UA" https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays/branches -o br.json -w "br %{http_code}\n"
repo 200
[3]-  Done                    curl -s -m 30 -A "$UA" "https://api.github.com/repos/DelicateNorman/bent-coulomb-arrays" -o repo.json -w "repo %{http_code}\n"
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, i

1 comment(s) on #10416
[4]+  Done                    ( python3 -I $T/list_issues.py PC-9010416 | head -3; python3 -I $T/list_issues.py --comments 10416 | tail -3 | cut -c1-250 )
Sun Dec 27 10:41:03 UTC 2026
['Springer Nature']
no abstract
citation_title []
citation_author []
citation_journal_title []
citation_volume []
citation_firstpage []
citation_lastpage []
citation_publication_date []
[('main', '3cef8f1')]
2026-12-27T07:43:59Z 0 0
052 2026-12-27 10:26:15.648407087 +0000 /PAPERS
- 2026-12-27 10:19 UTC. Prior-work search over papers, citing papers, public issues, theses, repositories and preprint servers. The lower bound is in the public note. No source was found for examples approaching the lower endpoint. A rotation scan of three known planar examples gave smallest maximal slopes of 2.45, 5.19 and 2.40, far above the endpoint.
- 2026-12-27 10:21 UTC. Public issue search: no issue on this problem.
- 2026-12-27 10:24 UTC. Found the parametrisation 3p^2+4 eps p=1. It makes the leading term of every coupling between short bonds an exact polynomial in the period number. Wrote all constants for eps up to 1/10. Found that the argument works for every power-law repulsion.
- 2026-12-27 10:26 UTC. First run of the checker. It rejected the stated slope bound s0+0.514 eps, because a derivative had been bounded at the wrong end of an interval. The corrected bound is s0(1+eps). An exponent-6 chain with 18 sites at p=0.33 was not a counterexample (too few periods for that eps). The one at p=0.31 is, by exact enumeration.
- 2026-12-27 10:28 UTC. Repeated the prior-work search (issues, proposal thread, the proposers' repository, citing papers, four web searches). Nothing new on examples approaching the endpoint.
- 2026-12-27 10:29 UTC. Wrote and reread the proof, the checker output and the summary files.
# Notes (PC-9010416)
## 10:30 Clean version of the construction (route 1), all constants explicit
Choose p=cos2th=u.v by 3p^2+4 p eps-1=0 (i.e. 3(u.om)^2-|om|^2=2eps^2, om=v+eps u). Then exact:
 same side D=n om: G=3(u.D)^2-|D|^2=2 eps^2 n^2.  cross D=v+n om: G=2eps^2 n^2-4p eps(n+1).
````

### TOOL CALL Bash  2026-12-27T10:41:28

````
command:
cd /WORK/PC-9010416/out
cat > /tmp/rev.py <<'E'
import json,re,sys
def ed(f,reps):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
ed('verify.py',[
("T0 = time.time()\n",'''T0 = time.time()
print("""SCOPE. The general theorems are proved in proof.md, not by this program. The program checks the identities and constants
used there, exact finite chains, and random samples. A PASS line means that all checks listed for that claim succeeded.
No chain with slope below the old bound 0.519355 is certified numerically here: the two Coulomb chains have slopes 0.566 and 0.647.
""")
'''),
('1: "slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0"','1: "[proof: Section 1. checked: identities, samples] slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0"'),
('2: "height form and signs of the couplings of the two-slope chain"','2: "[proof: Sections 3, 4. checked: identities, 6 chains exactly] height form and signs of the couplings"'),
('3: "Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4"','3: "[proof: Sections 3 to 5. checked: all constants, samples] Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4"'),
('4: "explicit chains with 80454 and 3202 sites have Delta_{M/2} < 0"','4: "[checked: criterion (5.1) in integer arithmetic] the chains with 80454 and 3202 sites have Delta_{M/2} < 0 for small hopping"'),
('5: "slopes tend to s0, so s_c = (sqrt3-1)/sqrt2"','5: "[proof: Lemma 2.1, Section 5. checked: slope bound] slopes tend to s0, so with claims 1 and 3 s_c = (sqrt3-1)/sqrt2"'),
('6: "for r^(-alpha) the threshold is tan(arctan(sqrt(1+alpha))/2)"','6: "[asymptotic theorem, proof: Section 6. checked: identities, finite chains for alpha = 2, 6] threshold tan(arctan(sqrt(1+alpha))/2) for r^(-alpha)"'),
])
ed('proof.md',[
(" (This is a form of the theorem of Ahlswede and Daykin.)"," (This is the finite form of the four functions theorem that is recalled in Section 5 of the note of Zhang and Cui. The proof below is self-contained.)"),
("**Theorem 2.** Replace","**Theorem 2 (asymptotic, without explicit constants).** Replace"),
("for $\\varepsilon\\approx0.09986$, $M=80454$, and for $\\varepsilon\\approx0.3023$, $M=3202$.","for $\\varepsilon\\approx0.09986$, $M=80454$, and for $\\varepsilon\\approx0.3023$, $M=3202$. Their slopes are about $0.5661$ and $0.6469$, so neither of them is below the earlier bound $0.519355$. Below that bound the examples come from part (B): for $\\varepsilon=1/302$ the slope is below $0.519353$ and $M=66545356926$ sites suffice. That chain is covered by the proof and not by a separate numerical certificate."),
("and Theorem 2 has no explicit constants.","and Theorem 2 is an asymptotic theorem: it does not say how small $\\varepsilon$ and how large $N$ must be for a given $\\alpha$."),
])
ed('README.md',[
("and $M=3202$ at slope about $0.6469$.","and $M=3202$ at slope about $0.6469$. Neither is below the earlier bound $0.519355$. Below it the examples come from claim 3 (for $\\varepsilon=1/302$ about $6.7\\cdot10^{10}$ sites suffice), so they rest on the proof and not on a separate numerical certificate."),
("the threshold is $\\tan(\\frac12\\arctan\\sqrt{1+\\alpha})$.\n","the threshold is $\\tan(\\frac12\\arctan\\sqrt{1+\\alpha})$. This is an asymptotic theorem without explicit constants.\n"),
("The program checks the identities,","A PASS line does not mean that the program proves the general statement. The program checks the identities,"),
("Claim 6 has no explicit constants.","Claim 6 does not say how small $\\varepsilon$ and how large $N$ must be for a given $\\alpha$. The problem was posted on 2026-12-27, so the statement that the result is new rests on searches made on that day."),
])
s=open('log.md').read()
for a,b in ((" 10:21 UTC."," (between 10:19 and 10:26 UTC)."),(" 10:24 UTC."," (between 10:19 and 10:26 UTC)."),(" 10:26 UTC. First run"," (before 10:26 UTC). First run"),(" 10:28 UTC. Repeated"," (about 10:26 UTC). Repeated")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open('log.md','w').write(s)
d=json.load(open('summary.json'))
d['checker_note']="The general theorems are proved in proof.md, and verify.py checks what they use: identities symbolically, constants with fractions, and two finite chains (80454 and 3202 sites, slopes 0.566 and 0.647) with integer enclosures. It also enumerates all balanced states of an 18-site chain with exponent 6 exactly, tests the lower bound on random quantum chains, and runs negative controls."
a="The same proof gives the threshold"; assert d['result'].count(a)==1
d['result']=d['result'].replace(a,"The same method gives, as an asymptotic theorem without explicit constants, the threshold")
d['notes'][-1]="Open: the best order of the number of sites as the slope approaches the threshold. The power-law theorem is asymptotic and has no explicit constants."
d['notes'].append("The two numerically certified Coulomb chains have slopes above the earlier bound 0.519355. Below it the examples come from the general proof (about 6.7e10 sites suffice at slope below 0.519353).")
d['notes'].append("The problem is a pending proposal posted on 2026-12-27. The novelty statement rests on searches of that day.")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
def walk(x):
    if isinstance(x,str): assert ';' not in x and '\\,' not in x and '\\\\' not in x,x
    else: [walk(y) for y in x]
walk(list(d.values())); print(len(d['title']),len(re.findall(r'\.\s',d['result']))+1)
E
python3 -I /tmp/rev.py && timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?
D=$(date -u +"%Y-%m-%d %H:%M UTC")
cat >> log.md <<E
- $D. Revision after an independent reading, which recomputed the constants and both finite certificates and found no error in the proof. The checker output now says what is checked and what is proved in the text. The power-law theorem is labelled as asymptotic. The README, the proof and the report say that the two certified chains do not lie below 0.519355. The paper of Ahlswede and Daykin could not be opened (the publisher page returned an error), so the lemma now refers to the note, and it is proved in full. Four log times above were estimates and are now marked as ranges. Checked again at 10:41 UTC: no issue on this problem, one automatic comment in the proposal thread, no new commit in the proposers' repository. Reran the checker: all six claims pass.
E
head -5 check_output.txt; grep -c "\[ok\]" check_output.txt; grep "BAD\|^CLAIM .: \(PASS\|FAIL\)" check_output.txt
grep -n ";" README.md proof.md sources.md log.md; grep -n "Ahlswede" *.md | cut -c1-80; grep -il "notes_review.md\|notes_plan.md\|notes_statement.md\|user" *.* src/* runs/*; tail -7 log.md | cut -c1-110
echo "## revision done $D: all 6 review points handled" >> ../notes.md
````

### TOOL RESULT  2026-12-27T10:41:31

````
89 8
exit 0
SCOPE. The general theorems are proved in proof.md, not by this program. The program checks the identities and constants
used there, exact finite chains, and random samples. A PASS line means that all checks listed for that claim succeeded.
No chain with slope below the old bound 0.519355 is certified numerically here: the two Coulomb chains have slopes 0.566 and 0.647.

CLAIM 1 checks: slopes <= s0 give Delta_k >= 1/|P_end - P_0|
43
CLAIM 1: PASS  [proof: Section 1. checked: identities, samples] slopes <= s0 imply Delta_k >= 1/|P_end-P_0| > 0
CLAIM 2: PASS  [proof: Sections 3, 4. checked: identities, 6 chains exactly] height form and signs of the couplings
CLAIM 3: PASS  [proof: Sections 3 to 5. checked: all constants, samples] Delta_{M/2} < 0 for every eps <= 1/10 and N+1 >= 2/eps^4
CLAIM 4: PASS  [checked: criterion (5.1) in integer arithmetic] the chains with 80454 and 3202 sites have Delta_{M/2} < 0 for small hopping
CLAIM 5: PASS  [proof: Lemma 2.1, Section 5. checked: slope bound] slopes tend to s0, so with claims 1 and 3 s_c = (sqrt3-1)/sqrt2
CLAIM 6: PASS  [asymptotic theorem, proof: Section 6. checked: identities, finite chains for alpha = 2, 6] threshold tan(arctan(sqrt(1+alpha))/2) for r^(-alpha)
log.md:13:- 2026-12-27 10:41 UTC. Revision after an independent reading, which r
- 2026-12-27 10:19 UTC. Prior-work search over papers, citing papers, public issues, theses, repositories and 
- 2026-12-27 (between 10:19 and 10:26 UTC). Public issue search: no issue on this problem.
- 2026-12-27 (between 10:19 and 10:26 UTC). Found the parametrisation 3p^2+4 eps p=1. It makes the leading ter
- 2026-12-27 (before 10:26 UTC). First run of the checker. It rejected the stated slope bound s0+0.514 eps, be
- 2026-12-27 (about 10:26 UTC). Repeated the prior-work search (issues, proposal thread, the proposers' reposi
- 2026-12-27 10:29 UTC. Wrote and reread the proof, the checker output and the summary files.
- 2026-12-27 10:41 UTC. Revision after an independent reading, which recomputed the constants and both finite
````

## ASSISTANT  2026-12-27T10:41:38

I fixed all six problems from `notes_review.md` and reran the checker: it exits 0 and all six claims pass. None of the fixes changes a claim.

1. **What a PASS line means:** `check_output.txt` now opens by saying that the general theorems are proved in `proof.md`, not by the program. Each claim line also says what is proved in the text and what is only checked.
2. **Theorem 2:** it is now labelled as an asymptotic theorem without explicit constants in the proof, the README, `summary.json` and the checker output.
3. **Old bound 0.519355:** the documents now say that the two certified chains, with slopes 0.566 and 0.647, are not below it. Examples below that bound (about 6.7·10¹⁰ sites) rest on the general proof.
4. **Ahlswede and Daykin:** the publisher's page returned an error, so I could not open the paper and removed the citation. The lemma now refers to the proposers' note, and its full proof stays in the text.
5. **Novelty:** I looked again at 10:41 UTC and found no issue on this problem, no new commit in the proposers' repository and only the automatic comment in the proposal thread. The README and `summary.json` now say the novelty claim rests on searches made the day the problem was posted. This look should be repeated just before release.
6. **Speed of the work:** the reviewer recomputed every constant and found no error, and `log.md` now records that. While checking the log I found that four of my earlier times were estimates rather than clock readings. They are now marked as approximate.

Done.
