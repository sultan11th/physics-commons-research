# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91301. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T11:14:30 to 2026-12-28T11:52:02.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T11:14:30

[Instruction text removed. It starts the work on PC-91301 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T11:14:32

````
command:
date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150

description:
List folder and read the plan
````

### TOOL RESULT  2026-12-28T11:14:33

````
Mon Dec 28 11:14:33 UTC 2026
.:
total 152
drwxrwxr-x    6 user user  4096 Dec 28 11:14 .
drwxrwxr-x 1083 user user 36864 Dec 28 11:12 ..
-rw-rw-r--    1 user user  4880 Dec 28 11:05 notes_statement.md
-rw-rw-r--    1 user user   840 Dec 28 11:01 cert.py
-rw-rw-r--    1 user user  2135 Dec 28 11:01 cert2.py
-rw-rw-r--    1 user user  2660 Dec 28 11:02 cert3.py
-rw-rw-r--    1 user user  9075 Dec 28 11:05 code_search.md
drwxrwxr-x   10 user user  4096 Dec 28 11:12 dl
-rw-rw-r--    1 user user  3397 Dec 28 11:03 exact.py
-rw-rw-r--    1 user user  3398 Dec 28 11:04 exact_p2.py
drwxrwxr-x    2 user user  4096 Dec 28 10:58 input
drwxrwxr-x    2 user user  4096 Dec 28 11:04 out
-rw-rw-r--    1 user user  3527 Dec 28 11:05 notes_plan.md
-rw-rw-r--    1 user user  6454 Dec 28 11:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 28 11:04 runs
-rw-rw-r--    1 user user  6460 Dec 28 11:00 sdp.py

input:
total 44
drwxrwxr-x 2 user user 4096 Dec 28 10:58 .
drwxrwxr-x 6 user user 4096 Dec 28 11:14 ..
-rw-rw-r-- 1 user user    2 Dec 28 10:58 accepted_results.json
-rw-rw-r-- 1 user user 6552 Dec 28 10:58 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 10:58 proposal_comments.md
-rw-rw-r-- 1 user user 9874 Dec 28 10:58 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 10:58 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 10:58 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 11:04 .
drwxrwxr-x 6 user user 4096 Dec 28 11:14 ..
-rw-rw-r-- 1 user user  893 Dec 28 11:14 log.md
-rw-rw-r-- 1 user user 2164 Dec 28 11:14 sources.md
   45   587  3527 notes_plan.md
   44   768  4880 notes_statement.md
   40  1005  6454 notes_literature.md
  129  2360 14861 total
[setup line removed]

## Main target
Theorem. No pure spin-9/2 state has order 3 (isotropic moments of n.J for k = 1, 2, 3). This settles the whole question in the negative.

## What counts as settled
An exact (rational) certificate that the order-3 system has no complex solution, checked by a short program, plus a written proof.
The proposal accepts "an exact sum-of-squares certificate with rational data".

## Routes
Route A (best, essentially found in the probe). Covariant identity of bidegree (4,4) in (psi, conj psi).
1. Order 3 is equivalent to T1 = T2 = T3 = 0, T_L the rank-L multipoles, i.e. transvectants (f,g)_{9-L} of the degree-9 form f and its time reverse g. Known.
2. There are two independent degree-4 covariants h1, h2 of f of order 10 (spin 5). Routine, computed.
3. Modulo the ideal (T1,T2,T3): |psi|^8 = A|h1|^2 + 2B Re<h1,h2> + l|h2|^2, with [[A,B],[B,l]] negative definite for l = -5000. Found numerically and by exact arithmetic mod two primes. Coefficients come from rational reconstruction. OPEN PART: lift to Q (routine).
4. If T1=T2=T3=0 then |psi|^8 <= 0, contradiction. Trivial.

Route B. Same hierarchy, another block. 36 of 53 single blocks suffice numerically. Routine fallback.
Route C. Branch and bound over the degree-5 apolar form (7 real parameters after rotations). Not needed, not tried.

## Probe
- sdp.py: SU(2)-invariant moment hierarchy with the ideal imposed, all (a,b) blocks with a+b=k. Spin 9/2, t=3: k=2 and k=3 do not exclude, k=4 excludes with a large margin (min shift +0.108, solver gap 1e-7). The invariants modulo the ideal have dimension only 3 at k=4.
- Controls behave: spins 3, 4, 5, 11/2, 6 (t=3) and spin 7/2 (t=2) are not excl
[... 1789 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:14:33

````
command:
cat notes_statement.md | head -200

description:
Read the brief
````

### TOOL RESULT  2026-12-28T11:14:33

````
# Brief: no spin-9/2 state of order 3

## Exact statement
Pure |psi>, spin 9/2, hbar=1. Order t: <(n.J)^k> is independent of the unit vector n for k=1..t. Question: "Does a pure spin-9/2 state of order 3 exist? Give one, or prove that there is none."
Equivalent system, |psi> = sum_k sqrt(C(9,k)) x_k |m=9/2-k>:
 sum_{l=0}^{6} C(6,l) x_{a+l} conj(x_{b+l}) = delta_ab/(4 C(3,a)), 0<=a,b<=3.
Success: exact nonexistence proof (analytic, exact SOS with rational data, elimination, or interval search with full coverage). Failed searches are not a proof.

## Bar
See the sources below. The claim of nonexistence is published without proof, the opposite is published in a table that contradicts itself. The proposal's numerics: min of summed squared multipoles 3.8982e-3 (1,000 starts, not rechecked).

## The proof to finish
Conventions (exact.py). A form F of order m has normalised coefficients a_i: F = sum C(m,i) a_i u^{m-i} v^i.
 tv(F,G,r) = r-th transvectant: raw coefficient at i+q is sum_s (-1)^s C(r,s) C(m-r,i) C(k-r,q) F[i+s] G[q+r-s], then divide coefficient number w by C(m+k-2r,w).
 f = (x_0..x_9). g_k = (-1)^k conj(x_{9-k}) (time reverse). Treat f and g as independent variables for the algebra.
 T_L = tv(f,g,9-L), L=1,2,3. Order 3 iff T1=T2=T3=0.
 N = tv(f,g,9)[0] = -|psi|^2 with |psi|^2 = sum C(9,k)|x_k|^2 (checked numerically), so N^4 = |psi|^8.
 h1 = tv(tv(f,f,0),tv(f,f,2),11), h2 = tv(tv(f,f,0),tv(f,f,4),9), both of order 10.
 H_ab = tv(h_a(f),h_b(g),10)[0]. H_aa = sum_k C(10,k)|h_a,k|^2 >= 0 (checked numerically, prove the sign in general). H12+H21 = 2 Re<h1,h2>.
Relations modulo the ideal (exact mod 2^61-1 and mod 2^89-1, same reconstructed rationals, NOT yet proved over Q):
 H22 = al H11 + be (H12+H21), al = 614244189/954408917, be = -69316/729113
 N^4 = a H11 + b (H12+H21),   a = -90340640/10583, b = 70790720/31749
So N^4 = (a-l al) H11 + (b-l be)(H12+H21) + l H22 for every l. At l=-5000 the matrix [[a-l al, b-l be],[b-l be, l]] is negative definite (checked with exact fractions, also at -4000 and -6000). Hence |psi|^8 <= 0 on any order-3 state. Contradiction.

## Remaining work
1. Lift to Q. Find rational u_i with N^4 - (quadratic form) = sum_i u_i <T_L, q_i>, q_i = tv(tv(c1(f),c2(g),(o1+o2-2L)/2)), c1, c2 from the 15 cubic covariants tv(tv(f,f,a),f,c) selected in exact.py. Solve mod p on 128 independent generators and reconstruct, or use several primes.
2. Verify exactly. Either expand in monomials (weight-zero monomials of bidegree (4,4)), or evaluate at integer points: the SL2 invariants of bidegree (4,4) have dimension 131 = sum of squared multiplicities of Sym^4(spin 9/2). Agreement at 131+ points whose evaluation matrix has exact rank 131 proves the identity.
3. Try for a shorter proof: the rank-one choice of l (det=0) needs one covariant only. L=1 and L=3 alone, or L=2 and L=3 alone, have smaller ideals (ranks 72 and 79 against 85 in the conj-symmetric space), not tested for N^4.
4. Optional: turn the identity into an explicit bound A_3 <= 1 - delta when A_1=A_2=1.
5. Optional extension: run sdp.py on other undecided (j,t) pairs. State clearly that it goes beyond the question.
6. Independent verifier that does not import exact.py. Include negative controls (spin 3 octahedron state, order 3, must have T1=T2=T3=0).

## Files here
- sdp.py (usage: sdp.py 2j t k), logs runs/sdp1.log, runs/sdp2.log. k=4 for spin 9/2: min shift +0.1077, 88 invariants, ideal rank 85, quotient 3.
- cert.py, cert2.py, cert3.py, logs runs/cert*.log. Floating-point certificates, held-out residual about 1e-11.
- exact.py and exact_p2.py (second prime), logs runs/exact.log, runs/exact_p2.log (4 seconds each). System python3 has numpy, scipy, sympy, mpmath.

## Source notes
- arXiv:1909.08355 (Martin, Weigert, Giraud, Quantum 4, 285). Sec. 4.4.3, cache lines 1098-1112: "For j=9/2, there is no anticoherent state to order t>=3." No proof there. Closest state Eq. (65), A_3=2347/2352. Sec. 4.4.5, lines 1216-1221: numerics to j about 100 suggest the ma
[... 879 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:14:34

````
command:
cat notes_literature.md | head -120; python3 -I /TOOLS/list_issues.py PC-9011773 | head -40

description:
Read prior-work notes and list public issues
````

### TOOL RESULT  2026-12-28T11:14:34

````
[setup line removed]
Closest earlier result: Björk, Grassl, de la Hoz, Leuchs, Sánchez-Soto, "Stars of the quantum Universe", Phys. Scr. 90, 108008 (2015), Sec. 4, S=9/2 paragraph: "we conjecture that no third-order unpolarized constellations exist" (conjecture, no proof)

CLEAR refers to the proof. The answer "none" is NOT new: it is conjectured (2015), and asserted without proof in two places (Grassl's web page, arXiv:1909.08355 Sec. 4.4.3). Present the result as a proof of that conjecture, never as a discovery that no state exists.

## By source type
- Papers: opened by section or word search 1503.03446, 1909.08355, 2106.11680, 1707.01246, 1509.08300, 1610.05841, 1409.1106, 1409.7486, 2505.06154, 2605.29436, 2605.15008, 2606.04681, 2610.11868, 2510.09747, 2608.11310, 2010.04732, 2011.03979, 1612.06804, 2601.20922, 2306.00532, 2112.01612, 2401.07904, 2310.06378, 2509.20545. No proof for spin 9/2. New to us: the explicit conjecture in "Stars of the quantum Universe" (read as reprinted in the de la Hoz thesis).
- Citing papers: list_citing.py on 1503.03446 (50), 2106.11680 (17), 1707.01246 (30), 1509.08300 (32), 1610.05841 (7), quant-ph/0608161 (49, no title hit). It returned 0 for 1909.08355, which cannot be right, so OpenAlex (2024 on, 40 hits) was used as well. No title announces a nonexistence proof.
- Public issues: only the proposal #11773 names these papers. Its one comment is the automatic intake message. No reviewer proof or sketch.
- Theses: Denis (Liège 2025) and de la Hoz (UCM 2018) opened and word-searched. Neither has a proof. One of the five --thesis queries FAILED (wording "maximally entangled symmetric states anticoherence"), replaced by a web search. No thesis by Baguette was located.
- GitHub: code_search.md read, no listed file is on the topic judging by name and path, so none was opened. Two web searches with "github". One new repository found (lean4human, below), unsolved. The GitHub repository search was rate limited for "anticoherent" (403) and gave 0 hits for "anticoherent spin states", so that check is weak.
- Zenodo: API search and DataCite search for "anticoherent". Z. He's six records of 12-13 Dec 2026 are deleted (HTTP 410). DataCite abstract of 25119300 read in full, of the other five only the first 1300 characters. None of the text read treats order 3 at spin 9/2 without repeated points. Full texts not seen.
- Personal pages: polarization.markus-grassl.de opened (index, table, nine-photon page, dim9.txt). It asserts maximality, no proof.

## Main target: no pure spin-9/2 state has order 3
Abstract statement: no nonzero binary form f of degree 9 has vanishing transvectants (f, f*)_8, (f, f*)_7, (f, f*)_6 with its conjugate form f*. Equivalently, no symmetric 9-qubit pure state has maximally mixed 3-qubit symmetric marginal, or no 1-dimensional spin-9/2 code has spin distance 4.

Searched: "no anticoherent state of order 3 for spin 9/2", the same with github.io/Zenodo/preprint 2026, "symmetric 9-qubit 3-uniform", "binary form degree 9 transvectants conjugate vanish sum of squares", "spin code spin 9/2 distance 4 nonexistence", "nonexistence anticoherent shadow inequality SDP hierarchy", "third-order unpolarized nine photons", Bannai-Tagami, Crann-Pereira-Kribs.

Found, closest first:
1. "Stars of the quantum Universe" (2015), Sec. 4 (dl/ucm/t.txt, lines 8018-8118). At S=9/2 "there are at least 31 different constellations with six different abstract symmetry groups that are second-order unpolarized, but we conjecture that no third-order unpolarized constellations exist." Method: Gröbner bases in MAGMA, "we can detect when no feasible solution exists". They still call 9/2 a conjecture, so that method evidently had not settled it by then.
2. Grassl's page, index (Last-Modified 8 Nov 2017), S=9/2: "(M = 2 is maximal)". The remark stands at every S from 1 to 6 and at none from 13/2 to 10, so it looks deliberate. It may rest on an unpublished computation. That is our inference. The same page's general remarks say only "the highest
[... 2475 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:14:37

````
command:
cat exact.py; cat out/log.md; cat out/sources.md; tail -40 runs/exact.log

description:
Read probe code, log and sources
````

### TOOL RESULT  2026-12-28T11:14:37

````
# independent exact (mod p, then rational reconstruction) test of: N^4 + X_ab (h_a,h_b) in ideal(T1,T2,T3); spin 9/2
import random
from math import comb
from fractions import Fraction
p=(1<<61)-1; n=9
def tv(F,G,r,md=p):
    m,k=len(F)-1,len(G)-1; M=m-r;K=k-r; out=[0]*(M+K+1)
    for s in range(r+1):
        c=(-1)**s*comb(r,s)
        for i in range(M+1):
            ai=c*comb(M,i)*F[i+s]
            for q in range(K+1): out[i+q]+=ai*comb(K,q)*G[q+r-s]
    if md: return [v%md*pow(comb(M+K,i),-1,md)%md for i,v in enumerate(out)]
    return [v/comb(M+K,i) for i,v in enumerate(out)]
def rref(rows):
    rows=[r[:] for r in rows]; piv=[]; r=0
    for c in range(len(rows[0])):
        q=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if q is None: continue
        rows[r],rows[q]=rows[q],rows[r]; iv=pow(rows[r][c],-1,p); rows[r]=[v*iv%p for v in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]:
                f=rows[i][c]; rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[r])]
        piv.append(c); r+=1
        if r==len(rows): break
    return rows[:r],piv
random.seed(5); rp=lambda:[random.randrange(p) for _ in range(n+1)]
def cubics(f,md=p): 
    return {(a,c):tv(tv(f,f,a,md),f,c,md) for a in range(0,n+1,2) for c in range(0,min(18-2*a,9)+1)}
# choose independent cubics per order
pts=[rp() for _ in range(8)]; cs=[cubics(f) for f in pts]; by={}
for key in cs[0]: by.setdefault(len(cs[0][key])-1,[]).append(key)
sel=[]
for o,keys in by.items():
    M=[[v for key in [k] for c in cs for v in c[key]] for k in keys]
    _,pv=rref([list(x) for x in zip(*M)]); sel+=[(o,keys[i]) for i in pv]
print('cubic covariants',len(sel),'dim check',sum(o+1 for o,_ in sel),'(220)')
quart=[(a,b,c) for a in range(0,n+1,2) for b in range(a,n+1,2) for c in range(0,37) if 36-2*a-2*b-2*c==10 and c<=min(18-2*a,18-2*b)]
def H(f,md=p):
    q={a:tv(f,f,a,md) for a in range(0,n+1,2)}; return [tv(q[a],q[b],c,md) for a,b,c in quart]
hs=[H(f) for f in pts]; M=[[v for h in hs for v in h[i]] for i in range(len(quart))]
_,pv=rref([list(x) for x in zip(*M)]); print('order-10 quartic covariants: dim',len(pv),[quart[i] for i in pv]); hi=pv
def row(f,g):
    A=cubics(f);B=cubics(g); r=[]
    for L in (1,2,3):
        T=tv(f,g,n-L)
        for o1,k1 in sel:
            for o2,k2 in sel:
                if abs(o1-o2)<=2*L<=o1+o2: r.append(tv(T,tv(A[k1],B[k2],(o1+o2-2*L)//2),2*L)[0])
    ng=len(r); hf,hg=H(f),H(g)
    r+=[tv(hf[a],hg[b],10)[0] for a in hi for b in hi]; r.append(pow(tv(f,g,n)[0],4,p)); return r,ng
rows=[]
for _ in range(190): r,ng=row(rp(),rp()); rows.append(r)
print('gens',ng)
R,pv=rref(rows); print('ideal rank',sum(c<ng for c in pv),'total rank',len(pv),'pivots beyond',[c-ng for c in pv if c>=ng])
def rat(v):
    a,b,s,t=p,v%p,0,1
    while b*b*2>p: q=a//b; a,b,s,t=b,a-q*b,t,s-q*t
    return Fraction(b,t)
# relations: columns after ideal = h11,h12,h21,h22,N4 ; print their rref
for r,c in zip(R,pv):
    if c>=ng: print('row',[str(rat(v)) for v in r[ng:]])
# sign conventions with a complex state
f=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(10)]; g=[(-1)**k*f[9-k].conjugate() for k in range(10)]
hf,hg=H(f,0),H(g,0); N=tv(f,g,9,0)[0]; print('N',N,'norm',sum(comb(9,k)*abs(f[k])**2 for k in range(10)))
for a in hi: print('(h,h~)',tv(hf[a],hg[a],10,0)[0],'sum',sum(comb(10,k)*abs(hf[a][k])**2 for k in range(11)))
# Log

- 2026-12-28 11:04 UTC. First study of the question. An invariant moment hierarchy excludes spin 9/2 at order 3 with four copies, but not with two or three. Spins 3, 4, 5, 11/2 and 6 are not excluded, as expected. Separate code with transvectants modulo one prime gives the same certificate. The identity is not yet verified over the rationals.
- 2026-12-28 11:05 UTC. A second prime gives the same rational relations. The abstract of the related Zenodo record 25119300 was read and does not settle spin 9/2. A second record (25147679) could not be opened because the server timed out.
- 2026-12-
[... 2965 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:14:38

````
command:
python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:2500])"; cut -c1-1500 input/proposal_issue.md | head -90; cat input/proposal_comments.md; python3 -I /TOOLS/list_issues.py PC-11773 | head; python3 -I /TOOLS/list_issues.py PC-9011773 --comments 11773 | tail -20

description:
Read problem statement, proposal and live comments
````

### TOOL RESULT  2026-12-28T11:14:40

````
no : 9011773
id : PC-9011773
title : [New problem] Can a spin-9/2 state have isotropic moments through third order?
type : pending proposal
proposal_issue : 11773
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.
statement : ### Field

Quantum metrology — optimal spin probes for rotations about an unknown axis.

### Statement

Let $`J_x,J_y,J_z`$ be the spin operators for spin $j$, with $\hbar=1$. A pure state $|\psi\rangle$ has **order** $t$ if, for each $k=1,\ldots,t$, the moment

```math
\langle\psi|(n_xJ_x+n_yJ_y+n_zJ_z)^k|\psi\rangle
```

has the same value for every unit vector $n\in\mathbb R^3$. Such states are also called anticoherent, or unpolarized to order $t$.

**Does a pure spin-9/2 state of order 3 exist?** Give one, or prove that there is none.

**Equivalent finite system.** Write

```math
|\psi\rangle=\sum_{k=0}^{9}\sqrt{\tbinom9k}\thinspace x_k\thinspace|m=\tfrac92-k\rangle .
```

The state is normalized and has order 3 exactly when the ten complex numbers $x_k$ satisfy

```math
\sum_{l=0}^{6}\binom6l\thinspace x_{a+l}\thinspace\overline{x_{b+l}}=\frac{\delta_{ab}}{4\binom3a}\qquad(0\le a,b\le3).
```

This says that three of the nine spin-1/2 constituents have the maximally mixed symmetric state $I_4/4$. After normalization there are 15 real equations. Phase and rotations leave 15 real parameters.

### Best known result

**Spin 9/2 is the only undecided spin at order 3.** The table combines published states with short arguments made for this proposal.

| Spin | Order 3? | Reason |
| --- | --- | --- |
| 1/2 to 5/2 | No | Rank bound, below |
| 3 | Yes | $(\vert2\rangle+\vert-2\rangle)/\sqrt2$, the octahedron state |
| 7/2 | No | Rank argument, below |
| 4, 5, 6, … | Yes | Levels $0,\pm j$, with weight $(j+1)/(6j)$ on each of $\pm j$ |
| **9/2** | **Open** | |
| 11/2 | Yes | $`\sqrt{17}(\vert\tfrac{11}2\rangle+\vert-\tfrac{11}2\rangle)/12+i\sqrt{55}(\vert\tfrac52\rangle+\vert-\tfrac52\rangle)/12`$ [1] |
| 13/2, 15/2, … | Yes | Levels $\pm\tfrac52,\pm j$, with weights fixed by $\langle J_z^2\rangle=j(j+1)/3$ |

- *The two families.* Their levels differ by at least 4, so only moments of $J_z$ matter. Symmetry gives $`\langle J_z\rangle=\langle J_z^3\rangle=0`$. The weights give $\langle J_z^2\rangle=j(j+1)/3$.
- *Rank bound.* View the state as $2j$ qubits. Order $t$ makes the $t$-qubit state maximally mixed, with rank $t+1$. The other $2j-t$ qubits allow rank at most $2j-t+1$. So $j\ge t$.
- *Spin 7/2.* The three-qubit state is $I_4/4$. The other four qubits then have the state $(I_5-|\phi\rangle\langle\phi|)/4$ for some spin-2 state $\phi$. Tracing out one more qubit must again give $I_4/4$. This forces the three-qubit state of $\phi$ to be $I_4/4$, of rank 4. A s
# [New problem] Can a spin-9/2 state have isotropic moments through third order?

### Field

Quantum metrology — optimal spin probes for rotations about an unknown axis.

### Statement

Let $`J_x,J_y,J_z`$ be the spin operators for spin $j$, with $\hbar=1$. A pure state $|\psi\rangle$ has **order** $t$ if, for each $k=1,\ldots,t$, the moment

```math
\langle\psi|(n_xJ_x+n_yJ_y+n_zJ_z)^k|\psi\rangle
```

has the same value for every unit vector $n\in\mathbb R^3$. Such states are also called anticoherent, or unpolarized to order $t$.

**Does a pure spin-9/2 state of order 3 exist?** Give one, or prove that there is none.

**Equivalent finite system.** Write

```math
|\psi\rangle=\sum_{k=0}^{9}\sqrt{\tbinom9k}\thinspace x_k\thinspace|m=\tfrac92-k\rangle .
```

The state is normalized and has order 3 exactly when the ten complex numbers $x_k$ satisfy

```math
\sum_{l=0}^{6}\binom6l\thinspace x_{a+l}\thinspace\overline{x_{b+l}}=\frac{\delta_{ab}}{4\binom3a}\qquad(0\le a,b\le3).
```

This says that three of the nine spin-1/2 constituents have the maximally mixed symmetric state $I_4/4$. After normalization there are 15 real equations. Phase and rotations leave 15 real parameters.
[... 5254 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:15:12

````
command:
mkdir -p w runs; cat > notes.md <<E
# notes (start 11:14 UTC, stop exploring 14:30)
- Plan: lift identity to Q with one big prime, verify by full monomial expansion over Z, then robust/quantitative version.
E
cat > w/subs.py <<'E'
# numerics: is min of |psi|=1 sum over subset of T_L zero?
import numpy as np, sys
from math import comb
from scipy.optimize import least_squares
sys.path.insert(0,sys.argv[1])
n=9
def tvm(m,k,r):
    M=m-r;K=k-r;A=np.zeros((M+K+1,m+1,k+1))
    for s in range(r+1):
        for i in range(M+1):
            for q in range(K+1): A[i+q,i+s,q+r-s]+=(-1)**s*comb(r,s)*comb(M,i)*comb(K,q)/comb(M+K,i+q)
    return A
A={L:tvm(9,9,9-L) for L in range(1,10)}
w={L:np.sqrt([comb(2*L,i) for i in range(2*L+1)]) for L in A}
b=np.sqrt([comb(9,k) for k in range(10)])
def T(f,L):
    g=np.array([(-1)**k*np.conj(f[9-k]) for k in range(10)]); return w[L]*np.einsum('kij,i,j->k',A[L],f,g)
def F(x,S):
    psi=x[:10]+1j*x[10:]; psi=psi/np.linalg.norm(psi); f=psi/b
    r=np.concatenate([T(f,L) for L in S]); return np.concatenate([r.real,r.imag])
rng=np.random.default_rng(1)
for S in [(1,2,3),(2,3),(1,3),(1,2),(3,)]:
    v=[]
    for t in range(40):
        r=least_squares(F,rng.normal(size=20),args=(S,),xtol=1e-14,ftol=1e-14,gtol=1e-14); v.append(2*r.cost)
    v=np.sort(v); print(S,v[:4],v[20],v[-1])
E
OMP_NUM_THREADS=2 python3 -I w/subs.py w

description:
Numerically test which multipole subsets can vanish
````

### TOOL CALL Bash  2026-12-28T11:15:24

````
command:
cat > w/lift.py <<'E'
# relation over Q via one large prime. Symmetrised generators.
import random,sys,json,time
from math import comb
from fractions import Fraction
p=(1<<1279)-1; n=9
def tv(F,G,r,md=p):
    m,k=len(F)-1,len(G)-1; M=m-r;K=k-r; out=[0]*(M+K+1)
    for s in range(r+1):
        c=(-1)**s*comb(r,s)
        for i in range(M+1):
            ai=c*comb(M,i)*F[i+s]
            for q in range(K+1): out[i+q]+=ai*comb(K,q)*G[q+r-s]
    if md: return [v%md*INV[comb(M+K,i)]%md for i,v in enumerate(out)]
    return [Fraction(v,comb(M+K,i)) for i,v in enumerate(out)]
class D(dict):
    def __missing__(s,k): s[k]=pow(k,-1,p); return s[k]
INV=D()
def rref(rows,ncol=None):
    rows=[r[:] for r in rows]; piv=[]; r=0
    for c in range(ncol or len(rows[0])):
        q=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if q is None: continue
        rows[r],rows[q]=rows[q],rows[r]; iv=pow(rows[r][c],-1,p); rows[r]=[v*iv%p for v in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]:
                f=rows[i][c]; rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[r])]
        piv.append(c); r+=1
        if r==len(rows): break
    return rows[:r],piv
def rat(v):
    a,b,s,t=p,v%p,0,1
    while b*b*2>p: q=a//b; a,b,s,t=b,a-q*b,t,s-q*t
    return Fraction(b,t)
E
cat > w/run1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from lift import *
random.seed(7); rp=lambda:[random.randrange(-3,4) for _ in range(10)]
CK=[(0,0),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,8),(0,9)]
def cubics(f): return {(a,c):tv(tv(f,f,a),f,c) for a in range(0,10,2) for c in range(0,min(18-2*a,9)+1)}
pts=[rp() for _ in range(8)]; cs=[cubics(f) for f in pts]; by={}
for key in cs[0]: by.setdefault(len(cs[0][key])-1,[]).append(key)
sel=[]
for o,keys in sorted(by.items()):
    M=[[v for c in cs for v in c[k]] for k in keys]
    _,pv=rref([list(x) for x in zip(*M)]); sel+=[(o,keys[i]) for i in pv]
print(sel)
gens=[(L,i,j) for L in (1,2,3) for i in range(15) for j in range(i,15) if abs(sel[i][0]-sel[j][0])<=2*L<=sel[i][0]+sel[j][0]]
def G(T,A,B,L,i,j):
    o1,o2=sel[i][0],sel[j][0]; return tv(T,tv(A[i],B[j],(o1+o2-2*L)//2),2*L)[0]
def row(f,g):
    ca,cb=cubics(f),cubics(g); A=[ca[k] for _,k in sel];B=[cb[k] for _,k in sel]; r=[]
    T={L:tv(f,g,9-L) for L in (1,2,3)};S={L:tv(g,f,9-L) for L in (1,2,3)}
    for L,i,j in gens: r.append((G(T[L],A,B,L,i,j)+G(S[L],B,A,L,i,j))%p)
    N=tv(f,g,9)[0]
    q=lambda f:(lambda s:(tv(s,tv(f,f,2),11),tv(s,tv(f,f,4),9)))(tv(f,f,0))
    a,b=q(f),q(g); h=lambda x,y:tv(x,y,10)[0]
    r+=[h(a[0],b[0]),(h(a[0],b[1])+h(a[1],b[0]))%p,h(a[1],b[1]),pow(N,4,p)]
    return r
rows=[row(rp(),rp()) for _ in range(110)]
ng=len(gens); print('sym gens',ng)
R,pv=rref(rows); print('rank ideal',sum(c<ng for c in pv),'total',len(pv))
for r,c in zip(R,pv):
    if c>=ng: print([str(rat(v)) for v in r[ng:]])
sub={}
for S in [(1,2),(1,3),(2,3),(1,),(2,),(3,)]:
    idx=[k for k in range(ng) if gens[k][0] in S]
    R2,p2=rref([[r[k] for k in idx]+r[ng:] for r in rows]); m=len(idx)
    print(S,'ideal rank',sum(c<m for c in p2),'total',len(p2))
# greedy sparse support
import pickle; pickle.dump((sel,gens,rows),open(sys.argv[1]+'/rows.pkl','wb'))
E
time python3 -I w/run1.py w

description:
Compute ideal relations with a large prime
````

### TOOL RESULT  2026-12-28T11:16:17

````
(1, 2, 3) [0.00138137 0.00138137 0.00138137 0.00138137] 0.0013813681070457763 0.001381373529296928
(2, 3) [4.56322499e-34 5.49063860e-34 6.09644431e-34 6.92023075e-34] 1.9883884247474247e-33 9.715671173509523e-26
(1, 3) [7.51586843e-34 7.84915796e-34 9.15251656e-34 9.34180789e-34] 3.052531885207375e-32 2.551653314151708e-26
(1, 2) [2.33953792e-33 2.70725900e-33 3.42892328e-33 4.05360521e-33] 2.1253637307396375e-27 1.259765891420401e-25
(3,) [3.30607786e-34 3.44948817e-34 4.30184142e-34 5.59785838e-34] 1.3871647655646206e-26 1.160793444727761e-24
````

### TOOL RESULT  2026-12-28T11:16:38

````
[(3, (4, 8)), (5, (2, 9)), (7, (2, 8)), (9, (0, 9)), (9, (2, 7)), (11, (0, 8)), (11, (2, 6)), (13, (0, 7)), (15, (0, 6)), (15, (2, 4)), (17, (0, 5)), (19, (0, 4)), (21, (0, 3)), (23, (0, 2)), (27, (0, 0))]
sym gens 155
rank ideal 85 total 87
['1', '0', '614244189/954408917', '-90340640/10583']
['0', '1', '-69316/729113', '70790720/31749']
(1, 2) ideal rank 68 total 72
(1, 3) ideal rank 72 total 76
(2, 3) ideal rank 79 total 83
(1,) ideal rank 35 total 39
(2,) ideal rank 48 total 52
(3,) ideal rank 58 total 62

real	0m20.967s
user	0m20.934s
sys	0m0.020s
````

### TOOL CALL Bash  2026-12-28T11:17:08

````
command:
cat > w/lib2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import lift, random
from lift import *
from multiprocessing import Pool
SEL=[(3,(4,8)),(5,(2,9)),(7,(2,8)),(9,(0,9)),(9,(2,7)),(11,(0,8)),(11,(2,6)),(13,(0,7)),(15,(0,6)),(15,(2,4)),(17,(0,5)),(19,(0,4)),(21,(0,3)),(23,(0,2)),(27,(0,0))]
GENS=[(L,i,j) for L in (1,2,3) for i in range(15) for j in range(i,15) if abs(SEL[i][0]-SEL[j][0])<=2*L<=SEL[i][0]+SEL[j][0]]
def setp(P): lift.p=P; lift.INV.clear()
def cub(f):
    q={a:tv(f,f,a,lift.p) for a in (0,2,4)}; return [tv(q[a],f,c,lift.p) for _,(a,c) in SEL]
def row(seed):
    P=lift.p; t=lambda F,G,r:tv(F,G,r,P)
    R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    A,B=cub(f),cub(g); r=[]
    T={L:t(f,g,9-L) for L in (1,2,3)};S={L:t(g,f,9-L) for L in (1,2,3)}
    for L,i,j in GENS:
        c=(SEL[i][0]+SEL[j][0]-2*L)//2
        r.append((t(T[L],t(A[i],B[j],c),2*L)[0]+t(S[L],t(B[i],A[j],c),2*L)[0])%P)
    q=lambda f:(lambda s:(t(s,t(f,f,2),11),t(s,t(f,f,4),9)))(t(f,f,0))
    a,b=q(f),q(g); h=lambda x,y:t(x,y,10)[0]
    return r+[h(a[0],b[0]),(h(a[0],b[1])+h(a[1],b[0]))%P,h(a[1],b[1]),pow(t(f,g,9)[0],4,P)]
def allrows(P,n=100):
    setp(P)
    with Pool(12) as pool: return pool.map(row,range(n))
E
cat > w/sparse.py <<'E'
from lib2 import *
import time
t0=time.time(); P=(1<<61)-1; rows=allrows(P); print('rows',time.time()-t0)
ng=len(GENS); al=Fraction(614244189,954408917); be=Fraction(-69316,729113); a=Fraction(-90340640,10583); b=Fraction(70790720,31749)
# exact range of l for negative definiteness
A2=-(al+be**2); B2=a+2*b*be; C2=-b*b   # det = A2 l^2 + B2 l + C2 >0
d=float(B2*B2-4*A2*C2)**.5; print('l range',sorted([(-float(B2)+s*d)/(2*float(A2)) for s in(1,-1)]))
def modf(x): return x.numerator*pow(x.denominator,-1,P)%P
def tgt(r,l): return (r[ng+3]-modf(a-l*al)*r[ng]-modf(b-l*be)*r[ng+1]-l*r[ng+2])%P
def solve(order,l):
    M=[[r[k] for k in order]+[tgt(r,l)] for r in rows]; R,pv=rref(M)
    assert len(order) not in pv
    return {order[c]:r[-1] for r,c in zip(R,pv) if r[-1]}
def job(seed):
    setp(P); R=random.Random(seed); o=list(range(ng)); R.shuffle(o)
    if seed%2: o.sort(key=lambda k:-(SEL[GENS[k][1]][0]+SEL[GENS[k][2]][0]) if seed%4==1 else SEL[GENS[k][1]][0]+SEL[GENS[k][2]][0])
    s=solve(o,-5000); return len(s),seed,sorted(s)
with Pool(12) as pool: res=pool.map(job,range(24),chunksize=1)
print(sorted(r[:2] for r in res),time.time()-t0)
E
time python3 -I w/sparse.py w; sed -n 1,140p sdp.py; grep -v "^ *$" runs/sdp2.log | head -30

description:
Find support sizes in parallel and view the SDP code
````

### TOOL RESULT  2026-12-28T11:17:08

````
Traceback (most recent call last):
  File "/WORK/PC-9011773/w/sparse.py", line 1, in <module>
    from lib2 import *
ModuleNotFoundError: No module named 'lib2'

real	0m0.016s
user	0m0.008s
sys	0m0.008s
# invariant moment hierarchy: is there psi in spin j with multipoles 1..t zero?  usage: sdp.py twoj t k
import sys, itertools, numpy as np, time
from math import factorial as F, sqrt
from functools import lru_cache
n2=int(sys.argv[1]); t=int(sys.argv[2]); k=int(sys.argv[3]); rng=np.random.default_rng(1)
d=n2+1; j=n2/2
@lru_cache(None)
def cgmat(a,b,c): # twice spins; returns array [m1,m2]->coef with M=m1+m2, indices from top
    C=np.zeros((a+1,b+1))
    for i1 in range(a+1):
        for i2 in range(b+1):
            m1=a-2*i1; m2=b-2*i2; M=m1+m2
            if abs(M)>c: continue
            f=lambda x:F(x//2)
            pre=sqrt((c+1)*f(c+a-b)*f(c-a+b)*f(a+b-c)/F((a+b+c)//2+1))
            pre*=sqrt(f(c+M)*f(c-M)*f(a-m1)*f(a+m1)*f(b-m2)*f(b+m2))
            s=0
            for q in range(0,(a+b-c)//2+1):
                den=[q,(a+b-c)//2-q,(a-m1)//2-q,(b+m2)//2-q,(c-b+m1)//2+q,(c-a-m2)//2+q]
                if min(den)<0: continue
                p=1
                for x in den:p*=F(x)
                s+=(-1)**q/p
            C[i1,i2]=pre*s
    return C
def fock(a):
    """irreps of Sym^a: list of (2J, matrix (2J+1, nbasis)), and basis"""
    bas=list(itertools.combinations_with_replacement(range(d),a)); ix={b:i for i,b in enumerate(bas)}
    wt=[sum(n2-2*q for q in b) for b in bas]
    low=np.zeros((len(bas),len(bas)))  # J- on Fock
    for b,i in ix.items():
        cnt={q:b.count(q) for q in set(b)}
        for q in cnt:
            if q<n2:
                nb=list(b); nb.remove(q); nb.append(q+1); nb=tuple(sorted(nb))
                m=j-q; low[ix[nb],i]+=sqrt(j*(j+1)-m*(m-1))*sqrt(cnt[q]*(cnt.get(q+1,0)+1))
    irr=[]; wt=np.array(wt)
    for J2 in range(a*n2,-1,-2):
        cur=np.where(wt==J2)[0]; up=np.where(wt==J2+2)[0]
        R=low[np.ix_(cur,up)].T  # J+ restricted
        if len(cur)==0: continue
        if len(up): 
            u,s,vh=np.linalg.svd(R,full_matrices=True); r=(s>1e-9).sum(); N=vh[r:]
        else: N=np.eye(len(cur))
        for v in N:
            vec=np.zeros(len(bas)); vec[cur]=v; M=[vec]; J=J2/2
            for q in range(J2):
                m=J-q; vec=low@vec/sqrt(J*(J+1)-m*(m-1)); M.append(vec)
            irr.append((J2,np.array(M)))
    return bas,irr
def ev(a,psi):
    """covariants values: list of (2J, array (2J+1,N))"""
    if a==0: return [(0,np.ones((1,psi.shape[1]),complex))]
    bas,irr=fock(a); V=np.empty((len(bas),psi.shape[1]),complex)
    for i,b in enumerate(bas):
        c=F(a)
        for q in set(b): c//=F(b.count(q))
        V[i]=sqrt(c)*np.prod(psi[list(b)],axis=0)
    return [(J2,M@V) for J2,M in irr]
def couple(x,y,c):
    a,X=x;b,Y=y; C=cgmat(a,b,c); out=np.zeros((c+1,X.shape[1]),complex)
    for i1 in range(a+1):
        for i2 in range(b+1):
            if C[i1,i2]!=0:
                M=a-2*i1+b-2*i2; out[(c-M)//2]+=C[i1,i2]*X[i1]*Y[i2]
    return out
def blocks(A,B,onlyL=None):
    D={}
    for x in A:
        for y in B:
            for c in range(abs(x[0]-y[0]),x[0]+y[0]+1,2):
                if onlyL and c not in onlyL: continue
                D.setdefault(c,[]).append(couple(x,y,c))
    return {c:np.array(v) for c,v in D.items()}
def build():
    m={}
    for J2,_ in fock(k)[1]: m[J2]=m.get(J2,0)+1
    D=sum(v*(v+1)//2 for v in m.values()); N=int(D*1.4)+20
    psi=rng.normal(size=(d,N))+1j*rng.normal(size=(d,N)); psi/=np.linalg.norm(psi,axis=0)
    th=np.array([(-1)**i*psi[n2-i].conj() for i in range(d)])
    E={a:ev(a,psi) for a in range(k+1)}; T={a:ev(a,th) for a in range(k+1)}
    def gram(H): # H (m,2J+1,N)-> (m,m,N) real
        return np.einsum('aMn,bMn->abn',H,H.conj()).real
    B=[]
    for c,H in sorted(blocks(E[k],T[0]).items()):
        G=gram(H); iu=np.triu_indices(len(H)); B.append(G[iu])
    B=np.concatenate(B).T; assert B.shape[1]==D
  
[... 4531 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:17:10

````
command:
sed -i '1i import sys; sys.path.insert(0,sys.argv[1])' w/sparse.py; time timeout 100 python3 -I w/sparse.py w

description:
Find support sizes of the certificate in parallel
````

### TOOL RESULT  2026-12-28T11:17:11

````
rows 0.11477422714233398
l range [-13150.433979686057, -579.2811306841118]
[(85, 0), (85, 1), (85, 2), (85, 3), (85, 4), (85, 5), (85, 6), (85, 7), (85, 8), (85, 9), (85, 10), (85, 11), (85, 12), (85, 13), (85, 14), (85, 15), (85, 16), (85, 17), (85, 18), (85, 19), (85, 20), (85, 21), (85, 22), (85, 23)] 0.5159039497375488

real	0m0.565s
user	0m5.606s
sys	0m0.145s
````

### TOOL CALL Bash  2026-12-28T11:17:21

````
command:
cat > w/lift2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from lib2 import *
import time,json,math
t0=time.time(); P=(1<<4423)-1; ng=len(GENS)
al=Fraction(614244189,954408917); be=Fraction(-69316,729113); a=Fraction(-90340640,10583); b=Fraction(70790720,31749)
rows=None
def modf(x): return x.numerator*pow(x.denominator,-1,P)%P
def heights(seed):
    lift.p=P; R=random.Random(seed); o=list(range(ng)); R.shuffle(o)
    w=lambda k:SEL[GENS[k][1]][0]+SEL[GENS[k][2]][0]
    m=seed%6
    if m==1:o.sort(key=w)
    if m==2:o.sort(key=lambda k:-w(k))
    if m==3:o.sort(key=lambda k:(GENS[k][0],w(k)))
    if m==4:o.sort(key=lambda k:(-GENS[k][0],w(k)))
    if m==5:o.sort(key=lambda k:(-GENS[k][0],-w(k)))
    # affine family in l: two right-hand sides  N4 - a h11 - b hs ;  al h11+be hs - h22
    M=[[r[k] for k in o]+[(r[ng+3]-modf(a)*r[ng]-modf(b)*r[ng+1])%P,(modf(al)*r[ng]+modf(be)*r[ng+1]-r[ng+2])%P] for r in rows]
    Rr,pv=rref(M,ng); 
    s0={o[c]:rat(r[-2]) for r,c in zip(Rr,pv)}; s1={o[c]:rat(r[-1]) for r,c in zip(Rr,pv)}
    den=math.lcm(*[v.denominator for v in list(s0.values())+list(s1.values())])
    mx=max(max(abs(v.numerator),v.denominator) for v in list(s0.values())+list(s1.values()))
    return len(str(den)),len(str(mx)),seed,s0,s1
if __name__=='__main__':
    rows=allrows(P,92); print('rows',time.time()-t0,flush=True)
    with Pool(12) as pool: res=pool.map(heights,range(24),chunksize=1)
    res.sort(key=lambda r:r[:3]); print([r[:3] for r in res],time.time()-t0)
    _,_,seed,s0,s1=res[0]
    json.dump({'sel':SEL,'terms':[[*GENS[k],str(s0[k]),str(s1[k])] for k in sorted(s0)]},open(sys.argv[1]+'/cert.json','w'),indent=0)
E
time timeout 300 python3 -I w/lift2.py w; head -c 600 w/cert.json | tr '\n' ' '; wc -c w/cert.json

description:
Lift the multipliers to exact rationals in parallel
````

### TOOL RESULT  2026-12-28T11:18:31

````
rows 3.769630193710327
[(40, 30, 21), (40, 35, 22), (40, 36, 10), (41, 33, 4), (42, 35, 16), (46, 35, 9), (50, 40, 3), (51, 40, 15), (53, 49, 7), (54, 55, 1), (55, 49, 13), (56, 54, 19), (88, 74, 2), (88, 74, 14), (89, 75, 20), (90, 75, 8), (104, 86, 11), (104, 86, 17), (104, 86, 23), (104, 88, 5), (174, 163, 0), (177, 161, 18), (194, 179, 6), (196, 184, 12)] 69.74370956420898

real	1m9.797s
user	13m32.256s
sys	0m0.454s
{ "sel": [ [ 3, [ 4, 8 ] ], [ 5, [ 2, 9 ] ], [ 7, [ 2, 8 ] ], [ 9, [ 0, 9 ] ], [ 9, [ 2, 7 ] ], [ 11, [ 0, 8 ] ], [ 11, [ 2, 6 ] ], [ 13, [ 0, 7 ] ], [ 15, [ 0, 6 ] ], [ 15, [ 2, 4 ] ], [ 17, [ 0, 5 ] ], [ 19, [ 0, 4 ] ], [ 21, [ 0, 3 ] ], [ 23, [ 0, 2 ] ], [ 27, [ 0, 0 ] ] ], "terms": [ [ 1, 0, 0, "-691287291164470073/551518657690000", "25912253098977/147856115095000" ], [ 1, 0, 1, "1786180689024964627/1145461827510000", "-29051216675320009/346802204728980000" ], [ 1, 1, 1, "-632950708938092557247/503298304518240000", "15723739603141343/160062556028760000" ], [ 1, 1, 2, "1668062901998600635647728 w/cert.json
````

### TOOL CALL Bash  2026-12-28T11:18:54

````
command:
cat >> notes.md <<'E'
- 11:40 w/lift2.py: exact multipliers over Q found, affine in l, 85 generators, denominators ~40 digits: w/cert.json (terms [L,i,j,s0,s1], identity
  N^4 - a h11 - b hs + l*(al h11 + be hs - h22) = sum (s0+l s1)*[<T_L(f,g),(A_i(f),A_j(g))>+swap]). l range neg. def. (-13150,-579).
- numerics: any two of T1,T2,T3 can vanish together (w/subs.py), so all three are needed.
- Extension idea: SDP for min |T3|^2 with T1=T2=0 (is A3<=2347/2352 sharp at k=4?), and robust bound.
E
python3 - <<'E'
s=open('sdp.py').read()
s=s.replace("k=int(sys.argv[3]);","k=int(sys.argv[3]); OBJ=sys.argv[4];")
s=s.replace("    e=P@([email redacted](N)); Fs=[]","""    e=P@([email redacted](N)); Fs=[]
    T3=blocks(E[1],T[1]); tl=lambda L:(abs(T3[2*L][0])**2).sum(0)
    global cobj; ob=sum(tl(int(x)) for x in OBJ); cobj=P@(Bp@ob); print('obj fit',abs(B@(Bp@ob)-ob).max(),'sample min',ob.min(), 'sum all',sum(tl(L) for L in range(n2+1)).mean())""")
i=s.index("t0=time.time(); e,Fs=build()")
s=s[:i]+'''
def opt(e,Fs):
    n=len(e); y0=e/(e@e); Z=np.linalg.svd(e[None])[2][1:]
    A0=[np.tensordot(y0,A,1) for _,A in Fs]; Az=[np.tensordot(Z,A,1) for _,A in Fs]
    c0=cobj@y0; c=Z@cobj; tot=sum(a.shape[0] for a in A0)
    # phase 1 and 2 with big-M style: minimise s then c
    def ipm(z,A0,Az,c,mu,stop):
        n=len(c)
        for it in range(600):
            g=c/mu; H=np.zeros((n,n))
            for a0,a in zip(A0,Az):
                S=a0+np.tensordot(z,a,1); L=np.linalg.inv(np.linalg.cholesky(S)); W=(L@a@L.T)
                g=g-np.trace(W,axis1=1,axis2=2); W=W.reshape(n,-1); H+=W@W.T
            dx=-np.linalg.solve(H+1e-14*np.trace(H)/n*np.eye(n),g); dec=sqrt(max(0,-g@dx)); st=0
            for tr in (1.,.7,.4,.2,.1,.03,.01):
                try:
                    for a0,a in zip(A0,Az): np.linalg.cholesky(a0+np.tensordot(z+1.1*tr*dx,a,1))
                    st=tr;break
                except np.linalg.LinAlgError: pass
            z=z+st*dx if dec>.3 or st==1 else z
            if stop(z): return z,mu*tot
            if dec<.5:
                if mu*tot<1e-9: break
                mu*=.4
        return z,mu*tot
    s=max(-np.linalg.eigvalsh(a)[0] for a in A0)+1
    B0=A0;Bz=[np.concatenate([a,np.eye(a.shape[1])[None]]) for a in Az]
    x,_=ipm(np.append(np.zeros(n-1),s),B0,Bz,np.eye(n)[-1],1.,lambda x:x[-1]<-1e-5)
    print('phase1 s',x[-1])
    if x[-1]>=0: print('infeasible or no interior'); return
    z,gap=ipm(x[:-1],A0,Az,c,1.,lambda x:False)
    print('OPT 2j',n2,'t',t,'k',k,'obj',OBJ,'value',c0+c@z,'gap',gap)
t0=time.time(); e,Fs=build(); print('ydim',len(e)); opt(e,Fs); print('time',time.time()-t0)
'''
open('w/sdpopt.py','w').write(s)
E
cat > w/minobj.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
sys.argv=['x','9','0','1','3']; src=open('/WORK/PC-9011773/sdp.py').read(); exec(src[:src.index('t0=time.time(); e,Fs')])
C={L:cgmat(9,9,2*L) for L in range(10)}
def T(psi,L):
    th=np.array([(-1)**i*psi[9-i].conj() for i in range(10)]); X=C[L]*np.outer(psi,th)
    return np.array([np.trace(X[:,::-1],offset=o) for o in range(-L,L+1)])
def val(x,S,pen):
    psi=x[:10]+1j*x[10:]; psi=psi/np.linalg.norm(psi); return sum(w*(abs(T(psi,L))**2).sum() for L,w in zip(S,pen))
r=np.random.default_rng(0)
psi=r.normal(size=10)+1j*r.normal(size=10); psi/=np.linalg.norm(psi); print('sum',sum((abs(T(psi,L))**2).sum() for L in range(10)))
b=[minimize(val,r.normal(size=20),args=((1,2,3),(1,1,1)),tol=1e-13).fun for _ in range(15)]; print('min T1+T2+T3',sorted(b)[:3])
for M in (1e2,1e4):
    b=[minimize(val,r.normal(size=20),args=((1,2,3),(M,M,1)),tol=1e-13).fun for _ in range(15)]; print('min T3, penalty',M,sorted(b)[:3])
p=np.zeros(10,complex); p[0]=p[9]=6**-.5; p[3]=p[6]=3**-.5; print('Psi+',[(abs(T(p,L))**2).sum() for L in range(4)])
E
export OMP_NUM_THREADS=2
(timeout 100 python3 w/minobj.py > w/minobj.log 2>&1 &) ; (timeout 100 python3 -I w/sdpopt.py 9 2 3 3 > w/o3.log 2>&1 &); (timeout 100 python3 -I w/sdpopt.py 9 0 4 123 > w/o4a.log 2>&1 & ); timeout 110 python3 -I w/sdpopt.py 9 2 4 3 > w/o4.log 2>&1; sleep 5; tail -n 9 w/minobj.log w/o3.log w/o4a.log w/o4.log | cut -c1-300

description:
Run bounding SDPs and direct minimisation side by side
````

### TOOL RESULT  2026-12-28T11:19:00

````
==> w/minobj.log <==

==> w/o3.log <==
D 18 N 45 cond 62.15592973918251
ideal gens 18 fit 3.50192964904128e-14
ideal rank 12 gap 0.1303551166221039 3.239270486611326e-15 quot dim 6
obj fit 5.90361093344427e-14 sample min 0.017810730303109222 sum all 1.0
ydim 6
phase1 s -0.0016055320108504315
OPT 2j 9 t 2 k 3 obj 3 value 1.2610101851606714e-10 gap 8.466767299456545e-10
time 0.11481714248657227

==> w/o4a.log <==
ydim 0
Traceback (most recent call last):
  File "/WORK/PC-9011773/w/sdpopt.py", line 168, in <module>
    t0=time.time(); e,Fs=build(); print('ydim',len(e)); opt(e,Fs); print('time',time.time()-t0)
                                                        ^^^^^^^^^
  File "/WORK/PC-9011773/w/sdpopt.py", line 161, in opt
    s=max(-np.linalg.eigvalsh(a)[0] for a in A0)+1
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: max() iterable argument is empty

==> w/o4.log <==
D 88 N 143 cond 582.6652030984437
ideal gens 144 fit 6.412500738739446e-13
ideal rank 68 gap 0.09630386238434899 3.0187787258138305e-12 quot dim 20
obj fit 7.058381656932511e-13 sample min 0.017726181841249758 sum all 1.0
ydim 20
phase1 s -5.9022996595191725e-05
OPT 2j 9 t 2 k 4 obj 3 value 0.006415533212364481 gap 7.839866231326572e-10
time 0.7386088371276855
````

### TOOL CALL Bash  2026-12-28T11:19:06

````
command:
python3 - <<'E'
s=open('w/sdpopt.py').read()
s=s.replace("""    TL=blocks(E[1],T[1],onlyL=[2*l for l in range(1,t+1)])""","""    TL=blocks(E[1],T[1],onlyL=[2*l for l in range(1,t+1)]) if t else {}""")
a=s.index("    Q=blocks(E[k-1]"); b=s.index("    e=P@([email redacted](N))")
blk=s[a:b]; s=s[:a]+"    if t:\n"+"".join("    "+l+"\n" for l in blk.rstrip().split("\n"))+"    else: P=np.eye(D)\n"+s[b:]
open('w/sdpopt.py','w').write(s)
E
export OMP_NUM_THREADS=3
for k in 4 5; do timeout 100 python3 -I w/sdpopt.py 9 0 $k 123 > w/o0$k.log 2>&1 & done
timeout 100 python3 -I w/sdpopt.py 9 2 5 3 > w/o5.log 2>&1 &
wait; tail -n 5 w/o04.log w/o05.log w/o5.log | cut -c1-200; cat w/minobj.log

description:
Run higher-level bounding SDPs in parallel
````

### TOOL RESULT  2026-12-28T11:20:02

````
[1]   Done                    timeout 100 python3 -I w/sdpopt.py 9 0 $k 123 > w/o0$k.log 2>&1
[2]-  Done                    timeout 100 python3 -I w/sdpopt.py 9 0 $k 123 > w/o0$k.log 2>&1
[3]+  Done                    timeout 100 python3 -I w/sdpopt.py 9 2 5 3 > w/o5.log 2>&1
==> w/o04.log <==
obj fit 7.303602167496592e-13 sample min 0.04489274430250302 sum all 1.0
ydim 88
phase1 s -0.00019922397541997645
OPT 2j 9 t 0 k 4 obj 123 value 0.0038982416778631096 gap 4.3349848573217517e-10
time 1.2707858085632324

==> w/o05.log <==
obj fit 6.779771188902828e-11 sample min 0.042567766131463694 sum all 1.0
ydim 358
phase1 s -3.858922051591115e-05
OPT 2j 9 t 0 k 5 obj 123 value 0.0038982418543265507 gap 5.377225897486343e-10
time 55.996546268463135

==> w/o5.log <==
obj fit 3.791197911162669e-11 sample min 0.004550029173949638 sum all 1.0
ydim 48
phase1 s -6.613567324566797e-05
OPT 2j 9 t 2 k 5 obj 3 value 0.00641553343439704 gap 8.77373265005812e-10
time 6.021153688430786
sum 1.0
min T1+T2+T3 [np.float64(0.003898241512957908), np.float64(0.0038982415129579125), np.float64(0.0038982415129579133)]
min T3, penalty 100.0 [np.float64(0.006394262615193866), np.float64(0.006394262615197218), np.float64(0.006394262615219799)]
min T3, penalty 10000.0 [np.float64(0.006475781128736981), np.float64(0.006543118741658503), np.float64(0.006544137897278355)]
Psi+ [np.float64(0.1), np.float64(0.0), np.float64(0.0), np.float64(0.14069661433211975)]
````

### TOOL CALL Bash  2026-12-28T11:20:24

````
command:
cat >> notes.md <<'E'
- 11:50 FINDING: w/sdpopt.py (min objective over hierarchy). k=4: min sum|T1..3|^2 = 0.00389824168 = direct minimum (proposal 3.8982e-3), tight. T1=T2=0: min |T3|^2=0.00641553 at k=4 and k=5; compare with A3=2347/2352. PLAN: exact rational dual certificate for A3<=2347/2352 on order-2 states (facial reduction at the state Eq.(65) of 1909.08355).
E
python3 -I /TOOLS/read_paper.py 1909.08355 --lines 1096-1116 | cut -c1-900
cat > w/c3.py <<'E'
import numpy as np, sys
from math import comb
from scipy.optimize import least_squares, minimize
src=open(sys.argv[1]+'/sdp.py').read(); a2=sys.argv[1]; sys.argv=['x','9','0','1','3']; exec(src[:src.index('t0=time.time(); e,Fs')])
C={L:cgmat(9,9,2*L) for L in range(10)}
def T(psi,L):
    th=np.array([(-1)**i*psi[9-i].conj() for i in range(10)]); X=C[L]*np.outer(psi,th)
    return np.array([np.trace(X[:,::-1],offset=o) for o in range(-L,L+1)])
def tr3(psi):
    x=psi/np.sqrt([comb(9,k) for k in range(10)]); R=np.array([[sum(comb(6,l)*x[a+l]*x[b+l].conj() for l in range(7)) for b in range(4)] for a in range(4)])
    w=np.sqrt([1,3,3,1]); R=R*np.outer(w,w); return np.trace(R@R).real, np.trace(R).real
r=np.random.default_rng(0); A=[];B=[]
for _ in range(8):
    p=r.normal(size=10)+1j*r.normal(size=10); p/=np.linalg.norm(p); A.append([(abs(T(p,L))**2).sum() for L in range(4)]); B.append(tr3(p)[0])
c=np.linalg.lstsq(np.array(A),np.array(B),rcond=None); print('Tr rho3^2 = sum c_L|T_L|^2, c=',c[0],c[1])
c3=c[0][3]; print('T3 value for 2347/2352:',5/2352*3/4/c3)
def nrm(x): p=x[:10]+1j*x[10:]; return p/np.linalg.norm(p)
from scipy.optimize import minimize
best=[]
def con(x): p=nrm(x); v=np.concatenate([T(p,1)[1:],T(p,2)[2:]]); return np.concatenate([v.real,v.imag,[x@x-1]])
for s in range(12):
    q=minimize(lambda x:(abs(T(nrm(x),3))**2).sum(),r.normal(size=20),constraints={'type':'eq','fun':con},method='SLSQP',options=dict(maxiter=500,ftol=1e-15))
    best.append((q.fun,abs(con(q.x)).max(),list(np.round(sorted([(abs(T(nrm(q.x),L))**2).sum() for L in range(4,10)]),6))))
for b in sorted(best,key=lambda b:b[0]): print(b)
E
timeout 100 python3 w/c3.py $PWD

description:
Read the paper's best state and compare the optimum with it
````

### TOOL RESULT  2026-12-28T11:20:29

````
1096: with $\mathcal{A}_{1}=\mathcal{A}_{2}=\mathcal{A}_{3}=1$ and $\mathcal{A}_{4}=281/288$.
 1097: 
 1098: #### 4.4.3 $j=9/2$
 1099: 
 1100: For $j=9/2$, there is no anticoherent state to order $t\geqslant 3$.
 1101: The anticoherent states of order $t=2$ with the largest $\mathcal{A}_{3}$
 1102: are found to be of the form
 1103: 
 1104: $|\psi\rangle=\tfrac{\sqrt{13}}{8}\,|\tfrac{9}{2},-\tfrac{9}{2}\rangle+e^{i\chi}\sqrt{\tfrac{15}{32}}\,|\tfrac{9}{2},-\tfrac{1}{2}\rangle-\tfrac{\sqrt{21}}{8}\,|\tfrac{9}{2},\tfrac{7}{2}\rangle,$
 1105: 
 1106: (65)
 1107: 
 1108: with $\chi\in[0,\pi/2]$. Their measures of anticoherence are $\mathcal{A}_{1}=\mathcal{A}_{2}=1$,
 1109: $\mathcal{A}_{3}=2347/2352$ and $\mathcal{A}_{4}=5\left(355609+175\sqrt{273}\cos(2\chi)\right)/1806336$.
 1110: Among these states, the one with $\chi=0$ has the largest value of
 1111: $\mathcal{A}_{4}$ and numerical results suggest that this is the
 1112: optimal state for small angles of rotation.
 1113: 
 1114: #### 4.4.4 $j=5$
 1115: 
 1116: For $j=5$, there is no anticoherent state to order $t\geqslant 4$.
Tr rho3^2 = sum c_L|T_L|^2, c= [2.5        1.83333333 0.91666667 0.24319728] [3.18934695e-32]
T3 value for 2347/2352: 0.006555944055943976
(np.float64(0.006557265321709924), np.float64(2.220446049250313e-16), [np.float64(0.070713), np.float64(0.087373), np.float64(0.135963), np.float64(0.188372), np.float64(0.193324), np.float64(0.217698)])
(np.float64(0.006558254058620998), np.float64(4.440892098500626e-16), [np.float64(0.046118), np.float64(0.047527), np.float64(0.120893), np.float64(0.17862), np.float64(0.23158), np.float64(0.268705)])
(np.float64(0.006572995099527018), np.float64(4.440892098500626e-16), [np.float64(0.052677), np.float64(0.055305), np.float64(0.12424), np.float64(0.18078), np.float64(0.223083), np.float64(0.257342)])
(np.float64(0.0065861464035777695), np.float64(2.220446049250313e-16), [np.float64(0.006066), np.float64(0.024994), np.float64(0.106246), np.float64(0.169132), np.float64(0.26876), np.float64(0.318216)])
(np.float64(0.00659205807418603), np.float64(4.440892098500626e-16), [np.float64(0.098005), np.float64(0.135992), np.float64(0.148292), np.float64(0.153703), np.float64(0.157579), np.float64(0.199837)])
(np.float64(0.0065978954222876696), np.float64(4.440892098500626e-16), [np.float64(0.055469), np.float64(0.060313), np.float64(0.126055), np.float64(0.181945), np.float64(0.218475), np.float64(0.251144)])
(np.float64(0.006628457367634824), np.float64(4.440892098500626e-16), [np.float64(0.108264), np.float64(0.131365), np.float64(0.134929), np.float64(0.154305), np.float64(0.160371), np.float64(0.204138)])
(np.float64(0.006635062940064927), np.float64(2.220446049250313e-16), [np.float64(0.031755), np.float64(0.039387), np.float64(0.115601), np.float64(0.175166), np.float64(0.245012), np.float64(0.286444)])
(np.float64(0.006847719103318993), np.float64(2.220446049250313e-16), [np.float64(0.06257), np.float64(0.073345), np.float64(0.130671), np.float64(0.184834), np.float64(0.206759), np.float64(0.234973)])
(np.float64(0.006889893465284217), np.float64(6.775997540842127e-10), [np.float64(0.067386), np.float64(0.081982), np.float64(0.133801), np.float64(0.186843), np.float64(0.198813), np.float64(0.224285)])
(np.float64(0.006968640256277576), np.float64(2.220446049250313e-16), [np.float64(0.099374), np.float64(0.10526), np.float64(0.124085), np.float64(0.170655), np.float64(0.182997), np.float64(0.21066)])
(np.float64(0.010252161638956397), np.float64(4.440892098500626e-16), [np.float64(0.095143), np.float64(0.136712), np.float64(0.151843), np.float64(0.153014), np.float64(0.155823), np.float64(0.197212)])
````

### TOOL CALL Bash  2026-12-28T11:20:42

````
command:
cat > w/polish.py <<'E'
import numpy as np, sys
from math import comb
from multiprocessing import Pool
from scipy.optimize import least_squares
src=open(sys.argv[1]+'/sdp.py').read(); sys.argv=['x','9','0','1','3']; exec(src[:src.index('t0=time.time(); e,Fs')])
C={L:cgmat(9,9,2*L) for L in range(10)}
def T(psi,L):
    th=np.array([(-1)**i*psi[9-i].conj() for i in range(10)]); X=C[L]*np.outer(psi,th)
    return np.array([np.trace(X[:,::-1],offset=o) for o in range(-L,L+1)])
def res(x,w,lam):
    n=np.linalg.norm(x); p=(x[:10]+1j*x[10:])/n
    v=np.concatenate([w*(T(p,1)+lam[0]),w*(T(p,2)+lam[1]),T(p,3)]); return np.concatenate([v.real,v.imag,[n-1]])
def run(seed):
    r=np.random.default_rng(seed); x=r.normal(size=20); lam=[np.zeros(3,complex),np.zeros(5,complex)]
    for it in range(60):   # augmented Lagrangian
        q=least_squares(res,x,args=(10.,lam),xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=200); x=q.x/np.linalg.norm(q.x); p=x[:10]+1j*x[10:]
        lam=[lam[0]+T(p,1),lam[1]+T(p,2)]
        c=max(abs(T(p,1)).max(),abs(T(p,2)).max())
        if c<1e-13: break
    s=[(abs(T(p,L))**2).sum() for L in range(10)]
    return s[3],c,it,s,p
with Pool(12) as pool: R=pool.map(run,range(48),chunksize=1)
R.sort(key=lambda r:r[0])
for r in R[:6]+R[20:22]+R[-3:]: print('%.13f %.1e %d'%r[:3],np.round(r[3][4:],9))
np.save('w/best.npy',np.array([r[4] for r in R])); print('A3',1-4/3*0.24319728*R[0][0], 2347/2352)
E
OMP_NUM_THREADS=1 timeout 100 python3 w/polish.py $PWD

description:
Polish the constrained minimiser with many starts
````

### TOOL RESULT  2026-12-28T11:20:47

````
0.0064155327798 2.9e-12 59 [0.02237762 0.32434737 0.10454545 0.0011396  0.27307692 0.1680975 ]
0.0064155327798 7.9e-12 59 [0.02237762 0.32434737 0.10454545 0.0011396  0.27307692 0.1680975 ]
0.0064155327799 3.3e-12 59 [0.02237762 0.32434737 0.10454545 0.0011396  0.27307692 0.1680975 ]
0.0064155327799 4.9e-12 59 [0.02237762 0.32434737 0.10454545 0.0011396  0.27307692 0.1680975 ]
0.0064155327799 2.7e-12 59 [0.02237762 0.32434737 0.10454545 0.0011396  0.27307692 0.1680975 ]
0.0064155327799 1.4e-12 59 [0.02237762 0.32434737 0.10454545 0.0011396  0.27307692 0.1680975 ]
0.0065559440558 1.0e-11 59 [0.1120662  0.12672359 0.16284303 0.16095552 0.12509077 0.20576495]
0.0065559440559 2.0e-12 59 [0.11016967 0.13089596 0.16161028 0.15758081 0.12822005 0.20496729]
0.0065559440561 3.9e-12 59 [0.03135681 0.30428424 0.11038193 0.01734029 0.25826126 0.17181953]
0.0065559440561 6.6e-12 59 [0.06642228 0.22714022 0.13317448 0.07973619 0.20040324 0.18656765]
0.0065559440599 7.5e-11 59 [0.04150553 0.28195707 0.11697859 0.03539903 0.24151588 0.17608796]
A3 0.9979196798376047 0.997874149659864
````

### TOOL CALL Bash  2026-12-28T11:21:03

````
command:
cat >> notes.md <<'E'
- 12:00 FINDING 2: Eq.(65) of 1909.08355 (A3=2347/2352=0.9978741) is NOT optimal. w/polish.py: order-2 states with |T3|^2=0.00641553278, A3=0.99791968, equal to SDP k=4 bound. w/best.npy row 0. Next: closed form, exact dual certificate.
E
cat > w/ident.py <<'E'
import numpy as np, sys
from fractions import Fraction
from scipy.optimize import minimize
from scipy.linalg import expm
j=4.5;m=j-np.arange(10);Jz=np.diag(m).astype(complex);Jp=np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)),1).astype(complex);Jx=(Jp+Jp.T)/2;Jy=(Jp-Jp.T)/2j
P=np.load(sys.argv[1]); 
for x in [0.0064155327798*24319728/1e8*4/3,0.0064155327798,.02237762,.32434737,.10454545,.0011396,.27307692,.1680975]: print(x,Fraction(x).limit_denominator(60000), end=' | ')
print()
def U(n,t): n=n/np.linalg.norm(n); return expm(-1j*t*(n[0]*Jx+n[1]*Jy+n[2]*Jz))
r=np.random.default_rng(1)
p=P[0]
for t in (np.pi,2*np.pi/3,np.pi/2,2*np.pi/5):
    b=[minimize(lambda n:-abs(p.conj()@U(n,t)@p),r.normal(size=3),tol=1e-13) for _ in range(25)]; b.sort(key=lambda q:q.fun)
    ax=[]
    for q in b:
        n=q.x/np.linalg.norm(q.x)
        if q.fun<-1+1e-7 and not any(abs(abs(n@a)-1)<1e-4 for a in ax): ax.append(n)
    print('angle',t,'best',-b[0].fun,'axes',np.round(ax,4).tolist())
    if ax and t==np.pi: A=ax
def toz(n):
    n=n/np.linalg.norm(n); th=np.arccos(n[2]); ph=np.arctan2(n[1],n[0]); return U(np.array([0,1.,0]),-th)@U(np.array([0,0,1.]),-ph)
if 'A' in dir():
    for n in A:
        q=toz(n)@p; print(np.round(abs(q)**2,8)); print('phase/pi',np.round(np.angle(q)/np.pi,5))
# antiunitary symmetry: |<p|R(n,t) Theta p>|
Th=np.array([(-1)**i*p[9-i].conj() for i in range(10)])
b=[minimize(lambda v:-abs(p.conj()@expm(-1j*(v[0]*Jx+v[1]*Jy+v[2]*Jz))@Th),r.normal(size=3)*2,tol=1e-12) for _ in range(30)]; b.sort(key=lambda q:q.fun)
print('antiunitary',[(round(-q.fun,7),round(np.linalg.norm(q.x)/np.pi,5)) for q in b[:6]])
# Majorana points
from math import comb
rt=np.roots([(-1)**k*np.sqrt(comb(9,k))*p[k] for k in range(10)]); X=np.array([[2*z.real,2*z.imag,1-abs(z)**2] for z in rt])/(1+abs(rt)**2)[:,None]
print(np.round(np.sort((X@X.T)[np.triu_indices(9,1)]),4)); print('inertia',np.linalg.eigvalsh(X.T@X))
E
OMP_NUM_THREADS=2 timeout 100 python3 w/ident.py w/best.npy

description:
Identify symmetry and exact values of the new optimal state
````

### TOOL RESULT  2026-12-28T11:21:04

````
0.0020803201623975985 105/50473 | 0.0064155327798 265/41306 | 0.02237762 16/715 | 0.32434737 4945/15246 | 0.10454545 23/220 | 0.0011396 2/1755 | 0.27307692 71/260 | 0.1680975 9379/55795 | 
angle 3.141592653589793 best 1.0 axes [[-0.4066, 0.7669, 0.4965], [0.7475, 0.1615, -0.6443], [0.3409, 0.9284, -0.1478]]
angle 2.0943951023931953 best 0.9999999999999997 axes [[-0.6632, 0.126, -0.7378]]
angle 1.5707963267948966 best 0.8942284004125901 axes []
angle 1.2566370614359172 best 0.664084403403007 axes []
[0.18629822 0.         0.046875   0.         0.42908564 0.
 0.0060108  0.         0.33173032 0.        ]
phase/pi [-0.26159 -0.62016 -0.9083   0.93833 -0.55502  0.59952  0.79827  0.16171
  0.15155 -0.8826 ]
[0.18629823 0.         0.046875   0.         0.42908565 0.
 0.0060108  0.         0.33173032 0.        ]
phase/pi [-0.84822  0.24135  0.32135  0.74073  0.49091 -0.71871 -0.33952 -0.75772
  0.83004 -0.58838]
[0.         0.33173032 0.         0.0060108  0.         0.42908565
 0.         0.046875   0.         0.18629823]
phase/pi [-0.24384  0.22136 -0.40541 -0.31467 -0.90939 -0.85071  0.02002 -0.38674
  0.96226 -0.92277]
antiunitary [(np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0)), (np.float64(1.0), np.float64(1.0)), (np.float64(0.8942284), np.float64(1.0))]
[-0.7485 -0.7485 -0.7485 -0.7485 -0.7485 -0.7485 -0.7093 -0.7093 -0.7093
 -0.7093 -0.7093 -0.7093 -0.5    -0.5    -0.5     0.0061  0.0061  0.0061
  0.2454  0.2454  0.2454  0.2454  0.2454  0.2454  0.3546  0.3546  0.3546
  0.3546  0.3546  0.3546  0.3546  0.3546  0.3546  0.3546  0.3546  0.3546]
inertia [2.98160317 3.00919841 3.00919841]
````

### TOOL CALL Bash  2026-12-28T11:21:35

````
command:
cat >> notes.md <<'E'
- 12:10 The optimal state is Psi_- (levels 9/2,3/2,-3/2,-9/2, D3 symmetric), |T3|^2 = 2((10 sqrt429-3 sqrt2002)/1287)^2 in Q(sqrt42), Tr rho3^2 = 1/4+ (143/588)|T3|^2 when T1=T2=0. GOAL: exact dual certificate over Q(sqrt42), k=4, few blocks.
E
python3 - <<'E'
s=open('w/sdpopt.py').read()
i=s.index("t0=time.time(); e,Fs=build()")
s=s[:i]+'''
from multiprocessing import Pool
import io,contextlib
e,Fs=build(); print('ydim',len(e)); np.savez('w/quot.npz',e=e,c=cobj)
def one(ii):
    f=io.StringIO()
    with contextlib.redirect_stdout(f):
        try: opt(e,[Fs[i] for i in ii])
        except Exception as ex: print('ERR',repr(ex)[:80])
    return [(Fs[i][0],Fs[i][1].shape[1]) for i in ii] if len(ii)<4 else len(ii), f.getvalue().strip().split('\\n')[-1][-70:]
n=len(Fs); jobs=[[i for i in range(n) if Fs[i][0][1]==b] for b in (0,1,2)]+[[i for i in range(n) if Fs[i][0][1]!=b] for b in (0,1,2)]+[[i] for i in range(n)]
with Pool(12) as pool:
    for r in pool.imap(one,jobs): print(r)
'''
open('w/blk.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 100 python3 w/blk.py 9 2 4 3 > w/blk.log 2>&1; cut -c1-150 w/blk.log

description:
Test which single blocks already give the sharp bound
````

### TOOL RESULT  2026-12-28T11:21:36

````
D 88 N 143 cond 582.6652030984446
ideal gens 144 fit 6.412743600026083e-13
ideal rank 68 gap 0.09630386238434906 3.0186829084539857e-12 quot dim 20
obj fit 7.05768776754212e-13 sample min 0.017726181841249758 sum all 1.0
ydim 20
(17, 'j 9 t 2 k 4 obj 3 value -0.02659291345370854 gap 7.746191359077264e-10')
(19, 'j 9 t 2 k 4 obj 3 value 0.006387891519733249 gap 7.205759403792804e-10')
(19, 'j 9 t 2 k 4 obj 3 value 0.006415533378177497 gap 9.295429630892718e-10')
(38, 'j 9 t 2 k 4 obj 3 value 0.006415533180650829 gap 6.600475613874209e-10')
(36, '2j 9 t 2 k 4 obj 3 value 0.006415533050987542 gap 4.95756246980945e-10')
(36, 'j 9 t 2 k 4 obj 3 value 0.006412896052863014 gap 4.121694378969485e-10')
([((4, 0, 0, 2), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value 41182977233777.77 gap 2.0')
([((4, 0, 4, 3), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value -4.207579150374624e+40 gap 3.0')
([((4, 0, 6, 2), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value 17731088649538.215 gap 2.0')
([((4, 0, 8, 4), 4)], 'OPT 2j 9 t 2 k 4 obj 3 value -6166325417277.722 gap 4.0')
([((4, 0, 10, 2), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value 9372832031055.865 gap 2.0')
([((4, 0, 12, 5), 5)], 'OPT 2j 9 t 2 k 4 obj 3 value 2387191482109.101 gap 5.0')
([((4, 0, 14, 3), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value -4415234601725.794 gap 3.0')
([((4, 0, 16, 4), 4)], 'OPT 2j 9 t 2 k 4 obj 3 value -6404151146046.954 gap 4.0')
([((4, 0, 18, 3), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value -10534911341690.98 gap 3.0')
([((4, 0, 20, 4), 4)], 'OPT 2j 9 t 2 k 4 obj 3 value -10862743357994.027 gap 4.0')
([((4, 0, 22, 2), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value 17799463072907.883 gap 2.0')
([((4, 0, 24, 3), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value 12400655795148.625 gap 3.0')
([((4, 0, 26, 1), 1)], 'OPT 2j 9 t 2 k 4 obj 3 value 204184103937593.3 gap 1.0')
([((4, 0, 28, 2), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value -47328103315565.93 gap 2.0')
([((4, 0, 30, 1), 1)], "ERR LinAlgError('Singular matrix')")
([((4, 0, 32, 1), 1)], "ERR LinAlgError('Singular matrix')")
([((4, 0, 36, 1), 1)], 'OPT 2j 9 t 2 k 4 obj 3 value 72167001019843.08 gap 1.0')
([((3, 1, 0, 2), 1)], 'OPT 2j 9 t 2 k 4 obj 3 value -1.8114781254790204e+68 gap 1.0')
([((3, 1, 2, 5), 2)], "ERR LinAlgError('Matrix is not positive definite')")
([((3, 1, 4, 7), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value 109910473390.59673 gap 3.0')
([((3, 1, 6, 10), 6)], 'OPT 2j 9 t 2 k 4 obj 3 value -14772866228.178236 gap 6.0')
([((3, 1, 8, 11), 7)], 'OPT 2j 9 t 2 k 4 obj 3 value -2391.6089896724993 gap 7.0')
([((3, 1, 10, 12), 8)], 'OPT 2j 9 t 2 k 4 obj 3 value -43868.80324594729 gap 8.0')
([((3, 1, 12, 13), 9)], ' 9 t 2 k 4 obj 3 value -0.01319956682560497 gap 4.0532396646334525e-10')
([((3, 1, 14, 13), 9)], 'OPT 2j 9 t 2 k 4 obj 3 value -3730.677065325659 gap 9.0')
([((3, 1, 16, 12), 8)], 'OPT 2j 9 t 2 k 4 obj 3 value -10663.172122925878 gap 8.0')
([((3, 1, 18, 12), 9)], 'OPT 2j 9 t 2 k 4 obj 3 value 556.3791398804362 gap 9.0')
([((3, 1, 20, 10), 8)], 'j 9 t 2 k 4 obj 3 value -0.04445263624284815 gap 9.007199254741005e-10')
([((3, 1, 22, 8), 7)], 'OPT 2j 9 t 2 k 4 obj 3 value -24479.540855334053 gap 7.0')
([((3, 1, 24, 7), 7)], 'OPT 2j 9 t 2 k 4 obj 3 value -7937356.091290459 gap 7.0')
([((3, 1, 26, 5), 5)], 'OPT 2j 9 t 2 k 4 obj 3 value -572233694298.6998 gap 5.0')
([((3, 1, 28, 4), 4)], 'OPT 2j 9 t 2 k 4 obj 3 value -9410179927909.59 gap 4.0')
([((3, 1, 30, 3), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value 1371138826916.1536 gap 3.0')
([((3, 1, 32, 2), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value 12320416008386.012 gap 2.0')
([((3, 1, 34, 1), 1)], 'OPT 2j 9 t 2 k 4 obj 3 value 49806643195205.39 gap 1.0')
([((3, 1, 36, 1), 1)], "ERR LinAlgError('Singular matrix')")
([((2, 2, 0, 5), 3)], 'OPT 2j 9 t 2 k 4 obj 3 value 0.06316271289668902 gap 3.0')
([((2, 2, 2, 5), 2)], 'OPT 2j 9 t 2 k 4 obj 3 value 5362236771647.902 gap 2.0')
([((2, 2, 4, 13), 6)], 'OPT 2j 9 t 2 k 4 obj 3 value -82923105274.48152 gap 6.0')
([((2, 2, 6, 12), 6)], 'OPT 2j 9 t 2 k 4 obj 3 value 2417053536306.5586 gap 6.0')
([((2, 2, 8, 18), 10)], 'OPT 2j 9 t 2 k 4 obj 3 valu
[... 1221 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:22:12

````
command:
cat > w/quot.py <<'E'
# exact quotient (mod ideal T1,T2) data for all Gram blocks. output w/quot.pkl
import sys; sys.path.insert(0,sys.argv[1])
import lift,random,pickle,time
from lift import *
from lib2 import SEL,cub
from multiprocessing import Pool
P=(1<<1279)-1; lift.p=P
t=lambda F,G,r:tv(F,G,r,P)
QO={0:18,2:14,4:10,6:6,8:2}; QA=[0,2,4,6,8]
G2=[(L,i,j) for L in (1,2) for i in range(15) for j in range(i,15) if abs(SEL[i][0]-SEL[j][0])<=2*L<=SEL[i][0]+SEL[j][0]]
B22={}  # (J,'S'/'D') -> list of (a,b)
for J in range(0,37,2):
    for a in QA:
        for b in QA:
            if a<=b and abs(QO[a]-QO[b])<=J<=QO[a]+QO[b]:
                r=(QO[a]+QO[b]-J)//2
                if a<b or r%2==0: B22.setdefault((J,'S'),[]).append((a,b))
                if a<b or r%2==1: B22.setdefault((J,'D'),[]).append((a,b))
B31={}
for J in range(0,37,2):
    for i,(o,_) in enumerate(SEL):
        if abs(o-9)<=J<=o+9: B31.setdefault((J,'C'),[]).append(i)
def b22(f,g):
    qf={a:t(f,f,a) for a in QA}; qg={a:t(g,g,a) for a in QA}; out={}
    for (J,s),L in B22.items():
        H=[]
        for a,b in L:
            r=(QO[a]+QO[b]-J)//2; x=t(qf[a],qg[b],r); y=t(qf[b],qg[a],r); sg=(-1)**r*(1 if s=='S' else -1)
            H.append([(u+sg*v)%P for u,v in zip(x,y)])
        out[J,s]=[(1 if s=='S' else -1)*t(H[i],H[j],J)[0]%P for i in range(len(H)) for j in range(i,len(H))]
    return out
def b31(f,g,A,B):
    out={}; mf=[-x%P for x in f]
    for (J,s),L in B31.items():
        X=[t(A[i],g,(SEL[i][0]+9-J)//2) for i in L]; Y=[t(B[i],mf,(SEL[i][0]+9-J)//2) for i in L]
        out[J,s]=[(t(X[i],Y[j],J)[0]+t(X[j],Y[i],J)[0])%P for i in range(len(L)) for j in range(i,len(L))]
    return out
def ideal(f,g,A,B):
    T={L:t(f,g,9-L) for L in (1,2)};S={L:t(g,f,9-L) for L in (1,2)}; r=[]
    for L,i,j in G2:
        c=(SEL[i][0]+SEL[j][0]-2*L)//2
        r.append((t(T[L],t(A[i],B[j],c),2*L)[0]+t(S[L],t(B[i],A[j],c),2*L)[0])%P)
    return r
def row(seed):
    R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    A,B=cub(f),cub(g); N=t(f,g,9)[0]; T3=t(f,g,6)
    return ideal(f,g,A,B),[pow(N,4,P),-t(T3,T3,6)[0]*N*N%P],b22(f,g),b31(f,g,A,B)
if __name__=='__main__':
    t0=time.time()
    with Pool(12) as pool: R=pool.map(row,range(96),chunksize=4)
    print('rows',time.time()-t0,flush=True)
    keys=[('T',0),('T',1)]+[(k,q) for k in R[0][2] for q in range(len(R[0][2][k]))]+[(k,q) for k in R[0][3] for q in range(len(R[0][3][k]))]
    ng=len(G2); M=[r[0]+r[1]+[v for k in r[2] for v in r[2][k]]+[v for k in r[3] for v in r[3][k]] for r in R]
    print('cols',len(M[0]),flush=True); RR,pv=rref(M,ng+2+sum(len(v) for v in R[0][2].values()))
    q=[c for c in pv if c>=ng]; print('ideal rank',sum(c<ng for c in pv),'quotient',len(q),[keys[c-ng] for c in q],time.time()-t0,flush=True)
    rowsq=[r for r,c in zip(RR,pv) if c>=ng]
    assert all(not any(r[ng+2+sum(len(v) for v in R[0][2].values()):]) for r in [])  
    co={keys[c-ng]:[rat(r[c]) for r in rowsq] for c in range(ng,len(M[0]))}
    mx=max(max(len(str(x.numerator)),len(str(x.denominator))) for v in co.values() for x in v); print('digits',mx,time.time()-t0)
    pickle.dump(dict(keys=keys,basis=[keys[c-ng] for c in q],co=co,B22=B22,B31=B31),open(sys.argv[1]+'/quot.pkl','wb'))
E
time timeout 110 python3 -I w/quot.py w

description:
Compute exact rational Gram matrices modulo the order-2 ideal
````

### TOOL RESULT  2026-12-28T11:23:10

````
rows 2.7629783153533936
cols 1657
ideal rank 68 quotient 20 [('T', 0), ('T', 1), ((0, 'S'), 0), ((0, 'S'), 1), ((0, 'S'), 2), ((0, 'S'), 5), ((2, 'D'), 0), ((2, 'D'), 1), ((2, 'D'), 5), ((4, 'S'), 0), ((4, 'S'), 1), ((4, 'S'), 2), ((4, 'S'), 3), ((4, 'S'), 9), ((4, 'S'), 10), ((4, 'S'), 11), ((4, 'S'), 17), ((4, 'D'), 0), ((4, 'D'), 1), ((6, 'D'), 0)] 56.79530072212219
digits 32 58.11622667312622

real	0m58.199s
user	1m27.410s
sys	0m0.208s
````

### TOOL CALL Bash  2026-12-28T11:23:23

````
command:
cat > w/sel.py <<'E'
import sys,pickle,numpy as np,time
from math import sqrt
from multiprocessing import Pool
from fractions import Fraction
D=pickle.load(open(sys.argv[1]+'/quot.pkl','rb')); co=D['co']; B22=D['B22'];B31=D['B31']
def mats(k,L):
    m=len(L); C=[[[0]*m for _ in range(m)] for _ in range(20)]; q=0
    for i in range(m):
        for j in range(i,m):
            v=co[k,q]; q+=1
            for l in range(20): C[l][i][j]=C[l][j][i]=v[l]
    return C
def indep(C,m):  # rational: independent covariants modulo ideal (columns of stacked C)
    rows=[r[:] for c in C for r in c]; piv=[]; r=0
    for c in range(m):
        q=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if q is None: continue
        rows[r],rows[q]=rows[q],rows[r]; iv=1/rows[r][c]; rows[r]=[v*iv for v in rows[r]]
        for i in range(r+1,len(rows)):
            if rows[i][c]: f=rows[i][c]; rows[i]=[a-f*b for a,b in zip(rows[i],rows[r])]
        piv.append(c); r+=1
    return piv
blocks=[]
for k,L in list(B22.items()):
    C=mats(k,L); p=indep(C,len(L))
    if p: blocks.append((k,[L[i] for i in p],[[[c[i][j] for j in p] for i in p] for c in C]))
if __name__=='__main__':
    print([(b[0],len(b[1])) for b in blocks],len(blocks)); pickle.dump(blocks,open(sys.argv[1]+'/blocks.pkl','wb'))
E
cat > w/ipm.py <<'E'
import numpy as np
from math import sqrt
def scale(y0,Cs):  # Cs list of arrays (n,m,m); returns scaled by diag at y0
    out=[];d=[]
    for C in Cs:
        s=1/np.sqrt(abs(np.tensordot(y0,C,1).diagonal())); out.append(C*s[None,:,None]*s[None,None,:]); d.append(s)
    return out,d
def ipm(y0,Cs,eq,c,mu=1.,end=1e-9,maxit=500):
    """min c.y st eq.y=eq.y0, C(y)>0, y0 strictly feasible"""
    Z=np.linalg.svd(eq[None])[2][1:]; y=y0.copy(); tot=sum(C.shape[1] for C in Cs); A=[np.tensordot(Z,C,1) for C in Cs]; cz=Z@c
    for it in range(maxit):
        g=cz/mu; H=np.zeros((len(Z),)*2)
        for C,a in zip(Cs,A):
            L=np.linalg.inv(np.linalg.cholesky(np.tensordot(y,C,1))); W=L@a@L.T; g=g-np.trace(W,axis1=1,axis2=2); W=W.reshape(len(Z),-1); H+=W@W.T
        dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
        for tr in (1.,.7,.4,.2,.1,.03,.01,.003):
            try:
                for C in Cs: np.linalg.cholesky(np.tensordot(y+1.1*tr*(dx@Z),C,1))
                st=tr;break
            except np.linalg.LinAlgError: pass
        y=y+st*(dx@Z)
        if abs(y).max()>1e6*abs(y0).max(): return None,y,0
        if dec<.5:
            if mu*tot<end: break
            mu*=.4
    X=[mu*np.linalg.inv(np.tensordot(y,C,1)) for C in Cs]
    return c@y,y,X
E
python3 -I w/sel.py w; date -u

description:
Reduce blocks exactly and write the interior-point solver
````

### TOOL RESULT  2026-12-28T11:23:23

````
[((0, 'S'), 3), ((2, 'D'), 2), ((4, 'S'), 4), ((4, 'D'), 2), ((6, 'D'), 4), ((6, 'S'), 2), ((8, 'S'), 6), ((8, 'D'), 4), ((10, 'D'), 5), ((10, 'S'), 3), ((12, 'S'), 7), ((12, 'D'), 5), ((14, 'D'), 5), ((14, 'S'), 4), ((16, 'S'), 7), ((16, 'D'), 5), ((18, 'D'), 6), ((18, 'S'), 4), ((20, 'S'), 7), ((20, 'D'), 5), ((22, 'D'), 5), ((22, 'S'), 4), ((24, 'S'), 6), ((24, 'D'), 4), ((26, 'D'), 4), ((26, 'S'), 2), ((28, 'S'), 4), ((28, 'D'), 2), ((30, 'D'), 2), ((30, 'S'), 1), ((32, 'S'), 2), ((32, 'D'), 1), ((34, 'D'), 1), ((36, 'S'), 1)] 34
Mon Dec 28 11:23:23 UTC 2026
````

### TOOL CALL Bash  2026-12-28T11:23:48

````
command:
sed -i 's/^- 1[12]:[0-9]* /- (before 11:24) /' notes.md
cat > w/star.py <<'E'
# exact values y* of the 20 basis invariants at Psi_-, over Q(sqrt42); plus float evaluation at order-2 states
import sys; sys.path.insert(0,sys.argv[1])
import pickle,numpy as np
from math import comb
from fractions import Fraction as Fr
from scipy.optimize import least_squares
class Q:
    __slots__='a','b'
    def __init__(s,a,b=0): s.a=Fr(a);s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,Q) else Q(o); return Q(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return Q(-s.a,-s.b)
    def __sub__(s,o): return s+(-o if isinstance(o,Q) else Q(-o))
    def __mul__(s,o):
        if not isinstance(o,Q): return Q(s.a*o,s.b*o)
        return Q(s.a*o.a+42*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def inv(s): d=s.a**2-42*s.b**2; return Q(s.a/d,-s.b/d)
    def __bool__(s): return bool(s.a or s.b)
    def __float__(s): return float(s.a)+float(s.b)*42**.5
    def __repr__(s): return f'({s.a}+{s.b}r)'
def tv(F,G,r):
    m,k=len(F)-1,len(G)-1; M=m-r;K=k-r; out=[0*F[0]]*(M+K+1)
    for s in range(r+1):
        c=(-1)**s*comb(r,s)
        for i in range(M+1):
            if F[i+s]==0: continue
            ai=F[i+s]*(c*comb(M,i))
            for q in range(K+1): out[i+q]=out[i+q]+ai*G[q+r-s]*comb(K,q)
    return [v*(Fr(1,comb(M+K,i)) if isinstance(v,Q) else 1/comb(M+K,i)) for i,v in enumerate(out)]
QO={0:18,2:14,4:10,6:6,8:2}
def basisvals(f,g,D):
    N=tv(f,g,9)[0]; T3=tv(f,g,6); N2=N*N; v=[N2*N2,-tv(T3,T3,6)[0]*N2]; qf={a:tv(f,f,a) for a in QO}; qg={a:tv(g,g,a) for a in QO}; ca={}
    for (k,q) in D['basis'][2:]:
        J,s=k; L=D['B22'][k]; pr=[(i,j) for i in range(len(L)) for j in range(i,len(L))][q]
        def H(i):
            if (k,i) not in ca:
                a,b=L[i]; r=(QO[a]+QO[b]-J)//2; x=tv(qf[a],qg[b],r); y=tv(qf[b],qg[a],r); sg=(-1)**r*(1 if s=='S' else -1); ca[k,i]=[u+v*sg for u,v in zip(x,y)]
            return ca[k,i]
        v.append(tv(H(pr[0]),H(pr[1]),J)[0]*(1 if s=='S' else -1))
    return v
def star(f,cj=lambda z:z): return [cj(f[9-k])*(-1)**k for k in range(10)]
if __name__=='__main__':
    D=pickle.load(open(sys.argv[1]+'/quot.pkl','rb'))
    f=[Q(0)]*10; f[0]=f[9]=Q(1); f[3]=f[6]=Q(0,Fr(-1,42)); g=star(f)
    T=[tv(f,g,9-L) for L in (1,2,3)]; print('T1,T2 zero',not any(x for t in T[:2] for x in t),'T3',T[2],'N',tv(f,g,9))
    ys=basisvals(f,g,D); n4=ys[0].inv(); ys=[y*n4 for y in ys]; print('y*',ys[:6],[float(y) for y in ys[:4]])
    rng=np.random.default_rng(3); Y=[]
    w=np.sqrt([comb(9,k) for k in range(10)])
    def F(x):
        p=(x[:10]+1j*x[10:]); f=list(p/w); g=star(f,np.conj); v=np.array(tv(f,g,8)+tv(f,g,7)); return np.concatenate([v.real,v.imag,[np.linalg.norm(p)-1]])
    for _ in range(40):
        q=least_squares(F,rng.normal(size=20),xtol=1e-15,ftol=1e-15,gtol=1e-15); 
        if q.cost<1e-24:
            f=list((q.x[:10]+1j*q.x[10:])/w); y=np.array(basisvals(f,star(f,np.conj),D)); Y.append((y/y[0]).real)
    print('order-2 samples',len(Y),'T3 min',min(y[1] for y in Y))
    pickle.dump(([(y.a,y.b) for y in ys],np.array(Y)),open(sys.argv[1]+'/star.pkl','wb'))
E
cat > w/greedy.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pickle,numpy as np,time
from ipm import *
from multiprocessing import Pool
bl=pickle.load(open(sys.argv[1]+'/blocks.pkl','rb')); ys,Y=pickle.load(open(sys.argv[1]+'/star.pkl','rb'))
yst=np.array([float(a)+float(b)*42**.5 for a,b in ys]); y0=Y.mean(0); 
sc=np.maximum(abs(Y).mean(0),1e-300)  # scale basis coordinates
Cs=[np.array([[[float(x) for x in r] for r in c] for c in b[2]])*sc[:,None,None] for b in bl]; y0=y0/sc; yst=yst/sc
Cs,_=scale(y0,Cs); eq=np.eye(20)[0]; c=np.eye(20)[1]*sc[1]
def val(S):
    try: v,y,X=ipm(y0,[Cs[i] for i in S],eq,c,end=1e-8); return v
    except Exception as e: return None
if __name__=='__main__':
    print('target',c@yst,'min eig at y0',min(np.linalg.eigvalsh(np.tensordot(y0,C,1))[0] for C in Cs),'eigs at y*:')
    for b,C in zip(bl,Cs): print(b[0],len(b[1]),'ker',(np.linalg.eigvalsh(np.tensordot(yst,C,1))<1e-9).sum(),end='; ')
    print(); full=val(range(len(Cs))); print('full',full)
    with Pool(12) as pool:
        S=list(range(len(Cs))); one=pool.map(val,[[i] for i in S]); print('singles',[(bl[i][0],round(v,6)) for i,v in enumerate(one) if v is not None and v>-1])
        while True:
            cand=[[s for s in S if s!=i] for i in S]; v=pool.map(val,cand); ok=[(len(bl[i][1]),i) for i,x in zip(S,v) if x is not None and x>full-1e-8]
            if not ok: break
            i=max(ok)[1]; S.remove(i)
        print('minimal',[(bl[i][0],len(bl[i][1])) for i in S],val(S))
E
export OMP_NUM_THREADS=1; timeout 100 python3 -I w/star.py w && timeout 100 python3 -I w/greedy.py w

description:
Evaluate the optimal state exactly and find a minimal block set
````

### TOOL RESULT  2026-12-28T11:23:53

````
T1,T2 zero True T3 [(10/21+-1/21r), (0+0r), (0+0r), (0+0r), (0+0r), (0+0r), (-10/21+1/21r)] N [(-6+0r)]
y* [(1+0r), (71/3969+-10/3969r), (728909033/2815827300+-1771696/217586655r), (58183079/1788878520+921640/760273371r), (2016827/101498670+-254374/111648537r), (95294809/19319888016+185060/402497667r)] [1.0, 0.0015602401148705966, 0.20609208106641444, 0.04038115709866237]
order-2 samples 40 T3 min 0.00518137284202747
target 0.0015602401148705966 min eig at y0 1.0836445596530786e-05 eigs at y*:
(0, 'S') 3 ker 2; (2, 'D') 2 ker 2; (4, 'S') 4 ker 3; (4, 'D') 2 ker 2; (6, 'D') 4 ker 3; (6, 'S') 2 ker 2; (8, 'S') 6 ker 5; (8, 'D') 4 ker 3; (10, 'D') 5 ker 4; (10, 'S') 3 ker 3; (12, 'S') 7 ker 5; (12, 'D') 5 ker 4; (14, 'D') 5 ker 4; (14, 'S') 4 ker 3; (16, 'S') 7 ker 5; (16, 'D') 5 ker 4; (18, 'D') 6 ker 4; (18, 'S') 4 ker 3; (20, 'S') 7 ker 5; (20, 'D') 5 ker 3; (22, 'D') 5 ker 3; (22, 'S') 4 ker 3; (24, 'S') 6 ker 3; (24, 'D') 4 ker 2; (26, 'D') 4 ker 2; (26, 'S') 2 ker 0; (28, 'S') 4 ker 1; (28, 'D') 2 ker 0; (30, 'D') 2 ker 0; (30, 'S') 1 ker 0; (32, 'S') 2 ker 0; (32, 'D') 1 ker 0; (34, 'D') 1 ker 0; (36, 'S') 1 ker 0; 
full 0.001560243863192087
/WORK/PC-9011773/w/ipm.py:15: RuntimeWarning: invalid value encountered in divide
  dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
/WORK/PC-9011773/w/ipm.py:15: RuntimeWarning: invalid value encountered in divide
  dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
/WORK/PC-9011773/w/ipm.py:15: RuntimeWarning: invalid value encountered in divide
  dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
/WORK/PC-9011773/w/ipm.py:15: RuntimeWarning: invalid value encountered in divide
  dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
/WORK/PC-9011773/w/ipm.py:15: RuntimeWarning: divide by zero encountered in divide
  dg=np.sqrt(H.diagonal()); dx=-np.linalg.lstsq(H/dg[:,None]/dg,g/dg,rcond=1e-15)[0]/dg; dec=sqrt(max(0,-g@dx)); st=0
singles [((6, 'S'), np.float64(0.445078)), ((28, 'D'), np.float64(0.668152)), ((32, 'D'), np.float64(0.011461)), ((34, 'D'), np.float64(0.014844))]
minimal [((2, 'D'), 2), ((4, 'S'), 4), ((4, 'D'), 2), ((6, 'D'), 4), ((6, 'S'), 2), ((8, 'S'), 6), ((10, 'D'), 5), ((12, 'D'), 5)] 0.0015602363018286784
````

### TOOL CALL Bash  2026-12-28T11:24:17

````
command:
cat >> notes.md <<'E'
- (11:27) exact: Psi_- : f=u^9+v^9-2 sqrt42 (u^6v^3+u^3v^6), |T3|^2/N^2:=-tv(T3,T3,6)/N^2=(71-10r)/3969, r=sqrt42; A3max=1-4(71-10r)/11907=(11623+40r)/11907.
  w/quot.py exact Gram matrices of (2,2) covariants S/D(J) mod ideal(T1,T2) (quotient dim 20) -> w/blocks.pkl; w/star.py y* exact; next w/dual.py facial dual.
E
cat > w/dual.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pickle,numpy as np,time
from ipm import *
from multiprocessing import Pool
from scipy.linalg import null_space
bl=pickle.load(open(sys.argv[1]+'/blocks.pkl','rb')); ys,Y=pickle.load(open(sys.argv[1]+'/star.pkl','rb'))
yst=np.array([float(a)+float(b)*42**.5 for a,b in ys]); sc=abs(Y).mean(0); y0=Y.mean(0)/sc; ystar=yst/sc
Cs=[np.array([[[float(x) for x in r] for r in c] for c in b[2]])*sc[:,None,None] for b in bl]; Cs,dg=scale(y0,Cs)
lam=yst[1]; rhs=np.zeros(20); rhs[1]=sc[1]; rhs[0]=-lam*sc[0]
V=[]
for C in Cs:
    w,U=np.linalg.eigh(np.tensordot(ystar,C,1)); V.append(U[:,w<1e-9])
def dual(S):
    rows=[];pos=[]
    for i in S:
        v=V[i]; m=v.shape[1]; K=v.T@Cs[i]@v
        for a in range(m):
            for b in range(a,m): rows.append(K[:,a,b]*(1 if a==b else 2)); pos.append((i,a,b))
    A=np.array(rows).T; sv=np.linalg.svd(A,compute_uv=False); z0,*_=np.linalg.lstsq(A,rhs*1e3,rcond=1e-11); re=abs(A@z0-rhs*1e3).max(); rk=(sv>1e-9*sv[0]).sum()
    if re>1e-7: return None,re,rk,len(pos)
    N=null_space(A,rcond=1e-11); n=N.shape[1]; Ps=[]
    vec=np.vstack([z0,N.T,np.zeros(len(pos))])
    for i in S:
        m=V[i].shape[1]
        if not m: continue
        P=np.zeros((n+2,m,m)); 
        for q,(ii,a,b) in enumerate(pos):
            if ii==i: P[:,a,b]=P[:,b,a]=vec[:,q]
        P[-1]=np.eye(m); Ps.append(P)
    # compactness: trace bound
    B=np.zeros((n+2,1,1)); B[0]=1e6; B[1:,0,0]=[-sum(np.trace(P[k]) for P in Ps) for k in range(1,n+2)]; B[0]-=sum(np.trace(P[0]) for P in Ps); B[-1]=0
    s=max(-np.linalg.eigvalsh(P[0])[0] for P in Ps)+1; y=np.zeros(n+2); y[0]=1;y[-1]=s
    lo=np.zeros((n+2,1,1)); lo[0]=1e3; lo[-1]=1  # s>-1e3
    v,y,X=ipm(y,Ps+[B,lo],np.eye(n+2)[0],np.eye(n+2)[-1],mu=10.,end=1e-6)
    return v,re,rk,len(pos)
if __name__=='__main__':
    print('full',dual(range(len(Cs)))); lowJ=[i for i,b in enumerate(bl) if b[0][0]<=12]; print('J<=12',dual(lowJ))
    with Pool(12) as pool:
        S=[i for i in range(len(Cs)) if V[i].shape[1]]
        while True:
            c=[[s for s in S if s!=i] for i in S]; r=pool.map(dual,c); ok=[((V[i].shape[1]),x[0],i) for i,x in zip(S,r) if x[0] is not None and x[0]<-1e-3]
            if not ok: break
            ok.sort(key=lambda t:(-t[0],t[1])); S.remove(ok[0][2]); print('drop',bl[ok[0][2]][0],'margin',ok[0][1],flush=True)
        print('minimal',[(bl[i][0],V[i].shape[1]) for i in S],dual(S)); pickle.dump(S,open(sys.argv[1]+'/S.pkl','wb'))
E
export OMP_NUM_THREADS=1; timeout 110 python3 -I w/dual.py w 2>&1 | grep -v -i warn | tail -45

description:
Search for a strictly feasible facial dual certificate
````

### TOOL RESULT  2026-12-28T11:24:19

````
full (np.float64(-0.00027977806041150507), np.float64(1.776512270623698e-11), np.int64(19), 189)
J<=12 (np.float64(-0.0001890073221171747), np.float64(3.0210722812284985e-11), np.int64(19), 86)
minimal [((0, 'S'), 2), ((2, 'D'), 2), ((4, 'S'), 3), ((4, 'D'), 2), ((6, 'D'), 3), ((6, 'S'), 2), ((8, 'S'), 5), ((8, 'D'), 3), ((10, 'D'), 4), ((10, 'S'), 3), ((12, 'S'), 5), ((12, 'D'), 4), ((14, 'D'), 4), ((14, 'S'), 3), ((16, 'S'), 5), ((16, 'D'), 4), ((18, 'D'), 4), ((18, 'S'), 3), ((20, 'S'), 5), ((20, 'D'), 3), ((22, 'D'), 3), ((22, 'S'), 3), ((24, 'S'), 3), ((24, 'D'), 2), ((26, 'D'), 2), ((28, 'S'), 1)] (np.float64(-0.00027977806041150507), np.float64(1.776512270623698e-11), np.int64(19), 189)
````

## ASSISTANT  2026-12-28T11:24:25

The dual is feasible, but my margin is badly scaled. I'll look at the analytic centre block by block and shrink the block set with a scale-free criterion.

### TOOL CALL Bash  2026-12-28T11:24:33

````
command:
cat > w/dual2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from dual import *
def setup(S):
    rows=[];pos=[]
    for i in S:
        v=V[i]; m=v.shape[1]; K=v.T@Cs[i]@v
        for a in range(m):
            for b in range(a,m): rows.append(K[:,a,b]*(1 if a==b else 2)); pos.append((i,a,b))
    return np.array(rows).T,pos
def center(S,end=1e-9):
    """min trace(sum Z) + barrier path: returns Z at given mu; feasibility via big start"""
    A,pos=setup(S); b=rhs*1e3; z0=np.linalg.lstsq(A,b,rcond=1e-11)[0]; re=abs(A@z0-b).max()
    if re>1e-7: return None
    N=null_space(A,rcond=1e-11); n=N.shape[1]; vec=np.vstack([z0,N.T,np.zeros(len(pos))]); Ps=[]; ids=[i for i in S if V[i].shape[1]]
    for i in ids:
        m=V[i].shape[1]; P=np.zeros((n+2,m,m))
        for q,(ii,a,c) in enumerate(pos):
            if ii==i: P[:,a,c]=P[:,c,a]=vec[:,q]
        P[-1]=np.eye(m); Ps.append(P)
    tr=np.array([sum(np.trace(P[k]) for P in Ps) for k in range(n+2)])
    s=max(-np.linalg.eigvalsh(P[0])[0] for P in Ps)+1; y=np.zeros(n+2); y[0]=1; y[-1]=s
    B=np.zeros((n+2,1,1)); B[:,0,0]=-tr; B[0]+=1e5+tr[0]; B[-1]=0
    e0=np.eye(n+2)[0]
    for it in range(40):   # drive s to 0
        lo=np.zeros((n+2,1,1)); lo[0]=1; lo[-1]=1
        v,y,X=ipm(y,Ps+[B,lo],e0,np.eye(n+2)[-1],mu=1.,end=1e-8); break
    if y[-1]>-1e-9: return None
    # recentre with s=0
    P2=[P[:-1] for P in Ps]+[B[:-1]]; y2=y[:-1]
    v,y2,X=ipm(y2,P2,e0[:-1],np.zeros(n+1),mu=1.,end=2*sum(P.shape[1] for P in P2))
    return y[-1],[(i,np.linalg.eigvalsh(np.tensordot(y2,P,1))) for i,P in zip(ids,P2)],n
if __name__=='__main__':
    for S in ([i for i in range(len(Cs))],[i for i,b in enumerate(bl) if b[0][0]<=12],[i for i,b in enumerate(bl) if b[0][0]<=10],[i for i,b in enumerate(bl) if b[0][0]<=8]):
        r=center(S)
        if r is None: print(len(S),'infeasible'); continue
        print('margin',r[0],'free',r[2]); print(' '.join(f'{bl[i][0][0]}{bl[i][0][1]}:'+','.join('%.1e'%x for x in e) for i,e in r[1]))
E
timeout 100 python3 -W ignore -I w/dual2.py w 2>&1 | cut -c1-2500

description:
Inspect dual eigenvalues at the analytic centre
````

### TOOL RESULT  2026-12-28T11:24:34

````
margin -0.00028028348713860955 free 170
0S:1.3e-03,7.0e+00 2D:4.8e-04,4.1e+00 4S:1.9e-04,1.7e+00,3.4e+00 4D:9.7e-05,8.1e-01 6D:4.6e-03,3.3e-01,5.3e+00 6S:9.4e-04,3.3e+00 8S:3.7e-05,1.6e-03,2.9e-01,2.5e+00,7.5e+01 8D:5.1e-05,1.4e-03,5.6e-02 10D:2.3e-04,2.8e-03,9.7e-01,2.4e+03 10S:1.5e-04,4.0e-03,1.1e-01 12S:2.8e-04,1.1e-02,2.6e-02,1.3e+00,5.4e+01 12D:8.0e-05,2.6e-03,8.2e-02,7.9e+00 14D:1.3e-04,1.3e-03,1.1e-01,3.1e+01 14S:1.4e-04,2.3e-02,9.1e-02 16S:1.2e-04,1.8e-04,3.1e-03,9.0e-02,2.0e+00 16D:5.2e-05,3.0e-04,3.6e-03,1.4e+00 18D:1.2e-04,6.2e-04,1.9e-03,4.6e-01 18S:1.3e-04,1.8e-03,1.9e-02 20S:9.0e-05,3.9e-04,5.2e-03,1.1e-02,2.4e+01 20D:1.2e-04,1.6e-03,3.6e-03 22D:8.1e-05,3.2e-04,1.7e-02 22S:8.7e-05,1.9e-04,5.6e-03 24S:1.4e-04,2.7e-04,8.4e-04 24D:1.8e-04,4.9e-04 26D:1.5e-04,1.8e-04 28S:4.2e-04
margin -0.00018947888503415502 free 67
0S:1.0e-03,2.7e+01 2D:4.1e-04,6.6e+00 4S:1.8e-04,1.1e+00,1.6e+01 4D:5.8e-05,3.3e+00 6D:4.4e-03,6.1e-02,6.4e+01 6S:5.4e-04,6.9e+00 8S:2.7e-05,1.4e-03,2.7e-01,3.8e+00,7.1e+01 8D:3.2e-05,9.3e-04,3.2e-02 10D:1.7e-04,2.2e-03,3.7e-01,1.3e+03 10S:9.3e-05,2.6e-03,6.0e-02 12S:2.1e-04,8.0e-03,1.6e-02,7.6e-01,4.4e+01 12D:5.8e-05,1.7e-03,7.9e-02,7.0e+00
10 infeasible
8 infeasible
````

## ASSISTANT  2026-12-28T11:24:37

A strictly positive dual solution exists using only the blocks with `J ≤ 12`, and there is no solution with `J ≤ 10`. That leaves room for exact rounding. I'll shrink the set further.

### TOOL CALL Bash  2026-12-28T11:24:42

````
command:
cat > w/shrink.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.filterwarnings('ignore')
from dual2 import *
def f(S):
    try: r=center(S)
    except Exception as e: return None
    return None if r is None else (r[0],r[2],min(e[0] for _,e in r[1]))
def run(seed):
    R=np.random.default_rng(seed); S=[i for i,b in enumerate(bl) if b[0][0]<=(12 if seed%2 else 20) and V[i].shape[1]]
    ch=True
    while ch:
        ch=False
        o=sorted(S,key=lambda i:-V[i].shape[1]*(1+.8*R.random())) if seed%4<2 else list(R.permutation(S))
        for i in o:
            T=[s for s in S if s!=i]; r=f(T)
            if r and r[0]<-1e-7: S=T; ch=True
    return sum(V[i].shape[1]*(V[i].shape[1]+1)//2 for i in S),[(bl[i][0],len(bl[i][1]),V[i].shape[1]) for i in S],f(S),[int(i) for i in S]
if __name__=='__main__':
    t0=time.time()
    with Pool(12) as pool:
        out=[]
        for r in pool.imap_unordered(run,range(24)): out.append(r)
    out.sort(key=lambda r:r[0]); print(time.time()-t0)
    for r in out[:6]: print(r[:3])
    pickle.dump(out,open(sys.argv[1]+'/shrink.pkl','wb'))
E
OMP_NUM_THREADS=1 timeout 170 python3 -W ignore -I w/shrink.py w 2>&1 | tail -12

description:
Randomised search for small feasible block sets
````

### TOOL RESULT  2026-12-28T11:24:47

````
4.976837396621704
(56, [((2, 'D'), 2, 2), ((4, 'S'), 4, 3), ((4, 'D'), 2, 2), ((6, 'D'), 4, 3), ((6, 'S'), 2, 2), ((8, 'S'), 6, 5), ((12, 'D'), 5, 4), ((14, 'D'), 5, 4)], (np.float64(-0.0002489993333403285), 37, np.float64(4.619982507796125e-05)))
(56, [((2, 'D'), 2, 2), ((4, 'S'), 4, 3), ((4, 'D'), 2, 2), ((6, 'D'), 4, 3), ((6, 'S'), 2, 2), ((8, 'S'), 6, 5), ((12, 'D'), 5, 4), ((14, 'D'), 5, 4)], (np.float64(-0.0002489993333403285), 37, np.float64(4.619982507796125e-05)))
(56, [((2, 'D'), 2, 2), ((4, 'S'), 4, 3), ((4, 'D'), 2, 2), ((6, 'D'), 4, 3), ((6, 'S'), 2, 2), ((8, 'S'), 6, 5), ((12, 'D'), 5, 4), ((14, 'D'), 5, 4)], (np.float64(-0.0002489993333403285), 37, np.float64(4.619982507796125e-05)))
(56, [((2, 'D'), 2, 2), ((4, 'S'), 4, 3), ((4, 'D'), 2, 2), ((6, 'D'), 4, 3), ((6, 'S'), 2, 2), ((8, 'S'), 6, 5), ((12, 'D'), 5, 4), ((14, 'D'), 5, 4)], (np.float64(-0.0002489993333403285), 37, np.float64(4.619982507796125e-05)))
(57, [((0, 'S'), 3, 2), ((4, 'S'), 4, 3), ((6, 'S'), 2, 2), ((8, 'S'), 6, 5), ((10, 'D'), 5, 4), ((12, 'D'), 5, 4), ((14, 'D'), 5, 4)], (np.float64(-0.00034846719234245347), 38, np.float64(5.4048003093309776e-05)))
(57, [((2, 'D'), 2, 2), ((4, 'S'), 4, 3), ((6, 'S'), 2, 2), ((8, 'S'), 6, 5), ((10, 'D'), 5, 4), ((12, 'D'), 5, 4), ((14, 'D'), 5, 4)], (np.float64(-0.0004496007390977693), 38, np.float64(6.665971500206636e-05)))
````

## ASSISTANT  2026-12-28T11:25:00

Seven blocks with 57 unknowns are enough, with 38 free directions. Now I round that solution and correct it exactly over Q(√42).

### TOOL CALL Bash  2026-12-28T11:25:19

````
command:
date -u; cat > w/exactdual.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.filterwarnings('ignore')
from dual2 import *
from star import Q
from fractions import Fraction as Fr
import json
S=[r for r in pickle.load(open(sys.argv[1]+'/shrink.pkl','rb')) if len(r[1])==7 and r[1][0][0]==(2,'D')][0][3]
print([bl[i][0] for i in S])
r42=42**.5
# numeric analytic centre: need Z matrices -> recompute inside
def centerZ(S):
    A,pos=setup(S); b=rhs*1e3; z0=np.linalg.lstsq(A,b,rcond=1e-11)[0]; N=null_space(A,rcond=1e-11); n=N.shape[1]; vec=np.vstack([z0,N.T]); Ps=[]
    for i in S:
        m=V[i].shape[1]; P=np.zeros((n+1,m,m))
        for q,(ii,a,c) in enumerate(pos):
            if ii==i: P[:,a,c]=P[:,c,a]=vec[:,q]
        Ps.append(P)
    P3=[np.concatenate([P,np.eye(P.shape[1])[None]]) for P in Ps]; tr=sum(np.trace(P,axis1=1,axis2=2) for P in P3); B=-tr[:,None,None]; B[0]+=1e5+2*tr[0]*0; B[-1]=0
    lo=np.zeros((n+2,1,1)); lo[0]=1; lo[-1]=1
    y=np.zeros(n+2); y[0]=1; y[-1]=max(-np.linalg.eigvalsh(P[0])[0] for P in Ps)+1
    v,y,X=ipm(y,P3+[B,lo],np.eye(n+2)[0],np.eye(n+2)[-1],end=1e-8)
    P2=Ps+[B[:-1]]; v,y,X=ipm(y[:-1],P2,np.eye(n+1)[0],np.zeros(n+1),end=1e3)
    return [np.tensordot(y,P,1)/1e3 for P in Ps]
Z=centerZ(S)
yq=[Q(a,b) for a,b in ys]
def kern(M):
    m=len(M); R=[r[:] for r in M]; piv=[]; r=0
    for c in range(m):
        q=next((i for i in range(r,m) if R[i][c]),None)
        if q is None: continue
        R[r],R[q]=R[q],R[r]; iv=R[r][c].inv(); R[r]=[x*iv for x in R[r]]
        for i in range(m):
            if i!=r and R[i][c]: f=R[i][c]; R[i]=[x-f*y for x,y in zip(R[i],R[r])]
        piv.append(c); r+=1
    out=[]
    for c in range(m):
        if c in piv: continue
        v=[Q(0)]*m; v[c]=Q(1)
        for i,p in enumerate(piv): v[p]=-R[i][c]
        out.append(v)
    return out
rows=[];num=[];pos=[];VE=[]
for i,Zi in zip(S,Z):
    C=bl[i][2]; m=len(C[0]); M=[[sum((yq[l]*C[l][a][b] for l in range(20)),Q(0)) for b in range(m)] for a in range(m)]
    K=kern(M); assert len(K)==V[i].shape[1]; VE.append(K)
    s=dg[i]; X=s[:,None]*(V[i]@Zi@V[i].T)*s[None]    # unscaled X
    KE=np.array([[float(x) for x in v] for v in K]).T; W=np.linalg.pinv(KE); ZE=W@X@W.T; print(bl[i][0],'ZE diag',['%.1e'%x for x in ZE.diagonal()],'err',abs(KE@ZE@KE.T-X).max()/abs(X).max())
    k=len(K); CK=[[[sum((K[a][p]*C[l][p][q] for p in range(m)),Q(0)) for q in range(m)] for a in range(k)] for l in range(20)]
    for a in range(k):
        for b in range(a,k):
            rows.append([sum((CK[l][a][q]*K[b][q] for q in range(m)),Q(0))*(1 if a==b else 2) for l in range(20)]); num.append(ZE[a,b]); pos.append((len(VE)-1,a,b,(ZE[a,a]*ZE[b,b])**.5))
lamq=yq[1]; target=[-lamq,Q(1)]+[Q(0)]*18
A=[[float(x) for x in r] for r in rows]; A=np.array(A).T; res=[email redacted](num)-np.array([float(t) for t in target]); print('float residual',abs(res).max())
def rnd(x,sz,dig):
    from math import log10,floor
    e=int(floor(log10(sz)))-dig; 
    return Fr(round(x/10.0**e))*Fr(10)**e if e<0 else Fr(round(x/10**e)*10**e)
for dig in (3,4,5,6,8):
    zr=[Q(rnd(x,p[3],dig)) for x,p in zip(num,pos)]
    # weighted least-change correction using pivots: choose pivot vars by scaled QR
    w=np.array([p[3] for p in pos]); from scipy.linalg import qr
    rs=np.linalg.norm(A*w,axis=1); _,_,pp=qr((A*w)/rs[:,None],pivoting=True,mode='economic'); pv=list(pp[:19])
    rhsq=[target[l]-sum((zr[q]*rows[q][l] for q in range(len(rows)) if q not in pv),Q(0)) for l in range(20)]
    M=[[rows[q][l] for q in pv]+[rhsq[l]] for l in range(20)]
    r=0
    for c in range(19):
        q=max((i for i in range(r,20) if M[i][c]),key=lambda i:abs(float(M[i][c]))); M[r],M[q]=M[q],M[r]; iv=M[r][c].inv(); M[r]=[x*iv for x in M[r]]
        for i in range(20):
            if i!=r and M[i][c]: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    assert not M[19][19], 'inconsistent'
    for i,q in enumerate(pv): zr[q]=M[i][19]
    ok=True;mn=[]
    for bi in range(len(S)):
        k=len(VE[bi]); G=np.zeros((k,k)); d=np.zeros(k)
        for z,p in zip(zr,pos):
            if p[0]==bi: G[p[1],p[2]]=G[p[2],p[1]]=float(z)/p[3]
        mn.append(np.linalg.eigvalsh(G)[0])
    print('digits',dig,'min scaled eig',['%.1e'%x for x in mn],'max len',max(len(str(z)) for z in zr))
    if min(mn)>1e-7: 
        pickle.dump(dict(S=S,keys=[bl[i][0] for i in S],cov=[bl[i][1] for i in S],V=[[[(x.a,x.b) for x in v] for v in K] for K in VE],Z=[(p[:3],z.a,z.b) for p,z in zip(pos,zr)],lam=(lamq.a,lamq.b)),open(sys.argv[1]+'/dualx.pkl','wb')); print('SAVED'); break
E
OMP_NUM_THREADS=4 timeout 100 python3 -W ignore -I w/exactdual.py w

description:
Round the dual to an exact certificate over Q(sqrt 42)
````

### TOOL RESULT  2026-12-28T11:25:20

````
Mon Dec 28 11:25:19 UTC 2026
[(2, 'D'), (4, 'S'), (6, 'S'), (8, 'S'), (10, 'D'), (12, 'D'), (14, 'D')]
(2, 'D') ZE diag ['6.4e+01', '1.5e+02'] err 0.0
(4, 'S') ZE diag ['7.4e+00', '1.7e+01', '1.7e+01'] err 2.1073081318378114e-13
(6, 'S') ZE diag ['9.6e+01', '9.5e+01'] err 0.0
(8, 'S') ZE diag ['4.2e+01', '1.6e-01', '9.1e+02', '1.8e+02', '1.1e+00'] err 1.9658647096076914e-13
(10, 'D') ZE diag ['4.8e+03', '2.9e+02', '3.3e+04', '1.6e+04'] err 6.642943100052808e-15
(12, 'D') ZE diag ['2.4e+01', '2.0e-02', '1.4e+03', '1.4e+01'] err 2.950384892142587e-14
(14, 'D') ZE diag ['3.6e+02', '3.2e+01', '8.5e-02', '1.0e+04'] err 3.0155840337992245e-12
float residual 1.1133815860375762e-06
digits 3 min scaled eig ['4.2e-04', '1.7e-04', '1.0e-03', '9.3e-05', '1.8e-05', '1.5e-04', '-4.4e-05'] max len 962
digits 4 min scaled eig ['4.2e-04', '1.5e-04', '1.0e-03', '9.1e-05', '5.2e-06', '9.5e-05', '9.7e-06'] max len 964
SAVED
````

### TOOL CALL Bash  2026-12-28T11:26:13

````
command:
cat >> notes.md <<'E'
- 11:27 UTC: w/exactdual.py -> w/dualx.pkl: exact dual (7 blocks 2D 4S 6S 8S 10D 12D 14D, X_b=V_b Z_b V_b^T, Z_b>0) over Q(r). Next w/mult.py multipliers for T1,T2, then out/verify.py by full expansion.
- Optional later: E2 rational certificate sum_{L<=3}|T_L|^2>=0.003898 for all states (t=0, 88 dims); uniqueness of maximiser.
E
cat > w/mult.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import quot,lift,pickle,json,time,random,math
from quot import *
from star import Q
D=pickle.load(open(sys.argv[1]+'/dualx.pkl','rb')); PB=(1<<4423)-1; PS=(1<<61)-1
# X_b
Xs=[]
for bi,(k,cv) in enumerate(zip(D['keys'],D['cov'])):
    V=[[Q(*x) for x in v] for v in D['V'][bi]]; K=len(V); m=len(cv); Z=[[None]*K for _ in range(K)]
    for p,a,b in D['Z']:
        if p[0]==bi: Z[p[1]][p[2]]=Z[p[2]][p[1]]=Q(a,b)
    VZ=[[sum((Z[a][b]*V[b][j] for b in range(K)),Q(0)) for j in range(m)] for a in range(K)]
    Xs.append([[sum((V[a][i]*VZ[a][j] for a in range(K)),Q(0)) for j in range(m)] for i in range(m)])
def md(x): return x.numerator*pow(x.denominator,-1,quot.P)%quot.P
def trow(seed):
    P=quot.P; R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    A,B=cub(f),cub(g); N=t(f,g,9)[0]; T3=t(f,g,6); t4=pow(N,4,P); t3=-t(T3,T3,6)[0]*N*N%P
    b=b22(f,g); ra=(t3-MD['la']*t4)%P; rb=-MD['lb']*t4%P
    for bi,k in enumerate(D['keys']):
        L=B22[k]; ix=[L.index(tuple(c)) for c in D['cov'][bi]]; pr={}; q=0
        for i in range(len(L)):
            for j in range(i,len(L)): pr[i,j]=pr[j,i]=b[k][q]; q+=1
        for i,ii in enumerate(ix):
            for j,jj in enumerate(ix):
                xa,xb=MD[bi,i,j]; ra-=xa*pr[ii,jj]; rb-=xb*pr[ii,jj]
    return ideal(f,g,A,B)+[ra%P,rb%P]
def setP(P):
    global MD,t
    quot.P=P; lift.p=P; lift.INV.clear(); quot.t=t=lambda F,G,r:tv(F,G,r,P)
    MD={(bi,i,j):(md(x.a),md(x.b)) for bi,X in enumerate(Xs) for i,r in enumerate(X) for j,x in enumerate(r)}; MD['la']=md(D['lam'][0]); MD['lb']=md(D['lam'][1])
def job(o):
    nr=len(o); M=[[r[k] for k in o]+r[-2:] for r in rowsB[:nr]]; RR,pv=rref(M,nr)
    if len(pv)<nr: return None
    ua=[rat(r[-2]) for r in RR]; ub=[rat(r[-1]) for r in RR]
    for r in rowsB[nr:]:
        if (sum(md(u)*r[k] for u,k in zip(ua,o))-r[-2])%PB or (sum(md(u)*r[k] for u,k in zip(ub,o))-r[-1])%PB: return None
    return max(len(str(u)) for u in ua+ub),o,ua,ub
if __name__=='__main__':
    t0=time.time(); setP(PS)
    with Pool(12) as pool: rs=pool.map(trow,range(90),chunksize=4)
    ng=len(G2); w=lambda k:SEL[G2[k][1]][0]+SEL[G2[k][2]][0]; ords=[]
    for s in range(12):
        o=list(range(ng)); random.Random(s).shuffle(o); o.sort(key=[w,lambda k:(G2[k][0],w(k)),lambda k:(-G2[k][0],w(k)),lambda k:-w(k)][s%4])
        RR,pv=rref([[r[k] for k in o]+r[-2:] for r in rs]); 
        if s==0: print('rank',len(pv),'targets in ideal',ng not in pv and ng+1 not in pv,time.time()-t0,flush=True)
        ords.append(sorted(o[c] for c in pv))
    setP(PB)
    with Pool(12) as pool: rowsB=pool.map(trow,range(100,172),chunksize=2)
    print('big rows',time.time()-t0,flush=True)
    uo=[list(x) for x in {tuple(o) for o in ords}]
    with Pool(12) as pool: res=[r for r in pool.map(job,uo,chunksize=1) if r]
    res.sort(key=lambda r:r[0]); print('orders',len(uo),'len',[r[0] for r in res],time.time()-t0)
    _,o,ua,ub=res[0]; pickle.dump((ngs:=[G2[k] for k in o],ua,ub),open(sys.argv[1]+'/mult.pkl','wb')); print(len(o))
E
OMP_NUM_THREADS=1 timeout 170 python3 -I w/mult.py w

description:
Compute exact multipliers for the optimality identity
````

### TOOL RESULT  2026-12-28T11:26:31

````
rank 68 targets in ideal True 0.3654336929321289
big rows 10.982456684112549
orders 12 len [517, 521, 521, 523, 525, 526, 526, 527, 533, 538, 540, 542] 17.789650440216064
68
````

### TOOL CALL Bash  2026-12-28T11:26:58

````
command:
cat > w/all0.py <<'E'
# exact data without ideal: 88-dim space of invariants; objective Tr rho3^2 N^2
import sys; sys.path.insert(0,sys.argv[1])
import quot,lift,pickle,time,random
from quot import *
P5=(1<<521)-1
def setP(P):
    global t; quot.P=P; lift.p=P; lift.INV.clear(); quot.t=t=lambda F,G,r:tv(F,G,r,P)
def row0(seed):
    P=quot.P; R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    N=t(f,g,9)[0]; tl=[(-1)**L*t(t(f,g,9-L),t(f,g,9-L),2*L)[0]%P for L in range(4)]
    R3=[[sum(comb(6,l)*f[a+l]*(-1)**(b+l)*g[9-b-l] for l in range(7)) for b in range(4)] for a in range(4)]  # conj x_i = (-1)^i g_{9-i}... sign
    tr=sum(comb(3,a)*comb(3,b)*R3[a][b]*R3[b][a] for a in range(4) for b in range(4))%P
    b=b22(f,g); return [N**4%P]+[tl[L]*N*N%P for L in range(1,4)]+[tr*N*N%P]+[v for k in b for v in b[k]]
if __name__=='__main__':
    t0=time.time(); setP(P5)
    with Pool(12) as pool: rs=pool.map(row0,range(98),chunksize=4)
    print(time.time()-t0,len(rs[0])); RR,pv=rref(rs); print('rank',len(pv),pv[:8],time.time()-t0)
    co=[[rat(r[c]) for r in RR] for c in range(len(rs[0]))]; print('Tr rho3^2 = N^2*',[str(x) for x in co[4][:5]],'zero else',not any(co[4][5:]))
    keys=[(k,q) for k in B22 for q in range(len(B22[k])*(len(B22[k])+1)//2)]
    pickle.dump(dict(co=co,pv=pv,keys=keys),open(sys.argv[1]+'/all0.pkl','wb')); print('digits',max(len(str(x)) for c in co for x in c))
E
cat > w/all0min.py <<'E'
import numpy as np,sys
from math import comb
from multiprocessing import Pool
from scipy.optimize import minimize
b=np.sqrt([comb(9,k) for k in range(10)]); w=np.sqrt([1,3,3,1]); c6=np.array([comb(6,l) for l in range(7)])
def tr(x):
    p=(x[:10]+1j*x[10:]); p=p/np.linalg.norm(p)/b; H=np.array([p[a:a+7] for a in range(4)]); R=(H*c6)@H.conj().T*np.outer(w,w); return (abs(R)**2).sum()
def run(s): 
    q=minimize(tr,np.random.default_rng(s).normal(size=20),tol=1e-14,options=dict(maxiter=3000)); return q.fun
with Pool(12) as p: r=np.sort(p.map(run,range(120)))
print('min Tr rho3^2',r[:3],r[60],r[-1],'1-A3',4/3*(r[0]-.25))
from scipy.optimize import minimize_scalar
def fam(th):
    x=np.zeros(20); x[0]=x[9]=np.cos(th); x[3]=x[6]=-np.sin(th); return tr(x)
q=minimize_scalar(fam,bounds=(.7,1.2),method='bounded',options=dict(xatol=1e-12)); print('D3 family',q.x,q.fun,4/3*(q.fun-.25),'Psi-',fam(np.arctan(2**.5)),4/3*(fam(np.arctan(2**.5))-.25))
E
export OMP_NUM_THREADS=1; timeout 60 python3 -I w/all0min.py; timeout 110 python3 -I w/all0.py w

description:
Minimise purity over all states and build exact data without the ideal
````

### TOOL RESULT  2026-12-28T11:27:08

````
min Tr rho3^2 [0.25143628 0.25143628 0.25143628] 0.25144508670521837 0.25144508670772353 1-A3 0.0019150442321652268
D3 family 0.9404455666287587 0.2514362831740707 0.0019150442320942465 Psi- 0.25156024011487055 0.0020803201531607307
0.621492862701416 835
rank 88 [0, 1, 2, 3, 5, 6, 7, 8] 6.7330121994018555
Tr rho3^2 = N^2* ['1/4', '9/10', '3/2', '1', '0'] zero else True
digits 125
````

## ASSISTANT  2026-12-28T11:27:14

The same D3 family wins over all states too, with minimum `1 − A_3 ≈ 0.00191504`. Now I test whether the relaxation is tight there, and with how few blocks.

### TOOL CALL Bash  2026-12-28T11:27:22

````
command:
cat > w/allsdp.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.filterwarnings('ignore')
import pickle,numpy as np,time
from ipm import *
from multiprocessing import Pool
from quot import B22,QO
from star import tv,star
from math import comb
D=pickle.load(open(sys.argv[1]+'/all0.pkl','rb')); co=D['co']; bl=[]; q=5
for k,L in B22.items():
    m=len(L); C=np.zeros((88,m,m))
    for i in range(m):
        for j in range(i,m): C[:,i,j]=C[:,j,i]=[float(x) for x in co[q]]; q+=1
    bl.append((k,C))
def vals(f):
    g=star(f,np.conj); N=tv(f,g,9)[0]; out=[N**4]+[(-1)**L*tv(tv(f,g,9-L),tv(f,g,9-L),2*L)[0]*N*N for L in (1,2,3)]+[None]
    qf={a:tv(f,f,a) for a in QO}; qg={a:tv(g,g,a) for a in QO}
    for (J,s),L in B22.items():
        H=[]
        for a,b in L:
            r=(QO[a]+QO[b]-J)//2; x=tv(qf[a],qg[b],r); y=tv(qf[b],qg[a],r); sg=(-1)**r*(1 if s=='S' else -1); H.append([u+v*sg for u,v in zip(x,y)])
        out+=[(1 if s=='S' else -1)*tv(H[i],H[j],J)[0] for i in range(len(H)) for j in range(i,len(H))]
    o=[out[c] for c in D['pv']]; return (np.array(o)/o[0]).real
w=np.sqrt([comb(9,k) for k in range(10)])
def hv(s):
    r=np.random.default_rng(s); p=r.normal(size=10)+1j*r.normal(size=10); return vals(list(p/w))
c=np.zeros(88); c[:4]=[.25,.9,1.5,1.]
if __name__=='__main__':
    t0=time.time()
    with Pool(12) as pool: Y=np.array(pool.map(hv,range(240)))
    y0=Y.mean(0); sc=abs(Y).mean(0); Cs=[C*sc[:,None,None] for _,C in bl]; Cs,dg=scale(y0/sc,Cs); print('mineig',min(np.linalg.eigvalsh(np.tensordot(y0/sc,C,1))[0] for C in Cs),time.time()-t0)
    pickle.dump((y0,sc),open(sys.argv[1]+'/ally0.pkl','wb'))
    def val(S):
        try:
            v,y,X=ipm(y0/sc,[Cs[i] for i in S],np.eye(88)[0],c*sc,mu=1e-2,end=1e-8); return v
        except Exception as e: return repr(e)[:50]
    n=len(Cs); fam=[[i for i in range(n) if bl[i][0][0]<=J] for J in range(8,37,2)]+[[i for i in range(n) if bl[i][0][1]==s] for s in 'SD']
    print('target .2514362831740707')
    with Pool(12) as pool:
        for S,v in zip(fam,pool.map(val,fam,chunksize=1)): print(bl[S[-1]][0],len(S),v)
    print(time.time()-t0)
E
timeout 150 python3 -W ignore -I w/allsdp.py w

description:
Test tightness of the all-states bound with two-two blocks
````

### TOOL RESULT  2026-12-28T11:27:25

````
mineig 0.03855444211513607 0.7050168514251709
target .2514362831740707
(8, 'D') 8 0.25000000033001507
(10, 'S') 10 0.25023325999823043
(12, 'D') 12 0.25071267031289884
(14, 'S') 14 0.25148542019873005
(16, 'D') 16 0.2515158655009182
(18, 'S') 18 0.2514449755871229
(20, 'D') 20 0.25153064380881607
(22, 'S') 22 0.25144496614029205
(24, 'D') 24 0.2515372229475952
(26, 'S') 26 0.25144622090458696
(28, 'D') 28 0.25153745016132345
(30, 'S') 30 0.2515282132710923
(32, 'D') 32 0.25152862615054095
(34, 'D') 33 0.25152844928627266
(36, 'S') 34 0.25153733381270227
(36, 'S') 17 0.25143275086547767
(34, 'D') 17 0.2514363295159479
2.4584953784942627
````

### TOOL CALL Bash  2026-12-28T11:27:39

````
command:
cat > w/ipm2.py <<'E'
import numpy as np
from math import sqrt
from scipy.linalg import solve_triangular
def ipm2(A0,A,c,z=None,mu=1.,end=1e-9,fac=.2,maxit=400,log=False):
    """min c.z, A0+sum z A >=0, start z feasible. returns val,z,X(dual),mu*tot"""
    n=len(c); z=np.zeros(n) if z is None else z; tot=sum(a.shape[0] for a in A0)
    S=[a0+np.tensordot(z,a,1) for a0,a in zip(A0,A)]
    for it in range(maxit):
        g=c/mu; J=[]; Ls=[]
        for s,a in zip(S,A):
            L=np.linalg.inv(np.linalg.cholesky(s)); W=L@a@L.T; Ls.append(L); g=g-np.trace(W,axis1=1,axis2=2); J.append(W.reshape(n,-1))
        J=np.concatenate(J,1).T  # least squares form: min |J dx|^2/2+g dx
        Qr,R=np.linalg.qr(J); u=solve_triangular(R,-g,trans='T'); dx=solve_triangular(R,u); dec=np.linalg.norm(u)
        dS=[np.tensordot(dx,a,1) for a in A]; mx=max(np.linalg.eigvalsh(-(L@d@L.T))[-1] for L,d in zip(Ls,dS)); st=1. if mx<=0 else min(1.,.9/mx)
        if dec<.1: st=1. if mx<.95 else .9/mx
        z=z+st*dx; S=[s+st*d for s,d in zip(S,dS)]
        if dec<.7:
            if mu*tot<end: break
            mu*=fac
    X=[]
    for s,a in zip(S,A): X.append(mu*np.linalg.inv(s))
    return c@z,z,X,mu*tot,it
E
cat > w/allsdp2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from allsdp import *
from ipm2 import ipm2
with Pool(12) as pool: Y=np.array(pool.map(hv,range(400)))
y0=Y.mean(0); U,s,Vt=np.linalg.svd(((Y-y0)/abs(Y).mean(0))[:,1:],full_matrices=False); print('whiten',s[0]/s[-1])
B=np.zeros((87,88)); B[:,1:]=(Vt/s[:,None])*0; B[:,1:]=(s[:,None]*Vt)*abs(Y).mean(0)[1:]/20   # y=y0+z B
A0=[];A=[]
for _,C in bl:
    d=1/np.sqrt(np.tensordot(y0,C,1).diagonal()); A0.append(np.tensordot(y0,C,1)*d[:,None]*d); A.append(np.tensordot(B,C,1)*d[:,None]*d)
def val(S):
    try: v,z,X,gap,it=ipm2([A0[i] for i in S],[A[i] for i in S],B@c,mu=1e-1,end=1e-10); return '%.10f gap %.0e it %d'%(v+c@y0,gap,it)
    except Exception as e: return repr(e)[:60]
if __name__=='__main__':
    t0=time.time(); n=len(bl); fam=[[i for i in range(n) if bl[i][0][0]<=J] for J in range(10,37,2)]+[[i for i in range(n) if bl[i][0][1]==s] for s in 'SD']
    with Pool(12) as pool:
        for S,v in zip(fam,pool.map(val,fam,chunksize=1)): print(bl[S[-1]][0],len(S),v)
    print(time.time()-t0)
E
OMP_NUM_THREADS=1 timeout 150 python3 -W ignore -I w/allsdp2.py w

description:
Rerun the all-states bound with a better conditioned solver
````

### TOOL RESULT  2026-12-28T11:27:42

````
whiten 285388658.75396335
(10, 'S') 10 LinAlgError('Matrix is not positive definite')
(12, 'D') 12 LinAlgError('Matrix is not positive definite')
(14, 'S') 14 LinAlgError('Matrix is not positive definite')
(16, 'D') 16 0.2514362963 gap 8e-11 it 113
(18, 'S') 18 0.2514362833 gap 9e-11 it 77
(20, 'D') 20 0.2514362832 gap 2e-11 it 81
(22, 'S') 22 0.2514362832 gap 2e-11 it 83
(24, 'D') 24 0.2514362832 gap 2e-11 it 83
(26, 'S') 26 0.2514362832 gap 2e-11 it 82
(28, 'D') 28 0.2514362832 gap 2e-11 it 82
(30, 'S') 30 0.2514362832 gap 2e-11 it 81
(32, 'D') 32 0.2514362832 gap 3e-11 it 81
(34, 'D') 33 0.2514362832 gap 3e-11 it 81
(36, 'S') 34 0.2514362832 gap 3e-11 it 81
(36, 'S') 17 0.2514178392 gap 7e-11 it 63
(34, 'D') 17 LinAlgError('Matrix is not positive definite')
0.7646245956420898
````

### TOOL CALL Bash  2026-12-28T11:28:00

````
command:
cat >> notes.md <<'E'
- E2 (all states): Tr rho3^2 = N^2(1/4)+9/10 t1+3/2 t2+t3, t_L=(-1)^L tv(T_L,T_L,2L). min over ALL states 0.2514362831741 (1-A3=0.00191504423), in D3 family cos th(..),tan th=1.3703.. (w/all0min.py). SDP with (2,2) blocks J<=18 tight (w/allsdp2.py, ipm2.py). Now rational certificate w/alldual.py with lambda ~.251436.
E
cat > w/greedy2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import allsdp2
from allsdp2 import *
def lb(S):
    try:
        v,z,X,gap,it=ipm2([A0[i] for i in S],[A[i] for i in S],B@c,mu=1e-1,end=1e-8); return v+c@y0-gap
    except Exception as e: return 0
if __name__=='__main__':
    t0=time.time(); S=[i for i in range(len(bl)) if bl[i][0][0]<=20]; print(lb(S))
    with Pool(12) as pool:
        while time.time()-t0<80:
            r=pool.map(lb,[[s for s in S if s!=i] for i in S],chunksize=1); ok=[(bl[i][1].shape[1]**2*(bl[i][0][0]+2),x,i) for i,x in zip(S,r) if x>.25143622]
            if not ok: break
            i=max(ok)[2]; S.remove(i); print('drop',bl[i][0],[x for a,x,j in ok if j==i][0],flush=True)
    print([(bl[i][0],bl[i][1].shape[1]) for i in S],lb(S)); pickle.dump(S,open(sys.argv[1]+'/allS.pkl','wb'))
E
OMP_NUM_THREADS=1 timeout 170 python3 -W ignore -I w/greedy2.py w | tail -25

description:
Find a small block set for the all-states bound
````

### TOOL RESULT  2026-12-28T11:28:06

````
whiten 285388658.75396335
0.2514362828324536
drop (16, 'S') 0.2514362828664277
drop (12, 'S') 0.25143628289578357
drop (20, 'S') 0.2514362829275166
drop (18, 'D') 0.2514362820885788
drop (14, 'D') 0.25143628217901587
drop (10, 'D') 0.25143627005112223
drop (16, 'D') 0.25143626940363245
drop (20, 'D') 0.2514362698586
[((0, 'S'), 5), ((2, 'D'), 5), ((4, 'S'), 9), ((4, 'D'), 4), ((6, 'D'), 8), ((6, 'S'), 4), ((8, 'S'), 11), ((8, 'D'), 7), ((10, 'S'), 6), ((12, 'D'), 8), ((14, 'S'), 7), ((18, 'S'), 6)] 0.2514362698586
````

### TOOL CALL Bash  2026-12-28T11:28:26

````
command:
cat > w/alldual.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import allsdp2
from allsdp2 import *
from fractions import Fraction as Fr
import json
S=pickle.load(open(sys.argv[1]+'/allS.pkl','rb'))
v,z,X,gap,it=ipm2([A0[i] for i in S],[A[i] for i in S],B@c,mu=1e-1,end=1.5e-7); print('dual value',v+c@y0-gap,'gap',gap)
# unscale: C raw basis; X_raw=d X d
dd=[1/np.sqrt(np.tensordot(y0,bl[i][1],1).diagonal()) for i in S]
Xr=[d[:,None]*x*d for d,x in zip(dd,X)]
off={}; q=5
for k,L in B22.items(): off[k]=q; q+=len(L)*(len(L)+1)//2
cols=[];num=[];siz=[];pos=[]
for bi,i in enumerate(S):
    k=bl[i][0]; m=len(Xr[bi]); q=off[k]
    for a in range(m):
        for b in range(a,m):
            cols.append([x*(1 if a==b else 2) for x in co[q]]); q+=1; num.append(Xr[bi][a,b]); siz.append((Xr[bi][a,a]*Xr[bi][b,b])**.5); pos.append((bi,a,b))
siz=np.array(siz); tgt=[Fr(1,4),Fr(9,10),Fr(3,2),Fr(1)]+[Fr(0)]*84
Af=np.array([[float(x) for x in c_] for c_ in cols]).T; As=Af*siz; rs=np.linalg.norm(As,axis=1); As=As/rs[:,None]
As1=As[1:]; sv=np.linalg.svd(As1,compute_uv=False); print('cond',sv[0]/sv[-1])
E=2**150
xe=[Fr(round(Fr(x)*E),E) for x in num]
def resid(xe): return [tgt[l]-sum((x*cols[q][l] for q,x in enumerate(xe) if cols[q][l]),Fr(0)) for l in range(88)]
P=np.linalg.pinv(As1,rcond=1e-15); tot=np.zeros(len(num))
for k in range(12):
    r=resid(xe); rf=np.array([float(x) for x in r[1:]])/rs[1:]; mx=max(abs(rf)); print(k,'%.2e'%mx,end=' ')
    if mx<1e-32: break
    e=P@(rf/mx); tot+=e*mx; xe=[x+Fr(round(Fr(float(d*s))*Fr(mx)*E),E) for x,d,s in zip(xe,e,siz)]
print('corr',abs(tot).max()); lam=r[0]; lam=Fr(1,4)-(Fr(1,4)-lam); print('lambda',float(lam))
mn=[]
for bi in range(len(S)):
    m=len(Xr[bi]); G=np.zeros((m,m))
    for x,p,s in zip(xe,pos,siz):
        if p[0]==bi: G[p[1],p[2]]=G[p[2],p[1]]=float(x)/s
    mn.append(np.linalg.eigvalsh(G)[0])
print('min scaled eig',['%.1e'%x for x in mn])
# reduce digits: round entries relative to size later; save ints over 2^150
json.dump(dict(den_log2=150,blocks=[dict(J=int(bl[i][0][0]),sign=bl[i][0][1],pairs=[list(p) for p in B22[bl[i][0]]],X=[str(x*E) for x,p in zip(xe,pos) if p[0]==bi]) for bi,i in enumerate(S)]),open(sys.argv[1]+'/allcert.json','w'))
print('size',__import__('os').path.getsize(sys.argv[1]+'/allcert.json'), 'max raw X %.1e'%max(abs(np.array(num))))
E
OMP_NUM_THREADS=4 timeout 170 python3 -W ignore -I w/alldual.py w

description:
Refine and round the all-states certificate
````

### TOOL RESULT  2026-12-28T11:28:29

````
whiten 285388658.75396335
dual value 0.25143625512632634 gap 3.276800000000002e-08
cond 7123507.507299784
0 6.18e-03 1 3.64e-14 2 3.42e-25 3 1.35e-35 corr 0.05057502363728643
lambda 0.2512021274019327
min scaled eig ['-8.3e-03', '-9.0e-03', '-4.4e-02', '-3.5e-03', '-1.4e-02', '-3.8e-03', '-1.6e-02', '-3.0e-02', '-2.4e-02', '-1.1e-02', '-8.4e-03', '-1.7e-02']
size 17813 max raw X 4.0e+02
````

## ASSISTANT  2026-12-28T11:28:36

The primal solution's dual isn't accurate in weakly resolved directions. I'll correct it in the metric of `X` itself, so that positivity is preserved.

### TOOL CALL Bash  2026-12-28T11:28:41

````
command:
python3 - <<'E'
s=open('w/alldual.py').read()
a=s.index("P=np.linalg.pinv(As1"); b=s.index("mn=[]")
s=s[:a]+'''Ls=[np.linalg.cholesky(x) for x in Xr]
def Jmat():
    J=[]
    for bi,i in enumerate(S): J.append(np.einsum('pa,lpq,qb->lab',Ls[bi],bl[i][1],Ls[bi]).reshape(88,-1))
    return np.concatenate(J,1)
idx={p:q for q,p in enumerate(pos)}
def step(r):
    J=Jmat()[1:]; rf=np.array([float(x) for x in r[1:]]); mx=max(abs(rf)); n=np.linalg.norm(J,axis=1); Q_,R_=np.linalg.qr((J/n[:,None]).T); u=[email redacted](R_.T,rf/mx/n); o=0; de=np.zeros(len(num)); 
    for bi in range(len(S)):
        m=len(Ls[bi]); U=u[o:o+m*m].reshape(m,m); o+=m*m; U=(U+U.T)/2; D_=Ls[bi]@U@Ls[bi].T
        for a in range(m):
            for b in range(a,m): de[idx[bi,a,b]]=D_[a,b]
    return de,mx,np.linalg.norm(u)*mx,np.linalg.cond(R_)
for k in range(14):
    r=resid(xe); de,mx,rel,cd=step(r); print(k,'%.1e rel %.1e cond %.0e'%(mx,rel,cd),end=' | ')
    if mx<1e-33: break
    xe=[x+Fr(round(Fr(float(d))*Fr(mx)*E),E) for x,d in zip(xe,de)]
print(); lam=r[0]; print('lambda',float(lam))
'''+s[b:]
s=s.replace("end=1.5e-7","end=float(sys.argv[2])")
open('w/alldual.py','w').write(s)
E
for e in 1e-6 2e-7; do OMP_NUM_THREADS=4 timeout 80 python3 -W ignore -I w/alldual.py w $e | tail -n +2; done

description:
Correct the dual in its own metric and re-round
````

### TOOL RESULT  2026-12-28T11:28:47

````
dual value 0.25143588352128393 gap 8.192000000000005e-07
cond 7562978.448004428
0 4.1e+04 rel 2.3e-01 cond 5e+10 | 1 5.1e-11 rel 2.5e-07 cond 5e+10 | 2 5.0e-18 rel 2.6e-14 cond 5e+10 | 3 6.4e-25 rel 2.7e-21 cond 5e+10 | 4 9.5e-32 rel 2.9e-28 cond 5e+10 | 5 8.8e-39 rel 3.1e-35 cond 5e+10 | 
lambda 0.2514358853540944
min scaled eig ['3.7e-07', '2.1e-05', '1.3e-05', '8.1e-06', '1.4e-06', '4.0e-05', '6.3e-07', '2.5e-05', '3.2e-05', '4.1e-06', '6.0e-06', '4.6e-06']
size 17823 max raw X 3.8e+02
dual value 0.2514361904347703 gap 1.638400000000001e-07
cond 7174444.692358581
0 1.9e+04 rel 1.2e-01 cond 1e+11 | 1 8.1e-12 rel 4.8e-09 cond 1e+11 | 2 5.4e-20 rel 7.1e-16 cond 1e+11 | 3 1.2e-26 rel 1.7e-22 cond 1e+11 | 4 2.4e-33 rel 4.0e-29 cond 1e+11 | 5 5.4e-40 rel 9.5e-36 cond 1e+11 | 
lambda 0.25143619062311545
min scaled eig ['9.2e-08', '7.5e-06', '3.0e-06', '2.9e-06', '2.4e-07', '1.9e-05', '1.3e-07', '9.1e-06', '1.4e-05', '9.3e-07', '1.2e-06', '1.5e-06']
size 17820 max raw X 3.6e+02
````

### TOOL CALL Bash  2026-12-28T11:30:40

````
command:
date -u; cat >> notes.md <<'E'
- 11:40 UTC: w/allcert.json = rational certificate for all states, lambda=0.25143619 (run alldual.py w 2e-7). Now w/mkcert.py -> out/certificate.json (parts A,B,C) and out/verify.py. Star lemma: F*_k=(-1)^k conj F_{m-k}; tv(F*,G*)=tv(F,G)*; F**=(-1)^m F; tv(F,F*,m)=(-1)^m sum C|F|^2; T_L*=(-1)^L T_L; (2,2) covariants H*=sigma H.
E
mkdir -p out/src out/runs
cat > w/mkcert.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import json,pickle
from fractions import Fraction as Fr
from lib2 import SEL
c=json.load(open(sys.argv[1]+'/cert.json')); l=-5000
al=Fr(614244189,954408917); be=Fr(-69316,729113); a=Fr(-90340640,10583); b=Fr(70790720,31749)
A=dict(quadratic_form=[str(a-l*al),str(b-l*be),str(l)],terms=[[L,i,j,str(Fr(s0)+l*Fr(s1))] for L,i,j,s0,s1 in c['terms']])
D=pickle.load(open(sys.argv[1]+'/dualx.pkl','rb')); g,ua,ub=pickle.load(open(sys.argv[1]+'/mult.pkl','rb'))
B=dict(lambda_=[str(x) for x in D['lam']],blocks=[dict(J=k[0],sign=k[1],pairs=[list(p) for p in cv],V=[[[str(x) for x in e] for e in v] for v in D['V'][bi]],Z=[[p[1],p[2],str(x),str(y)] for p,x,y in D['Z'] if p[0]==bi]) for bi,(k,cv) in enumerate(zip(D['keys'],D['cov']))],terms=[[*t,str(x),str(y)] for t,x,y in zip(g,ua,ub)])
C=json.load(open(sys.argv[1]+'/allcert.json'))
json.dump(dict(cubics=[k for _,k in SEL],A=A,B=B,C=C),open(sys.argv[2],'w'),indent=0)
E
python3 -I w/mkcert.py w out/certificate.json; ls -la out/certificate.json
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact checker for: spin-9/2 states and anticoherence of order 3.

Run from this folder:  python3 -I verify.py        (standard library only)
All arithmetic is exact (integers, fractions, and numbers a + b*sqrt(42) with rational a, b).
Notation follows proof.md.  A polynomial in x_0..x_9 (form f) and y_0..y_9 (form g) is a dict
{packed exponents: integer}.  Three bits per variable, f first, g from bit 30 on.
"""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, lcm, isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = json.load(open(os.path.join(HERE, "certificate.json")))
T0 = time.time()
MASK = (1 << 30) - 1


# ---------------------------------------------------------------- numbers a + b*sqrt(42)
class Q42:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(self, o):
        o = o if isinstance(o, Q42) else Q42(o)
        return Q42(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return Q42(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Q42) else Q42(o)))

    def __mul__(self, o):
        o = o if isinstance(o, Q42) else Q42(o)
        return Q42(self.a * o.a + 42 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        d = self.a ** 2 - 42 * self.b ** 2
        return Q42(self.a / d, -self.b / d)

    def __eq__(self, o):
        o = o if isinstance(o, Q42) else Q42(o)
        return self.a == o.a and self.b == o.b

    def sign(self):
        """exact sign of a + b*sqrt(42)"""
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return int(a > 0 or b > 0)
        if a <= 0 and b <= 0:
            return -1
        big = a * a - 42 * b * b          # never 0 for rational a, b not both 0
        return (1 if big > 0 else -1) * (1 if a > 0 else -1)


def sgn(x):
    return x.sign() if isinstance(x, Q42) else (x > 0) - (x < 0)


def positive_definite(M):
    """exact symmetric elimination: symmetric and all pivots > 0"""
    n = len(M)
    if any(not (M[i][j] == M[j][i]) for i in range(n) for j in range(i)):
        return False
    M = [list(r) for r in M]
    for c in range(n):
        if sgn(M[c][c]) <= 0:
            return False
        iv = M[c][c].inv() if isinstance(M[c][c], Q42) else 1 / Fr(M[c][c])
        for i in range(c + 1, n):
            f = M[i][c] * iv
            for j in range(c, n):
                M[i][j] = M[i][j] - f * M[c][j]
    return True


# ---------------------------------------------------------------- transvectants
def tv_coeff(m, k, r):
    """tv(F,G,r)_w = sum_p K[w][p] F[p] G[w+r-p]"""
    M, K = m - r, k - r
    out = []
    for w in range(M + K + 1):
        row = {}
        for p in range(max(0, w + r - k), min(m, w + r) + 1):
            c = sum((-1) ** s * comb(r, s) * comb(M, p - s) * comb(K, w - p + s)
                    for s in range(r + 1) if 0 <= p - s <= M and 0 <= w - p + s <= K)
            if c:
                row[p] = Fr(c, comb(M + K, w))
        out.append(row)
    return out


def tvn(F, G, r):
    """transvectant of two lists of numbers"""
    out = []
    for w, row in enumerate(tv_coeff(len(F) - 1, len(G) - 1, r)):
        s = 0
        for p, c in row.items():
            s = s + F[p] * G[w + r - p] * c
        out.append(s)
    return out


def addmul(acc, P, R, c):
    if len(P) > len(R):
        P, R = R, P
    get = acc.get
    for k1, v1 in P.items():
        v1 = v1 * c
        for k2, v2 in R.items():
            k = k1 + k2
            acc[k] = get(k, 0) + v1 * v2


class Form:
    """binary form with polynomial coefficients comp[i]/den"""

    def __init__(self, comp, den=1):
        self.comp, self.den = comp, den


def tv(F, G, r, only=None):
    K = tv_coeff(len(F.comp) - 1, len(G.comp) - 1, r)
    d = lcm(*[c.denominator for row in K for c in row.values()])
    comp = []
    for w, row in enumerate(K):
        acc = {}
        for p, c in row.items():
            addmul(acc, F.comp[p], G.comp[w + r - p], int(c * d))
        comp.append({k: v for k, v in acc.items() if v})
    return Form(comp, F.den * G.den * d)


def swap(P):
    """exchange f and g"""
    return {(k >> 30) | ((k & MASK) << 30): v for k, v in P.items()}


def swapform(F):
    return Form([swap(p) for p in F.comp], F.den)


def pmul(P, R):
    acc = {}
    addmul(acc, P, R, 1)
    return acc


class Total:
    """rational linear combination of integer polynomials, collected over a common denominator"""

    def __init__(self):
        self.parts = []

    def add(self, P, c):
        if c:
            self.parts.append((P, Fr(c)))

    def collect(self):
        d = lcm(*[c.denominator for _, c in self.parts])
        acc = {}
        for P, c in self.parts:
            m = c.numerator * (d // c.denominator)
            for k, v in P.items():
                acc[k] = acc.get(k, 0) + m * v
        return {k: v for k, v in acc.items() if v}, d


f = Form([{1 << (3 * i): 1} for i in range(10)])
g = Form([{1 << (30 + 3 * i): 1} for i in range(10)])
N = tv(f, g, 9)                                    # N = -|psi|^2 when g = f*
TL = {L: tv(f, g, 9 - L) for L in (1, 2, 3)}
QA = {a: tv(f, f, a) for a in (0, 2, 4, 6, 8)}     # orders 18, 14, 10, 6, 2
QB = {a: swapform(F) for a, F in QA.items()}
QORD = {a: 18 - 2 * a for a in QA}
CUB = [tv(QA[a], f, c) for a, c in CERT["cubics"]]
CUBG = [swapform(F) for F in CUB]
N2 = pmul(N.comp[0], N.comp[0])
N4 = pmul(N2, N2)
N4den = N.den ** 4


def tnorm(L):
    """t_L = (-1)^L tv(T_L,T_L,2L), equal to sum binom(2L,s)|T_{L,s}|^2 when g = f*"""
    F = tv(TL[L], TL[L], 2 * L)
    return {k: (-1) ** L * v for k, v in F.comp[0].items()}, F.den


def ideal_part(terms, tot):
    """subtract sum u * ( tv(T_L, tv(A_i(f), A_j(g), c), 2L) + the same with f and g exchanged )"""
    for L in (1, 2, 3):
        use = [t for t in terms if t[0] == L]
        if not use:
            continue
        acc = [Total() for _ in range(2 * L + 1)]
        for _, i, j, u in use:
            oi, oj = len(CUB[i].comp) - 1, len(CUB[j].comp) - 1
            F = tv(CUB[i], CUBG[j], (oi + oj - 2 * L) // 2)
            assert len(F.comp) == 2 * L + 1
            for q in range(2 * L + 1):
                acc[q].add(F.comp[q], Fr(u) / F.den)
        res, dens = zip(*[a.collect() for a in acc])
        d = lcm(*dens)
        R = Form([{k: v * (d // e) for k, v in P.items()} for P, e in zip(res, dens)], d)
        W = tv(TL[L], R, 2 * L)
        tot.add(W.comp[0], Fr(-1, W.den))
        tot.add(swap(W.comp[0]), Fr(-1, W.den))


def block_forms(J, sign, pairs):
    """H_ab = tv(Q_a(f),Q_b(g),r) + sigma (-1)^r tv(Q_b(f),Q_a(g),r), order J, sigma = +1 (S) or -1 (D)"""
    assert J % 2 == 0 and sign in "SD"
    out = []
    for a, b in pairs:
        r = (QORD[a] + QORD[b] - J) // 2
        e = (-1) ** r * (1 if sign == "S" else -1)
        X, Y = tv(QA[a], QB[b], r), tv(QA[b], QB[a], r)
        d = lcm(X.den, Y.den)
        comp = []
        for p, q in zip(X.comp, Y.comp):
            acc = {k: v * (d // X.den) for k, v in p.items()}
            for k, v in q.items():
                acc[k] = acc.get(k, 0) + e * v * (d // Y.den)
            comp.append({k: v for k, v in acc.items() if v})
        assert len(comp) == J + 1
        out.append(Form(comp, d))
    return out


def gram_part(J, sign, H, X, tots, parts):
    """subtract sum_ij X_ij sigma tv(H_i,H_j,J).  parts(x) gives the rational parts of the entry x, one per total"""
    sig = 1 if sign == "S" else -1
    n = len(H)
    d = lcm(*[F.den for F in H])
    comps = [[{k: v * (d // F.den) for k, v in p.items()} for p in F.comp] for F in H]
    for z, tot in enumerate(tots):
        W = [[parts(X[i][j])[z] for j in range(n)] for i in range(n)]
        dw = lcm(*[x.denominator for r in W for x in r])
        acc = {}
        for i in range(n):
            for s in range(J // 2 + 1):            # terms s and J-s agree because X is symmetric and J is even
                Y = {}
                for j in range(n):
                    c = int(W[i][j] * dw)
                    if c:
                        for k, v in comps[j][J - s].items():
                            Y[k] = Y.get(k, 0) + c * v
                addmul(acc, comps[i][s], Y, (-1) ** s * comb(J, s) * (1 if 2 * s == J else 2))
        tot.add(acc, Fr(-sig, dw * d * d))


# ---------------------------------------------------------------- states
def star(F):
    return [F[len(F) - 1 - k] * (-1) ** k for k in range(len(F))]     # real coefficients only


def rho3(x):
    """R_ab = sum_l binom(6,l) x_{a+l} x_{b+l} for real x"""
    return [[sum((x[a + l] * x[b + l] * comb(6, l) for l in range(7)), 0) for b in range(4)] for a in range(4)]


def purity(R, norm):
    s = 0
    for a in range(4):
        for b in range(4):
            s = s + R[a][b] * R[a][b] * (comb(3, a) * comb(3, b))
    iv = norm.inv() if isinstance(norm, Q42) else 1 / Fr(norm)
    return s * iv * iv


def rank(rows):
    rows = [[Fr(v) for v in r] for r in rows]
    r = 0
    for c in range(len(rows[0])):
        q = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if q is None:
            continue
        rows[r], rows[q] = rows[q], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c]:
                m = rows[i][c] / rows[r][c]
                rows[i] = [u - m * v for u, v in zip(rows[i], rows[r])]
        r += 1
        if r == len(rows):
            break
    return r


# ---------------------------------------------------------------- claims
def claim1():
    """order 3  <=>  T_1=T_2=T_3=0  <=>  the 4x4 system, and the purity formula"""
    # a linear form in conj(x_i) x_j is a vector of length 100.  conj(x_i) = -(-1)^i g_{9-i}
    def vec(P, den):
        v = [Fr(0)] * 100
        for k, c in P.items():
            j = next(i for i in range(10) if (k >> (3 * i)) & 7)
            q = next(i for i in range(10) if (k >> (30 + 3 * i)) & 7)
            i = 9 - q                                       # g_q = (-1)^q conj(x_{9-q})
            v[10 * i + j] += Fr(c * (-1) ** q, den)
        return v
    Tv = {L: [vec(p, TL[L].den) for p in TL[L].comp] for L in TL}
    Nv = vec(N.comp[0], N.den)
    ok = Nv == [Fr(-comb(9, i)) if i == j else Fr(0) for i in range(10) for j in range(10)]
    # (a) moments.  In the coordinates x the operators J+, J-, Jz are rational, the metric is binom(9,k)
    def moments(p, q, z):
        A = [[Fr(0)] * 10 for _ in range(10)]
        for k in range(10):
            A[k][k] += z * (Fr(9, 2) - k)
            if k > 0:
                A[k - 1][k] += q * Fr(10 - k) / 2           # n_- J+ / 2
            if k < 9:
                A[k + 1][k] += p * Fr(k + 1) / 2            # n_+ J- / 2
        P, res = A, []
        for _ in range(3):
            res.append([comb(9, i) * P[i][j] for i in range(10) for j in range(10)])
            P = [[sum(P[i][l] * A[l][j] for l in range(10) if A[l][j]) for j in range(10)] for i in range(10)]
        return res
    pts = []
    for a in range(-4, 5):
        for b in (1, 2, 3, -5):
            z = Fr(a, 3)
            pts.append((Fr(b), (1 - z * z) / b, z))         # n_+ n_- + z^2 = 1
    mono = [[p ** a * q ** b * z ** c for a in range(4) for b in range(4 - a) for c in range(4 - a - b)] for p, q, z in pts]
    ok &= rank(mono) == 16                                  # the points determine degree <= 3 on the quadric
    F = [moments(*n) for n in pts]
    for t in (1, 2, 3):
        diff = [[u - v for u, v in zip(F[i][k], F[0][k])] for k in range(t) for i in range(1, len(pts))]
        T = [v for L in range(1, t + 1) for v in Tv[L]]
        d = t * (t + 2)
        ok &= rank(T) == d and rank(diff) == d and rank(T + diff) == d
    # (b) the finite system: R_ab - delta_ab |psi|^2/(4 binom(3,a))
    S = []
    for a in range(4):
        for b in range(4):
            v = [Fr(0)] * 100
            for l in range(7):
                v[10 * (b + l) + a + l] += comb(6, l)
            if a == b:
                v = [u + w / (4 * comb(3, a)) for u, w in zip(v, Nv)]
            S.append(v)
    T = [v for L in (1, 2, 3) for v in Tv[L]]
    ok &= rank(S) == 15 and rank(S + T) == 15
    # (c) purity: sum binom(3,a)binom(3,b) R_ab R_ba = N^2/4 + (9/10) t_1 + (3/2) t_2 + t_3
    tot = Total()
    for a in range(4):
        for b in range(4):
            def R(a, b):
                return {(1 << (3 * (a + l))) + (1 << (30 + 3 * (9 - b - l))): -comb(6, l) * (-1) ** (b + l) for l in range(7)}
            tot.add(pmul(R(a, b), R(b, a)), comb(3, a) * comb(3, b))
    tot.add(N2, Fr(-1, 4 * N.den ** 2))
    for L, c in PUR.items():
        P, d = tnorm(L)
        tot.add(P, -c / d)
    ok &= not tot.collect()[0]
    return ok


PUR = {1: Fr(9, 10), 2: Fr(3, 2), 3: Fr(1)}


def identityA(terms, form):
    s = QA[0]
    h1, h2 = tv(s, QA[2], 11), tv(s, QA[4], 9)
    k1, k2 = swapform(h1), swapform(h2)
    tot = Total()
    tot.add(N4, Fr(1, N4den))
    for (x, y), c in (((h1, k1), form[0]), ((h1, k2), form[1]), ((h2, k1), form[1]), ((h2, k2), form[2])):
        W = tv(x, y, 10)
        tot.add(W.comp[0], -c / W.den)
    ideal_part(terms, tot)
    return tot


def claim2():
    """|psi|^8 = negative definite form in (h1,h2), modulo T_1,T_2,T_3"""
    A = CERT["A"]
    p, q, l = [Fr(v) for v in A["quadratic_form"]]
    neg = positive_definite([[-p, -q], [-q, -l]])
    tot = identityA(A["terms"], (p, q, l))
    ok = not tot.collect()[0]
    # negative control: a changed multiplier must break the identity
    bad = [list(t) for t in A["terms"]]
    bad[0][3] = str(Fr(bad[0][3]) + 1)
    ctrl = bool(identityA(bad, (p, q, l)).collect()[0])
    print(f"  quadratic form negative definite: {neg}, identity exact: {ok}, changed multiplier rejected: {ctrl}")
    return neg and ok and ctrl


LAM2 = Q42(Fr(71, 3969), Fr(-10, 3969))
A3MAX2 = Q42(Fr(11623, 11907), Fr(40, 11907))


def claim3():
    """order 2 implies t_3 >= LAM2 N^2, equality for Psi_-"""
    B = CERT["B"]
    lam = Q42(*B["lambda_"])
    ok = lam == LAM2
    ta, tb = Total(), Total()
    t3, d3 = tnorm(3)
    ta.add(pmul(t3, N2), Fr(1, d3 * N.den ** 2))
    ta.add(N4, -lam.a / N4den)
    tb.add(N4, -lam.b / N4den)
    pd = True
    for b in B["blocks"]:
        V = [[Q42(*x) for x in v] for v in b["V"]]
        n, m = len(V), len(b["pairs"])
        Z = [[None] * n for _ in range(n)]
        for i, j, x, y in b["Z"]:
            Z[i][j] = Z[j][i] = Q42(x, y)
        pd &= positive_definite(Z)
        ZV = [[sum((Z[i][k] * V[k][j] for k in range(n)), Q42(0)) for j in range(m)] for i in range(n)]
        X = [[sum((V[k][i] * ZV[k][j] for k in range(n)), Q42(0)) for j in range(m)] for i in range(m)]
        gram_part(b["J"], b["sign"], block_forms(b["J"], b["sign"], b["pairs"]), X, (ta, tb), lambda x: (x.a, x.b))
    assert all(t[0] in (1, 2) for t in B["terms"])
    ideal_part([t[:4] for t in B["terms"]], ta)
    ideal_part([t[:3] + [t[4]] for t in B["terms"]], tb)
    ra, rb = ta.collect()[0], tb.collect()[0]
    ident = not ra and not rb
    # the extremal state Psi_-: x_0 = x_9 = 1, x_3 = x_6 = -1/sqrt(42)  (norm^2 = 6)
    x = [Q42(0)] * 10
    x[0] = x[9] = Q42(1)
    x[3] = x[6] = Q42(0, Fr(-1, 42))
    y = star(x)
    zero = all(v == 0 for L in (1, 2) for v in tvn(x, y, 9 - L))
    notthree = any(not (v == 0) for v in tvn(x, y, 6))
    pur = purity(rho3(x), Q42(6))
    A3 = (Q42(1) - pur) * Fr(4, 3)
    att = A3 == A3MAX2 and (Q42(1) - lam * Fr(4, 3)) == A3MAX2
    print(f"  multipliers positive definite: {pd}, identity exact: {ident}, Psi_- has order 2: {zero}, "
          f"order 3 rejected: {notthree}, value attained: {att}")
    return ok and pd and ident and zero and notthree and att


LAM3 = Fr(251436, 10 ** 6)


def claim4():
    """Tr rho_3^2 >= 0.251436 for every normalised state, and a state with A_3 > 0.99808495"""
    C = CERT["C"]
    E = 1 << C["den_log2"]
    tot = Total()
    tot.add(N4, (Fr(1, 4) - LAM3) / N4den)
    for L, c in PUR.items():
        P, d = tnorm(L)
        tot.add(pmul(P, N2), c / (d * N.den ** 2))
    pd = True
    for b in C["blocks"]:
        n = len(b["pairs"])
        it = iter(b["X"])
        X = [[None] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                X[i][j] = X[j][i] = Fr(int(next(it)), E)
        pd &= positive_definite(X)
        gram_part(b["J"], b["sign"], block_forms(b["J"], b["sign"], b["pairs"]), X, (tot,), lambda x: (x,))
    # what is left is slack*N^4 + tiny.  Choose slack = rational, bound the tiny rest by the sum of |coefficients|
    rest, d = tot.collect()
    key = max(N4, key=lambda k: abs(N4[k]))
    slack = Fr(rest.get(key, 0), d) / Fr(N4[key], N4den)
    slack = Fr(int(slack * 10 ** 12), 10 ** 12)
    tot2 = Total()
    tot2.add(rest, Fr(1, d))
    tot2.add(N4, -slack / N4den)
    tiny, d2 = tot2.collect()
    err = Fr(sum(abs(v) for v in tiny.values()), d2)
    good = pd and slack > err
    # a rational state in the same family: x_0 = x_9 = 1, x_3 = x_6 = -c
    c = Fr(1495, 10000)
    x = [Fr(0)] * 10
    x[0] = x[9] = Fr(1)
    x[3] = x[6] = -c
    pur = purity(rho3(x), 2 + 168 * c * c)
    A3 = Fr(4, 3) * (1 - pur)
    low = A3 > Fr(99808495, 10 ** 8)
    up = Fr(4, 3) * (1 - LAM3) < Fr(99808534, 10 ** 8)
    print(f"  multipliers positive definite: {pd}, slack {float(slack):.3e} > remainder bound {float(err):.3e}: {slack > err}, "
          f"upper value < 0.99808534: {up}, attained > 0.99808495: {low} ({float(A3):.12f})")
    return good and low and up


def claim5():
    """the published states: Eq. (65) of arXiv:1909.08355 and Psi_+"""
    # Eq. (65): weights 13/64 at m=-9/2, 15/32 at m=-1/2, 21/64 at m=7/2.  Levels differ by 4, so R is diagonal
    w = {9: Fr(13, 64), 5: Fr(15, 32), 1: Fr(21, 64)}
    X2 = {k: v / comb(9, k) for k, v in w.items()}
    diag = [sum(comb(6, l) * X2.get(a + l, 0) for l in range(7)) for a in range(4)]
    A3 = Fr(4, 3) * (1 - sum((comb(3, a) * diag[a]) ** 2 for a in range(4)))
    two = [sum(comb(7, l) * X2.get(a + l, 0) for l in range(8)) for a in range(3)]
    order2 = two == [Fr(1, 3 * comb(2, a)) for a in range(3)]
    less = (A3MAX2 - Q42(A3)).sign() > 0
    x = [Q42(0)] * 10
    x[0] = x[9] = Q42(1)
    x[3] = x[6] = Q42(0, Fr(1, 42))
    y = star(x)
    plus2 = all(v == 0 for L in (1, 2) for v in tvn(x, y, 9 - L))
    Aplus = (Q42(1) - purity(rho3(x), Q42(6))) * Fr(4, 3)
    print(f"  Eq. (65) state: order 2 {order2}, A_3 = {A3}, below the maximum: {less}. Psi_+: order 2 {plus2}, "
          f"below: {(A3MAX2 - Aplus).sign() > 0}")
    return order2 and A3 == Fr(2347, 2352) and less and plus2 and (A3MAX2 - Aplus).sign() > 0


def controls():
    # spin 3 octahedron state u^5 v - u v^5: order 3 exists there, and the same transvectant test finds it
    x = [Fr(0)] * 7
    x[1], x[5] = Fr(1), Fr(-1)
    y = star(x)
    a = all(v == 0 for L in (1, 2, 3) for v in tvn(x, y, 6 - L)) and tvn(x, y, 6)[0] != 0
    b = any(v != 0 for v in tvn(x, y, 2))                   # and it does not have order 4
    c = not positive_definite([[Fr(1), Fr(2)], [Fr(2), Fr(1)]])
    d = not positive_definite([[Q42(-6, 1), Q42(0)], [Q42(0), Q42(6, -1)]])   # 6 - sqrt(42) < 0
    print(f"CONTROLS: spin-3 order-3 state recognised {a}, its order 4 rejected {b}, indefinite matrices rejected {c and d}")
    return a and b and c and d


if __name__ == "__main__":
    TEXT = {
        1: "order 3 is equivalent to T_1=T_2=T_3=0 and to the 4x4 system, purity formula exact",
        2: "exact identity: |psi|^8 is a negative definite form modulo T_1,T_2,T_3 (no order-3 state)",
        3: "order-2 states satisfy A_3 <= (11623+40 sqrt(42))/11907 < 1, attained by Psi_-",
        4: "every state satisfies A_3 < 0.99808534, and some state has A_3 > 0.99808495",
        5: "the state of Eq. (65) in arXiv:1909.08355 has A_3 = 2347/2352, below the maximum of claim 3",
    }
    res = [controls()]
    for i, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        ok = bool(fn())
        res.append(ok)
        print(f"CLAIM {i}: {'PASS' if ok else 'FAIL'}  {TEXT[i]}", flush=True)
        print(f"  [{time.time() - T0:.0f} s]", file=sys.stderr, flush=True)
    print("ALL PASS" if all(res) else "FAILED")
    sys.exit(0 if all(res) else 1)
E
cd out && time timeout 280 python3 -I verify.py > check_output.txt 2> ../w/ver.err; tail -5 ../w/ver.err; cat check_output.txt; cd ..

description:
Assemble certificates, write the exact checker and run it
````

### TOOL RESULT  2026-12-28T11:30:47

````
Mon Dec 28 11:30:40 UTC 2026
-rw-rw-r-- 1 user user 115101 Dec 28 11:30 out/certificate.json

real	0m6.766s
user	0m6.631s
sys	0m0.131s
  [0 s]
  [1 s]
  [4 s]
  [7 s]
  [7 s]
CONTROLS: spin-3 order-3 state recognised True, its order 4 rejected True, indefinite matrices rejected True
CLAIM 1: PASS  order 3 is equivalent to T_1=T_2=T_3=0 and to the 4x4 system, purity formula exact
  quadratic form negative definite: True, identity exact: True, changed multiplier rejected: True
CLAIM 2: PASS  exact identity: |psi|^8 is a negative definite form modulo T_1,T_2,T_3 (no order-3 state)
  multipliers positive definite: True, identity exact: True, Psi_- has order 2: True, order 3 rejected: True, value attained: True
CLAIM 3: PASS  order-2 states satisfy A_3 <= (11623+40 sqrt(42))/11907 < 1, attained by Psi_-
  multipliers positive definite: True, slack 1.906e-07 > remainder bound 7.934e-03: False, upper value < 0.99808534: True, attained > 0.99808495: False (0.998084946098)
CLAIM 4: FAIL  every state satisfies A_3 < 0.99808534, and some state has A_3 > 0.99808495
  Eq. (65) state: order 2 True, A_3 = 2347/2352, below the maximum: True. Psi_+: order 2 True, below: True
CLAIM 5: PASS  the state of Eq. (65) in arXiv:1909.08355 has A_3 = 2347/2352, below the maximum of claim 3
FAILED
````

### TOOL CALL Bash  2026-12-28T11:30:53

````
command:
sed -i 's/- 1[12]:\([0-9]*\) UTC: w\/allcert/- (11:29) w\/allcert/' notes.md
python3 -c "
import math
from fractions import Fraction as F
c=math.tan(0.9404455666287587)/84**.5; print(c, F(c).limit_denominator(2000))"
python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("slack = Fr(int(slack * 10 ** 12), 10 ** 12)","slack = Fr(int(slack * 10 ** 60), 10 ** 60)")
open('out/verify.py','w').write(s)
E
grep -n "1495" out/verify.py

description:
Compute the optimal ratio and refine slack rounding
````

### TOOL RESULT  2026-12-28T11:30:53

````
0.14953557460445024 291/1946
473:    c = Fr(1495, 10000)
````

### TOOL CALL Bash  2026-12-28T11:31:07

````
command:
sed -i 's/c = Fr(1495, 10000)/c = Fr(149536, 10 ** 6)/' out/verify.py
cd out && python3 -I verify.py > check_output.txt 2> ../w/ver.err; echo exit $?; cut -c1-330 check_output.txt; cd ..
cat > out/src/independent_test.py <<'E'
#!/usr/bin/env python3
"""Floating-point test of the final statements with code that shares nothing with verify.py (angular momentum matrices,
partial trace over qubits).  usage: python3 independent_test.py   (numpy, scipy)"""
import numpy as np
from itertools import product
from math import comb, sqrt
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize
j = 4.5
m = j - np.arange(10)
Jz = np.diag(m).astype(complex)
Jp = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex)
Jx, Jy = (Jp + Jp.T) / 2, (Jp - Jp.T) / 2j
DIR = np.random.default_rng(0).normal(size=(24, 3)); DIR /= np.linalg.norm(DIR, axis=1)[:, None]
OPS = [[np.linalg.matrix_power(n[0] * Jx + n[1] * Jy + n[2] * Jz, k) for n in DIR] for k in (1, 2, 3)]
def state(x):
    p = x[:10] + 1j * x[10:]
    return p / np.linalg.norm(p)
def spread(p, k):
    v = np.array([(p.conj() @ O @ p).real for O in OPS[k - 1]])
    return v - v.mean()
# full 2^9 vector, partial trace onto three qubits
IDX = np.array([sum(b) for b in product((0, 1), repeat=9)]); W = np.array([1 / sqrt(comb(9, k)) for k in IDX])
def A3(p):
    v = (p[IDX] * W).reshape(8, 64)
    r = v @ v.conj().T
    return 4 / 3 * (1 - np.trace(r @ r).real)
def job(seed):
    rng = np.random.default_rng(seed)
    a = A3(state(rng.normal(size=20)))
    q = minimize(lambda x: -A3(state(x)), rng.normal(size=20), tol=1e-13)
    s = least_squares(lambda x: np.concatenate([spread(state(x), 1), spread(state(x), 2), [np.linalg.norm(x) - 1]]), rng.normal(size=20), xtol=1e-15, ftol=1e-15, gtol=1e-15)
    t = least_squares(lambda x: np.concatenate([spread(state(x), k) for k in (1, 2, 3)]), rng.normal(size=20))
    return a, -q.fun, A3(state(s.x)) if s.cost < 1e-22 else np.nan, t.cost
if __name__ == "__main__":
    with Pool(12) as pool:
        R = np.array(pool.map(job, range(240), chunksize=4))
    B2, B4 = (11623 + 40 * sqrt(42)) / 11907, 0.99808534
    psi = np.zeros(10, complex); psi[0] = psi[9] = 6 ** -.5; psi[3] = psi[6] = -3 ** -.5
    print("Psi_-: moment spreads k=1,2,3", ["%.1e" % abs(spread(psi, k)).max() for k in (1, 2, 3)], "A_3 %.12f, formula %.12f" % (A3(psi), B2))
    e = np.zeros(10, complex); e[9] = sqrt(13) / 8; e[5] = np.exp(.7j) * sqrt(15 / 32); e[1] = -sqrt(21) / 8
    print("Eq. (65): spreads", ["%.1e" % abs(spread(e, k)).max() for k in (1, 2, 3)], "A_3 %.12f, 2347/2352 = %.12f" % (A3(e), 2347 / 2352))
    print("random states: max A_3 %.8f" % R[:, 0].max(), "| maximised over all states: %.12f (bound %.8f)" % (R[:, 1].max(), B4))
    o = R[:, 2][~np.isnan(R[:, 2])]
    print("random order-2 states: %d found, max A_3 %.10f (bound %.10f)" % (len(o), o.max(), B2))
    print("search for order 3: smallest residual %.3e in 240 starts" % R[:, 3].min())
    assert R[:, :2].max() < B4 and o.max() <= B2 + 1e-12 and R[:, 3].min() > 1e-4
    print("all statements consistent")
E
time OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/independent_test.py | tee out/runs/independent_test.log

description:
Rerun the checker and test statements with independent code
````

### TOOL RESULT  2026-12-28T11:31:54

````
exit 0
CONTROLS: spin-3 order-3 state recognised True, its order 4 rejected True, indefinite matrices rejected True
CLAIM 1: PASS  order 3 is equivalent to T_1=T_2=T_3=0 and to the 4x4 system, purity formula exact
  quadratic form negative definite: True, identity exact: True, changed multiplier rejected: True
CLAIM 2: PASS  exact identity: |psi|^8 is a negative definite form modulo T_1,T_2,T_3 (no order-3 state)
  multipliers positive definite: True, identity exact: True, Psi_- has order 2: True, order 3 rejected: True, value attained: True
CLAIM 3: PASS  order-2 states satisfy A_3 <= (11623+40 sqrt(42))/11907 < 1, attained by Psi_-
  multipliers positive definite: True, slack 1.906e-07 > remainder bound 2.265e-30: True, upper value < 0.99808534: True, attained > 0.99808495: True (0.998084955767)
CLAIM 4: PASS  every state satisfies A_3 < 0.99808534, and some state has A_3 > 0.99808495
  Eq. (65) state: order 2 True, A_3 = 2347/2352, below the maximum: True. Psi_+: order 2 True, below: True
CLAIM 5: PASS  the state of Eq. (65) in arXiv:1909.08355 has A_3 = 2347/2352, below the maximum of claim 3
ALL PASS
Psi_-: moment spreads k=1,2,3 ['5.2e-17', '3.6e-15', '2.4e+00'] A_3 0.997919679847, formula 0.997919679847
Eq. (65): spreads ['1.3e-16', '3.6e-15', '3.5e+00'] A_3 0.997874149660, 2347/2352 = 0.997874149660
random states: max A_3 0.96982980 | maximised over all states: 0.998084955768 (bound 0.99808534)
random order-2 states: 240 found, max A_3 0.9965265605 (bound 0.9979196798)
search for order 3: smallest residual 2.814e+00 in 240 starts
all statements consistent

real	0m40.217s
user	7m16.254s
sys	0m0.292s
````

### TOOL CALL Bash  2026-12-28T11:32:04

````
command:
cat >> notes.md <<'E'
- 11:36 UTC: out/verify.py passes (7 s), 5 claims; out/src/independent_test.py agrees. Left: prior search again, proof.md, README, summary.json, log, sources, self-review list.
E
T=/TOOLS
(python3 -I $T/list_issues.py PC-11773; python3 -I $T/list_issues.py PC-9011773 --comments 11773 | wc -l) 2>&1 | tail -5 &
python3 -I $T/list_citing.py 1909.08355 --grep anticoheren,unpolarized,spin,rotosensor 2>&1 | head -40 > w/cit1.txt &
python3 -I $T/list_citing.py 2106.11680 --grep anticoheren,unpolarized,spin,purity 2>&1 | head -40 > w/cit2.txt &
wait; cut -c1-170 w/cit1.txt; echo ---; cut -c1-170 w/cit2.txt
echo; sed -n 8075,8118p dl/ucm/t.txt | grep -n -i -B1 -A2 "conjecture" | cut -c1-200
python3 -I $T/read_paper.py 2106.11680 --lines 1018-1030 | cut -c1-500
python3 -I $T/read_paper.py 1909.08355 --grep "largest" | cut -c1-260 | head

description:
Recheck issues, citations and the quoted source lines
````

### TOOL CALL WebSearch  2026-12-28T11:32:05

````
query:
spin-9/2 anticoherent state order 3 does not exist proof maximal A_3 measure of anticoherence j=9/2 order 2 optimal state

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:32:06

````
query:
minimum purity three-qubit reduced state symmetric nine-qubit pure states bound semidefinite hierarchy anticoherent "9/2" 2026 github.io OR zenodo OR thesis

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:32:07

````
query:
invariant sum of squares transvectants binary forms nonexistence unpolarized states "third-order" nine photons maximally unpolarized quantum states proof

mode:
standard
````

### TOOL RESULT  2026-12-28T11:32:50

````
0 issue(s) name PC-11773
1
[1]   Done                    ( python3 -I $T/list_issues.py PC-11773; python3 -I $T/list_issues.py PC-9011773 --comments 11773 | wc -l ) 2>&1 | tail -5
[2]-  Done                    python3 -I $T/list_citing.py 1909.08355 --grep anticoheren,unpolarized,spin,rotosensor 2>&1 | head -40 > w/cit1.txt
[3]+  Done                    python3 -I $T/list_citing.py 2106.11680 --grep anticoheren,unpolarized,spin,purity 2>&1 | head -40 > w/cit2.txt
== public issues that name 1909.08355: 0
== papers that cite 1909.08355: 0, 0 with anticoheren/unpolarized/spin/rotosensor
---
== public issues that name 2106.11680: 1
  #11773 2026-12-28  [New problem] Can a spin-9/2 state have isotropic moments through third order?  type:problem,needs-review
== papers that cite 2106.11680 (INSPIRE only, the list can be incomplete, so add a web search for the title): 17, 7 with anticoheren/unpolarized/spin/purity
  2026-11-30  A Lieb--Mattis theorem for Liouvillian decay spectra of isotropic spin jumps  2611.41172
  2026-05-28  Total, quantum, and classical measures of anticoherence for mixed spin states  2605.29436
  2025-09-30  Bridging Concepts of Quantumness: Phase-space, Entanglement and Anticoherence in Spin Systems  
  2025-06-18  Dynamical decoupling of interacting spins through group factorization  2506.15382
  2025-05-09  Coherent generation and protection of anticoherent spin states  2505.06154
  2024-11-12  Spin entanglement in antiferromagnetic spin-1 Bose-Einstein condensates  2411.07637
  2024-04-23  Quantum metrology of rotations with mixed spin states  2404.15548

25-                constellations with six different abstract symmetry groups that                      symmetric’ fashion has a long history and many different
26:                are second-order unpolarized, but we conjecture that no third-                       solutions depending on the cost function one tries to optimize
27-                order unpolarized constellations exist. The constellations                           [5, 6]. Here, we shall only discuss a few of the formulations:
28-                differ in how the aggregated multipole strength                             ()92     spherical t-designs [33–35], the Thomson problem [36–39]
 1018: $4$
 1019: $3$
 1020: $\begin{array}[]{l}\rule[0.0pt]{0.0pt}{15.0pt}|\psi\rangle=\frac{\sqrt{\frac{5}{6}}}{2}\left(\left|4,4\right\rangle+\left|4,-4\right\rangle\right)+\frac{\sqrt{\frac{7}{3}}}{2}\left|4,0\right\rangle\\
 1021: \rho_{00}=\frac{1}{3},\,\rho_{4-4}=\frac{7}{6}\sqrt{\frac{5}{143}},\,\rho_{40}=\frac{7}{3}\sqrt{\frac{7}{286}},\,\rho_{6-4}=\frac{1}{3}\sqrt{\frac{35}{22}},\,\rho_{60}=-\frac{1}{3}\sqrt{\frac{5}{11}},\,\rho_{8-8}=\frac{5}{24},\,\rho_{8-4}=\frac{1}{12}\sqrt{\frac{35}{13}},\\
 1022: \rho_{80}=\frac{1}{4}\sqrt{\frac{55}{26}}\rule[-9.0pt]{0.0pt}{9.0pt}\end{array}$
 1023: 
 1024: $9/2$
 1025: $3$
 1026: $\begin{array}[]{l}\rule[0.0pt]{0.0pt}{15.0pt}|\psi\rangle=\frac{1}{\sqrt{6}}\left(\left|\tfrac{9}{2},\tfrac{9}{2}\right\rangle+\left|\tfrac{9}{2},-\tfrac{9}{2}\right\rangle\right)-\frac{1}{\sqrt{3}}\left(\left|\tfrac{9}{2},\tfrac{3}{2}\right\rangle+\left|\tfrac{9}{2},-\tfrac{3}{2}\right\rangle\right)\\
 1027: \rho_{00}=\frac{1}{\sqrt{10}},\,\rho_{3-3}=\frac{10\sqrt{429}-3\sqrt{2002}}{1287},\,\rho_{40}=\frac{4}{\sqrt{715}},\,\rho_{5-3}=-\frac{1}{117}\left(6\sqrt{26}+\sqrt{273}\right),\,\rho_{6-6}=-\frac{1}{\sqrt{30}},\\
 1028: \rho_{60}=\frac{1}{2}\sqrt{\frac{5}{33}},\,\rho_{7-3}=-\frac{5\sqrt{3}-2\sqrt{14}}{\sqrt{2431}},\,\rho_{8-6}=-\frac{1}{3}\sqrt{\frac{7}{10}},\,\rho_{80}=-\frac{1}{6}\sqrt{\frac{55}{13}},\,\rho_{9-9}=\frac{1}{6},\,\rho_{9-3}=-\frac{\sqrt{2}+2\sqrt{21}}{3\sqrt{221}}\rule[-9.0pt]{0.0pt}{9.0pt}\end{array}$
 1029: 
 1030: $5$
  150: is the largest integer smaller than or equal to $j$. The main challenge is to
  920: state with the largest measure of $2$-anticoherence, that is given
 1101: The anticoherent states of order $t=2$ with the largest $\mathcal{A}_{3}$
 1110: Among these states
[... 125 more characters cut ...]
````

### TOOL RESULT  2026-12-28T11:32:56

````
Web search results for query: "spin-9/2 anticoherent state order 3 does not exist proof maximal A_3 measure of anticoherence j=9/2 order 2 optimal state"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1509.08300"},{"title":"orbi.uliege.be","url":"https://orbi.uliege.be/bitstream/2268/188553/1/PhysRevA.92.052333.pdf"},{"title":"Anticoherence measures for pure spin states","url":"https://arxiv.org/pdf/1707.01246"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.29436"},{"title":"uliege.be","url":"https://orbi.uliege.be/bitstream/2268/183348/2/abstract.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1610.05841"},{"title":"Quantum metrology of rotations with mixed spin states","url":"https://arxiv.org/pdf/2404.15548"},{"title":"Coherent Generation and Protection of Anticoherent Spin States","url":"https://arxiv.org/pdf/2505.06154"},{"title":"Symmetric Resourceful Steady States via Non-Markovian Dissipation","url":"https://arxiv.org/pdf/2603.20091"},{"title":"Anticoherent Subspaces","url":"https://arxiv.org/pdf/1610.05841"}]

The search didn't turn up a proof that no order-3 anticoherent pure state exists for j = 9/2, or a result on the maximal anticoherence order for that spin. The results cover the general framework, not that specific case.

- **Definition:** A spin-j state is t-anticoherent when its moments of the spin component along any direction are the same up to order t. This motivates the following definition [16]: a spin-j state |ψj〉 is said to be anticoherent to order t (or t-anticoherent) if 〈(J · n)k〉 is independent of the unit vector n for k = 1, . . . , t.
- **Existence in general:** One paper reports that construct infinite families of anticoherent states with point-group symmetry of their Majorana points, showing that anticoherent states do exist to arbitrary order. This is a general existence result, not a statement about j = 9/2.
- **Pure-state order-2 example:** A spin-2 "tetrahedron" state achieves anticoherence to order 2. That paper is about small spins, so it doesn't settle j = 9/2.
- **Symmetry-based bounds:** One source says a mixed state whose symmetry group contains the octahedral group is 3-anticoherent, and one whose symmetry group contains the icosahedral group is 5-anticoherent. A mixed spin state whose symmetry group contains D2, T, O, or I is respectively 1-, 2-, 3-, or 5-anticoherent. These are sufficient conditions, and the source concerns mixed states, so they don't answer the pure-state question.

For a definitive answer on j = 9/2, you'd need a paper that classifies pure spin-9/2 states by anticoherence order, such as the Baguette–Bastin–Martin work on anticoherence or the Majorana-point analyses. I didn't confirm either of those in this search, so treat them as leads to check, not verified results.


````

### TOOL RESULT  2026-12-28T11:32:56

````
Web search results for query: "minimum purity three-qubit reduced state symmetric nine-qubit pure states bound semidefinite hierarchy anticoherent "9/2" 2026 github.io OR zenodo OR thesis"

Links: [{"title":"On the one-particle reduced density matrices of a pure three-qutrit quantum state","url":"https://ar5iv.labs.arxiv.org/html/quant-ph/0309186"},{"title":"arxiv.org","url":"https://arxiv.org/abs/quant-ph/0309186v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1002.2820"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1211.4118"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/quant-ph/0309186"},{"title":"Quantum channels and some absolute properties of quantum states","url":"https://arxiv.org/pdf/2304.00711"},{"title":"Geometric picture for SLOCC classification of pure permutation symmetric three-qubit states","url":"https://arxiv.org/pdf/2204.09586"},{"title":"The most entangled states of four and seven qubits","url":"https://arxiv.org/pdf/2611.05757"},{"title":"Construction and Characterization of Symmetrical States for Multiqubit Systems","url":"https://arxiv.org/pdf/quant-ph/0301083"},{"title":"Geometric picture for SLOCC classification of pure permutation symmetric three-qubit states","url":"https://arxiv.org/pdf/2208.03024"}]

The search didn't turn up the nine-qubit result you're after. None of the hits covers symmetric nine-qubit states, a "9/2" value, or a semidefinite hierarchy, and no GitHub Pages, Zenodo, or thesis pages came up. I ran the query without the OR operators.

The closest match is a 2026 arXiv paper on the most entangled four- and seven-qubit states. It gives a purity minimum for three-qubit reduced states of seven-qubit pure states, obtained with five-copy positivity certificates, and it reports that the minimiser is an icosahedral state. That is a seven-qubit result, so it is only a methodological analogue for your nine-qubit question. Every pure seven-qubit state satisfies π3(ψ) ≥ 121/917, with equality for the icosahedral state (equivalent under local unitaries and permutations of the qubits).

Other hits are only tangential:
- A 2013 arXiv paper on multipartite entanglement and symmetric states (arXiv 1211.4118) shows symmetric states cannot have all maximally mixed k-qubit reductions with k > 1.
- Papers on three-qubit symmetric states (arXiv 2204.09586 and 2208.03024) classify them under SLOCC by Majorana spinor count, which may be useful background for symmetric-state methods.

For the nine-qubit bound, I'd search for the Majorana or permutation-symmetric reduced-state literature directly, or check arXiv for the seven-qubit paper's references.


````

### TOOL RESULT  2026-12-28T11:32:56

````
Web search results for query: "invariant sum of squares transvectants binary forms nonexistence unpolarized states "third-order" nine photons maximally unpolarized quantum states proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0502542v1"},{"title":"Invariant of a binary form","url":"https://www.wikipedia.org/wiki/Binary_quantic"},{"title":"The Bipartite Brill–Gordan Locus and angular momentum","url":"https://ar5iv.labs.arxiv.org/html/math/0502542"},{"title":"Quadratic involutions","url":"https://ar5iv.arxiv.org/html/1008.3117"},{"title":"The higher transvectants are redundant","url":"https://ar5iv.arxiv.org/html/0801.1533"},{"title":"Sequential generation of Polynomial Invariants and N-body non-local correlations","url":"https://arxiv.org/pdf/1404.7445"},{"title":"Transvectant","url":"https://en.wikipedia.org/wiki/Transvectant"},{"title":"9933 pdf","url":"https://www.gutenberg.org/files/9933/9933-pdf.pdf"},{"title":"On the quadratic invariant of binary sextics","url":"https://arxiv.org/pdf/1504.07998"},{"title":"Lectures on Quantum Tensor Networks","url":"https://arxiv.org/pdf/1912.10049"}]

The search didn't turn up a source on the specific claim, that no sum-of-squares invariant exists for maximally unpolarized nine-photon states. The results cover the surrounding invariant theory, and the most relevant items are these:

- **Bipartite Brill–Gordan locus paper (Abdesselam and Chipalkatti):** The proof crucially relies on the nonvanishing of certain 3j-symbols from the quantum theory of angular momentum. It also reduces a key case to a problem about transvectants of binary forms. This is the closest match to the query's method, though it concerns a different locus rather than unpolarized states.
- **"The higher transvectants are redundant" (same authors):** This paper uses the Cauchy exact sequence of SL2-representations, and the notion of a 9-j symbol from the quantum theory of angular momentum. The 9-j symbol is relevant to the nine-photon setting.
- **Wikipedia on transvectants:** The source states the First Fundamental Theorem, that all polynomial covariants and invariants of any system of binary forms can be expressed as linear combinations of iterated transvectants.
- **Sequential generation of invariants (arXiv 1404.7445):** This paper links binary-form transvectants to N-qubit invariants, which is the quantum-information connection the query needs.

I did not find a source stating the nonexistence result itself or a proof of it for third-order, nine-photon states. A follow-up search aimed at the quantum-information literature (for example, "maximally unpolarized photon states" or "Brill–Gordan locus quantum states") would be the next step.


````

## ASSISTANT  2026-12-28T11:33:00

A very recent paper (arXiv:2611.05757) uses multi-copy positivity certificates for seven qubits. It's the closest method, so I'm opening it and checking whether it touches spin 9/2.

### TOOL CALL Bash  2026-12-28T11:33:03

````
command:
T=/TOOLS
python3 -I $T/read_paper.py 2611.05757 | cut -c1-1800 | head -50
for w in symmetric "nine" "spin" "anticoheren" "copies"; do echo "== $w"; python3 -I $T/read_paper.py 2611.05757 --grep $w | cut -c1-260 | head -7; done
for p in 2404.15548 2505.06154 2605.29436 1503.03446; do echo "== $p"; python3 -I $T/read_paper.py $p --grep "9/2" | cut -c1-240 | head -5; done
grep -n "2347\|11623\|0\.9979\|0\.9980" dl/denis/t.txt dl/ucm/t.txt | head
python3 -I $T/list_citing.py 2611.05757 --grep qubit,entangled | cut -c1-160 | head -8

description:
Inspect the closest methodological paper and related papers
````

### TOOL CALL WebSearch  2026-12-28T11:33:03

````
query:
"anticoherence" OR "anticoherent" pure spin states maximal purity threshold N=9 t=3 "A_3" maximum over all states certificate December 2026

mode:
extended
````

### TOOL RESULT  2026-12-28T11:33:18

````
cache file: /PAPERS/2611.05757.txt (3585 lines)
# The most entangled states of four and seven qubits

arXiv:2611.05757 (fetched 2026-12-25)

## Abstract

Pure states of four and seven qubits cannot be maximally entangled across every balanced bipartition; we determine how entangled they can be on average. For four qubits we prove the conjecture of Higuchi and Sudbery: the mean von Neumann entropy of the three $2|2$ cuts is at most $1+\tfrac12\log_2 3$ bits, with equality exactly on the local-unitary orbits of their state $M_4$ and its complex conjugate. For seven qubits the mean purity of the 35 balanced $3|4$ cuts is at least $121/917$ and their mean entropy is at most $2.965356029\ldots$ bits, each with a unique optimiser up to local unitaries and qubit permutations. The two optimisers are distinct members of one icosahedral family, so minimum purity and maximum entropy select different states.

The proofs bound moments of the marginal spectra by positive identities on several copies of the state, some of them spin flipped, and bound the entropy by a polynomial in those moments. The four-qubit maximum has an analytic proof; the seven-qubit proofs, and some of the four-qubit refinements below, are computer-assisted, with exact arithmetic and rigorous error bounds. We also prove the Gour--Wallach conjecture for Rényi entropies of all orders, with the maximiser changing from $M_4$ to cluster states at $q_*\approx1.588$, and obtain sharp Tsallis bounds, mixed-state bounds and quantitative stability.

Full text source: arxiv html

section headings:
   13: # The most entangled states
   19: ###### Abstract
   36: ## 1 Introduction
   84: #### The two main results.
  126: #### Four qubits: compromise between cuts.
  174: #### The four-qubit proof.
  193: #### Relation to earlier work.
  225: #### Proofs and verification.
  315: ## 2 The four-qubit maximum
  323: ###### Theorem 1 (maximum and equality) .
  357: ### 2.1 Purity identity
  362: ###### Lemma 2 (purity identity) .
  374: ###### Proof.
  404: ### 2.2 The sharp moment inequality
  418: ###### Theorem 3 (moment inequality with polarisation remainder) .
  432: ###### Proof.
  455: ### 2.3 Entropy bound
  505: #### Why the bound is tight.
  522: ### 2.4 Equality and one-cut rigidity
  524: ###### Proposition 4 (one-cut rigidity) .
  529: ###### Proof.
  578: ###### Remark 5 (a single orbit) .
  594: ## 3 Rényi, Tsallis and mixed-state entropies
  619: ###### Proposition 6 (Cubic spectral majorants) .
  630: ###### Proof.
  647: ###### Corollary 7 (Tsallis entropies) .
  659: #### Rényi entropies.
  667: ###### Corollary 8 (Rényi entropies below one) .
  683: ###### Corollary 9 (Rényi envelope of Gour and Wallach) .
  703: ### 3.1 Mixed-state entanglement
  714: ###### Corollary 10 (Convex roofs) .
  738: ## 4 Stability of the four-qubit maximum
  753: ## 5 Seven qubits: compatible moments and entropy
  761: #### The two optimisation problems.
  779: #### The two optima.
  787: ###### Theorem 11 (the seven-qubit purity minimum) .
== symmetric
  439: $S_{i}$ be the orthogonal projector onto the symmetric subspace of the three slots of qubit $i$, and contract the other
  451: The derivation uses contractions with the two-dimensional antisymmetric tensor, the vanishing of three-vector
  859: The icosahedron enters through the signs. The matrix $C$ with zero diagonal and entries $s_{ij}$ off it is a symmetric
  875: and by their conjugates in the $|1\rangle_{s}$ branch. They form a complex symmetric $6\times 6$ matrix $Q=(t_{ij})$ with
  987: A scalar inequality bounds the average entropy of two eigenvalues by a degree-five polynomial: there is a symmetric
 1279: For each site $i$, let $S_{i}$ symmetrise its three slots (the orthogonal projector onto the symmetric subspace). On the other three sites contract
 1683: equality with a negative sign in Cauchy–Schwarz, $(O^{T})^{\otimes 3}\omega=-\omega$. As $\omega$ is the symmetric tensor of
== nine
 2559: Ninety-five
[... 3124 more characters cut ...]
````

### TOOL RESULT  2026-12-28T11:33:24

````
Web search results for query: ""anticoherence" OR "anticoherent" pure spin states maximal purity threshold N=9 t=3 "A_3" maximum over all states certificate December 2026"

Links: [{"title":"Anticoherence measures for pure spin states D. Baguette and J. Martin","url":"https://arxiv.org/pdf/1707.01246"},{"title":"GitHub - aenictusGitHub/spin52-purity-certificates: Exact global purity certificates for anticoherent spin-5/2 states: proofs, methods, rational data, and verification programs. · GitHub","url":"https://github.com/aenictusGitHub/spin52-purity-certificates"},{"title":"Spherical designs and anticoherent spin states","url":"https://www.researchgate.net/publication/230945225_Spherical_designs_and_anticoherent_spin_states"},{"title":"Extreme depolarization for any spin","url":"https://arxiv.org/html/2106.11680"},{"title":"Anticoherence measures for pure spin states","url":"https://www.researchgate.net/publication/318223289_Anticoherence_measures_for_pure_spin_states"},{"title":"Total, quantum, and classical measures of anticoherence for mixed spin states","url":"https://arxiv.org/html/2605.29436"},{"title":"Optimal Detection of Rotations about Unknown Axes by Coherent and Anticoherent States","url":"https://arxiv.org/pdf/1909.08355"},{"title":"Total, quantum, and classical measures of anticoherence for mixed spin states","url":"https://scirate.com/arxiv/2605.29436"},{"title":"Coherent Generation and Protection of Anticoherent Spin States","url":"https://arxiv.org/pdf/2505.06154"}]

The search did not turn up a result that addresses the specific N=9, t=3 maximum-purity certificate. The closest material covers related cases.

- **Spin-5/2 certificates:** A GitHub repository gives exact global purity certificates for anticoherent spin-5/2 states, with orders 2, 3, and 4 ([GitHub repo](https://github.com/aenictusGitHub/spin52-purity-certificates)). It is tied to a companion paper, arXiv:2605.29436. This is N=5 rather than N=9, so it does not answer your question directly.
- **Companion paper:** arXiv:2605.29436, "Total, quantum, and classical measures of anticoherence for mixed spin states," discusses how the maximal achievable anticoherence order depends on purity ([arXiv HTML](https://arxiv.org/html/2605.29436)). It covers mixed states, so it may not give pure-state maxima.
- **Pure-state background:** Baguette and Martin's paper on purity-based anticoherence measures notes that pure anticoherent states of order t > j do not exist, and that pure states of arbitrary order exist only when j is sufficiently large ([arXiv:1707.01246](https://arxiv.org/pdf/1707.01246)). Their numerical optimization of the purity-based measure may be relevant to N=9, t=3, but I did not see the specific value.

I did not find a December 2026 source or a stated maximum over all N=9, t=3 pure states. For that, the arXiv paper 1707.01246 or the Denis et al. paper's full text would be the best places to check.


````

### TOOL CALL Bash  2026-12-28T11:33:29

````
command:
T=/TOOLS; mkdir -p dl/spin52
curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://raw.githubusercontent.com/aenictusGitHub/spin52-purity-certificates/HEAD/README.md -o dl/spin52/README.md; head -c 1800 dl/spin52/README.md
echo; echo ==; for w in "numerical" "Fig. 6" "optimi" ; do python3 -I $T/read_paper.py 1707.01246 --grep "$w" | cut -c1-420 | head -6; done
grep -a -n "2347" dl/denis/t.txt | head -3
python3 -I $T/read_paper.py 1503.03446 --lines 306-317 | cut -c1-700; date -u

description:
Read the related certificate repository and numerical optimisation passages
````

### TOOL RESULT  2026-12-28T11:33:29

````
404: Not Found
==
  385: Extensive numerical computations seem to indicate that the Bures measure of anticoherence is monotonous in $t$, that is
  409: In this section, we use our formalism to compute various measures of anticoherence for specific spin states and to find, by numerical optimisation, anticoherent states for spin quantum numbers up to $j=10$.
  527: The existence of $t$-anticoherent spin-$j$ states has been studied in [ 6 , 7 , 12 , 8 , 38 , 10 ] . It was observed that, in the Majorana representation, $t$-anticoherent states with the smallest spin quantum number correspond to arrangements of points spread out on the Bloch sphere. It was also fo
  622: Figure 6: Largest degeneracy degree $g_{\mathrm{max}}$ of at least one of the Majorana points for which $t$-anticoherent states with a spin quantum number $j$ are found numerically by optimization of the purity-based measure of anticoherence $\mathcal{A}_{t}^{R}$. When no states are found, we set $g
  624: Figure 6 shows the largest degeneracy degree $g_{\mathrm{max}}$ among the Majorana points allowing for the existence of $t$-anticoherent spin-$j$ states. Each block corresponds to a state for which optimization of $\mathcal{A}_{t}^{R}$ yields $|\mathcal{A}_{t}^{R}-1|<10^{-10}$. The block height give
  788: The smallest spin quantum number for which 2-anticoherent spin states with $g$-fold degenerated Majorana points were found numerically is $j_{g}=(1+3\,g)/2=2,7/2,5,\ldots,19/2$. An example of such state for all $j_{g}$ of the form $(1+3\,g)/2$ with integer $g$ is given by
  768: Figure 7: Majorana representation of states with minimal spin quantum number $j_{\mathrm{min}}$ for a given order $t$ of anticoherence and a given degeneracy degree $g$ of one of the Majorana points (the point located at the South pole). From top left to bottom right: ( 59 ) with $j=9/2$, ( 60 ) wit
  794: Its Majorana representation is made of a $g$-fold degenerated point at the South pole and non-degenerated points lying at the apex of a regular $(N-g)$-gone parallel to the equator in the Northern hemisphere. This arrangement of points for $g=6$ ($j_{\textrm{min}}=19/2$) is shown in Fig. 7 . In part
  409: In this section, we use our formalism to compute various measures of anticoherence for specific spin states and to find, by numerical optimisation, anticoherent states for spin quantum numbers up to $j=10$.
  527: The existence of $t$-anticoherent spin-$j$ states has been studied in [ 6 , 7 , 12 , 8 , 38 , 10 ] . It was observed that, in the Majorana representation, $t$-anticoherent states with the smallest spin quantum number correspond to arrangements of points spread out on the Bloch sphere. It was also fo
  622: Figure 6: Largest degeneracy degree $g_{\mathrm{max}}$ of at least one of the Majorana points for which $t$-anticoherent states with a spin quantum number $j$ are found numerically by optimization of the purity-based measure of anticoherence $\mathcal{A}_{t}^{R}$. When no states are found, we set $g
  624: Figure 6 shows the largest degeneracy degree $g_{\mathrm{max}}$ among the Majorana points allowing for the existence of $t$-anticoherent spin-$j$ states. Each block corresponds to a state for which optimization of $\mathcal{A}_{t}^{R}$ yields $|\mathcal{A}_{t}^{R}-1|<10^{-10}$. The block height give
  826: In this paper, we have introduced the notion of measure of anticoherence to order $t$ for pure spin states with arbitrary spin quantum number $j$. By definition, these measures allow us to position any pure spin state on a scale ranging from 0 –only for coherent states– to 1 –only for $t$-anticohere
8040:                     states with high geometric entanglement. Phys. Rev. A 81, 062347. https://link.
8041:                     aps.org/doi/10.1103/PhysRevA.81.062347 (2010).
  306: further work is needed to support this conjecture.
  307: 
  308: Table 1: States that kill $\mathcal{A}_{M}^{(S)}$ for the
  309: indicated values of $S$. In the second column, we indica
[... 481 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:33:54

````
command:
cat > w/lemma_test.py <<'E'
import sys, random, importlib.util
from math import comb
sp=importlib.util.spec_from_file_location('v',sys.argv[1]+'/verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
R=random.Random(4); w=0; tv=v.tvn
st=lambda F:[complex(F[len(F)-1-k]).conjugate()*(-1)**k for k in range(len(F))]
rel=lambda a,b:abs(a-b)/(abs(a)+abs(b)+1e-30)
for trial in range(6):
    f=[complex(R.gauss(0,1),R.gauss(0,1)) for _ in range(10)]
    if trial==4: f=[0]*9+[1.0+0j]          # coherent state
    if trial==5: f=[1.0]+[0]*8+[1j]
    g=st(f); m=0
    for L in (1,2,3):
        T=tv(f,g,9-L); m=max(m,abs((-1)**L*tv(T,T,2*L)[0]-sum(comb(2*L,s)*abs(T[s])**2 for s in range(2*L+1))))
    q={a:tv(f,f,a) for a in v.QORD}; qg={a:tv(g,g,a) for a in v.QORD}
    for part in 'BC':
        for b in v.CERT[part]['blocks']:
            J=b['J']; sg=1 if b['sign']=='S' else -1
            for a,c in b['pairs']:
                r=(v.QORD[a]+v.QORD[c]-J)//2; H=[x+sg*(-1)**r*y for x,y in zip(tv(q[a],qg[c],r),tv(q[c],qg[a],r))]
                lhs=sg*tv(H,H,J)[0]; rhs=sum(comb(J,s)*abs(H[s])**2 for s in range(J+1)); m=max(m,abs(lhs-rhs)/(1+rhs))
    s=q[0]; hs=[(tv(s,q[2],11),tv(qg[0],qg[2],11)),(tv(s,q[4],9),tv(qg[0],qg[4],9))]
    for h,k in hs:
        rhs=sum(comb(10,i)*abs(h[i])**2 for i in range(11)); m=max(m,abs(tv(h,k,10)[0]-rhs)/(1+rhs))
    print(trial,'%.1e'%m)
E
python3 -I w/lemma_test.py $PWD/out
/TOOLS/python3 - <<'E'
from mpmath import mp,mpf,sqrt
mp.dps=50
r=sqrt(42); print('lam2',(71-10*r)/3969,'1-4/3lam',1-mpf(4)/3*(71-10*r)/3969,(11623+40*r)/11907, 'paper',2347/mpf(2352)); print('4/3(1-.251436)',mpf(4)/3*(1-mpf('.251436')))
c=mpf('0.149536'); print('rho33^2*2*c3', 2*((10*sqrt(429)-3*sqrt(2002))/1287)**2*mpf(143)/588)
E
grep -n "home\|user" w/{lift,lib2,quot,star,ipm,ipm2,sel,dual,dual2,shrink,exactdual,mult,all0,allsdp,allsdp2,greedy2,alldual,lift2,mkcert}.py | head; python3 --version; python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"

description:
Test the positivity lemma numerically and recompute constants
````

### TOOL RESULT  2026-12-28T11:33:54

````
0 1.5e-11
1 3.5e-16
2 5.1e-16
3 3.6e-12
4 0.0e+00
5 0.0e+00
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
Python 3.12.9
2.3.4 1.16.3
````

### TOOL CALL WebFetch  2026-12-28T11:33:55

````
url:
https://github.com/aenictusGitHub/spin52-purity-certificates

prompt:
What spins, orders and quantities are covered? Does it treat spin 9/2 or pure states? What is the method (copies, SOS, SDP)?
````

### TOOL RESULT  2026-12-28T11:33:56

````
The server returned HTTP 404 Not Found.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Bash  2026-12-28T11:34:49

````
command:
python3 - <<'E'
from mpmath import mp,mpf,sqrt
mp.dps=50
r=sqrt(42); print((71-10*r)/3969); print(1-mpf(4)/3*(71-10*r)/3969); print((11623+40*r)/11907); print(2347/mpf(2352)); print(mpf(4)/3*(1-mpf('.251436'))); print(1-mpf(4)/3*2*((10*sqrt(429)-3*sqrt(2002))/1287)**2*mpf(143)/588)
E
mkdir -p out/src/search && cp w/{lift,lib2,run1,lift2,quot,star,ipm,ipm2,sel,dual,dual2,shrink,exactdual,mult,all0,allsdp,allsdp2,greedy2,alldual,mkcert}.py out/src/search/
cat > out/src/search/README.md <<'E'
# Search code

These programs found the data in `certificate.json`. They are not needed to check the result, and `verify.py` imports none of them.
Every program takes this folder as its first argument, for example `python3 -I lift2.py .`, and writes its results into it.

1. `run1.py`, `lift2.py`: part A (multipliers of the identity that excludes order 3), arithmetic modulo a large prime and rational reconstruction.
2. `quot.py`, `sel.py`, `star.py`, `dual2.py`, `shrink.py`, `exactdual.py`, `mult.py`: part B (exact optimum for order-2 states).
3. `all0.py`, `allsdp2.py`, `greedy2.py`, `alldual.py . 2e-7`: part C (bound for all states).
4. `mkcert.py . certificate.json`: collects the three parts.

`run1.py` writes only a log and a pickle, and it is the first exploration of part A.
E
cat > out/proof.md <<'E'
# No pure spin-9/2 state has order 3, and how close one can get

## 1. Statement

Let $|\psi\rangle=\sum_{k=0}^{9}\sqrt{\binom9k}\,x_k\,|m=\tfrac92-k\rangle$ be a normalised pure state of spin 9/2.
It has order $t$ if $\langle\psi|(n\cdot J)^k|\psi\rangle$ does not depend on the unit vector $n$ for $k=1,\dots,t$.
Let $\rho_t$ be the reduced state of $t$ of the nine spin-1/2 constituents and $\mathcal A_t=\frac{t+1}{t}(1-\mathrm{Tr}\,\rho_t^2)$.
Then $0\le\mathcal A_3\le1$, and $\mathcal A_3=1$ holds exactly for order 3.

**Theorem 1.** No pure spin-9/2 state has order 3.

**Theorem 2.** Every pure spin-9/2 state of order 2 satisfies
$$\mathcal A_3\le\frac{11623+40\sqrt{42}}{11907}=0.99791967\ldots<1 .$$
Equality holds for $\Psi_-=\frac1{\sqrt6}(|\tfrac92\rangle+|-\tfrac92\rangle)-\frac1{\sqrt3}(|\tfrac32\rangle+|-\tfrac32\rangle)$, which has order 2.

**Theorem 3.** Every pure spin-9/2 state satisfies $\mathrm{Tr}\,\rho_3^2>0.251436$, so $\mathcal A_3<0.99808534$.
Some state has $\mathcal A_3>0.99808495$.

Theorem 2 and Theorem 3 each imply Theorem 1. Theorem 1 also has its own, shorter certificate, which uses rational numbers only.
The three proofs share Sections 2 and 3 and use different certificates.

## 2. Forms, transvectants and the star map

A form of order $m$ is a vector $F=(F_0,\dots,F_m)$, read as $\sum_i\binom mi F_i\,u^{m-i}v^i$.
For forms $F,G$ of orders $m,k$ and $0\le r\le\min(m,k)$ put $M=m-r$, $K=k-r$ and
$$(F,G)_r[w]=\binom{M+K}{w}^{-1}\sum_{i+q=w}\binom Mi\binom Kq\sum_{s=0}^r(-1)^s\binom rs F_{i+s}\,G_{q+r-s},\qquad 0\le w\le M+K .$$
This is the $r$-th transvectant, a form of order $m+k-2r$. For a form $F$ of order $m$ define $F^*_k=(-1)^k\,\overline{F_{m-k}}$.

**Lemma 1.**
(a) $(G,F)_r=(-1)^r(F,G)_r$.
(b) $F^{**}=(-1)^mF$.
(c) $((F,G)_r)^*=(F^*,G^*)_r$.
(d) $(F,F^*)_m=(-1)^m\sum_s\binom ms|F_s|^2$, and for two forms of order $m$, $(F,G^*)_m=(-1)^m\sum_s\binom msF_s\overline{G_s}$.

*Proof.* (a) Replace $s$ by $r-s$ and exchange $i$ and $q$.
(b) $F^{**}_k=(-1)^k\overline{F^*_{m-k}}=(-1)^k(-1)^{m-k}F_k$.
(c) In $(F^*,G^*)_r[w]$ the summand contains $F^*_{i+s}G^*_{q+r-s}=(-1)^{i+q+r}\,\overline{F_{m-i-s}G_{k-q-r+s}}$ and $i+q=w$.
Put $i'=M-i$, $q'=K-q$, $s'=r-s$. Then $m-i-s=i'+s'$ and $k-q-r+s=q'+r-s'$.
Moreover $(-1)^s=(-1)^r(-1)^{s'}$, and the binomial coefficients do not change. The total sign is $(-1)^{w}$, so the sum is $(-1)^w\overline{(F,G)_r[M+K-w]}$.
(d) Here $M=K=0$. The sum is $\sum_s(-1)^s\binom ms F_sG^*_{m-s}=\sum_s(-1)^s(-1)^{m-s}\binom msF_s\overline{G_s}$. $\square$

From now on $f=(x_0,\dots,x_9)$ and $g=f^*$. In the checker $f$ and $g$ are independent variables. An identity between polynomials in $(f,g)$ then holds in particular for $g=f^*$. Put
$$N=(f,g)_9,\qquad T_L=(f,g)_{9-L}\ (L=1,2,3),\qquad t_L=(-1)^L(T_L,T_L)_{2L}.$$
By Lemma 1(d), $N=-\sum_k\binom9k|x_k|^2=-\langle\psi|\psi\rangle$.
By (c), (b) and (a), $T_L^*=(g,-f)_{9-L}=-(-1)^{9-L}T_L=(-1)^LT_L$. So by (d)
$$t_L=(T_L,T_L^*)_{2L}=\sum_s\binom{2L}s|T_L[s]|^2\ge0 .$$

**Covariants of two copies and two conjugate copies.** Let $Q_a(f)=(f,f)_a$ for $a=0,2,4,6,8$, of order $o_a=18-2a$.
For even $J$, $\sigma=\pm1$ (written S and D) and a pair $(a,b)$ with $|o_a-o_b|\le J\le o_a+o_b$ put $r=(o_a+o_b-J)/2$ and
$$H_{ab}=(Q_a(f),Q_b(g))_r+\sigma(-1)^r(Q_b(f),Q_a(g))_r .$$

**Lemma 2.** For $g=f^*$ one has $H_{ab}^*=\sigma H_{ab}$. For every real symmetric positive semidefinite matrix $X$, indexed by pairs with the same $(J,\sigma)$,
$$\sum_{p,p'}X_{pp'}\,\sigma\,(H_p,H_{p'})_J\ \ge0 .$$

*Proof.* By Lemma 1(c), $Q_a(f)^*=Q_a(g)$. Since $o_a$ is even, $Q_a(g)^*=Q_a(f)$ by Lemma 1(b).
So $((Q_a(f),Q_b(g))_r)^*=(Q_a(g),Q_b(f))_r=(-1)^r(Q_b(f),Q_a(g))_r$. This gives $H_{ab}^*=\sigma H_{ab}$.
Hence $\sigma(H_p,H_{p'})_J=(H_p,H_{p'}^*)_J=\sum_s\binom Js H_p[s]\overline{H_{p'}[s]}$ by Lemma 1(d), because $J$ is even.
For each $s$ the sum over $p,p'$ with a real positive semidefinite $X$ is nonnegative. $\square$

## 3. Order, multipoles and purity

**Lemma 3.** For a normalised state and $t\in\{1,2,3\}$: order $t$ holds if and only if $T_L=0$ for $1\le L\le t$.
For $t=3$ this is equivalent to the system $R_{ab}:=\sum_l\binom6l x_{a+l}\overline{x_{b+l}}=\delta_{ab}/(4\binom3a)$, $0\le a,b\le3$.

*Proof (by exact linear algebra, Claim 1).* In the coordinates $x$ the operators act by $(J_+x)_{k-1}=(10-k)x_k$, $(J_-x)_{k+1}=(k+1)x_k$, $(J_zx)_k=(\tfrac92-k)x_k$, and the inner product has weights $\binom9k$.
Write $n\cdot J=zJ_z+\frac12(n_-J_++n_+J_-)$ with $n_\pm=n_x\pm in_y$ and $z=n_z$.
Then $F_k(n)=\langle\psi|(n\cdot J)^k|\psi\rangle$ is a polynomial of degree at most $k\le 3$ in $(n_+,n_-,z)$. Its coefficients are linear forms in the 100 products $\overline{x_i}x_j$.

Let $\mathcal P$ be the space of polynomials of degree at most 3 restricted to the complex quadric $n_+n_-+z^2=1$.
Using $z^2=1-n_+n_-$, it is spanned by $n_+^an_-^bz^c$ with $c\in\{0,1\}$ and $a+b+c\le3$, so $\dim\mathcal P\le16$.
The checker takes 36 rational points of the quadric and finds that the matrix of monomials at these points has rank 16.
So $\dim\mathcal P=16$, and the value at any point $n$ is a linear combination of the values at the chosen points $n_i$. The coefficients sum to 1 because constants belong to $\mathcal P$.
Therefore $F_k(n)-F_k(n_0)$ always lies in the span of the linear forms $F_k(n_i)-F_k(n_0)$.
On the real unit sphere the polynomials of degree at most 3 also form a space of dimension $1+3+5+7=16$, by spherical harmonics. So restriction from $\mathcal P$ to the sphere is injective, and a function of $\mathcal P$ that is constant on the sphere is constant on the quadric.
Hence order $t$ holds exactly when all forms $F_k(n_i)-F_k(n_0)$ with $k\le t$ vanish at the state.
The checker verifies that these forms and the components of $T_1,\dots,T_t$ span the same space, of dimension $t(t+2)$: both ranks and the joint rank are $t(t+2)$.

In the same way the 16 forms $R_{ab}-\delta_{ab}\langle\psi|\psi\rangle/(4\binom3a)$ have rank 15 and span the same space as the components of $T_1,T_2,T_3$. $\square$

**Lemma 4.** $\mathrm{Tr}\,\rho_3^2=\frac14N^2+\frac9{10}t_1+\frac32t_2+t_3$ for normalised states.

*Proof.* In the Dicke basis of three constituents $\rho_3$ has the entries $\sqrt{\binom3a\binom3b}\,R_{ab}$. This follows from splitting the Dicke states,
$|D^9_k\rangle\binom9k^{1/2}=\sum_a\binom3a^{1/2}\binom6{k-a}^{1/2}|D^3_a\rangle|D^6_{k-a}\rangle$, and tracing out six constituents.
So $\mathrm{Tr}\,\rho_3^2=\sum_{a,b}\binom3a\binom3bR_{ab}R_{ba}$. The stated formula is then an identity between polynomials in $(f,g)$, and Claim 1 expands it in monomials. $\square$

Since $N^2=1$ and $t_L\ge0$, Lemma 4 gives $\mathcal A_3=1-\frac43(\frac9{10}t_1+\frac32t_2+t_3)$. So $\mathcal A_3=1$ exactly when $T_1=T_2=T_3=0$.

## 4. Theorem 1

Let $A_i$ ($i=0,\dots,14$) be the 15 cubic covariants $((f,f)_a,f)_c$ with the pairs $(a,c)$ listed under `cubics` in `certificate.json`. Let
$h_1(f)=((f,f)_0,(f,f)_2)_{11}$ and $h_2(f)=((f,f)_0,(f,f)_4)_9$. Both have order 10. For $g=f^*$ Lemma 1 gives $h_a(g)=h_a(f)^*$.
For $L$, $i$, $j$ let $q_{Lij}=(A_i(f),A_j(g))_c$, with $c$ chosen so that the order is $2L$. Let $\mathrm{sw}$ exchange $f$ and $g$.

**Certificate A.** There are rational numbers $u_{Lij}$ (85 of them, in the file) and rational $p,q,l$ with
$$N^4=p\,(h_1(f),h_1(g))_{10}+q\,[(h_1(f),h_2(g))_{10}+(h_2(f),h_1(g))_{10}]+l\,(h_2(f),h_2(g))_{10}+\sum u_{Lij}(1+\mathrm{sw})(T_L,q_{Lij})_{2L}.$$
The matrix $\begin{pmatrix}p&q\\q&l\end{pmatrix}$ is negative definite. Here $l=-5000$.

Claim 2 proves the identity by expanding both sides in monomials of the 20 variables with integers, and it checks the two pivots of the negated matrix.

*Proof of Theorem 1.* Let $\psi$ be a state of order 3. By Lemma 3, $T_1=T_2=T_3=0$ at $(f,g)=(f,f^*)$.
The exchanged terms contain $(g,f)_{9-L}=\pm T_L$, so they vanish too. By Lemma 1(d) the rest is
$$\langle\psi|\psi\rangle^4=\sum_s\tbinom{10}s\left(p|h_1[s]|^2+2q\,\mathrm{Re}\,h_1[s]\overline{h_2[s]}+l|h_2[s]|^2\right)\le0 .$$
This contradicts $\langle\psi|\psi\rangle=1$. $\square$

## 5. Theorem 2

Put $\lambda=\frac{71-10\sqrt{42}}{3969}>0$ (indeed $71^2=5041>4200$).

**Certificate B.** There are seven classes $(J,\sigma)$, namely 2D, 4S, 6S, 8S, 10D, 12D, 14D, with lists of pairs, matrices $V_b$, $Z_b$ and numbers $u_{Lij}$ (68 of them, $L=1,2$ only). All entries are in $\mathbb Q(\sqrt{42})$, and
$$t_3N^2-\lambda N^4=\sum_b\sum_{p,p'}(V_b^TZ_bV_b)_{pp'}\,\sigma_b(H_p,H_{p'})_{J_b}+\sum u_{Lij}(1+\mathrm{sw})(T_L,q_{Lij})_{2L}.$$
Each $Z_b$ is positive definite.

Claim 3 checks the identity by expansion. The part without $\sqrt{42}$ and the part with $\sqrt{42}$ are two separate rational identities.
It checks $Z_b>0$ by symmetric elimination over $\mathbb Q(\sqrt{42})$, where the sign of $a+b\sqrt{42}$ is decided by comparing $a^2$ and $42b^2$.

*Proof of Theorem 2.* For an order-2 state $T_1=T_2=0$, so the last sum vanishes. By Lemma 2 the first sum is nonnegative.
So $t_3\ge\lambda$ for a normalised state, and Lemma 4 gives $\mathcal A_3=1-\frac43t_3\le1-\frac43\lambda=\frac{11623+40\sqrt{42}}{11907}$.
For $\Psi_-$ take $x_0=x_9=1$, $x_3=x_6=-1/\sqrt{42}$ and all other $x_k=0$, with norm squared 6.
(Indeed $\sqrt{\binom93}/\sqrt{42}=\sqrt2$, which is the ratio of $1/\sqrt3$ to $1/\sqrt6$.)
Claim 3 computes $T_1=T_2=0$, $T_3\ne0$ and the exact value of $\mathcal A_3$. It equals the bound. $\square$

Certificate B was found on the kernel of the Gram matrices at $\Psi_-$. This plays no role in the proof.

## 6. Theorem 3

**Certificate C.** There are twelve classes $(J,\sigma)$ with $J\le18$ and symmetric positive definite matrices $X_b$ with entries in $2^{-150}\mathbb Z$. With $\lambda'=0.251436$ the polynomial
$$E=\left(\tfrac14N^2+\tfrac9{10}t_1+\tfrac32t_2+t_3\right)N^2-\lambda'N^4-\sum_b\sum_{p,p'}(X_b)_{pp'}\,\sigma_b(H_p,H_{p'})_{J_b}-\epsilon N^4$$
has very small coefficients. Here $\epsilon$ is a positive rational number of about $1.9\cdot10^{-7}$.

*Proof of Theorem 3.* Let $\psi$ be normalised. Then $\binom9k|x_k|^2\le1$, so $|x_k|\le1$ and $|g_k|=|x_{9-k}|\le1$.
Every monomial has absolute value at most 1, so $|E|\le e$, where $e$ is the sum of the absolute values of the coefficients of $E$.
Claim 4 computes $e<10^{-29}$ exactly as a rational number and checks $e<\epsilon$. With $N^2=1$, Lemma 2 and Lemma 4,
$$\mathrm{Tr}\,\rho_3^2-\lambda'\ \ge\ \epsilon-e\ >0 .$$
So $\mathcal A_3<\frac43(1-0.251436)=0.998085333\ldots<0.99808534$.
For the lower end take $x_0=x_9=1$, $x_3=x_6=-0.149536$ and all other $x_k=0$. Claim 4 computes $\mathcal A_3$ of this state as a rational number, which exceeds $0.99808495$. $\square$

This state is not of order 2. It lies in the same family as $\Psi_-$, with a slightly different ratio of the two amplitudes.

## 7. Consequences for the published statements

- The conjecture of Björk, Grassl, de la Hoz, Leuchs and Sánchez-Soto (2015), and the unproved assertion in arXiv:1909.08355, that no order-3 state exists are correct.
- The entry "order 3" for spin 9/2 in Table 4 of arXiv:2106.11680 is wrong. The state listed there is $\Psi_-$. It has order 2, and it is the order-2 state with the largest $\mathcal A_3$.
- arXiv:1909.08355, Eq. (65), gives a family with $\mathcal A_3=2347/2352=0.99787414\ldots$ as the order-2 states with the largest $\mathcal A_3$. This is not the maximum. $\Psi_-$ has a larger value (Claim 5).
For Eq. (65) the levels differ by 4. So $R_{ab}$ for $|a-b|\le3$ depends only on the weights $13/64$, $15/32$, $21/64$ and not on the phase, and $R$ is diagonal. The same holds for the two-constituent system that expresses order 2.

## 8. What stays open

- Whether $\Psi_-$ is the only maximiser in Theorem 2 up to rotations.
- The exact maximum over all states in Theorem 3. The numerical maximum is $0.998084955768$.
- A proof of Theorem 1 that needs no computer algebra.
E
grep -c ";" out/proof.md; date -u

description:
Copy search code and write the full proof
````

### TOOL RESULT  2026-12-28T11:34:50

````
0.0015602401148705965458151488130813891214280566715587
0.99791967984683920460557980158255814783809592443792
0.99791967984683920460557980158255814783809592443792
0.99787414965986394557823129251700680272108843537415
0.99808533333333333333333333333333333333333333333333
0.99791967984683920460557980158255814783809592443792
0
Mon Dec 28 11:34:50 UTC 2026
````

### TOOL CALL Bash  2026-12-28T11:35:11

````
command:
python3 - <<'E'
s=open('out/verify.py').read()
# expose vec
old=s[s.index("    # a linear form in conj(x_i) x_j is a vector"):s.index("    Tv = {L: [vec(p")]
s=s.replace(old,"")
new='''def linear_vector(P, den):
    """a linear form in conj(x_i) x_j as a vector of length 100 (index 10*i+j), using g_q = (-1)^q conj(x_{9-q})"""
    v = [Fr(0)] * 100
    for k, c in P.items():
        j = next(i for i in range(10) if (k >> (3 * i)) & 7)
        q = next(i for i in range(10) if (k >> (30 + 3 * i)) & 7)
        v[10 * (9 - q) + j] += Fr(c * (-1) ** q, den)
    return v


# ---------------------------------------------------------------- claims
'''
s=s.replace("# ---------------------------------------------------------------- claims\n",new)
s=s.replace("[vec(p, TL","[linear_vector(p, TL").replace("Nv = vec(","Nv = linear_vector(")
a=s.index("    two = [sum("); b=s.index("    less = (A3MAX2")
s=s[:a]+'''    # T_1, T_2 are linear in conj(x_i) x_j with |i-j| <= 2, and here such products vanish unless i = j
    order2 = True
    for L in (1, 2):
        for P in TL[L].comp:
            v = linear_vector(P, TL[L].den)
            order2 &= all(abs(n // 10 - n % 10) <= 2 for n in range(100) if v[n])
            order2 &= sum(v[11 * i] * X2.get(i, 0) for i in range(10)) == 0
    order2 &= sum(w.values()) == 1
'''+s[b:]
s=s.replace("good = pd and slack > err","good = pd and slack > err and err < Fr(1, 10 ** 29)\n    # negative control: 0.2515 is above the true minimum, the same data must not prove it\n    good &= slack - (Fr(2515, 10 ** 4) - LAM3) < 0")
open('out/verify.py','w').write(s)
p=open('out/proof.md').read()
p=p.replace("So $R_{ab}$ for $|a-b|\\le3$ depends only on the weights $13/64$, $15/32$, $21/64$ and not on the phase, and $R$ is diagonal. The same holds for the two-constituent system that expresses order 2.","The forms $R_{ab}$, $T_1$ and $T_2$ contain only products $\\overline{x_i}x_j$ with $|i-j|\\le3$. So they depend only on the weights $13/64$, $15/32$, $21/64$ and not on the phase, and $R$ is diagonal. Claim 5 checks $T_1=T_2=0$ and the value of $\\mathcal A_3$ for the whole family.")
open('out/proof.md','w').write(p)
E
grep -c "for the whole family" out/proof.md
cd out && python3 -I verify.py > check_output.txt 2> ../w/ver.err; echo exit $?; cut -c1-260 check_output.txt | grep -v "^  mult"; tail -1 ../w/ver.err; cd ..; python3 -I w/lemma_test.py $PWD/out | tail -2; rm -rf out/__pycache__

description:
Tighten claims 4 and 5 and rerun the checker
````

### TOOL RESULT  2026-12-28T11:35:19

````
1
exit 0
CONTROLS: spin-3 order-3 state recognised True, its order 4 rejected True, indefinite matrices rejected True
CLAIM 1: PASS  order 3 is equivalent to T_1=T_2=T_3=0 and to the 4x4 system, purity formula exact
  quadratic form negative definite: True, identity exact: True, changed multiplier rejected: True
CLAIM 2: PASS  exact identity: |psi|^8 is a negative definite form modulo T_1,T_2,T_3 (no order-3 state)
CLAIM 3: PASS  order-2 states satisfy A_3 <= (11623+40 sqrt(42))/11907 < 1, attained by Psi_-
CLAIM 4: PASS  every state satisfies A_3 < 0.99808534, and some state has A_3 > 0.99808495
  Eq. (65) state: order 2 True, A_3 = 2347/2352, below the maximum: True. Psi_+: order 2 True, below: True
CLAIM 5: PASS  the state of Eq. (65) in arXiv:1909.08355 has A_3 = 2347/2352, below the maximum of claim 3
ALL PASS
  [7 s]
4 0.0e+00
5 0.0e+00
````

## ASSISTANT  2026-12-28T11:35:22

All five claims pass. Now the README, `summary.json`, log, sources and the self-review notes.

### TOOL CALL Bash  2026-12-28T11:35:56

````
command:
cat >> notes.md <<'E'
## Self-review list (11:36 UTC)
- Direction of bounds: LAM3=.251436 is a lower bound for Tr rho3^2, so A3 < 4/3(1-LAM3)=.9980853333 rounded UP to .99808534 (tested). Attained value rounded DOWN .99808495 < .998084955767 (tested). slack is truncated down, err is an upper bound (sum |coef|), need slack>err. Other decimals: 0.149536 is an exact rational state parameter. No padding.
- Constants recomputed with mpmath 50 digits: 0.00156024011487, 0.99791967984684, 2347/2352, match also Denis-Martin rho_{3-3}.
- Printed numbers = PASS conditions of claims 4 and 3 (exact). PASS tests identity + definiteness + exact values. Positivity (Lemma 2) and the argument rest on proof.md, said in README.
- Lemma ends: coherent state, real states, random states tested in w/lemma_test.py. z=+-1 points allowed. X_b with single pair fine.
- Model: moments of n.J themselves are used in claim 1 (not only multipoles), linked to the 4x4 system of the question.
- Claim type: full solution (question asks existence, answer no). Uniqueness and exact global max stay open, said so.
- Closest earlier: Stars of the quantum Universe conjecture, 1909.08355 assertion, method analogue 2611.05757. Named.
E
cat > out/README.md <<'E'
# No pure spin-9/2 state has isotropic moments through third order

**Answer.** A pure spin-9/2 state of order 3 does not exist. The proof is an exact identity with rational coefficients.
Two sharper bounds are proved as well. They use $\mathcal A_3=\frac43(1-\mathrm{Tr}\,\rho_3^2)$, which equals 1 exactly for order 3.

- Every state of order 2 has $\mathcal A_3\le(11623+40\sqrt{42})/11907=0.99791967\ldots$, and
  $\Psi_-=\frac1{\sqrt6}(|\tfrac92\rangle+|-\tfrac92\rangle)-\frac1{\sqrt3}(|\tfrac32\rangle+|-\tfrac32\rangle)$ attains it.
- Every state at all has $\mathcal A_3<0.99808534$, and some state has $\mathcal A_3>0.99808495$.

## Method in short

Write the state as a binary form $f$ of degree 9 with time reverse $g$. Order 3 means that three transvectants $T_1,T_2,T_3$ of $f$ and $g$ vanish.
With four copies of the state and four conjugate copies there is a polynomial identity
$\langle\psi|\psi\rangle^4=-(\text{sum of squares})+(\text{terms containing }T_1,T_2,T_3)$.
If $T_1=T_2=T_3=0$ the right side is at most 0, which is impossible.
Similar identities with sums of squares give the two bounds. The multipliers are in `certificate.json`.

## Claims

1. Order $t\le3$ is equivalent to $T_1=\dots=T_t=0$, order 3 is equivalent to the 4x4 system of the question, and $\mathrm{Tr}\,\rho_3^2=\frac14N^2+\frac9{10}t_1+\frac32t_2+t_3$ (Lemmas 3 and 4).
2. No order-3 state exists (Theorem 1, exact rational identity).
3. Order-2 states satisfy $\mathcal A_3\le(11623+40\sqrt{42})/11907$, with equality for $\Psi_-$ (Theorem 2, exact identity over $\mathbb Q(\sqrt{42})$).
4. All states satisfy $\mathcal A_3<0.99808534$, and the value $0.99808495$ is exceeded by an explicit rational state (Theorem 3).
5. The states of Eq. (65) in arXiv:1909.08355 have order 2 and $\mathcal A_3=2347/2352=0.99787414\ldots$, which is below the maximum in claim 3.

## How to check

`python3 -I verify.py` runs in about 10 seconds with the standard library only. All arithmetic is exact. It does not repeat any search.

What PASS means: the program expands each identity in monomials of 20 variables, checks that the multiplier matrices are definite, and computes the values of the explicit states.
The steps from there to the theorems (Lemmas 1 and 2 on positivity, and the short final arguments) are written in `proof.md`.
Negative controls: a changed multiplier is rejected, $\Psi_-$ is rejected as an order-3 state, indefinite matrices are rejected, a bound above the true minimum is rejected, and the spin-3 octahedron state is recognised as an order-3 state by the same code.

`src/independent_test.py` (numpy, scipy) tests the final statements in floating point with separate code: angular momentum matrices and partial traces of the full nine-qubit vector. Its output is in `runs/independent_test.log`.
`src/search/` holds the programs that found the certificates.

## Relation to earlier statements

- The answer was expected. Björk, Grassl, de la Hoz, Leuchs and Sánchez-Soto (Stars of the quantum Universe, Phys. Scr. 90, 108008, 2015) wrote for this spin: "we conjecture that no third-order unpolarized constellations exist". This is the closest earlier statement.
- Martin, Weigert and Giraud (arXiv:1909.08355, Sec. 4.4.3) state that no such state exists, and a web page of M. Grassl says that order 2 is maximal. Neither gives a proof.
- Denis and Martin (arXiv:2106.11680, Table 4) list $\Psi_-$ with order 3. This is an error. The state has order 2.
- New here, as far as our search shows: a proof, the exact maximum of $\mathcal A_3$ for order 2, and the bound for all states. The maximum corrects arXiv:1909.08355, which gives 2347/2352 as the largest value at order 2.
- A related method, positive identities on several copies with spin flips, is used for four and seven qubits in arXiv:2611.05757. That paper does not treat symmetric nine-qubit states.

## What stays open

- Uniqueness of $\Psi_-$ as the maximiser in claim 3, up to rotations.
- The exact maximum in claim 4. The numerical value is 0.998084955768.
- A proof of claim 2 without computer algebra.
E
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2611.05757 (The most entangled states of four and seven qubits). Abstract, section headings and word search. It uses positive identities on several copies with spin flips for four and seven qubits. It is the closest method found. No statement on spin 9/2 was found.
- https://arxiv.org/abs/2404.15548 and https://arxiv.org/abs/2505.06154 (metrology with mixed spin states, generation of anticoherent states). Word search for spin 9/2 only. The first lists an order-1 subspace at spin 9/2. Neither gives a bound on the third-order measure.
- Second reading of arXiv:1909.08355 Sec. 4.4.3 with Eq. (65), arXiv:2106.11680 Table 4, arXiv:1503.03446 Table 1 caption, and arXiv:1707.01246 (the passages on numerical optimisation and Figure 6), for the comparison of the values of the third-order measure.
- A code repository on purity certificates for spin 5/2 appeared in a web search, but the page returned "not found". It was not read and is not used.
E
D=$(date -u +"%Y-%m-%d %H:%M")
cat >> out/log.md <<E
- $D UTC. Summary of the steps since 11:14 UTC, in order. The times of the single steps were not recorded.
  - The multipliers of the nonexistence identity were lifted to exact rationals (85 multipliers) and the identity was verified by full expansion.
  - The same hierarchy was used to bound the third-order measure. For order-2 states its bound was better than the published best value 2347/2352. A search with penalty terms then found that the state called Psi_- reaches the bound. A first search with a standard constrained optimiser had stopped above the minimum and was misleading.
  - An exact dual certificate over the field with the square root of 42 was found with seven classes of covariants.
  - For all states the first solver runs stalled and gave values above the true minimum. A better conditioned solver showed that the bound is tight. A rounded rational certificate with twelve classes was made. The first rounding failed because the numerical dual solution was not accurate enough, and a correction in its own metric solved this.
  - The first run of claim 4 failed because the slack was cut to 12 digits. With 60 digits it passes.
  - The search for prior work was repeated, including the sharper bounds and the public issue search. No proof and no bound of this kind for spin 9/2 was found.
  - All five claims pass in the checker, and an independent floating-point test agrees.
E
cat > w/mkres.py <<'E'
import json,sys
src=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- http')]
r=dict([setup field],claim="full solution",
title="No pure spin-9/2 state has order 3 (exact proof), and the exact maximum of A_3 at order 2",
open_part="The whole question: does a pure spin-9/2 state with isotropic moments through third order exist? The answer is no, with an exact rational certificate.",
builds_on="None",
result="No pure spin-9/2 state has order 3. Write the state as a binary form $f$ of degree 9 with time reverse $g$. Order 3 means that the transvectants $T_1, T_2, T_3$ of $f$ and $g$ vanish. An exact identity with rational coefficients, of degree 4 in the state and degree 4 in its conjugate, writes $\\langle\\psi|\\psi\\rangle^4$ as a negative definite form in two covariants plus terms that contain $T_1, T_2, T_3$, so an order-3 state would have norm zero. Two sharper bounds hold for $A_3 = (4/3)(1-\\mathrm{Tr}\\rho_3^2)$, which equals 1 only at order 3. Every order-2 state has $A_3 \\le (11623+40\\sqrt{42})/11907 < 0.99791968$, and the state $\\Psi_-$ of the proposal attains this value. Every pure state has $A_3 < 0.99808534$, and an explicit state has $A_3 > 0.99808495$. This proves the 2015 conjecture of Björk et al., corrects the entry of order 3 in Table 4 of arXiv:2106.11680, and shows that the value 2347/2352 in arXiv:1909.08355 is not the largest one at order 2.",
checker_note="verify.py expands all identities in monomials of 20 variables with exact arithmetic, checks the definiteness of the multipliers exactly and runs in about 10 seconds with the standard library. Separate floating-point code with angular momentum matrices and nine-qubit partial traces agrees with the final values.",
sources=src,software="Python 3.12.9 (standard library for the checker), numpy 2.3.4 and scipy 1.16.3 for the search and the independent test",
notes=["Method: rotation-invariant semidefinite hierarchy with four copies of the state and four conjugate copies, rounded to exact certificates.",
"Hypotheses: pure states of spin 9/2 only. Mixed states are not covered.",
"The answer was expected. The closest earlier statement is the conjecture in Stars of the quantum Universe (Phys. Scr. 90, 108008, 2015). arXiv:1909.08355 and a web page of M. Grassl assert nonexistence without proof. New here are the proof, the exact maximum of A_3 at order 2 and the bound for all states.",
"Closest method: arXiv:2611.05757 uses positive identities on several copies for four and seven qubits. It does not treat spin 9/2.",
"Open: uniqueness of the maximiser at order 2 up to rotations, the exact maximum of A_3 over all states (numerically 0.998084955768), and a proof without computer algebra.",
"PASS lines certify the identities, the definiteness and the exact values. The positivity lemmas and the final arguments are in proof.md."],
[setup field])
assert len(r['title'])<=110
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False); print(len(src),len(r['title']))
E
python3 w/mkres.py
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json | cut -c1-160
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/home|/lvm|lean4human" out --include=* | cut -c1-140
find out -type f | xargs ls -la | awk '{print $5,$9}'; python3 -I /TOOLS/list_issues.py PC-11773 | tail -3; python3 -I /TOOLS/list_issues.py PC-9011773 --comments 11773 | cut -c1-200; date -u

description:
Write remaining deliverables and run final checks
````

### TOOL RESULT  2026-12-28T11:35:57

````
13 89
out/summary.json:20:  "https://github.com/lean4human/L4H-20261210-065343-F63C-DenisEtAlMaxAnticoherenceOrderFixedPurity (problem statement on
out/sources.md:13:- https://github.com/lean4human/L4H-20261210-065343-F63C-DenisEtAlMaxAnticoherenceOrderFixedPurity (problem statement on p
4084 out/README.md
115101 out/certificate.json
1116 out/check_output.txt
2308 out/log.md
12034 out/proof.md
5600 out/summary.json
467 out/runs/independent_test.log
3137 out/sources.md
2881 out/src/independent_test.py
790 out/src/search/README.md
1429 out/src/search/all0.py
2888 out/src/search/alldual.py
2128 out/src/search/allsdp.py
1043 out/src/search/allsdp2.py
2488 out/src/search/dual.py
1976 out/src/search/dual2.py
4560 out/src/search/exactdual.py
810 out/src/search/greedy2.py
1343 out/src/search/ipm.py
1184 out/src/search/ipm2.py
1261 out/src/search/lib2.py
1288 out/src/search/lift.py
1638 out/src/search/lift2.py
958 out/src/search/mkcert.py
3105 out/src/search/mult.py
3271 out/src/search/quot.py
1873 out/src/search/run1.py
1276 out/src/search/sel.py
1090 out/src/search/shrink.py
3064 out/src/search/star.py
20740 out/verify.py
0 issue(s) name PC-11773
0 issue(s) name PC-9011773
Mon Dec 28 11:35:57 UTC 2026
````

### TOOL CALL Bash  2026-12-28T11:36:09

````
command:
sed -i 's|For order-2 states its bound was better than the published best value 2347/2352\.|For order-2 states its upper bound was larger than the published best value 2347/2352, so that value was in doubt.|' out/log.md; grep -c "was in doubt" out/log.md
python3 -c "
t=open('out/proof.md').read();print(t.count('\$')%2)"
rm -rf w/clean; mkdir w/clean; cp out/src/search/*.py w/clean/; cd w/clean; export OMP_NUM_THREADS=1
(timeout 170 python3 -I lift2.py . > A.log 2>&1) &
(timeout 170 python3 -I quot.py . > B.log 2>&1 && python3 -I sel.py . >> B.log 2>&1 && python3 -I star.py . >> B.log 2>&1 && python3 -W ignore -I shrink.py . >> B.log 2>&1 && python3 -W ignore -I exactdual.py . >> B.log 2>&1 && python3 -I mult.py . >> B.log 2>&1) &
(timeout 170 python3 -I all0.py . > C.log 2>&1 && python3 -W ignore -I greedy2.py . >> C.log 2>&1 && python3 -W ignore -I alldual.py . 2e-7 >> C.log 2>&1) &
wait; tail -n 2 A.log B.log C.log | cut -c1-200; python3 -I mkcert.py . certificate.json && cp ../../out/verify.py . && python3 -I verify.py 2>/dev/null | grep -E "CLAIM|ALL|FAILED" | cut -c1-40

description:
Rebuild all certificates in a clean folder and check them

timeout:
300000
````

### TOOL CALL WebSearch  2026-12-28T11:36:10

````
query:
doctoral thesis anticoherent spin states maximal order existence proof nonexistence spin 9/2 order three multipole "anticoherence" symmetric multiqubit states

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:36:11

````
query:
spin codes SU(2) covariant nonexistence one-dimensional code distance 4 spin 9/2 semidefinite programming bounds permutation-invariant pure states k-uniform symmetric states

mode:
standard
````

### TOOL RESULT  2026-12-28T11:37:42

````
1
0
[1]   Done                    ( timeout 170 python3 -I lift2.py . > A.log 2>&1 )
[3]+  Done                    ( timeout 170 python3 -I all0.py . > C.log 2>&1 && python3 -W ignore -I greedy2.py . >> C.log 2>&1 && python3 -W ignore -I alldual.py . 2e-7 >> C.log 2>&1 )
[2]+  Done                    ( timeout 170 python3 -I quot.py . > B.log 2>&1 && python3 -I sel.py . >> B.log 2>&1 && python3 -I star.py . >> B.log 2>&1 && python3 -W ignore -I shrink.py . >> B.log 2>&1 && python3 -W ignore -I exactdual.py . >> B.log 2>&1 && python3 -I mult.py . >> B.log 2>&1 )
==> A.log <==
rows 3.7701714038848877
[(40, 30, 21), (40, 35, 22), (40, 36, 10), (41, 33, 4), (42, 35, 16), (46, 35, 9), (50, 40, 3), (51, 40, 15), (53, 49, 7), (54, 55, 1), (55, 49, 13), (56, 54, 19), (88, 74, 2), (88, 74, 14), (89, 75, 

==> B.log <==
orders 12 len [517, 521, 521, 523, 525, 526, 526, 527, 533, 538, 540, 542] 17.903764963150024
68

==> C.log <==
min scaled eig ['9.2e-08', '7.5e-06', '3.0e-06', '2.9e-06', '2.4e-07', '1.9e-05', '1.3e-07', '9.1e-06', '1.4e-05', '9.3e-07', '1.2e-06', '1.5e-06']
size 17820 max raw X 3.6e+02
CLAIM 1: PASS  order 3 is equivalent to 
CLAIM 2: PASS  exact identity: |psi|^8 i
CLAIM 3: PASS  order-2 states satisfy A_
CLAIM 4: PASS  every state satisfies A_3
CLAIM 5: PASS  the state of Eq. (65) in 
ALL PASS
[This command modified 1 file you've previously read: ../../out/log.md. Call Read before editing.]
````

### TOOL RESULT  2026-12-28T11:37:47

````
Web search results for query: "spin codes SU(2) covariant nonexistence one-dimensional code distance 4 spin 9/2 semidefinite programming bounds permutation-invariant pure states k-uniform symmetric states"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2310.17652v2"},{"title":"Permutation-Invariant Quantum Codes with Transversal Generalized Phase Gates","url":"https://arxiv.org/html/2310.17652v3"},{"title":"arxiv.org","url":"https://arxiv.org/html/2310.17652v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2408.10323"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2408.10323"},{"title":"SDP bounds on quantum codes","url":"https://arxiv.org/html/2408.10323v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2408.10323v2"},{"title":"Quantum distance of large symmetry-sector codes equals a classical systole","url":"https://arxiv.org/pdf/2612.02314"},{"title":"Intrinsic Quantum Codes","url":"https://arxiv.org/pdf/2511.14840"},{"title":"A Quantum Analog of Delsarte's Linear Programming Bounds","url":"https://arxiv.org/pdf/2502.14165"}]

The search didn't turn up a source that addresses the specific claim you asked about: nonexistence of a one-dimensional SU(2)-covariant spin code at spin 9/2 with distance 4, or SDP bounds for k-uniform symmetric states. The results cover related ground, though.

- **Spin codes and permutation-invariant codes:** A recent paper on permutation-invariant codes with transversal generalized phase gates describes a "Dicke bootstrap" that converts a spin code into a permutation-invariant multiqubit code with the same gate group and distance, so spin codes can be studied in place of multiqubit codes (arXiv 2310.17652). The same paper's abstract says its new spin codes outperform the best known stabilizer codes with transversal T.
- **SDP bounds for quantum codes:** Anglès Munné, Nemec, and Huber give a semidefinite programming hierarchy for the existence of quantum codes with given parameters, with block-diagonalized bounds that scale as O(n^4) (arXiv 2408.10323). They also show that this approach gives tighter bounds than the shadow-enhanced LP bounds in some cases, including nonexistence of ((8,9,3))_2 and ((10,5,4))_2 codes.
- **SU(2) covariant codes:** A 2026 paper on symmetry-sector codes says Kubischta and Teixeira bound the dimension of codes of given distance in a fixed small representation using linear and semidefinite programming (arXiv 2612.02314). That same paper also cites Kubischta and Teixeira for distance bounds on covariant codes. A separate 2025 paper on intrinsic quantum codes presents a distance-3 intrinsic SU(2) code in the spin-13/2 irrep (arXiv 2511.14840).

For the spin-9/2 nonexistence result and the k-uniform symmetric state bounds, the Kubischta–Teixeira papers are the most likely source. A more targeted search on their names or on "anticoherence" and "symmetric subspace" would probably locate them.


````

### TOOL RESULT  2026-12-28T11:37:47

````
Web search results for query: "doctoral thesis anticoherent spin states maximal order existence proof nonexistence spin 9/2 order three multipole "anticoherence" symmetric multiqubit states"

Links: [{"title":"orbi.uliege.be","url":"https://orbi.uliege.be/bitstream/2268/188553/1/PhysRevA.92.052333.pdf"},{"title":"Quantum metrology of rotations with mixed spin states","url":"https://arxiv.org/pdf/2404.15548"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1509.08300"},{"title":"Doctoral thesis (Dissertations and theses)","url":"https://orbi.uliege.be/handle/2268/336540"},{"title":"John Martin DPG16","url":"https://orbi.uliege.be/bitstream/2268/194256/1/John_Martin_DPG16.pdf"},{"title":"Anticoherence measures for pure spin states","url":"https://arxiv.org/pdf/1707.01246"},{"title":"Anticoherence of spin states with point group symmetries","url":"https://arxiv.org/pdf/1509.08300"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1610.05841"},{"title":"JD Thesis Final","url":"https://orbi.uliege.be/bitstream/2268/336540/1/JD_Thesis_Final.pdf"},{"title":"uliege.be","url":"https://orbi.uliege.be/bitstream/2268/183348/2/abstract.pdf"}]

I ran one search. It turned up the relevant literature but not the specific result you asked about: I found no source stating whether a spin-9/2 state anticoherent to order three exists or not.

- **Doctoral thesis:** A 2025 University of Liège thesis by Jérôme Denis, "Bridging Concepts of Quantumness: Phase-space, Entanglement and Anticoherence in Spin Systems," covers anticoherence, defined by the isotropy of spin states resulting from quantum superpositions. The search showed only the front matter and abstract, so I can't confirm whether it treats spin 9/2 or order three.
- **Existence to arbitrary order:** Papers by Martin and colleagues construct infinite families of anticoherent states with point-group symmetry of their Majorana points, showing that anticoherent states do exist to arbitrary order.
- **Cyclic-symmetric and computational results:** A follow-up paper reports that solutions were found using N=t(t+1)(t+2)/6 up to t=120. That paper also gives a method based on linear programming for finding N-qubit C_n-symmetric t-anticoherent states with t < n, when they exist.
- **Nonexistence criterion:** A separate paper gives a nonexistence criterion allowing us to know immediately whether SLOCC classes of symmetric states can contain anticoherent states or not.
- **Spin range checked numerically:** One paper uses its measures of anticoherence to study the existence of anticoherent states for spin quantum numbers up to j=10. Spin 9/2 falls in that range, so its tables may answer your question, but the snippet didn't include them.

A spin-9/2 state corresponds to 9 qubits in the symmetric subspace. To settle the order-three case, check the tables in the j ≤ 10 paper, or the thesis's anticoherence chapter.


````

## ASSISTANT  2026-12-28T11:37:51

One lead needs checking: Kubischta and Teixeira's bounds for SU(2) codes. An order-3 state is a one-dimensional spin-9/2 code of distance 4, so a table of theirs could already settle this.

### TOOL CALL Bash  2026-12-28T11:37:53

````
command:
cd /WORK/PC-9011773; T=/TOOLS
for p in 2502.14165 2612.02314 2511.14840 2408.10323; do echo "=== $p"; python3 -I $T/read_paper.py $p | sed -n '2,3p;6,12p' | cut -c1-1100; for w in "9/2" "spin code" "K=1" "anticoheren" "one-dimensional"; do echo "-- $w"; python3 -I $T/read_paper.py $p --grep "$w" | cut -c1-260 | head -5; done; done 2>&1 | head -120

description:
Check the spin-code bound papers for spin 9/2
````

### TOOL CALL WebSearch  2026-12-28T11:37:54

````
query:
Kubischta Teixeira semidefinite programming linear programming bounds SU(2) spin codes distance table maximum dimension fixed spin

mode:
standard
````

### TOOL RESULT  2026-12-28T11:38:03

````
=== 2502.14165
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
-- 9/2
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
-- spin code
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
-- K=1
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^
[... 4433 more characters cut ...]
````

### TOOL RESULT  2026-12-28T11:38:09

````
Web search results for query: "Kubischta Teixeira semidefinite programming linear programming bounds SU(2) spin codes distance table maximum dimension fixed spin"

Links: [{"title":"SDP bounds on quantum codes","url":"https://arxiv.org/html/2408.10323v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2408.10323"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2408.10323v2"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2408.10323"},{"title":"arxiv.org","url":"https://arxiv.org/html/2310.17652v2"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.19901v1"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.19901"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2310.17652v2"},{"title":"Permutation-Invariant Quantum Codes with Transversal Generalized Phase Gates","url":"https://arxiv.org/html/2310.17652v3"},{"title":"Semidefinite programming bounds on the size of entanglement-assisted codeword stabilized quantum codes","url":"https://arxiv.org/pdf/2311.07111"}]

The search didn't turn up an SDP or LP bounds paper by Kubischta and Teixeira on SU(2) spin codes, so I couldn't confirm a distance table or maximum-dimension results for fixed spin.

What did turn up:

- **Kubischta and Teixeira, "The Not-So-Secret Fourth Parameter of Quantum Codes" (arXiv:2310.17652):** This is the closest match. It builds spin codes, which are a K dimensional subspace of a spin-j irrep, and connects them to permutation-invariant multiqubit codes through the Dicke bootstrap. It frames spin codes as easier to find, since they transform in a single irrep of SU(2) instead of a tensor product of irreps. It also cites a result that the LP bound on distance for non-additive codes is at most one above the stabilizer LP bound for small n. I did not see SDP bounds or a spin-code distance table in the excerpts.
- **SDP bounds on quantum codes (Anglès Munné, Nemec, Huber, arXiv:2408.10323):** This paper gives an SDP hierarchy for quantum codes, and its bounds are tighter than the "enhanced" quantum linear programming bounds that include the shadow inequalities by Rains. It is not about SU(2) spin codes specifically, so it is related background rather than a match.

A follow-up search for the Kubischta–Teixeira paper's later versions or a title containing "spin codes" and "linear programming" would be the next step if the distance table is essential.


````

## ASSISTANT  2026-12-28T11:38:11

`pdftotext` isn't on this machine, so 2502.14165 came back unread. I'll look for another PDF reader and find the exact citation in 2612.02314.

### TOOL CALL Bash  2026-12-28T11:38:14

````
command:
T=/TOOLS
python3 -I $T/read_paper.py 2612.02314 --grep "Kubischta" | cut -c1-420 | head -8
ls -la /PAPERS | grep -E "2502.14165" ; for m in fitz pypdf PyPDF2 pdfminer; do for py in python3 /TOOLS/python3; do $py -c "import $m;print('$py','$m')" 2>/dev/null; done; done; which mutool gs qpdf pdf2txt.py
for p in 2511.14840 2408.10323; do echo "== $p"; for w in "9/2" "anticoheren" "distance 4"; do python3 -I $T/read_paper.py $p --grep "$w" 2>&1 | cut -c1-240 | head -4; done; done

description:
Find a PDF reader and the exact spin-code citation
````

### TOOL RESULT  2026-12-28T11:38:15

````
98: The lower bound is not new in spirit. For the trivial character and $\mathrm{SU}(2)$ it is the anticoherence of spaces of point-group invariants [ 49 ] . Kubischta and Teixeira [ 34 ] prove $d\geq t+1$ for twisted unitary $t$-groups acting logically on a covariant code, and Corollary 3.2 is the vers
  227: Corollary 3.2 is the stabilizer counterpart of the bound of Kubischta and Teixeira for twisted unitary $t$-groups acting by logical gates [ 34 ] . On regular orbits it is sharp for large systems in all computed cases (Theorem 4.11 , Conjecture 5.4 ), while on the minimal orbit it can be far from sha
 1778: E. Kubischta and I. Teixeira (2023)
 1794: E. Kubischta and I. Teixeira (2024)
 1809: E. Kubischta and I. Teixeira (2025)
 1820: E. Kubischta and I. Teixeira (2025)
 1834: E. Kubischta and I. Teixeira (2026)
 2130: In the constructions of Gross [ 24 , 47 ] and Kubischta–Teixeira [ 33 , 34 ] the roles of the two tensor factors are exchanged. The code is a single copy $\rho\otimes v$ of an irreducible representation, $K$ acts on it by logical gates, and the vector $v$ in the multiplicity space is chosen to satis
-rw-rw-r--    1 user user   852122 Dec 28 11:38 2502.14165.pdf
/usr/bin/gs
== 2511.14840
== 2408.10323
````

### TOOL CALL WebFetch  2026-12-28T11:38:16

````
url:
https://arxiv.org/pdf/2502.14165

prompt:
Does this paper give bounds (table) for spin codes, i.e. subspaces of a single spin-j irrep of SU(2), with dimension K and distance d? In particular what does it say for spin j=9/2 and K=1 with distance 4 (or for anticoherent states)? Quote the relevant lines, tables and the method (LP, shadow, SDP).
````

### TOOL RESULT  2026-12-28T11:38:20

````
I can't answer this from the content you provided. It's a raw, compressed PDF stream (FlateDecode-encoded binary with a truncated tail), so I can't see any readable text, tables, or method descriptions. I can't tell whether the paper includes spin-code bounds, what it says for j = 9/2 with K = 1 and distance 4, or whether it uses LP, shadow, or SDP methods.

To get an answer, you could:
- Paste the paper's extracted text, or the relevant section and table.
- Share the arXiv or journal link, if you have one, and paste the abstract or the section on spin codes.

[Binary content (application/pdf, 832.2KB) also saved to [agent-state path redacted]
````

## ASSISTANT  2026-12-28T11:38:22

Ghostscript can extract the text.

### TOOL CALL Bash  2026-12-28T11:38:24

````
command:
T=/TOOLS; mkdir -p dl/delsarte
gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=dl/delsarte/t.txt /PAPERS/2502.14165.pdf 2>&1 | tail -2; wc dl/delsarte/t.txt
head -40 dl/delsarte/t.txt | cut -c1-200
for w in "9/2" "spin" "anticoheren" "Table" "K = 1" "semidefinite" "shadow" "SU(2)"; do echo "-- $w: $(grep -c -- "$w" dl/delsarte/t.txt)"; grep -n -- "$w" dl/delsarte/t.txt | cut -c1-200 | head -7; done
python3 -I $T/read_paper.py 2612.02314 --lines 1809-1846 | cut -c1-300

description:
Extract the Delsarte-bound paper and look for spin 9/2
````

### TOOL RESULT  2026-12-28T11:38:27

````
5121  45405 465082 dl/delsarte/t.txt
               AQuantum Analog of Delsarte’s Linear Programming Bounds
                            By
                         RUI S. OKADA
                         DISSERTATION
             Submitted in partial satisfaction of the requirements for the degree of
                      DOCTOROFPHILOSOPHY
                             in
                          Mathematics
                            in the
                     OFFICE OF GRADUATE STUDIES
                            of the
                     UNIVERSITY OF CALIFORNIA
                           DAVIS
                           Approved:
                        Greg Kuperberg, Chair
                          Eric Babson
   arXiv:2502.14165v1  [quant-ph]  20 Feb 2025
                         Bruno Nachtergaele
                        Committee in Charge
                            2023
                             i
                                                       Contents
                 Abstract                                                                                iii
                 Acknowledgments                                                                          iv
               Chapter 1.  Introduction and Background                                                    1
                 1.1.  Classical Error Correction                                                         3
                 1.2.  Quantum Probability                                                                6
                 1.3.  Quantum Error Correction                                                          13
               Chapter 2.  Quantum Metrics and Quantum Codes                                             17
                 2.1.  Quantum Metrics                                                                   17
                 2.2.  Quantum Codes                                                                     19
                 2.3.  Quantum Metrics from Representations of Algebras                                  26
                 2.4.  Distance 2 Codes for the su(2) Quantum Metrics                                    47
                 2.5.  Distance 3 Codes for the Cliﬀord Quantum Metrics                                  50
               Chapter 3.  Quantum Linear Programming Bounds                                             56
                 3.1.  Multiplicity-Free, 2-Homogeneous Quantum Metric Spaces                            56
                 3.2.  The Quantum Linear Programming Bound                                              73
                 3.3.  Self-Dual Linear Inequalities                                                     82
                 3.4.  Numerical Bounds                                                                  88
                 3.5.  Analytical Distance 2 Bounds                                                      92
-- 9/2: 0
-- spin: 43
grep: dl/delsarte/t.txt: binary file matches
-- anticoheren: 0
-- Table: 8
grep: dl/delsarte/t.txt: binary file matches
-- K = 1: 0
-- semidefinite: 0
-- shadow: 5
grep: dl/delsarte/t.txt: binary file matches
-- SU(2): 10
grep: dl/delsarte/t.txt: binary file matches
 1809: E. Kubischta and I. Teixeira (2025)
 1810: 
 1811: Intrinsic quantum codes .
 1812: 
 1813: External Links: 2511.14840
 1814: 
 1815: Cited by: Remark A.2 ,
 1816: §1 ,
 1817: §8 .
 1818: 
 1819: [36]
 1820: E. Kubischta and I. Teixeira (2025)
 1821: 
 1822: Permutation-invariant quantum codes with transversal generalized phase gates .
 1823: 
 1824: IEEE Trans. Inf. Theory 71 , pp. 485–498 .
 1825: 
 1826: External Links: Document ,
 1827: 2310.17652
 1828: 
 1829: Cited by: §1 ,
 1830: §2.2 ,
 1831: §8 .
 1832: 
 1833: [37]
 1834: E. Kubischta and I. Teixeira (2026)
 1835: 
 1836: MacWilliams identities for intrinsic quantum codes .
 1837: 
 1838: External Links: 2604.16023
 1839: 
 1840: Cited by: §1 .
 1841: 
 18
[... 144 more characters cut ...]
````

## ASSISTANT  2026-12-28T11:38:29

Two relevant leads: Okada's thesis (LP bounds for su(2) codes, Section 3.4) and arXiv:2604.16023 (MacWilliams identities for intrinsic codes). I'm checking both.

### TOOL CALL Bash  2026-12-28T11:38:32

````
command:
T=/TOOLS
grep -a -n "Numerical Bounds\|Table \|Figure 3" dl/delsarte/t.txt | cut -c1-200 | head -20
L=$(grep -a -n "Numerical Bounds" dl/delsarte/t.txt | tail -1 | cut -d: -f1); sed -n "$((L)),$((L+75))p" dl/delsarte/t.txt | grep -a -v "^ *$" | cut -c1-190
echo "=== 2604.16023"; python3 -I $T/read_paper.py 2604.16023 2>&1 | cut -c1-1900 | head -60
for w in "9/2" "distance 4" "d=4" "Table" "semidefinite" "K=1" "anticoheren" "pure state" "shadow"; do echo "-- $w"; python3 -I $T/read_paper.py 2604.16023 --grep "$w" 2>&1 | cut -c1-330 | head -6; done

description:
Read numerical bounds for su(2) codes in both sources
````

### TOOL RESULT  2026-12-28T11:38:34

````
39:                 3.4.  Numerical Bounds                                                                  88
3466:                                                    3.4. Numerical Bounds
3496:                                    Table 3.1. su(2) Linear Programming Bounds for 3 ≤ n ≤ 30.
3517:                              For the su(2) bounds in Table 3.1, the self-dual inequalities were applied. In comparison to
3552:                         Table 3.2. su(3) Symmetric Power Linear Programming Bounds for 1 ≤ n ≤ 30.
3598:                      Table 3.3. Cl(2n+1) Linear Programming Bounds (with Self-Dual Inequalities)
3658:                        Table 3.4. Cl(2n+1) Linear Programming Bounds (with Self-Dual Inequalities)
3693:                      Table 3.5. Cl(2n) Linear Programming Bounds (with Self-Dual Inequalities) for
3763:                        Table 3.6. Cl(2n) Linear Programming Bounds (with Self-Dual Inequalities) for
                                                    3.4. Numerical Bounds
                   In this section, we present numerically computed upper bounds on the size of quantum codes.
                We used computer software to solve the linear systems in Theorem 3.2.2 for various values of K
                to compute (or approximate) the upper bound on the right-hand side of inequality (3.7). Our
                methodology in computing the upper bounds is a simple binary search program on the dimension
                of the value of distance distributions. We ﬁrst specify the distance and other parameters of the
                code (excluding dimension) we would like to investigate. Next, we specify variables K        := 1,
                                                                                                        lower
                K      := dim(H), and K := Klower+Kupper. The W (j) coeﬃcients of each quantum metric space in
                  upper                            2              t
                Section 3.2.3 are rational, and we may use rational arithmetic to compute simpliﬁed exact rational
                                                                88
                 expressions of the Wt(j) corresponding to the chosen quantum metric space. Using these rational
                 expressions, we produce the linear programs in Theorem 3.2.2 with value K for the optimization
                 software Gurobi [Gur23] and search for a numerical solution to the linear program. If no solution
                 exists then we set K           := K and if a solution exists then we set K              := K. Lastly, we
                                         upper                                                     lower
                 set K := Klower+Kupper and repeat the solving process with the new K value until the diﬀerence
                                   2
                                                              −5
                 between K         andK        is less than 10   . K      is then an approximation of the quantum linear
                             upper        lower                     upper
                 programming bound. Repeating this for various parameters results in the tables of bounds such as
                 those in this section (Tables 3.1, 3.1, 3.2, 3.3, 3.5). We mention that Gurobi does not solve linear
                 systems in exact rational arithmetic. As a result, for certain edge cases where the Wt(j) require
                 high precision (i.e. relatively large values of d or dim(H)), the quantum linear programming bounds
                 may not be accurate. For all smaller values, however, the numerical bounds agree with bounds
                 computed in the same manner with GLPK’s [Mak08] exact rational arithmetic solver. For these
                 cases, this produces formal proofs of bounds, which we apply later in this section. Solving larger
                 cases using exa
[... 10954 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:38:46

````
command:
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2502.14165 (Okada, A Quantum Analog of Delsarte's Linear Programming Bounds, doctoral thesis, UC Davis, 2023). Section 3.4 with Table 3.1. The linear programming bound for a code of distance 4 in the spin 9/2 representation (row n=9) is dimension at most 1. This does not exclude a single state.
- https://arxiv.org/abs/2604.16023 (MacWilliams identities for intrinsic quantum codes). Abstract, section headings and word search. It has semidefinite bounds for codes in group representations. No statement on spin 9/2 was found.
- https://arxiv.org/abs/2612.02314, https://arxiv.org/abs/2511.14840 and https://arxiv.org/abs/2408.10323 (symmetry-sector codes, intrinsic quantum codes, semidefinite bounds on quantum codes). Word search only. No statement on this question at spin 9/2 was found.
E
python3 - <<'E'
s=open('out/README.md').read()
s=s.replace("\n## What stays open","""- A state of order 3 is a one-dimensional code of distance 4 in the spin-9/2 representation. Okada's linear programming bound (arXiv:2502.14165, Table 3.1) gives dimension at most 1 there, so it does not exclude such a state.

## What stays open""",1)
open('out/README.md','w').write(s)
r=open('w/mkres.py').read()
r=r.replace('It does not treat spin 9/2.",','It does not treat spin 9/2. The linear programming bound for codes in arXiv:2502.14165, Table 3.1, allows dimension 1 at distance 4 and spin 9/2, so it does not decide the question.",')
open('w/mkres.py','w').write(r)
E
echo "- $(date -u +'%Y-%m-%d %H:%M') UTC. The search programs were rerun in a clean folder and gave certificates that pass the checker. The literature on codes in spin representations was searched as well. Its linear programming bound does not exclude spin 9/2. Final check of all files." >> out/log.md
python3 w/mkres.py; cd out && python3 -I verify.py > check_output.txt 2>/dev/null; echo exit $?; tail -3 check_output.txt; rm -rf __pycache__; cd ..
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json out/src/search/README.md | head; python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['sources']))"
grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user|/home|/lvm" out | head -3; echo "- 11:42 UTC: all deliverables final, DONE [setup value]" >> notes.md; date -u

description:
Record last sources, rerun the checker and finalise files
````

### TOOL RESULT  2026-12-28T11:38:53

````
16 89
exit 0
  Eq. (65) state: order 2 True, A_3 = 2347/2352, below the maximum: True. Psi_+: order 2 True, below: True
CLAIM 5: PASS  the state of Eq. (65) in arXiv:1909.08355 has A_3 = 2347/2352, below the maximum of claim 3
ALL PASS
[setup value] full solution 16
Mon Dec 28 11:38:53 UTC 2026
````

## ASSISTANT  2026-12-28T11:38:54

Done.

## USER  2026-12-28T11:48:49

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T11:48:51

````
command:
cd /WORK/PC-9011773; date -u; ls -la --time-sort=yes . 2>/dev/null | head -12; ls -la out; wc notes_review.md; cat notes_review.md

description:
Read the review and list current files
````

### TOOL RESULT  2026-12-28T11:48:52

````
Mon Dec 28 11:48:52 UTC 2026
total 196
drwxrwxr-x 4 user user   4096 Dec 28 11:36 .
drwxrwxr-x 7 user user   4096 Dec 28 11:48 ..
-rw-rw-r-- 1 user user   4310 Dec 28 11:38 README.md
-rw-rw-r-- 1 user user 115101 Dec 28 11:30 certificate.json
-rw-rw-r-- 1 user user   1116 Dec 28 11:38 check_output.txt
-rw-rw-r-- 1 user user   2612 Dec 28 11:38 log.md
-rw-rw-r-- 1 user user  12034 Dec 28 11:35 proof.md
-rw-rw-r-- 1 user user   6580 Dec 28 11:38 summary.json
drwxrwxr-x 2 user user   4096 Dec 28 11:31 runs
-rw-rw-r-- 1 user user   3954 Dec 28 11:38 sources.md
drwxrwxr-x 3 user user   4096 Dec 28 11:34 src
-rw-rw-r-- 1 user user  20740 Dec 28 11:35 verify.py
  72 1263 7634 notes_review.md
[setup line removed]
Closest earlier result: Björk, Grassl, de la Hoz, Leuchs, Sánchez-Soto, Phys. Scr. 90, 108008 (2015), Sec. 4, S=9/2: "we conjecture that no third-order unpolarized constellations exist" (conjecture only). arXiv:1909.08355 Sec. 4.4.3 asserts the same without proof.
[setup line removed]

## Does it settle the whole question?

Question (input/problem.json, one part): "Does a pure spin-9/2 state of order 3 exist? Give one, or prove that there is none."
- Settled. Theorem 1 of proof.md: no pure spin-9/2 state has order 3. All pure states are covered, with no added hypothesis.
- The "equivalent finite system" of the question (4x4 system in x_0..x_9) is covered by Lemma 3 (rank 15, same span as T_1,T_2,T_3).
- The proposal accepts "an exact sum-of-squares certificate with rational data". Certificate A is of that kind.
- Nothing narrowed: same definition of order (moments of n.J for k=1,2,3), same spin, hbar=1, pure states.
Theorems 2 and 3 (bounds on A_3) are extras beyond the question.

## What I checked, with my own numbers

Checker. Copied verify.py and certificate.json to ref/run, ran `python3 -I verify.py`: exit 0, 6.7 s, ALL PASS, output identical to check_output.txt (diff empty).
Read all 544 lines. Every identity is proved by full expansion in monomials of 20 variables with integers. Definiteness by exact elimination (Fraction and a+b sqrt(42)).
No CLAIM line is circular. PASS lines 2 to 4 rest on Lemmas 1 and 2 (hand proofs), which I tested separately.
Floating point: none on the proof path. Floats appear only in print statements. Decimal constants (0.251436, 0.99808534, 0.99808495, 0.149536) are exact fractions.
The only rounding is the truncation of `slack` to 60 digits in claim4. The remainder is then recomputed exactly for the truncated value, so it cannot change a claim.
Packed exponents use 3 bits per variable, and the largest exponent is 4, so no overflow.

Own code (ref/mycheck.py, ref/states.py, logs ref/mycheck.log, ref/states.log). Own transvectant by differentiating the binary form, own states by the full 512-dimensional nine-qubit vector and by spin matrices.
- Lemma 1 (a) to (d) on random complex forms at 70 digits: deviations below 1e-70.
- Certificate A: N^4 minus the right side is exactly 0 at 4 random rational points with f and g independent (Fractions). Without the ideal part the residual is -1.9e14, so the test has power.
  Quadratic form p = -5318.46, q = 1754.35, l = -5000, with -p > 0 and pl - q^2 > 0. So negative definite.
- For g = f*: N = -|psi|^2, h_a(g) = h_a(f)*, H11 = sum C(10,s)|h1_s|^2, H12+H21 = 2 Re: all to 1e-68.
- Certificate B: identity residual 1.8e-61 (independent g) and 1.5e-62, 2.5e-62 (g = f*) at 70 digits. Z blocks have smallest eigenvalues 0.037, 1.6e-3, 0.096, 7.7e-5, 5.4e-3, 2.7e-5, 3.7e-4, all positive. Terms use L = 1, 2 only.
  1 - (4/3) lambda = 0.99791967984683920461 = (11623+40 sqrt 42)/11907.
- Lemma 2: H* = sigma H to 2e-69, Gram sums real and positive.
- Certificate C: at 3 random normalised states, Tr rho_3^2 - 0.251436 - Gram = 1.906231154476863327e-7 each time (equal to 25 digits). X blocks: smallest eigenvalues from 8.7e-9 to 2.6e-5, all positive.
- Lemma 4: p
[... 4365 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:49:01

````
command:
cd /WORK/PC-9011773; ls dl; ls -la dl/stars 2>/dev/null
grep -nE "largest|the maximum|maximiser|unique|only|the order-2 state|Lemma 3|Lemma 4|reprinted" out/README.md out/proof.md out/summary.json out/sources.md | cut -c1-330
python3 -I /TOOLS/list_issues.py PC-11773 | tail -2; python3 -I /TOOLS/list_issues.py PC-9011773 --comments 11773 | cut -c1-200 | tail -3

description:
Find loose wording and recheck public issues
````

### TOOL CALL WebSearch  2026-12-28T11:49:01

````
query:
Bannai Tagami "A note on anticoherent spin states" 2011 arXiv

mode:
standard
````

### TOOL RESULT  2026-12-28T11:49:02

````
api
delsarte
denis
grassl
l4h
op57
spin52
ucm
z
zfull
out/README.md:24:5. The states of Eq. (65) in arXiv:1909.08355 have order 2 and $\mathcal A_3=2347/2352=0.99787414\ldots$, which is below the maximum in claim 3.
out/README.md:28:`python3 -I verify.py` runs in about 10 seconds with the standard library only. All arithmetic is exact. It does not repeat any search.
out/README.md:42:- New here, as far as our search shows: a proof, the exact maximum of $\mathcal A_3$ for order 2, and the bound for all states. The maximum corrects arXiv:1909.08355, which gives 2347/2352 as the largest value at order 2.
out/README.md:48:- Uniqueness of $\Psi_-$ as the maximiser in claim 3, up to rotations.
out/proof.md:19:Theorem 2 and Theorem 3 each imply Theorem 1. Theorem 1 also has its own, shorter certificate, which uses rational numbers only.
out/proof.md:62:**Lemma 3.** For a normalised state and $t\in\{1,2,3\}$: order $t$ holds if and only if $T_L=0$ for $1\le L\le t$.
out/proof.md:80:**Lemma 4.** $\mathrm{Tr}\,\rho_3^2=\frac14N^2+\frac9{10}t_1+\frac32t_2+t_3$ for normalised states.
out/proof.md:86:Since $N^2=1$ and $t_L\ge0$, Lemma 4 gives $\mathcal A_3=1-\frac43(\frac9{10}t_1+\frac32t_2+t_3)$. So $\mathcal A_3=1$ exactly when $T_1=T_2=T_3=0$.
out/proof.md:100:*Proof of Theorem 1.* Let $\psi$ be a state of order 3. By Lemma 3, $T_1=T_2=T_3=0$ at $(f,g)=(f,f^*)$.
out/proof.md:109:**Certificate B.** There are seven classes $(J,\sigma)$, namely 2D, 4S, 6S, 8S, 10D, 12D, 14D, with lists of pairs, matrices $V_b$, $Z_b$ and numbers $u_{Lij}$ (68 of them, $L=1,2$ only). All entries are in $\mathbb Q(\sqrt{42})$, and
out/proof.md:117:So $t_3\ge\lambda$ for a normalised state, and Lemma 4 gives $\mathcal A_3=1-\frac43t_3\le1-\frac43\lambda=\frac{11623+40\sqrt{42}}{11907}$.
out/proof.md:132:Claim 4 computes $e<10^{-29}$ exactly as a rational number and checks $e<\epsilon$. With $N^2=1$, Lemma 2 and Lemma 4,
out/proof.md:142:- The entry "order 3" for spin 9/2 in Table 4 of arXiv:2106.11680 is wrong. The state listed there is $\Psi_-$. It has order 2, and it is the order-2 state with the largest $\mathcal A_3$.
out/proof.md:143:- arXiv:1909.08355, Eq. (65), gives a family with $\mathcal A_3=2347/2352=0.99787414\ldots$ as the order-2 states with the largest $\mathcal A_3$. This is not the maximum. $\Psi_-$ has a larger value (Claim 5).
out/proof.md:144:For Eq. (65) the levels differ by 4. The forms $R_{ab}$, $T_1$ and $T_2$ contain only products $\overline{x_i}x_j$ with $|i-j|\le3$. So they depend only on the weights $13/64$, $15/32$, $21/64$ and not on the phase, and $R$ is diagonal. Claim 5 checks $T_1=T_2=0$ and the value of $\mathcal A_3$ for the whole fam
out/proof.md:148:- Whether $\Psi_-$ is the only maximiser in Theorem 2 up to rotations.
out/summary.json:7: "result": "No pure spin-9/2 state has order 3. Write the state as a binary form $f$ of degree 9 with time reverse $g$. Order 3 means that the transvectants $T_1, T_2, T_3$ of $f$ and $g$ vanish. An exact identity with rational coefficients, of degree 4 in the state and degree 4 in its conjugate, writes $\\lang
out/summary.json:13:  "https://arxiv.org/abs/1707.01246 (Baguette, Martin). Abstract and word search only. No statement on spin 9/2 was found.",
out/summary.json:14:  "https://arxiv.org/abs/2605.29436 (mixed-state anticoherence). Abstract and word search only. No statement on spin 9/2 was found.",
out/summary.json:15:  "https://api.datacite.org/dois/10.5281/zenodo.25119300 (He, Exact spin thresholds for pure anticoherence with and without repeated Majorana points). Abstract only. At order three it gives thresholds for repeated Majorana points and no statement on spin 9/2 without repetition.",
out/summary.json:16:  "https://doi.org/10.1088/0031-8949/90/10/108008 (Björk, Grassl, de la Hoz, Leuchs, Sánchez-Soto, Stars of the quantum Universe, 2015). Read as reprinted in the thesis below. Section 4 conjectures that no third-order unpolarized constellation exists for spin 9/2 and describes th
[... 2425 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-28T11:49:02

````
query:
Crann Pereira Kribs "Spherical designs and anticoherent spin states" 2010 arXiv full text pdf

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T11:49:03

````
query:
"Stars of the quantum Universe: extremal constellations on the Poincaré sphere" Physica Scripta 90 108008 open access pdf

mode:
standard
````

### TOOL RESULT  2026-12-28T11:49:06

````
Web search results for query: "Bannai Tagami "A note on anticoherent spin states" 2011 arXiv"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2306.00532v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.29436"},{"title":"Anticoherence measures for pure spin states","url":"https://arxiv.org/pdf/1707.01246"},{"title":"Quantum metrology of rotations with mixed spin states","url":"https://arxiv.org/html/2404.15548v3"},{"title":"Anticoherence of spin states with point group symmetries","url":"https://arxiv.org/pdf/1509.08300"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1610.05841"},{"title":"Coherent Generation and Protection of Anticoherent Spin States","url":"https://arxiv.org/pdf/2505.06154"},{"title":"Tensor Representation of Spin States","url":"https://arxiv.org/pdf/1409.1106"},{"title":"Protecting Quantum States via the Super-Zeno Effect and Anticoherence","url":"https://arxiv.org/pdf/2606.04681"},{"title":"Orthonormal bases of extreme quantumness","url":"https://arxiv.org/pdf/2306.00532"}]

I couldn't find the Bannai–Tagami paper "A note on anticoherent spin states" (2011) in these results, so I can't confirm its arXiv ID or abstract. The results did include related work on anticoherence:

- **Pereira and Paul-Paddock, "Anticoherent Subspaces" (arXiv:1610.05841):** extends anticoherent spin states to subspaces, with a 2017 revision that corrects an error in section three. The paper extends the notion of anticoherent spin states to anticoherent subspaces.
- **"Anticoherence measures for pure spin states" (arXiv:1707.01246):** introduces measures of anticoherence that place any state between coherent and anticoherent states.
- **"Anticoherence of spin states with point group symmetries" (arXiv:1509.08300):** studies anticoherent states with symmetry constraints and proves that anticoherent states exist to all orders.
- **"Orthonormal bases of extreme quantumness" (arXiv:2306.00532):** considers anticoherence for whole orthonormal bases of spin states rather than single states.

A follow-up search using the exact title, or "Bannai anticoherent" with the arXiv listing, may locate the 2011 note.


````

### TOOL RESULT  2026-12-28T11:49:07

````
Web search results for query: ""Stars of the quantum Universe: extremal constellations on the Poincaré sphere" Physica Scripta 90 108008 open access pdf"

Links: [{"title":"s3.cern.ch","url":"https://s3.cern.ch/inspire-prod-files-6/6176153f09dde6b85730cafc51193a8f"},{"title":"docta.ucm.es","url":"https://docta.ucm.es/rest/api/core/bitstreams/[id]/content"},{"title":"docta.ucm.es","url":"https://docta.ucm.es/rest/api/core/item/[id]/export/endnote"},{"title":"Extremal quantum states and their Majorana constellations","url":"https://ar5iv.arxiv.org/html/1503.03446"},{"title":"Extremal quantum states and their Majorana constellations","url":"https://arxiv.org/pdf/1503.03446"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2110.11361"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2206.00195v1"},{"title":"Stellar representation of extremal Wigner-negative spin states","url":"https://arxiv.org/pdf/2206.00195"},{"title":"ir.cwi.nl","url":"https://ir.cwi.nl/pub/34006/34006.pdf"},{"title":"Orthonormal bases of extreme quantumness","url":"https://arxiv.org/pdf/2306.00532"}]

The paper is an Invited Comment by Gunnar Björk, Markus Grassl, Pablo de la Hoz, Gerd Leuchs and Luis L. Sánchez-Soto, published in Physica Scripta 90 (2015) 108008, and it is open access. A PDF copy is hosted at s3.cern.ch (an INSPIRE file link), and the search snippet shows the front matter with a Creative Commons Attribution 3.0 licence notice. I only saw the first pages, so I haven't confirmed the full text.

The paper's core idea is that, using the Majorana representation, the problem of finding the most unpolarized quantum light states reduces to distributing a number of points uniformly over the surface of the Poincaré sphere. A closely related arXiv preprint, "Extremal quantum states and their Majorana constellations" (arXiv:1503.03446), covers the same topic and is also available as a PDF.


````

### TOOL RESULT  2026-12-28T11:49:07

````
Web search results for query: "Crann Pereira Kribs "Spherical designs and anticoherent spin states" 2010 arXiv full text pdf"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1610.05841"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1610.05841"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/1610.05841"},{"title":"Anticoherent Subspaces","url":"https://arxiv.org/pdf/1610.05841"},{"title":"Anticoherent Subspaces","url":"https://www.arxiv-vanity.com/papers/1610.05841/"},{"title":"Spin-coherent quantum designs","url":"https://arxiv.org/pdf/2608.11310"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2306.00532v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.29436"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1509.08300"},{"title":"Geometric Entanglement of Symmetric States and the Majorana Representation","url":"https://arxiv.org/pdf/1010.4777"}]

I didn't find the 2010 Crann, Pereira, Kribs paper itself, and none of the results gave its arXiv ID or full text.

The closest hit is a later paper, "Anticoherent Subspaces" by Rajesh Pereira and Connor Paul-Paddock (arXiv:1610.05841, 2016). It says spin-1 and spin-3/2 states were anticoherent of order 1 if and only if their Majorana representations were spherical 1-designs, which is the earlier connection between the two concepts. It also reports that the conjecture linking them was shown in [2] to be false in both directions. The paper cites an earlier work for this conjecture, but the results don't identify that reference as the 2010 Crann, Pereira, Kribs paper, so I can't confirm it is the one you want.

A third result, a 2026 preprint on spin-coherent designs, is about related topics but isn't the paper you asked for.

To get the 2010 paper, try searching arXiv or Google Scholar directly for the exact title, or check the reference list of arXiv:1610.05841 for its full citation and arXiv number.


````

## ASSISTANT  2026-12-28T11:49:11

The Stars article has an open PDF. For the other two I'll look up open copies through OpenAlex and CrossRef.

### TOOL CALL Bash  2026-12-28T11:49:16

````
command:
cd /WORK/PC-9011773; mkdir -p dl/stars dl/bt
UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 60 -A "$UA" https://s3.cern.ch/inspire-prod-files-6/6176153f09dde6b85730cafc51193a8f -o dl/stars/a.pdf &
curl -s -m 60 -A "$UA" "https://api.openalex.org/works?search=anticoherent%20spin%20states%20spherical%20designs&per-page=15" -o dl/bt/oa1.json &
curl -s -m 60 -A "$UA" "https://api.openalex.org/works?search=note%20on%20anticoherent%20spin%20states&per-page=15" -o dl/bt/oa2.json &
curl -s -m 60 -A "$UA" "https://zenodo.org/api/records/25119300" -o dl/bt/z.json &
wait
file dl/stars/a.pdf; head -c 200 dl/bt/z.json; echo
gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=dl/stars/t.txt dl/stars/a.pdf 2>&1 | tail -2
grep -a -n -i "conjecture\|MAGMA\|feasible\|S = 9\|9/2" dl/stars/t.txt | cut -c1-220 | head -20
python3 -I - dl/bt/oa1.json dl/bt/oa2.json <<'E'
import json,sys
seen=set()
for f in sys.argv[1:]:
    try: d=json.load(open(f))
    except Exception as e: print(f,e); continue
    for w in d.get('results',[]):
        t=w.get('title') or ''
        if w['id'] in seen or 'coheren' not in t.lower(): continue
        seen.add(w['id']); print(w['publication_year'],t[:80],'|',w['doi'],'|',[l.get('landing_page_url') or l.get('pdf_url') for l in w['locations']][:4])
E

description:
Fetch the Stars article and look up open copies of the two papers
````

### TOOL RESULT  2026-12-28T11:50:16

````
[1]   Done                    curl -s -m 60 -A "$UA" https://s3.cern.ch/inspire-prod-files-6/6176153f09dde6b85730cafc51193a8f -o dl/stars/a.pdf
[2]   Done                    curl -s -m 60 -A "$UA" "https://api.openalex.org/works?search=anticoherent%20spin%20states%20spherical%20designs&per-page=15" -o dl/bt/oa1.json
[3]-  Done                    curl -s -m 60 -A "$UA" "https://api.openalex.org/works?search=note%20on%20anticoherent%20spin%20states&per-page=15" -o dl/bt/oa2.json
[4]+  Exit 28                 curl -s -m 60 -A "$UA" "https://zenodo.org/api/records/25119300" -o dl/bt/z.json
dl/stars/a.pdf: PDF document, version 1.7
head: cannot open 'dl/bt/z.json' for reading: No such file or directory

346:              4. Stars of the quantum Universe                                       counting, it was conjectured in [22] that ﬁve-photon anti-
368:              implemented in the computer algebra system MAGMA                       the maximumsumofStokesoperatorvariances. Since for any
370:              we can detect when no feasible solution exists.                                           áSñ=0,
405:                                                                                                                                                                       The S = 9 2 case is rather typical for S > 4: sev
420:                         constellations we have found for S = 9 2. The last constellation,                                                                    which one can easily compute the points of the Majorana
428:                         are second-order unpolarized, but we conjecture that no third-                                                                       solutions depending on the cost function one tries to opti
446:                        9/2    Three triangles                2    similar    2    1    three staggered triangles          1    similar     1
464:              those represented by the Platonic solids, the conjecture is not        point charges on the surface of a sphere so that the electro-
486:              therefore conjecture that if an optimal spherical design of            vex hull of the mixed SU(2) coherent states [40]. This convex
614:                         rical t-design. Our conjecture is that this is indeed true for                                                                                      Soc. 9 399–416
668:                      conjecture J. Phys. A: Math. Gen. 21 3749–56                   [38] Edmundson J R 1992 The distribution of point charges on the
689:              [29] http://magma.maths.usyd.edu.au/magma/                                     of places of exit on the surface of pollen grains Recueil Trav.
690:              [30] Bosma W, Cannon J and Playoust C 1997 The Magma algebra                   Bot. Néerl. 27 1–84
````

## ASSISTANT  2026-12-28T11:50:19

The Stars article is now opened directly, and the sentence is at line 428 of its text. OpenAlex returned nothing useful, so I'm trying other indexes with short timeouts.

### TOOL CALL Bash  2026-12-28T11:50:24

````
command:
cd /WORK/PC-9011773
UA="Mozilla/5.0 (compatible; generic-research-client)"
head -c 250 dl/bt/oa1.json; echo
sed -n '1,30p' dl/stars/t.txt | grep -a -v "^ *$" | cut -c1-170 | head -12; sed -n '403,430p' dl/stars/t.txt | cut -c1-110 | grep -a -v "^ *$"
curl -s -m 25 -A "$UA" "https://api.crossref.org/works?query.bibliographic=Bannai+Tagami+note+on+anticoherent+spin+states&rows=3" -o dl/bt/c1.json &
curl -s -m 25 -A "$UA" "https://api.crossref.org/works?query.bibliographic=Crann+Pereira+Kribs+spherical+designs+anticoherent+spin+states&rows=3" -o dl/bt/c2.json &
curl -s -m 25 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/search?query=anticoherent+spin+states&limit=25&fields=title,year,externalIds,openAccessPdf" -o dl/bt/s2.json &
curl -s -m 25 -A "$UA" "https://api.datacite.org/dois/10.5281/zenodo.25119300" -o dl/bt/dc.json &
wait
python3 -I - <<'E'
import json
for f in ('c1','c2'):
    try:
        for w in json.load(open(f'dl/bt/{f}.json'))['message']['items']: print(f,w.get('title'),w['DOI'])
    except Exception as e: print(f,repr(e)[:90])
try:
    for w in json.load(open('dl/bt/s2.json'))['data']: print(w['year'],w['title'][:80],w['externalIds'].get('ArXiv'),w['externalIds'].get('DOI'),(w['openAccessPdf'] or {}).get('url'))
except Exception as e: print('s2',repr(e)[:90],open('dl/bt/s2.json').read()[:150])
E

description:
Verify the Stars quote and search other indexes for the papers
````

### TOOL CALL WebSearch  2026-12-28T11:50:25

````
query:
Eiichi Bannai Makoto Tagami anticoherent spin states spherical designs J. Phys. A 44 342002 arxiv.org/abs/1104

mode:
extended
````

### TOOL RESULT  2026-12-28T11:50:42

````
{"error":"Rate limit exceeded","message":"Insufficient budget. This request has no API key, so it counts against the free daily budget shared by everyone on your network's IP address, and that budget is used up ($0 remaining; resets at 16:34 UTC). Us
        Physica Scripta
        INVITED COMMENT • OPEN ACCESS                                       Related content
                                                                               - Quantum versus classical polarization
        Stars of the quantum Universe: extremal                                 states: when multipoles count
                                                                                L L Sánchez-Soto, A B Klimov, P de la
                                                                                Hoz et al.
        constellations on the Poincaré sphere
                                                                               - Quantum polarization tomography of bright
        To cite this article: Gunnar Björk et al 2015 Phys. Scr. 90 108008      squeezed light
                                                                                C R Müller, B Stoklasa, C Peuntinger et al.
                                                                               - Quantum polarization characterization and
                                                                                tomography
                         Figure 3. The multipole cumulative distribution M                                 
                         of the multipole order M for all the 31 maximally unpolarized                        
                         constellations we have found for S = 9 2. The last constellation,                    
                         number 32, corresponds to an SU(2) coherent state, taken as a                        
                         reference.
                         moments (M = 4) as a function of the direction on the                                
                         Poincaré sphere for this state.
                                                        In this space there are at least 31 different         
                                  S9=             2.
                         constellations with six different abstract symmetry groups that                      
                         are second-order unpolarized, but we conjecture that no third-                       
                         order unpolarized constellations exist. The constellations                           
                         differ in how the aggregated multipole strength                                      
[1]   Done                    curl -s -m 25 -A "$UA" "https://api.crossref.org/works?query.bibliographic=Bannai+Tagami+note+on+anticoherent+spin+states&rows=3" -o dl/bt/c1.json
[3]-  Done                    curl -s -m 25 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/search?query=anticoherent+spin+states&limit=25&fields=title,year,externalIds,openAccessPdf" -o dl/bt/s2.json
[4]+  Done                    curl -s -m 25 -A "$UA" "https://api.datacite.org/dois/10.5281/zenodo.25119300" -o dl/bt/dc.json
[2]+  Done                    curl -s -m 25 -A "$UA" "https://api.crossref.org/works?query.bibliographic=Crann+Pereira+Kribs+spherical+designs+anticoherent+spin+states&rows=3" -o dl/bt/c2.json
c1 ['A note on anticoherent spin states'] 10.1088/1751-8113/44/34/342002
c1 ['Coherent generation and protection of anticoherent spin states'] 10.21468/scipostphyscore.9.1.001
c1 ['Anticoherent spin-2 states and spherical designs'] 10.1088/1751-8121/ac971d
c2 ['Spherical designs and anticoherent spin states'] 10.1088/1751-8113/43/25/255307
c2 ['Anticoherent spin-2 states and spherical designs'] 10.1088/1751-8121/ac971d
c2 ['Orthogonal unitary bases and a subfactor conjecture'] 10.1090/proc/16346
s2 KeyError('data') {"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limi
[... 53 more characters cut ...]
````

### TOOL RESULT  2026-12-28T11:50:47

````
Web search results for query: "Eiichi Bannai Makoto Tagami anticoherent spin states spherical designs J. Phys. A 44 342002 arxiv.org/abs/1104"

Links: [{"title":"Spherical designs and anticoherent spin states","url":"https://www.researchgate.net/publication/230945225_Spherical_designs_and_anticoherent_spin_states"},{"title":"Researchgate","url":"https://www.researchgate.net/profile/Makoto-Tagami/publication/241406636_A_note_on_anticoherent_spin_states/links/53fe34a30cf283c3583bcf7f/A-note-on-anticoherent-spin-states.pdf"},{"title":"Makoto TAGAMI","url":"https://www.researchgate.net/profile/Makoto-Tagami"},{"title":"Spherical designs and anticoherent spin states","url":"https://www.semanticscholar.org/paper/Spherical-designs-and-anticoherent-spin-states-Crann-Pereira/966e47ce2ceb79a4752b2b15751ef28c7b52d073"},{"title":"Extremal quantum states","url":"https://arxiv.org/pdf/2010.04732"},{"title":"Anticoherent Subspaces","url":"https://arxiv.org/pdf/1610.05841"},{"title":"Spherical designs and anticoherent spin states (Journal Article)","url":"https://www.osti.gov/etdeweb/biblio/21425794"},{"title":"Anticoherent spin-2 states and spherical designs - ADS","url":"https://ui.adsabs.harvard.edu/abs/2022JPhA...55P5304W/abstract"},{"title":"Orthonormal bases of extreme quantumness","url":"https://arxiv.org/pdf/2306.00532"},{"title":"Spherical designs and anticoherent spin states - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1751-8113/43/25/255307"}]

The search confirms the paper exists and gives its journal reference, but it did not turn up an arXiv page, so I could not verify the "1104" arXiv identifier.

- **Publication:** The paper appears as "A note on anticoherent spin states" in *Journal of Physics A: Mathematical and Theoretical*, volume 44, article 342002 (2011). Bannai and Tagami wrote the note, published in J. Phys. A: Math. Theor. 44, 342002 (2011).
- **Main claim:** The authors test a conjecture from Crann, Pereira, and Kribs. They give counterexamples for the conjecture in Crann-Pereira-Kribs' paper about anticoherent spin states.
- **Related results:** The note also reports that the duality relationship of Platonic solids has a counterpart in the Majorana representation, and that in general maximally entangled symmetric states neither correspond to anticoherent spin states nor to spherical designs.
- **Background:** The Crann-Pereira-Kribs paper is the one that linked the two topics. It showed that any spin state whose Majorana representation is both the orbit of a finite subgroup of O(3) and a spherical t-design must be an anticoherent spin state of order t.
- **Later work:** A 2022 paper proves that this conjecture is true for s = 2.


````

### TOOL CALL Bash  2026-12-28T11:50:55

````
command:
cd /WORK/PC-9011773; UA="Mozilla/5.0 (compatible; generic-research-client)"; T=/TOOLS
curl -sL -m 25 -A "$UA" -o dl/bt/bt.pdf -w "RG %{http_code}\n" "https://www.researchgate.net/profile/Makoto-Tagami/publication/241406636_A_note_on_anticoherent_spin_states/links/53fe34a30cf283c3583bcf7f/A-note-on-anticoherent-spin-states.pdf" &
curl -sL -m 25 -A "$UA" -o dl/bt/osti.html -w "OSTI %{http_code}\n" "https://www.osti.gov/etdeweb/biblio/21425794" &
curl -sL -m 25 -A "$UA" -o dl/bt/iop1.html -w "IOPbt %{http_code}\n" "https://iopscience.iop.org/article/10.1088/1751-8113/44/34/342002" &
curl -sL -m 25 -A "$UA" -o dl/bt/iop2.html -w "IOPcpk %{http_code}\n" "https://iopscience.iop.org/article/10.1088/1751-8113/43/25/255307" &
wait; file dl/bt/bt.pdf
sed 's/<[^>]*>/ /g' dl/bt/osti.html | grep -i -E "anticoheren|spin-" | tr -s ' ' | cut -c1-900 | head -6
for p in 1610.05841 1909.08355 1707.01246 2608.11310 2010.04732 2306.00532; do echo "== $p"; for w in Bannai Crann counterexample "false in both"; do python3 -I $T/read_paper.py $p --grep "$w" 2>/dev/null | cut -c1-420 | head -4; done; done
python3 -I -c "
import json;d=json.load(open('dl/bt/dc.json'))['data']['attributes'];print(d['titles'],d['state'],d['url'])"

description:
Try to obtain both older papers and what later papers say of them
````

### TOOL CALL WebFetch  2026-12-28T11:50:56

````
url:
https://www.semanticscholar.org/paper/Spherical-designs-and-anticoherent-spin-states-Crann-Pereira/966e47ce2ceb79a4752b2b15751ef28c7b52d073

prompt:
Give the abstract and any statement about nonexistence of anticoherent states or about spin 9/2 or 9 points.
````

### TOOL CALL WebSearch  2026-12-28T11:50:57

````
query:
Bannai Tagami "anticoherent spin states" counterexamples conjecture Crann Pereira Kribs which spin and order counterexample "spherical t-design" abstract

mode:
standard
````

### TOOL RESULT  2026-12-28T11:50:58

````
RG 403
[1]   Done                    curl -sL -m 25 -A "$UA" -o dl/bt/bt.pdf -w "RG %{http_code}\n" "https://www.researchgate.net/profile/Makoto-Tagami/publication/241406636_A_note_on_anticoherent_spin_states/links/53fe34a30cf283c3583bcf7f/A-note-on-anticoherent-spin-states.pdf"
IOPcpk 200
IOPbt 200
OSTI 200
[2]   Done                    curl -sL -m 25 -A "$UA" -o dl/bt/osti.html -w "OSTI %{http_code}\n" "https://www.osti.gov/etdeweb/biblio/21425794"
[3]-  Done                    curl -sL -m 25 -A "$UA" -o dl/bt/iop1.html -w "IOPbt %{http_code}\n" "https://iopscience.iop.org/article/10.1088/1751-8113/44/34/342002"
[4]+  Done                    curl -sL -m 25 -A "$UA" -o dl/bt/iop2.html -w "IOPcpk %{http_code}\n" "https://iopscience.iop.org/article/10.1088/1751-8113/43/25/255307"
dl/bt/bt.pdf: HTML document, Unicode text, UTF-8 text, with very long lines (1722)
 Spherical designs and anticoherent spin states (Journal Article) | ETDEWEB 
 Spherical designs and anticoherent spin states 
 Spherical designs and anticoherent spin states
 Anticoherent spin states are quantum states that exhibit maximally nonclassical behaviour in a certain sense. Any spin state whose Majorana representation is a Platonic solid is called a perfect state. By direct calculation, it has been shown that any perfect state is an anticoherent spin state. We show that any spin state whose Majorana representation is both the orbit of a finite subgroup of O(3) and a spherical t-design must be an anticoherent spin state of order t. Since all Platonic solids are spherical designs, this result gives an explanation of the anticoherence of perfect states and explains their observed order. We also show that any spin state whose Majorana representation lies in any single open hemisphere cannot be anticoherent of any order. This result is then used to give further relations between spherical designs and anticoherent spin states. We also pose some questions
 Spherical designs and anticoherent spin states. 
 Spherical designs and anticoherent spin states. 
== 1610.05841
  313: Eiichi Bannai and Makoto Tagami.
  346: Jason Crann, Rajesh Pereira, and David W Kribs.
   35: In this paper we examine subspaces of the spin $s$-states all of whose unit vectors are anticoherent states, a concept first considered in [ 17 ] . Loosely speaking, anticoherent states have certain low degree spin moments whose values are independent of the axis of rotation. In [ 17 ] the author st
  285: The connection between $t$-anticoherent states and spherical $t$-designs was noted in [ 6 ] , where it was observed that spin-$1$ and spin-$\tfrac{3}{2}$ states where anticoherent of order $1$ if and only if their Majorana representations were spherical $1$-designs. These partial results lead the au
== 1909.08355
== 1707.01246
  988: M. Kitagawa, and M. Ueda, Phys. Rev. A 47 , 5138 (1993); J. H. Hannay, J. Phys. A 31 , L53 (1998); H. Mäkelä and K.-A. Suominen, Phys. Rev. Lett. 99 , 190408 (2007); J. Martin, O. Giraud, P. A. Braun, D. Braun, T. Bastin, Phys. Rev. A 81 , 062347 (2010); M. Aulbach, D. Markham, and M. Murao, New J. 
  919: J. Crann, R. Pereira, and D. W. Kribs, J. Phys. A 43 , 255307 (2010).
== 2608.11310
 1114: E. Bannai and E. Bannai (2009)
== 2010.04732
 1823: E. Bannai and M. Tagami, “A note on
 1819: J. Crann, R. Pereira, and D. W. Kribs, “Spherical designs and
== 2306.00532
 1122: E. Bannai and M. Tagami, A note on anticoherent spin states, J. Phys. A: Math. Theor. 44 , 342002 (2011).
 1119: J. Crann, D.W. Kribs, and R. Pereira, Spherical designs and anticoherent spin states, J. Phys. A: Math. Theor. 43 , 255307 (2010).
[{'title': 'Exact spin thresholds for pure anticoherence with and without repeated Majorana points'}] findable https://zenodo.org/doi/10.5281/zenodo.25119300
````

### TOOL RESULT  2026-12-28T11:50:59

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL RESULT  2026-12-28T11:51:04

````
Web search results for query: "Bannai Tagami "anticoherent spin states" counterexamples conjecture Crann Pereira Kribs which spin and order counterexample "spherical t-design" abstract"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1610.05841"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1610.05841"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/1610.05841"},{"title":"Tensor Representation of Spin States","url":"https://arxiv.org/pdf/1409.1106"},{"title":"Anticoherent Subspaces","url":"https://arxiv.org/pdf/1610.05841"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1509.08300"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2605.29436"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/195024/1/1844-10.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0802.02905.pdf"},{"title":"orbi.uliege.be","url":"https://orbi.uliege.be/bitstream/2268/188553/1/PhysRevA.92.052333.pdf"}]

The search didn't turn up the Crann, Pereira, or Kribs paper, so I can't confirm the counterexample authors or their construction. The results do cover the conjecture and its status.

- **The conjecture:** These partial results lead the authors of [6] to conjecture that a symmetric spin state is t-anticoherent if and only if its Majorana representation is a spherical t-design. The results don't name those authors. A 2011 J. Phys. A paper by Bannai and Tagami appears in a reference list in one result, but I couldn't confirm it is that source.
- **Disproof:** One source says this conjecture, was however disproved in [2], through constructions of counterexamples in both directions. The results don't identify reference [2], so the disproving authors are unconfirmed here.
- **Related context:** Pereira and Paul-Paddock's "Anticoherent Subspaces" paper (arXiv:1610.05841) extends the notion of anticoherent spin states to anticoherent subspaces. Its abstract also notes that these constructions give subspaces whose unit vectors have Majorana representations that are spherical designs of order at least t.
- **Definition:** A spin state is anticoherent of order t when the expectation of (n̂·S)^k doesn't depend on the direction n̂ for all k ≤ t, per the same paper's definitions.

For the counterexample paper itself, a search on the author names plus "anticoherent" or "Majorana" would be the next step.


````

## ASSISTANT  2026-12-28T11:51:07

The Kyoto repository item may be Tagami's own open account of the Bannai–Tagami paper. I'm reading it along with the IOP pages.

### TOOL CALL Bash  2026-12-28T11:51:10

````
command:
cd /WORK/PC-9011773; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -sL -m 40 -A "$UA" -o dl/bt/rims.pdf -w "%{http_code} %{size_download}\n" "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/195024/1/1844-10.pdf"
gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=dl/bt/rims.txt dl/bt/rims.pdf 2>&1 | tail -1; wc dl/bt/rims.txt; grep -a -v "^ *$" dl/bt/rims.txt | head -25 | cut -c1-160
grep -a -n -i "anticoher\|counter\|9/2\|s = 9\|s=9\|order 3\|no .*state\|not exist\|nonexist" dl/bt/rims.txt | cut -c1-200 | head -50
for f in iop1 iop2; do echo "== $f $(wc -c < dl/bt/$f.html)"; sed 's/<[^>]*>/ /g' dl/bt/$f.html | tr -s ' \n' | grep -i -E "anticoheren|counterexample|captcha|robot|radware" | cut -c1-700 | head -5; done

description:
Read the open conference report and the journal landing pages
````

### TOOL RESULT  2026-12-28T11:51:13

````
200 3058
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
wc: dl/bt/rims.txt: No such file or directory
grep: dl/bt/rims.txt: No such file or directory
grep: dl/bt/rims.txt: No such file or directory
== iop1 142720
 src="https://cdp.iopscience.iop.org/script.js"> A note on anticoherent spin states - IOPscience 
 Fast Track Communication A note on anticoherent spin states Eiichi Bannai and Makoto Tagami Published 8 August 2011 &bull; 
 target="_blank" rel="noopener" aria-label="Share on Facebook (opens new window)" class="share-icon-links__link replicate-hover"> <a href="https://x.com/share?url=https%3A%2F%2Fdoi.org%2F10.1088%2F1751-8113%2F44%2F34%2F342002&amp;text=A+note+on+anticoherent+spin+states&amp;via=JPhysA"
 rel="noopener" aria-label="Share on Mendeley (opens new window)" class="share-icon-links__link replicate-hover"> <a href="https://bsky.app/intent/compose?text=A+note+on+anticoherent+spin+states%0Ahttps%3A%2F%2Fdoi.org%2F10.1088%2F1751-8113%2F44%2F34%2F342002%0Avia+%40ioppublishing.bsky.social" target="_blank"
 In this communication, we give counterexamples for the conjecture in Crann–Pereira–Kribs’ paper about anticoherent spin states. 
== iop2 89388
 src="https://cdp.iopscience.iop.org/script.js"> Spherical designs and anticoherent spin states - IOPscience 
 Spherical designs and anticoherent spin states Jason Crann , Rajesh Pereira and David W Kribs Published 28 May 2010 &bull; 
 target="_blank" rel="noopener" aria-label="Share on Facebook (opens new window)" class="share-icon-links__link replicate-hover"> <a href="https://x.com/share?url=https%3A%2F%2Fdoi.org%2F10.1088%2F1751-8113%2F43%2F25%2F255307&amp;text=Spherical+designs+and+anticoherent+spin+states&amp;via=JPhysA"
 rel="noopener" aria-label="Share on Mendeley (opens new window)" class="share-icon-links__link replicate-hover"> <a href="https://bsky.app/intent/compose?text=Spherical+designs+and+anticoherent+spin+states%0Ahttps%3A%2F%2Fdoi.org%2F10.1088%2F1751-8113%2F43%2F25%2F255307%0Avia+%40ioppublishing.bsky.social" target="_blank"
 Anticoherent spin states are quantum states that exhibit maximally nonclassical behaviour in a certain sense. Any spin state whose Majorana representation is a Platonic solid is called a perfect state. By direct calculation, it has been shown that any perfect state is an anticoherent spin state. We show that any spin state whose Majorana representation is both the orbit of a finite subgroup of O (3) and a spherical t -design must be an anticoherent spin state of order t . Since all Platonic solids are spherical designs, this result gives an explanation of the anticoherence of perfect states and explains their observed order. We also show that any spin state whose Majorana representation lie
````

## ASSISTANT  2026-12-28T11:51:15

The Bannai–Tagami page is 142 KB, which could mean it has the full text. Checking.

### TOOL CALL Bash  2026-12-28T11:51:19

````
command:
cd /WORK/PC-9011773
python3 -I - dl/bt/iop1.html dl/bt/iop2.html <<'E'
import re,sys,html
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='ignore').read(); t=re.sub(r'<(script|style)[\s\S]*?</\1>',' ',t); t=re.sub(r'alt="([^"]*)"',r'> \1 <',t); t=html.unescape(re.sub(r'<[^>]*>',' ',t)); t=re.sub(r'\s+',' ',t)
    open(f+'.txt','w').write(t); print('==',f,len(t)); i=t.find('Abstract'); print(t[i:i+900]); 
    for w in ['counterexample','9/2','order 3','spherical 3-design','nine','does not exist','no anticoherent','spin-','Introduction','References','Buy this article','Theorem','Proposition']:
        hits=[m.start() for m in re.finditer(re.escape(w),t)]; print('--',w,len(hits),[t[max(0,h-110):h+170] for h in hits[:3]] if w not in('References','Introduction') else '')
E
head -c 300 dl/bt/rims.pdf

description:
Extract text from the saved journal pages
````

### TOOL RESULT  2026-12-28T11:51:19

````
== dl/bt/iop1.html 16363
Abstract In this communication, we give counterexamples for the conjecture in Crann–Pereira–Kribs’ paper about anticoherent spin states. Export citation and abstract BibTeX RIS Previous article in issue Next article in issue 1. Introduction The concept of anticoherent spin state was first introduced and studied in [ 4 ] as quantum states that exhibit maximally nonclassical behavior. Spherical designs are finite subsets on the unit sphere which approximates the whole of the sphere well in the meaning of surface integral on the sphere. From this viewpoint, Crann–Pereira–Kribs [ 1 ] studied the relationship between anticoherent spin states and spherical designs throughout the Majorana representation, and they conjectured that the order of the anticoherent spin state is quite corresponding to the strength of the finite set on the two-dimensional unit sphere as a spherical design, that is to 
-- counterexample 6 ['ournal RSS Sign up for new issue notifications 1751-8121/44/34/342002 Abstract In this communication, we give counterexamples for the conjecture in Crann–Pereira–Kribs’ paper about anticoherent spin states. Export citation and abstract BibTeX RIS Previous article in issue Next ar', 'combinatorics. However, the conjecture does not hold in general. The purpose of this communication is to give counterexamples of the conjecture for both sides, the necessity and the sufficiency. Although the conjecture unfortunately does not hold in general, it would be very inte', 'ill give a lemma which is useful to check whether a state is anticoherent or not. In section 4 , we construct counterexamples of the conjecture. 2. Definition and notation In this section, we give the definitions of anticoherent spin states and spherical designs and prepare some ']
-- 9/2 0 []
-- order 3 2 [' the cyclic permutation such that X ↦ Y , Y ↦ Z and Z ↦ X , and 〈( X , Y , Z )〉 denote the cyclic subgroup of order 3 which is generated by ( X , Y , Z ). Sym({ X , Y , Z }) acts on W [ X , Y , Z ] naturally. Denote the action by σ · W for σ ∈ Sym({ X , Y , Z }) and W ∈ W [ X , Y', 'or symbol description not available Equation or symbol description not available (iii) |ϕ〉 is anticoherent to order 3 if and only if (i), (ii) hold and Equation or symbol description not available Equation or symbol description not available Equation or symbol description not ava']
-- spherical 3-design 0 []
-- nine 0 []
-- does not exist 0 []
-- no anticoherent 0 []
-- spin- 1 ['e 2 on ${\\mathbb R}^3$ , respectively. Let $|\\phi \\rangle =\\displaystyle {\\sum _{m=-s}^s} a_m |m\\rangle$ be a spin- s state. We map |ϕ〉 to a polynomial M |ϕ〉 ( z ) of degree s : Equation or symbol description not available M |ϕ〉 ( z ) has 2 s roots in ${\\mathbb C}$ and the roots ']
-- Introduction 1 
-- References 3 
-- Buy this article 1 [' re-use this article Share this article Article information Dates Received 2 May 2011 Published 8 August 2011 Buy this article in print Journal RSS Sign up for new issue notifications 1751-8121/44/34/342002 Abstract In this communication, we give counterexamples for the conjectur']
-- Theorem 0 []
-- Proposition 0 []
== dl/bt/iop2.html 5563
Abstract Anticoherent spin states are quantum states that exhibit maximally nonclassical behaviour in a certain sense. Any spin state whose Majorana representation is a Platonic solid is called a perfect state. By direct calculation, it has been shown that any perfect state is an anticoherent spin state. We show that any spin state whose Majorana representation is both the orbit of a finite subgroup of O (3) and a spherical t -design must be an anticoherent spin state of order t . Since all Platonic solids are spherical designs, this result gives an explanation of the anticoherence of perfect states and explains their observed order. We also show that any spin state whose Majorana representation lies in any single open hemisphere cannot be anticoherent of any order. This result is then used to give furt
[... 1200 more characters cut ...]
````

## ASSISTANT  2026-12-28T11:51:20

The Bannai–Tagami full text is there, with some formulas missing. I'm reading its counterexample section to see which spins it covers.

### TOOL CALL Bash  2026-12-28T11:51:23

````
command:
cd /WORK/PC-9011773
python3 -I -c "
t=open('dl/bt/iop1.html.txt').read()
i=t.find('4. Counter'); i=i if i>0 else t.find('4. ',9000)
print(i); print(t[i:i+4200])"
python3 -I /TOOLS/read_paper.py 1610.05841 --lines 285-287 | cut -c1-1500
grep -n "3\. \|orders 1" dl/bt/iop1.html.txt | head -2 | cut -c1-100

description:
Read the counterexample section and the later summary
````

### TOOL RESULT  2026-12-28T11:51:23

````
12155
4. Counterexamples In this section, we construct counterexamples for the conjecture. First we shall give a counterexample for the sufficiency. Let Equation or symbol description not available We can easily check by lemma 2.1 that M is a spherical 1-design. Then Equation or symbol description not available So Equation or symbol description not available The corresponding spin state is Equation or symbol description not available We can easily check $\langle S_y\rangle =-\case{5\hbar }{6}$ . Therefore, by corollary 3.1 ( i ), |ϕ〉 is not anticoherent to order 1. Next, let Equation or symbol description not available We can easily check by lemma 2.1 that M is a spherical 2-design. The corresponding spin state is Equation or symbol description not available For |ϕ〉, we can calculate the following: Equation or symbol description not available This calculation is due to an approximation by the software Maple. The errors are bounded by 10 −5 . By cororally 3.1 ( ii ), this implies that |ϕ〉 cannot be anticoherent to order 2. Next we shall give a counterexample for the necessity. By cororally 3.1 ( i ), an anticoherent state |ψ〉 of spin 5/2 and order 1 satisfies Equation or symbol description not available A solution of the equations is given by Equation or symbol description not available So Equation or symbol description not available Using Maple again, we can obtain all the complex roots of M |ψ〉 ( z ) with error at most 10 −20 from the correct values of the roots as follows: Equation or symbol description not available So the Majorana representation is obtained with error at most 10 −15 as follows: Equation or symbol description not available The sum of all vectors on M is Equation or symbol description not available This value is different from the correct value only by error at most 10 −10 . Therefore, the sum of all vectors in the Majorana representation for ψ can never be 0, that is, it can never be a spherical 1-design by lemma 2.1. By corollary 3.1 ( ii ), an anticoherent state |ψ〉 of spin 7/2 and order 2 satisfies Equation or symbol description not available Equation or symbol description not available and Equation or symbol description not available A solution of the equations is given by Equation or symbol description not available So Equation or symbol description not available Using Maple, we can obtain all the complex roots of M |ψ〉 ( z ) with error at most 10 −20 from the correct values of the roots as follows: Equation or symbol description not available So the Majorana representation is obtained with error at most 10 −15 as follows: Equation or symbol description not available If M has the index 2, then for a harmonic polynomial p = x 2 − z 2 , ∑ x ∈ M p ( x ) must be 0. But the calculated value in an approximation is Equation or symbol description not available This value is correct with error at most 10 −10 . Therefore, M can never have the index 2. Hide References Show References Please wait… references are loading. Back to top 10.1088/1751-8113/44/34/342002 You may also like Physics World Jobs Senior Research Scientist - Fault Tolerant Quantum Algorithms IonQ Cell Science Fellow Allen Institute Tenure-track Faculty Positions in Theoretical and Computational Physics The Hong Kong University of Science and Technology More jobs Post a job IOPscience Journals Books IOP Conference Series About IOPscience Contact Us Developing countries access IOP Publishing open access policy Accessibility IOP Publishing Copyright notice Terms and Conditions Disclaimer Privacy and Cookie Policy Text and Data mining policy Publishing Support Authors Reviewers Conference Organisers About IOP Publishing IOP Publishing, the publishing arm of the Institute of Physics, is a purpose-led, not-for-profit, society-owned scientific publisher. We publish high-quality, trusted, peer-reviewed research in over 100 scientific journals on our IOPscience platform, providing visibility, recognition, and impact for work across the physical sciences.
[... 1176 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T11:51:46

````
command:
cd /WORK/PC-9011773
cat > w/fix.py <<'E'
def sub(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a[:50],s.count(a)); open(f,'w').write(s.replace(a,b))
P,R,S,M='out/proof.md','out/README.md','out/sources.md','w/mkres.py'
# 1 uniqueness wording
sub(P,"It has order 2, and it is the order-2 state with the largest $\\mathcal A_3$.","It has order 2, and it is an order-2 state with the largest $\\mathcal A_3$. Whether it is the only one up to rotations is open (Section 8).")
sub(R,"with equality for $\\Psi_-$ (Theorem 2, exact identity over $\\mathbb Q(\\sqrt{42})$).","with equality for $\\Psi_-$ (Theorem 2, exact identity over $\\mathbb Q(\\sqrt{42})$). Other maximisers are not excluded.")
# 2, 3 sources
sub(S,"Read as reprinted in the thesis below. Section 4 conjectures","Opened directly (open access article, PDF from the INSPIRE file store at https://s3.cern.ch/inspire-prod-files-6/6176153f09dde6b85730cafc51193a8f). Section 4, paragraph on S=9/2: \"we conjecture that no third-order unpolarized constellations exist\". It conjectures")
open(S,'a').write("""- https://doi.org/10.1088/1751-8113/44/34/342002 (Bannai, Tagami, A note on anticoherent spin states, J. Phys. A 44, 342002, 2011). Text of the journal page read, where some displayed formulas are missing. It gives counterexamples to the conjecture that anticoherent states of order t correspond to spherical t-designs. For the direction from states to designs it uses spin 5/2 at order 1 and spin 7/2 at order 2. It has no statement on spin 9/2 or on nonexistence.
- https://doi.org/10.1088/1751-8113/43/25/255307 (Crann, Pereira, Kribs, Spherical designs and anticoherent spin states, J. Phys. A 43, 255307, 2010). Abstract only, the full text was not accessible. The abstract has no statement on spin 9/2.
- https://arxiv.org/abs/1610.05841 (Pereira, Paul-Paddock, Anticoherent subspaces). The paragraph on designs was read. It confirms that the conjectured equivalence is false in both directions.
""")
sub(R,"\n## What stays open","""- The nonexistence of nine-point spherical 3-designs would not prove the result. The conjectured equivalence of designs and anticoherent states is false in both directions (Bannai and Tagami, J. Phys. A 44, 342002, 2011).
- Two related texts could not be read in full: Crann, Pereira and Kribs (J. Phys. A 43, 255307, 2010) and Zenodo record 25119300 (He, 2026). Only their abstracts were read. They have no statement on spin 9/2 at order 3 without repeated Majorana points.

## What stays open""")
# 5 what rests on the program
sub(R,"The steps from there to the theorems","Lemmas 3 and 4 are finished by the program (exact ranks and an exact expansion), not by hand.\nThe steps from there to the theorems")
sub(M,"The positivity lemmas and the final arguments are in proof.md.\"","Lemmas 3 and 4 are finished by the checker (exact ranks and expansion). The positivity lemmas and the final arguments are in proof.md.\",\n\"Read only as abstracts, because the full texts were not accessible: Crann, Pereira and Kribs (J. Phys. A 43, 255307, 2010) and Zenodo record 25119300 (He, 2026).\"")
sub(M,"Open: uniqueness of the maximiser at order 2","Open: whether Psi_- is the only maximiser at order 2")
E
python3 w/fix.py && sed -i 's/It conjectures that no third-order unpolarized constellation exists for spin 9\/2 and describes/The same section describes/' out/sources.md
grep -n "nine-point\|nine point" out/README.md | cut -c1-120; grep -n "10/108008" out/sources.md; date -u
cat >> out/log.md <<E
- $(date -u +'%Y-%m-%d %H:%M') UTC. Changes after an independent review, which found no fatal problem.
  - The proof text called Psi_- "the" order-2 state with the largest third-order measure. This read as uniqueness, which is open. The wording is corrected.
  - The 2015 article with the conjecture was opened directly and is now cited that way.
  - The paper of Bannai and Tagami (2011) was read. It treats spins 5/2 and 7/2 and does not concern spin 9/2. For the paper of Crann, Pereira and Kribs (2010) and for Zenodo record 25119300 only the abstracts were accessible.
  - The README and the result file now say that Lemmas 3 and 4 are finished by the program.
  - No theorem, claim, certificate or program was changed. The checker was run again.
E
python3 w/mkres.py; cp out/check_output.txt w/old_check.txt; cd out; python3 -I verify.py > check_output.txt 2>../w/ver.err; echo "exit $?"; rm -rf __pycache__; diff check_output.txt ../w/old_check.txt && echo same; grep -E "CLAIM|ALL|CONTROLS" check_output.txt | cut -c1-70; cd ..
grep -n ";" out/{README,proof,log,sources}.md out/summary.json | head; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|/home|/lvm" out | head -3
python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],d['title'],len(d['sources']),len(d['notes']))"
sed -n 38,60p out/README.md; echo "- 11:55 UTC: review fixes applied (w/fix.py), checker rerun, DONE [setup value]" >> notes.md

description:
Apply the review fixes, rerun the checker and verify deliverables
````

### TOOL RESULT  2026-12-28T11:51:53

````
46:- The nonexistence of nine-point spherical 3-designs would not prove the result. The conjectured equivalence of desig
9:- https://doi.org/10.1088/0031-8949/90/10/108008 (Björk, Grassl, de la Hoz, Leuchs, Sánchez-Soto, Stars of the quantum Universe, 2015). Opened directly (open access article, PDF from the INSPIRE file store at https://s3.cern.ch/inspire-prod-files-6/6176153f09dde6b85730cafc51193a8f). Section 4, paragraph on S=9/2: "we conjecture that no third-order unpolarized constellations exist". The same section describes the Gröbner basis method.
Mon Dec 28 11:51:46 UTC 2026
19 89
exit 0
same
CONTROLS: spin-3 order-3 state recognised True, its order 4 rejected T
CLAIM 1: PASS  order 3 is equivalent to T_1=T_2=T_3=0 and to the 4x4 s
CLAIM 2: PASS  exact identity: |psi|^8 is a negative definite form mod
CLAIM 3: PASS  order-2 states satisfy A_3 <= (11623+40 sqrt(42))/11907
CLAIM 4: PASS  every state satisfies A_3 < 0.99808534, and some state 
CLAIM 5: PASS  the state of Eq. (65) in arXiv:1909.08355 has A_3 = 234
ALL PASS
[setup value] full solution No pure spin-9/2 state has order 3 (exact proof), and the exact maximum of A_3 at order 2 19 7
## Relation to earlier statements

- The answer was expected. Björk, Grassl, de la Hoz, Leuchs and Sánchez-Soto (Stars of the quantum Universe, Phys. Scr. 90, 108008, 2015) wrote for this spin: "we conjecture that no third-order unpolarized constellations exist". This is the closest earlier statement.
- Martin, Weigert and Giraud (arXiv:1909.08355, Sec. 4.4.3) state that no such state exists, and a web page of M. Grassl says that order 2 is maximal. Neither gives a proof.
- Denis and Martin (arXiv:2106.11680, Table 4) list $\Psi_-$ with order 3. This is an error. The state has order 2.
- New here, as far as our search shows: a proof, the exact maximum of $\mathcal A_3$ for order 2, and the bound for all states. The maximum corrects arXiv:1909.08355, which gives 2347/2352 as the largest value at order 2.
- A related method, positive identities on several copies with spin flips, is used for four and seven qubits in arXiv:2611.05757. That paper does not treat symmetric nine-qubit states.
- A state of order 3 is a one-dimensional code of distance 4 in the spin-9/2 representation. Okada's linear programming bound (arXiv:2502.14165, Table 3.1) gives dimension at most 1 there, so it does not exclude such a state.
- The nonexistence of nine-point spherical 3-designs would not prove the result. The conjectured equivalence of designs and anticoherent states is false in both directions (Bannai and Tagami, J. Phys. A 44, 342002, 2011).
- Two related texts could not be read in full: Crann, Pereira and Kribs (J. Phys. A 43, 255307, 2010) and Zenodo record 25119300 (He, 2026). Only their abstracts were read. They have no statement on spin 9/2 at order 3 without repeated Majorana points.

## What stays open

- Uniqueness of $\Psi_-$ as the maximiser in claim 3, up to rotations.
- The exact maximum in claim 4. The numerical value is 0.998084955768.
- A proof of claim 2 without computer algebra.
````

## ASSISTANT  2026-12-28T11:51:59

I fixed everything in the review that can be fixed from here. The checker was rerun: all five claims pass and the output is unchanged. No theorem, certificate or program was touched.

1. **Uniqueness wording:** `proof.md` now calls Ψ₋ "an order-2 state with the largest A₃". The README and `summary.json` say that other maximisers are not excluded.
2. **Stars paper:** I opened the open-access journal article itself, confirmed the conjecture sentence, and now cite it directly.
3. **Unchecked texts:** this is only partly resolved.
   - **Bannai–Tagami (2011):** I read the journal page, where some displayed formulas are missing. Its counterexamples from states to designs use spins 5/2 and 7/2, and it says nothing about spin 9/2.
   - **Crann–Pereira–Kribs (2010) and He's Zenodo record:** I could only get the abstracts. The README, `summary.json`, `sources.md` and `log.md` all say so.
4. **Release timing:** this can't be fixed in this folder, because another stage handles release. No public issue had posted a solution when I rechecked at the start of this round. The reviewer advises releasing soon.
5. **Lemmas 3 and 4:** the README and `summary.json` now say that the program finishes these two lemmas, not a hand proof.
6. **Title:** kept as it is, as the reviewer advised.

Done.
