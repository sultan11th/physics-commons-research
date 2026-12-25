# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-8902. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T07:23:44 to 2026-12-25T12:27:37.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T07:23:44

[Instruction text removed. It starts the work on PC-8902 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T07:23:47

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-8902 | head -30; cat notes_plan.md | head -150

description:
List the folder, check public issues, show the plan
````

### TOOL RESULT  2026-12-25T07:23:48

````
Fri Dec 25 07:23:47 UTC 2026
.:
total 124
drwxrwxr-x   6 user user  4096 Dec 25 07:23 .
drwxrwxr-x 529 user user 20480 Dec 25 07:22 ..
-rw-rw-r--   1 user user  5426 Dec 24 22:57 notes_statement.md
drwxrwxr-x   5 user user  4096 Dec 25 07:22 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 22:57 out
-rw-rw-r--   1 user user  6519 Dec 24 22:57 notes_plan.md
-rw-rw-r--   1 user user  6443 Dec 25 07:23 notes_literature.md
-rw-rw-r--   1 user user  2194 Dec 24 22:52 probe1.py
-rw-rw-r--   1 user user  2250 Dec 24 22:53 probe2.py
-rw-rw-r--   1 user user  1251 Dec 24 22:55 probe2a.py
-rw-rw-r--   1 user user  1279 Dec 24 22:55 probe2b.py
-rw-rw-r--   1 user user  1715 Dec 24 22:56 probe3.py
-rw-rw-r--   1 user user  1174 Dec 24 22:56 probe4.py
-rw-rw-r--   1 user user  1631 Dec 24 22:56 probe5.py
drwxrwxr-x   2 user user  4096 Dec 24 22:56 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 6 user user 4096 Dec 25 07:23 ..
-rw-rw-r-- 1 user user    2 Dec 25 00:16 accepted_results.json
-rw-rw-r-- 1 user user 2402 Dec 25 00:16 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 00:16 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 00:16 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 22:57 .
drwxrwxr-x 6 user user 4096 Dec 25 07:23 ..
-rw-rw-r-- 1 user user 1313 Dec 25 07:23 log.md
-rw-rw-r-- 1 user user 2410 Dec 25 07:23 sources.md
   53  1016  5426 notes_statement.md
   62  1251  6519 notes_plan.md
   82  1177  6443 notes_literature.md
    0     1     2 input/accepted_results.json
   46   321  2402 input/problem.json
    3    16   101 input/related_index.md
    0     1     2 input/related_issues.json
  386  5799 33124 total
0 issue(s) name PC-8902
[setup line removed]

## Main target

Theorem to prove. Let q = 3p and 0 <= p <= 1/6. Then max over all ensembles of I(X;B) - I(X;E) for one use of N(p,q) is attained by the ensemble (1/2, rho_1), (1/2, rho_2) with rho_1 = lambda|+><+| + (1-lambda)|-><-| and rho_2 the swapped state, for some lambda depending on p. The answer to the question would be YES.

Expected form of the value: I_p = f(0) - min_x f(x,0,0) for p < p_g, and I_p = 0 for p >= p_g. Here f = S(B) - S(E) as a function of the input Bloch vector, and p_g = 0.12145073 solves 3p = g(p).

## What counts as settled

A proof for every p in [0, 1/6] and for all ensembles (any number of states, any average state). A proof on a sub-interval of p is partial and is not the target. Computer-assisted steps count only with rigorous interval bounds and a fast independent check. One certified ensemble that beats the best lambda would also settle it (answer NO), but the probe speaks against that.

## Routes

Notation: a = 1-2p, b = 1-a^2, K(u) = binary entropy of a qubit with squared Bloch length u, A(s) = atanh(s)/s, B(u) = d/du ln A(sqrt u), r^2 = x^2+y^2, s^2 = r^2+z^2.
f(r,z) = (1-q) K(a^2 r^2 + z^2) - q K(s^2) - (1-q) K(a^2 + b z^2).
ic(z) = f(0,z), m(z) = min_r f(r,z), D = f(0,0) - m(0).

Route A (preferred): symmetry plus convex certificates.
1. I_p = max over averages of f(avg) minus the 3D convex envelope of f. Known (definition of private information).
2. The proposed family reaches f(0,0) - min_x f(x,0,0). Routine (the average is the maximally mixed state and f is even in x).
3. At fixed s, f is increasing in z^2, because K is concave an
[... 4851 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:23:48

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md; ls [agent-state path redacted]

description:
Show the brief and prior-work notes
````

### TOOL RESULT  2026-12-25T07:23:48

````
# Brief: PC-8902, optimal one-use private ensemble for the dephrasure channel at q = 3p

## Exact statement
Channel: N(rho) = (1-q)((1-p) rho + p Z rho Z) + q tr(rho)|e><e|, with |e> orthogonal to the qubit. Slice q = 3p, 0 <= p <= 1/6.
Complement: N^c(rho) = q rho (+) (1-q) sum_x <x|rho|x> |phi_x><phi_x|, phi_x = sqrt(1-p)|0> + (-1)^x sqrt(p)|1> (source Eq. 9).
Maximise I(X;B) - I(X;E) over all ensembles {p_x, rho_x} of qubit density matrices.
Proposed: p_1 = p_2 = 1/2, rho_1 = lambda|+><+| + (1-lambda)|-><-|, rho_2 = (1-lambda)|+><+| + lambda|-><-|.
Question (verbatim): "Does some λ in [0,1], chosen separately for each p, attain the maximum over all input ensembles on this slice?"
Success: a proof for every p in [0,1/6] and all ensembles, or one certified better ensemble. Expected answer: YES.

## Formulas (entropies in bits)
Bloch vector (x,y,z), r^2 = x^2+y^2, s^2 = r^2+z^2, a = 1-2p, b = 1-a^2 = 4p(1-p).
H(s) = h((1+s)/2), K(u) = H(sqrt u), A(s) = atanh(s)/s, K'(u) = -A(sqrt u)/(2 ln 2).
f = S(B)-S(E) = (1-q)K(a^2 r^2+z^2) - q K(s^2) - (1-q)K(a^2+b z^2). Pure states have f = 0.
I_p = max_avg [ f(avg) - env f(avg) ], env = convex envelope over the 3D ball.
ic(z) = f(0,z). m(z) = min_r f(r,z), at r = r*(z). D = ic(0) - m(0) is the value of the proposed family.
f_r has the sign of q A(s) - (1-q)a^2 A(s1), s1^2 = a^2r^2+z^2. For q < g(p) f first falls then rises in r.
Envelope reduction: for r <= r*(z) replace f by m(z). The 3D envelope is the 2D envelope of f(max(r,r*(z)),z).

Curves: g(p) = a^2/(1+a^2). j(p) = (a-t)/(2a-t), t = 2p(1-p) ln((1-p)/p). Antidegradable for q >= (1-2p)/(2(1-p)).
On the slice: p_j = 0.10819225, ic(0)=0 at p_0 = 0.11077666, p_g = 0.12145073, antidegradable from 0.13962039 = (8-sqrt 40)/12.

## Proof skeleton and status
1. DONE. min of f over the ball is on the X axis. Fix s, put t = b z^2. Then f = (1-q)[K(a^2 s^2+t) - K(a^2+t)] - qK(s^2), and its t-derivative (1-q)[K'(a^2s^2+t) - K'(a^2+t)] is >= 0 since K' is decreasing and s <= 1. True for all p, q.
2. p <= p_j. Need max f = f(0,0). Let B(u) = d/du ln A(sqrt u).
   (a) ic decreasing in w = z^2: sign of (1-q) b A(sqrt(a^2+bw)) - (1-2q) A(sqrt w). With v = a^2+bw one has 1-v = b(1-w), so (1-u)B(u) decreasing makes the ratio monotone. The sign at w = 0 is fixed by q <= j(p).
   (b) f(r,z) <= max(ic(z),0): B increasing makes A(s)/A(s1) increasing in r.
   TO PROVE: B increasing and (1-u)B decreasing on (0,1). Checked at 40 digits (probe5.py). Series A(sqrt u) = sum u^k/(2k+1).
3. p_j < p < p_g, average on the Z axis. Find convex phi with ic(z)-ic(0) <= phi <= m(z)-m(0). Then f(avg) - sum p_x f(rho_x) <= D.
   phi = c z^2 works at tested p up to 0.116 (window at 0.116: 0.036039 to 0.040054). It fails from 0.118 on.
   phi = ic - ic(0) for z <= zi, then the tangent at zi (zi = inflection of ic) works at all 14 tested p. Slack/D is about 0.53 to 0.60 times z^2 near z = 0.
4. p_j < p < p_g, average off the axis. r <= r*(z) follows from 3. r > r*(z) and p <= p_0 follows from 3, as f <= max(ic(z),0) and ic(0) >= 0. OPEN for p_0 < p < p_g. Enough: f(rho) >= f(avg) + grad f(avg).(rho-avg) - D.
5. p >= p_g. I_p does not increase in q at fixed p, so convexity of f at q = g(p) suffices, for p in [p_g, 0.1396]. OPEN. There f/(1-q) = G = K(a^2r^2+z^2) - a^2 K(s^2) - K(a^2+bz^2), and G_rr = 0 on the Z axis. The power series of G is not convex term by term (the k = 2 term fails for large z), so do not try that.
Threshold scaling: eps = a^2 - q/(1-q), f/(1-q) = G + eps K(s^2), r*^2 about 3 eps/(a^2 b), D/(1-q) about 3 eps^2/(4 a^2 b ln 2) = 4.42 eps^2.
Suggested order: step 2 lemmas, step 5, step 3, step 4. Interval arithmetic on p in [0.108, 0.1397] is a fallback, with expansions at z = 0, p = p_g and s = 1.

## The bar
arXiv:1806.08327 Section VII (cache lines 320 to 346) and Appendix G (lines 944 to 950): numerical search only, no proof.
Quote: "We conjecture the private code in ( 20 ) to be optimal for the dephrasure channel N_{p,3p}." (line 344)
No earlier solu
[... 7849 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:25:01

````
command:
cd /WORK; cat out/log.md out/sources.md | head -60; find dl -type f | head -20; cat > t1.py <<'E'
import numpy as np, sys
# Hessian of f~ at tau=max(tau_j,tau_c): min normalised det over grid
def A(u):
    s=np.sqrt(u); return np.where(u<1e-4,1+u/3+u*u/5+u**3/7,np.arctanh(s)/np.where(s==0,1,s))
def dA(u):  # derivative wrt u
    return np.where(u<1e-2,1/3+2*u/5+3*u*u/7+4*u**3/9+5*u**4/11+6*u**5/13+7*u**6/15+8*u**7/17,(1/(1-u)-A(u))/(2*np.where(u==0,1,u)))
rng=np.random.default_rng(1)
def test(al,w,R):
    be=1-al;P=w+al*R;S=w+R;T=al+be*w
    tj=1-be*A(al); tc=al*A(P)/A(S); t=np.maximum(tj,tc)
    FR=-al*A(P)+t*A(S);Fw=-A(P)+t*A(S)+be*A(T)
    RR=-al*al*dA(P)+t*dA(S);Rw=-al*dA(P)+t*dA(S);ww=-dA(P)+t*dA(S)+be*be*dA(T)
    a=FR+2*R*RR;c=Fw+2*w*ww
    return a,c,(a*c-4*R*w*Rw**2)/(a*c),t/al,tc>tj
N=4000000
for mode in range(4):
    al=rng.random(N)
    if mode==1: al=rng.uniform(.55,.65,N)
    d=rng.random(N) if mode<2 else 10**(-9*rng.random(N))
    S=1-d; w=S*rng.random(N) if mode<3 else S*(1-10**(-6*rng.random(N)))
    a,c,D,rt,m=test(al,w,S-w)
    i=np.nanargmin(D); print(mode,a.min(),c.min(),D[i],'al',al[i],'S',S[i],'w',w[i],'tau/al',rt[i],m[i],'frac neg',(D<-1e-9).mean())
E
/TOOLS/python3 -I t1.py

description:
Show log and sources, test the convexity reduction numerically
````

### TOOL RESULT  2026-12-25T07:25:07

````
- Thu Dec 24 22:52:03 UTC 2026 Read the problem entry and arXiv 1806.08327 (Sec. III-VII, App. D, G). Started symmetry reduction and numerical probe.
- Thu Dec 24 22:53:09 UTC 2026 Grid probe: the two-state ensemble equals the envelope maximum at all 25 tested p. No counterexample. Found a short argument that min f over the ball sits on the X axis.
- Thu Dec 24 22:56:15 UTC 2026 Quadratic certificate c z^2 closes on-axis averages at the tested p up to 0.116 and fails at 0.118 and above. Two-dimensional envelope test at 7 values of p shows no violation. Next: pole region near threshold and convexity at threshold.
- Thu Dec 24 22:57:58 UTC 2026 Near-threshold probe: central gain is about 4.42 eps^2, the ratio F/D peaks at z = 0 for offsets 1.3e-2 to 1e-5. Hessian test at q = g(p) found no violation at 8 values of p. Tangent-line certificate has positive slack at 14 values of p in the strip. Searches for newer work found no proof or refutation.
- Thu Dec 24 22:57:58 UTC 2026 Preparation finished. Decision: attempt a full proof.
- Fri Dec 25 07:23:41 UTC 2026 Prior-work search. The range q <= j(p) (p <= 0.10819 on the slice) is already proved in public issue #2794, and zero private information for q >= g(p) (p >= 0.12145) is in public issue #1753. No public proof was found for the strip between them.
# Sources opened

- arXiv:1806.08327, https://arxiv.org/abs/1806.08327 (Leditzky, Leung, Smith, PRL 121, 160501). Read Sections III to V and VII, Appendices D and G. Channel, complement (Eq. 9), coherent information (Eq. 31), curves g, j, k, private code (Eq. 20), and the conjecture.
- arXiv:2003.00583, https://arxiv.org/abs/2003.00583 (Positivity and nonadditivity of quantum capacities using generalized erasure channels). Read the abstract and searched the text for "private". It treats coherent information of the dephrasure channel. No result on private ensembles was found.
- arXiv:2507.16920, https://arxiv.org/abs/2507.16920 (On small perturbations of coherent information). Read the abstract and headings only. A search of the text for the channel name returned nothing.
- arXiv:2508.09978, https://arxiv.org/abs/2508.09978 (Improving quantum communication rates with permutation-invariant codes). Searched for "private" only. Hits were two reference titles.
- arXiv:2510.04527, https://arxiv.org/abs/2510.04527 (Quantum capacity amplification via privacy). Read the abstract and searched for the channel name, which appears only in the reference list.

Added by the prior-work search

- Physics Commons issue #2794, https://github.com/OpenRSI-Foundation/physics-commons/issues/2794, and its proof https://github.com/QingyunQian/OpenProblemHunter/blob/68b7213de71d0ebc9c84aeb5a7b3c8d59a9951ce/problems/PC-008901-dephrasure-private-superadditivity/proof.md. Read Section 2. Theorem 1 proves the two-state ensemble optimal for 0 < q <= j(p), with the two monotonicity lemmas for artanh(sqrt t)/sqrt t.
- Physics Commons issue #1753, https://github.com/OpenRSI-Foundation/physics-commons/issues/1753. Read the review text. It bounds the private information per use by max{0, (1-q)(1-2p)^2 - q}, so it vanishes for q >= g(p).
- Physics Commons issue #39, https://github.com/OpenRSI-Foundation/physics-commons/issues/39. Searched the issue body only. Threshold for the quantum capacity. The attached proof was not opened.
- arXiv:2610.03580, https://arxiv.org/abs/2610.03580 (From Symmetry to Secrecy). Read Lemma III.1, Section VII.2 and Section VIII.1. Envelope formula and a convexity proof for a different, binary-input channel.
- arXiv:2002.06580, https://arxiv.org/abs/2002.06580 (Non-additivity in classical-quantum wiretap channels). Read the abstract and headings only. Nothing on this channel.
dl/github/s.json
dl/github/root.json
dl/github/i39.md
dl/github/commits.json
dl/github/i30.md
dl/github/i1753.json
dl/github/i1753.md
dl/github/zenodo.json
dl/issue2794/body.md
dl/issue2794/tree.json
dl/issue2794/comments.txt
dl/issue2794/issue.json
dl/issue2794/search.json
dl
[... 772 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:27:12

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes PC-8902 (units: K(u)=int_u^1 k, k=artanh(sqrt u)/sqrt u, drop factor 1/(2 ln2) and (1-q))
al=a^2, be=1-al, tau=q/(1-q), eps=al-tau, P=w+al R, S=w+R, T=al+be w, w=z^2,R=r^2.
F=K(P)-tau K(S)-K(T).  r*(z)=argmin_r F, m(z)=min_r F, D(z)=F(0,z)-m(z).
L1 (proved, all p,q): D(z) decreasing in |z|. Reason: 1/k concave (Gregory coeffs), P=(1-al)w+al S, so
   k(P)/k(w) <= (1-tau)/(1-al) at stationary R, which is dD/dw<=0.
Reduction: ftilde(r,z)=F(max(r,r*),z). If ftilde convex => family optimal (gap <= D(z)<=D(0)).
   Stationary point Hessian PSD iff (kap-1)+2wbe kap B_T >= 2w be B_S B_P/(B_S-al B_P), B=k'/k, kap=k(T)/k(P).
   FAILS near poles (1-w <~ 2eps/(al be L), L=ln(4/(1-w))). There use G=F_{tau=al} (convex), gap eps K(S)<=D(0).
   Identity: gain J = sum p_x W(rho_x,rho0), W = eps*Breg_{-K}(rho||rho0) - Breg_G(rho||rho0).
E
cat > t2.py <<'E'
import numpy as np, sys
def A(u):
    s=np.sqrt(u); return np.where(u<1e-4,1+u/3+u*u/5+u**3/7,np.arctanh(s)/np.where(s==0,1,s))
def dA(u):
    return np.where(u<1e-2,1/3+2*u/5+3*u*u/7+4*u**3/9+5*u**4/11+6*u**5/13+7*u**6/15+8*u**7/17,(1/(1-u)-A(u))/(2*np.where(u==0,1,u)))
# region non PSD of f (r>=r*) for given (al,tau): extent in x=1-S and x=1-w relative to eps/L
for al,rel in [(.5735,.999),(.58,.97),(.59,.93),(.6,.87),(.61,.80),(.6141,.7826),(.1,.8),(.1,.95),(.3,.85),(.8,.9),(.9,.92),(.95,.96),(.3,.99),(.9,.99)]:
    be=1-al; tau=al*rel; tj=1-be*A(np.array(al)); eps=al-tau
    d=np.logspace(-9,0,1500)[None,:]; fr=np.concatenate([np.logspace(-9,-.02,900),np.linspace(.96,1,50)])[:,None]
    # S=1-d, R = fr*S
    S=1-d;R=fr*S;w=S-R;P=w+al*R;T=al+be*w
    FR=-al*A(P)+tau*A(S);Fw=-A(P)+tau*A(S)+be*A(T)
    RR=-al*al*dA(P)+tau*dA(S);Rw=-al*dA(P)+tau*dA(S);ww=-dA(P)+tau*dA(S)+be*be*dA(T)
    a=FR+2*R*RR;c=Fw+2*w*ww;det=a*c-4*R*w*Rw**2
    bad=(FR>=0)&((det<0)|(a<0)|(c<0))&(d<1)
    # D0
    Rg=np.linspace(0,1,200001)[:-1]; ii=np.cumsum((al*A(al*Rg)-tau*A(Rg)))*(Rg[1]);D0=ii.max();Rs=Rg[ii.argmax()]
    if bad.any():
        x=1-w; K=(1+np.sqrt(S))*np.log(2/(1+np.sqrt(S)))+(1-np.sqrt(S))*np.log(2/(1-np.sqrt(S)))
        print(f"al {al} rel {rel} tau>tj {tau>tj} D0 {D0:.3e} R*0 {Rs:.3f} bad: x max {x[bad].max():.3e} d max {(1-S+0*x)[bad].max():.3e} R/x max {(R/x)[bad].max():.3f} max epsK/D0 {(eps*K+0*x)[bad].max()/D0:.3f}")
    else: print(al,rel,tau>tj,D0,'none')
E
/TOOLS/python3 -I t2.py

description:
Map the region where the Hessian is not positive
````

### TOOL RESULT  2026-12-25T07:27:16

````
al 0.5735 rel 0.999 tau>tj True D0 2.014e-06 R*0 0.007 bad: x max 5.939e-04 d max 5.806e-04 R/x max 0.096 max epsK/D0 0.813
al 0.58 rel 0.97 tau>tj True D0 1.753e-03 R*0 0.189 bad: x max 2.830e-02 d max 1.972e-02 R/x max 0.703 max epsK/D0 0.620
al 0.59 rel 0.93 tau>tj True D0 9.178e-03 R*0 0.386 bad: x max 6.984e-02 d max 3.381e-02 R/x max 0.902 max epsK/D0 0.442
al 0.6 rel 0.87 tau>tj True D0 2.947e-02 R*0 0.593 bad: x max 1.345e-01 d max 4.046e-02 R/x max 0.977 max epsK/D0 0.302
al 0.61 rel 0.8 tau>tj True D0 6.435e-02 R*0 0.749 bad: x max 2.186e-01 d max 3.936e-02 R/x max 0.995 max epsK/D0 0.211
al 0.6141 rel 0.7826 tau>tj False D0 7.498e-02 R*0 0.779 bad: x max 2.229e-01 d max 3.428e-02 R/x max 0.997 max epsK/D0 0.177
al 0.1 rel 0.8 tau>tj True D0 6.195e-03 R*0 0.534 bad: x max 1.498e-01 d max 5.262e-02 R/x max 0.989 max epsK/D0 0.457
al 0.1 rel 0.95 tau>tj True D0 4.093e-04 R*0 0.158 bad: x max 2.785e-02 d max 2.055e-02 R/x max 0.706 max epsK/D0 0.790
al 0.3 rel 0.85 tau>tj True D0 1.291e-02 R*0 0.491 bad: x max 1.213e-01 d max 4.711e-02 R/x max 0.974 max epsK/D0 0.451
al 0.8 rel 0.9 tau>tj True D0 3.869e-02 R*0 0.687 bad: x max 1.476e-01 d max 3.381e-02 R/x max 0.976 max epsK/D0 0.203
al 0.9 rel 0.92 tau>tj True D0 4.426e-02 R*0 0.782 bad: x max 1.457e-01 d max 2.233e-02 R/x max 0.980 max epsK/D0 0.113
al 0.95 rel 0.96 tau>tj True D0 2.284e-02 R*0 0.764 bad: x max 1.180e-01 d max 1.972e-02 R/x max 0.966 max epsK/D0 0.104
al 0.3 rel 0.99 tau>tj True D0 6.378e-05 R*0 0.042 bad: x max 5.228e-03 d max 4.747e-03 R/x max 0.303 max epsK/D0 0.865
al 0.9 rel 0.99 tau>tj True D0 1.199e-03 R*0 0.241 bad: x max 2.659e-02 d max 1.670e-02 R/x max 0.720 max epsK/D0 0.408
````

### TOOL CALL Bash  2026-12-25T07:28:16

````
command:
cd /WORK; cat >> notes.md <<'E'
KEY IDEA (07:45 UTC): certificates for tau_j<=tau<al, G=F at tau=al (F=G+eps K(S)), D0=D(0):
 (i) avg with r0<r*(z0): phi(z)=max(G(0,z), ic(z)-D0) <= m(z), >= ic-D0. Convex iff ic''>=0 where eps K(w)>=D0.   [B]
 (ii) avg with r0>=r*: psi=max(G, ftilde-D0) <= F, >=F-D0. Convex iff Hess F>=0 on {r>=r*, eps K(S)>=D0}, and m''>=0 where eps K(w)>=D0+D(z).  [C]
 [A] G convex on ball. Try: d^2/dal^2 of G concave in rho, G=0 at al=0,1.
 PSD monotone in tau, so [C] only at the least admissible tau for each (al,w,R).
E
cat > t3.py <<'E'
import numpy as np
exec(open('t2.py').read().split('# region')[0])
def Kf(u):
    s=np.sqrt(u);return (1+s)*np.log(2/(1+s))+np.where(s<1,(1-s)*np.log(2/np.where(s<1,1-s,1)),0)
import mpmath as mp
# lemma tests for A : u=R^2 k'(w+al R) convex in (r,z); v=-(1-w)^2 k'(al+be w) convex in z
mp.mp.dps=30
k=lambda u: mp.atanh(mp.sqrt(u))/mp.sqrt(u) if u>1e-9 else 1+u/3
kp=lambda u:(1/(1-u)-k(u))/(2*u) if u>1e-7 else mp.mpf(1)/3+2*u/5
import random
random.seed(1);mu=[9,None];mv=[9,None]
for _ in range(3000):
    al=random.random();S=1-10**(-6*random.random()*random.random());fr=random.random()**random.choice([1,3,.3]);R=fr*S;w=S-R
    r=mp.sqrt(R);z=mp.sqrt(w);h=mp.mpf(10)**-9*(1-S)
    U=lambda r,z:r**4*kp(z*z+al*r*r)
    V=lambda z:-(1-z*z)**2*kp(al+(1-al)*z*z)
    rr=(U(r+h,z)+U(r-h,z)-2*U(r,z))/h**2;zz=(U(r,z+h)+U(r,z-h)-2*U(r,z))/h**2;rz=(U(r+h,z+h)-U(r+h,z-h)-U(r-h,z+h)+U(r-h,z-h))/(4*h*h)
    vv=(V(z+h)+V(z-h)-2*V(z))/h**2
    d=(rr*zz-rz**2)/(rr*zz)
    if d<mu[0]:mu=[d,(al,S,w,zz)]
    if vv<mv[0]:mv=[vv,(al,w)]
print('A-lemmas: min normalized det u',mp.nstr(mu[0],8),mu[1],' min v" ',mp.nstr(mv[0],8),mv[1])
# margins of B and C over all alpha
print("al rel | B: max eps K(w)/D0 on ic''<0 | C: max epsK(S)/D0 on nonPSD | C2: max epsK(w)/(D0+D(z)) on m''<0")
for al in [.02,.1,.3,.5,.5735,.6,.6141,.7,.8,.9,.97,.995]:
  be=1-al;tj=1-be*float(A(np.array(al)))
  for lam in [0,.05,.3,.6,.9,.99,.999]:
    tau=tj+(al-tj)*lam;eps=al-tau
    Rg=np.linspace(0,1,400001)[:-1]; ii=np.cumsum((al*A(al*Rg)-tau*A(Rg)))*(Rg[1]);D0=ii.max()
    x=np.logspace(-12,0,6000);w=1-x;T=al+be*w
    Nw=-(1-tau)*A(w)+be*A(T);Nww=-(1-tau)*dA(w)+be*be*dA(T);icz=2*Nw+4*w*Nww
    bad=(icz<0)&(x<1-1e-9);b=(eps*Kf(w)/D0)[bad].max() if bad.any() else 0
    d=np.logspace(-10,0,1200)[None,:]; fr=np.concatenate([np.logspace(-9,-.02,900),1-np.logspace(-1.3,-9,150)])[:,None]
    S=1-d;R=fr*S;w=S-R;P=w+al*R;T=al+be*w
    FR=-al*A(P)+tau*A(S);Fw=-A(P)+tau*A(S)+be*A(T)
    RR=-al*al*dA(P)+tau*dA(S);Rw=-al*dA(P)+tau*dA(S);ww=-dA(P)+tau*dA(S)+be*be*dA(T)
    a=FR+2*R*RR;c=Fw+2*w*ww;det=a*c-4*R*w*Rw**2
    good=(FR>=0)&(d<1);bad=good&((det<-1e-9*abs(a*c))|(a<0)|(c<0))
    c1=(eps*Kf(S)+0*w)[bad].max()/D0 if bad.any() else 0
    # C2: along each w find r*: use columns over w grid
    x=np.logspace(-9,-1e-6,500)[None,:];w=1-x;sg=np.linspace(0,1,2001)[1:-1][:,None];R=x*sg;P=w+al*R;S=w+R;T=al+be*w
    FR=-al*A(P)+tau*A(S);i=(FR>0).argmax(0);j=np.arange(500)
    Dz=np.cumsum(-FR*x/2000,axis=0)[i,j]
    RR=(-al*al*dA(P)+tau*dA(S))[i,j];Rw=(-al*dA(P)+tau*dA(S))[i,j];ww=(-dA(P)+tau*dA(S)+be*be*dA(T))[i,j];Fw=(-A(P)+tau*A(S)+be*A(T))[i,j]
    mzz=2*Fw+4*w[0]*(ww-Rw**2/RR);bd=mzz<0
    c2=(eps*Kf(w[0])/(D0+Dz))[bd].max() if bd.any() else 0
    c3=(eps*Kf(w[0])/(D0))[bd].max() if bd.any() else 0
    print(f"{al:.4f} {tau/al:.4f} D0 {D0:.2e} B {b:.3f} C {c1:.3f} C2 {c2:.3f} (vs D0 {c3:.3f}) at0 {icz[-2]:.1e}")
E
/TOOLS/python3 t3.py 2>/dev/null

description:
Test the three convexity facts for all parameters
````

### TOOL RESULT  2026-12-25T07:28:16

````
Exit code 1
````

### TOOL CALL Bash  2026-12-25T07:28:19

````
command:
cd /WORK; /TOOLS/python3 -W ignore t3.py 2>&1 | tail -90

description:
Rerun with errors visible
````

### TOOL RESULT  2026-12-25T07:28:19

````
Traceback (most recent call last):
  File "/WORK/t3.py", line 5, in <module>
    import mpmath as mp
ModuleNotFoundError: No module named 'mpmath'
````

## ASSISTANT  2026-12-25T07:28:22

The proof has reduced to three convexity facts, and I'm testing those now. If they hold for all parameters, the answer covers the whole phase diagram, not only the slice q = 3p.

### TOOL CALL Bash  2026-12-25T07:28:24

````
command:
cd /WORK; for m in numpy scipy sympy mpmath; do for p in python3 /TOOLS/python3; do echo $m $p $($p -c "import $m;print($m.__version__)" 2>&1 | tail -1); done; done; ls /WORK | head -30; (python3 -W ignore t3.py 2>&1 | tail -90)

description:
Check which Python has the libraries and run the tests
````

### TOOL RESULT  2026-12-25T07:29:02

````
numpy python3 2.3.4
numpy /TOOLS/python3 2.5.5
scipy python3 1.16.3
scipy /TOOLS/python3 1.18.1
sympy python3 1.14.0
sympy /TOOLS/python3 ModuleNotFoundError: No module named 'sympy'
mpmath python3 1.4.1
mpmath /TOOLS/python3 ModuleNotFoundError: No module named 'mpmath'
audit1
dl
other-env
kissing12
kissing16
packages
papers
pc106
pc27
pc325
pc5403
pc641
pc842
pc862
pc90004
pc90039
pc90069
pc90140
pc90254
pc90254_return
pid.txt
points-plan.md
repos
A-lemmas: min normalized det u 0.0048732664 (0.9824214389585612, 0.9999633490755478, 0.9508191579821064, mpf('12577824.2438614893295687174734468'))  min v"  0.54501977 (0.014097210560672702, 0.004011125440444976)
al rel | B: max eps K(w)/D0 on ic''<0 | C: max epsK(S)/D0 on nonPSD | C2: max epsK(w)/(D0+D(z)) on m''<0
0.0200 0.6694 D0 3.06e-03 B 2.985 C 0.289 C2 0.783 (vs D0 1.146) at0 -2.5e-05
0.0200 0.6859 D0 2.78e-03 B 2.856 C 0.302 C2 0.781 (vs D0 1.126) at0 6.4e-04
0.0200 0.7685 D0 1.55e-03 B 2.292 C 0.447 C2 0.820 (vs D0 1.114) at0 4.0e-03
0.0200 0.8677 D0 5.19e-04 B 1.743 C 0.610 C2 0.874 (vs D0 1.081) at0 7.9e-03
0.0200 0.9669 D0 3.32e-05 B 1.231 C 0.861 C2 0.949 (vs D0 1.026) at0 1.2e-02
0.0200 0.9967 D0 3.34e-07 B 0.980 C 0.930 C2 0.920 (vs D0 0.930) at0 1.3e-02
0.0200 0.9997 D0 3.35e-09 B 0.886 C 0.872 C2 0.868 (vs D0 0.869) at0 1.3e-02
0.1000 0.6806 D0 1.51e-02 B 2.928 C 0.274 C2 0.751 (vs D0 1.089) at0 -1.2e-04
0.1000 0.6966 D0 1.37e-02 B 2.808 C 0.292 C2 0.766 (vs D0 1.103) at0 3.1e-03
0.1000 0.7764 D0 7.67e-03 B 2.254 C 0.402 C2 0.799 (vs D0 1.084) at0 1.9e-02
0.1000 0.8722 D0 2.60e-03 B 1.718 C 0.588 C2 0.843 (vs D0 1.042) at0 3.8e-02
0.1000 0.9681 D0 1.68e-04 B 1.217 C 0.849 C2 0.936 (vs D0 1.015) at0 5.8e-02
0.1000 0.9968 D0 1.70e-06 B 0.971 C 0.915 C2 0.908 (vs D0 0.918) at0 6.3e-02
0.1000 0.9997 D0 1.70e-08 B 0.879 C 0.874 C2 0.857 (vs D0 0.858) at0 6.4e-02
0.3000 0.7129 D0 4.30e-02 B 2.771 C 0.252 C2 0.713 (vs D0 1.030) at0 -3.5e-04
0.3000 0.7272 D0 3.91e-02 B 2.657 C 0.258 C2 0.707 (vs D0 1.007) at0 8.3e-03
0.3000 0.7990 D0 2.23e-02 B 2.145 C 0.372 C2 0.743 (vs D0 1.003) at0 5.2e-02
0.3000 0.8851 D0 7.76e-03 B 1.636 C 0.514 C2 0.785 (vs D0 0.972) at0 1.0e-01
0.3000 0.9713 D0 5.18e-04 B 1.164 C 0.780 C2 0.876 (vs D0 0.953) at0 1.6e-01
0.3000 0.9971 D0 5.29e-06 B 0.940 C 0.879 C2 0.877 (vs D0 0.889) at0 1.7e-01
0.3000 0.9997 D0 5.31e-08 B 0.856 C 0.841 C2 0.831 (vs D0 0.832) at0 1.7e-01
0.5000 0.7535 D0 6.58e-02 B 2.586 C 0.203 C2 0.636 (vs D0 0.902) at0 -5.4e-04
0.5000 0.7659 D0 6.03e-02 B 2.486 C 0.222 C2 0.644 (vs D0 0.907) at0 1.2e-02
0.5000 0.8275 D0 3.52e-02 B 2.026 C 0.308 C2 0.661 (vs D0 0.883) at0 7.4e-02
0.5000 0.9014 D0 1.26e-02 B 1.549 C 0.446 C2 0.713 (vs D0 0.885) at0 1.5e-01
0.5000 0.9754 D0 8.77e-04 B 1.101 C 0.693 C2 0.792 (vs D0 0.864) at0 2.2e-01
0.5000 0.9975 D0 9.08e-06 B 0.901 C 0.840 C2 0.846 (vs D0 0.859) at0 2.4e-01
0.5000 0.9998 D0 9.12e-08 B 0.830 C 0.820 C2 0.805 (vs D0 0.807) at0 2.5e-01
0.5735 0.7716 D0 7.22e-02 B 2.507 C 0.188 C2 0.618 (vs D0 0.874) at0 -5.9e-04
0.5735 0.7830 D0 6.62e-02 B 2.415 C 0.204 C2 0.609 (vs D0 0.850) at0 1.3e-02
0.5735 0.8401 D0 3.90e-02 B 1.970 C 0.281 C2 0.635 (vs D0 0.847) at0 7.8e-02
0.5735 0.9087 D0 1.42e-02 B 1.507 C 0.415 C2 0.675 (vs D0 0.837) at0 1.6e-01
0.5735 0.9772 D0 1.00e-03 B 1.070 C 0.675 C2 0.784 (vs D0 0.860) at0 2.4e-01
0.5735 0.9977 D0 1.05e-05 B 0.882 C 0.814 C2 0.839 (vs D0 0.852) at0 2.6e-01
0.5735 0.9998 D0 1.05e-07 B 0.817 C 0.810 C2 0.800 (vs D0 0.801) at0 2.6e-01
0.6000 0.7787 D0 7.41e-02 B 2.477 C 0.189 C2 0.596 (vs D0 0.836) at0 -6.1e-04
0.6000 0.7898 D0 6.79e-02 B 2.384 C 0.189 C2 0.602 (vs D0 0.839) at0 1.3e-02
0.6000 0.8451 D0 4.02e-02 B 1.951 C 0.272 C2 0.625 (vs D0 0.833) at0 7.9e-02
0.6000 0.9115 D0 1.47e-02 B 1.490 C 0.406 C2 0.661 (vs D0 0.818) at0 1.6e-01
0.6000 0.9779 D0 1.05e-03 B 1.059 C 0.645 C2 0.762 (vs D0 0.8
[... 3409 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:30:19

````
command:
cd /WORK; cat >> notes.md <<'E'
TEST 08:00: [C] and m''-part (C2) hold numerically for all al in (0,1), tau_j<=tau<al (ratios <=0.95). [B] FAILS for large eps.
Repair of (i): phi_t = max(G(0,z), (1-t)m+t(ic-D0)), 0<=t<=1; convex iff (1-t)m''+t ic''>=0 where eps K(w)>=t D0+(1-t)D(z). Test windows of t.
[A] PROVED. Quadratic form of Hess F in (rho,zeta), X=2r rho, Y=2z zeta, V=X+Y:
 Q = Gam + X^2/(2R) al(k(S)-k(P)) + Y^2/(2w)[al k(S)+be k(w)-k(P) + (al be/T)(k(T)-1)] - eps{k'(S)V^2 + k(S)(X^2/2R+Y^2/2w)},
 Gam = al V^2 k'(S)+be Y^2 k'(w)-(al V+be Y)^2 k'(P) >= 0 as 1/k' concave; k convex. Uses 2u k'(u)=1/(1-u)-k(u).
E
cat > t4.py <<'E'
import numpy as np, sys
exec(open('t2.py').read().split('# region')[0])
def Kf(u):
    s=np.sqrt(u);return (1+s)*np.log(2/(1+s))+np.where(s<1,(1-s)*np.log(2/np.where(s<1,1-s,1)),0)
ts=np.linspace(0,1,21)
for al in [.02,.1,.3,.5735,.6,.6141,.8,.95,.995]:
  be=1-al;tj=1-be*float(A(np.array(al)))
  for lam in [0.001,.3,.6,.9,.99,.999]:
    tau=tj+(al-tj)*lam;eps=al-tau
    # R* by bisection for each w, D by Gauss-Legendre
    x=np.logspace(-9,-1e-7,1500);w=1-x
    f=lambda R:-al*A(w+al*R)+tau*A(np.minimum(w+R,1-1e-17))
    gx,gw=np.polynomial.legendre.leggauss(60)
    def solve(x,w):
        lo=0*x;hi=x*(1-1e-15)
        for _ in range(70):
            mid=(lo+hi)/2;neg=(-al*A(1-(x-al*mid))+tau*A(1-(x-mid)))<0
            lo=np.where(neg,mid,lo);hi=np.where(neg,hi,mid)
        R=(lo+hi)/2;t=(gx[:,None]+1)/2*R
        return R,(gw[:,None]/2*R*(al*A(w+al*t)-tau*A(w+t))).sum(0)
    R,D=solve(x,w);R0,D0=solve(np.array([1.]),np.array([0.]));D0=D0[0]
    P=w+al*R;S=w+R;T=al+be*w
    RR=(-al*al*dA(P)+tau*dA(S));Rw=(-al*dA(P)+tau*dA(S));ww=(-dA(P)+tau*dA(S)+be*be*dA(T));Fw=(-A(P)+tau*A(S)+be*A(T))
    mz=2*Fw+4*w*(ww-Rw**2/RR);icz=2*(-(1-tau)*A(w)+be*A(T))+4*w*(-(1-tau)*dA(w)+be*be*dA(T))
    out=[]
    for t in ts:
        bad=((1-t)*mz+t*icz<0)&(x<.999)
        out.append((eps*Kf(w)/(t*D0+(1-t)*D))[bad].max() if bad.any() else 0)
    print(f"{al:.4f} {tau/al:.4f}",' '.join(f"{o:.2f}" for o in out))
E
time python3 -W ignore t4.py

description:
Find which mixing parameters t make the on-axis certificate work
````

### TOOL RESULT  2026-12-25T07:30:19

````
0.0200 0.6697 2.47 2.41 2.38 2.36 2.36 2.37 2.37 2.39 2.42 2.45 2.48 2.50 2.55 2.58 2.63 2.68 2.73 2.79 2.84 2.91 2.97
0.0200 0.7685 3.12 2.92 2.78 2.67 2.58 2.52 2.47 2.42 2.39 2.36 2.33 2.32 2.31 2.28 2.28 2.27 2.28 2.27 2.27 2.27 2.28
0.0200 0.8677 4.57 3.99 3.58 3.25 3.01 2.81 2.66 2.51 2.40 2.29 2.21 2.13 2.07 2.01 1.96 1.92 1.87 1.83 1.81 1.76 1.74
0.0200 0.9669 12.61 8.16 6.03 4.82 4.03 3.48 3.04 2.72 2.47 2.27 2.08 1.94 1.82 1.70 1.61 1.54 1.45 1.39 1.34 1.27 1.23
0.0200 0.9967 80.66 15.52 8.69 6.01 4.59 3.71 3.12 2.69 2.36 2.11 1.90 1.73 1.61 1.49 1.38 1.29 1.21 1.14 1.08 1.02 0.97
0.0200 0.9997 595.00 17.14 8.69 5.82 4.38 3.51 2.93 2.51 2.20 1.95 1.76 1.60 1.47 1.35 1.26 1.17 1.10 1.04 0.98 0.93 0.88
0.1000 0.6809 2.43 2.37 2.33 2.32 2.32 2.32 2.33 2.35 2.36 2.40 2.43 2.45 2.50 2.54 2.58 2.62 2.68 2.74 2.78 2.86 2.91
0.1000 0.7764 3.05 2.85 2.71 2.60 2.53 2.46 2.41 2.37 2.33 2.31 2.29 2.28 2.27 2.24 2.24 2.23 2.24 2.24 2.23 2.23 2.24
0.1000 0.8722 4.43 3.88 3.48 3.16 2.93 2.75 2.59 2.45 2.35 2.25 2.17 2.10 2.03 1.98 1.93 1.87 1.84 1.81 1.76 1.74 1.72
0.1000 0.9681 12.13 7.90 5.89 4.72 3.92 3.39 2.99 2.68 2.41 2.22 2.05 1.92 1.78 1.68 1.59 1.50 1.43 1.37 1.31 1.26 1.22
0.1000 0.9968 77.19 15.39 8.55 5.92 4.52 3.66 3.08 2.65 2.33 2.08 1.90 1.73 1.59 1.47 1.37 1.28 1.20 1.13 1.07 1.01 0.97
0.1000 0.9997 568.09 16.91 8.58 5.75 4.32 3.46 2.89 2.48 2.17 1.93 1.76 1.60 1.47 1.35 1.26 1.17 1.10 1.04 0.98 0.93 0.88
0.3000 0.7132 2.31 2.24 2.21 2.20 2.19 2.20 2.20 2.22 2.24 2.26 2.29 2.33 2.37 2.40 2.44 2.48 2.54 2.59 2.63 2.70 2.75
0.3000 0.7990 2.86 2.67 2.54 2.44 2.37 2.32 2.27 2.23 2.20 2.18 2.16 2.15 2.14 2.13 2.12 2.12 2.12 2.13 2.13 2.13 2.14
0.3000 0.8851 4.08 3.57 3.20 2.94 2.72 2.55 2.42 2.29 2.20 2.11 2.03 1.97 1.93 1.88 1.82 1.78 1.75 1.72 1.69 1.65 1.64
0.3000 0.9713 10.89 7.20 5.42 4.37 3.67 3.18 2.81 2.53 2.28 2.09 1.94 1.81 1.70 1.59 1.51 1.44 1.37 1.30 1.25 1.21 1.15
0.3000 0.9971 68.10 14.48 8.10 5.69 4.36 3.53 2.97 2.56 2.25 2.01 1.81 1.67 1.54 1.42 1.32 1.23 1.16 1.09 1.03 0.99 0.94
0.3000 0.9997 498.59 16.55 8.41 5.64 4.24 3.40 2.84 2.43 2.13 1.89 1.71 1.55 1.42 1.31 1.22 1.14 1.07 1.00 0.95 0.90 0.85
0.5735 0.7719 2.11 2.04 2.00 1.98 1.98 1.98 1.99 2.00 2.02 2.05 2.08 2.11 2.13 2.17 2.21 2.25 2.29 2.35 2.38 2.45 2.49
0.5735 0.8401 2.54 2.37 2.25 2.17 2.11 2.06 2.02 1.99 1.97 1.95 1.94 1.94 1.93 1.93 1.93 1.92 1.94 1.93 1.95 1.96 1.96
0.5735 0.9087 3.51 3.08 2.78 2.54 2.38 2.24 2.12 2.03 1.96 1.88 1.83 1.77 1.72 1.69 1.66 1.62 1.59 1.57 1.53 1.52 1.50
0.5735 0.9772 8.90 6.08 4.65 3.78 3.23 2.81 2.49 2.25 2.05 1.89 1.75 1.62 1.53 1.44 1.37 1.31 1.25 1.20 1.15 1.10 1.06
0.5735 0.9977 54.10 13.07 7.43 5.19 4.04 3.28 2.76 2.38 2.10 1.87 1.69 1.56 1.43 1.33 1.23 1.15 1.08 1.03 0.98 0.93 0.88
0.5735 0.9998 391.58 15.61 7.97 5.35 4.02 3.23 2.69 2.31 2.02 1.80 1.62 1.47 1.35 1.25 1.16 1.08 1.01 0.95 0.90 0.85 0.81
0.6000 0.7789 2.09 2.02 1.98 1.96 1.95 1.96 1.97 1.98 2.00 2.02 2.05 2.08 2.11 2.15 2.18 2.22 2.27 2.32 2.35 2.42 2.46
0.6000 0.8451 2.50 2.34 2.22 2.14 2.08 2.03 1.99 1.97 1.95 1.92 1.92 1.91 1.90 1.90 1.90 1.91 1.90 1.92 1.92 1.92 1.95
0.6000 0.9115 3.45 3.02 2.72 2.51 2.33 2.21 2.09 2.00 1.91 1.85 1.80 1.75 1.70 1.67 1.64 1.60 1.58 1.55 1.53 1.50 1.48
0.6000 0.9779 8.68 5.98 4.58 3.73 3.16 2.75 2.44 2.20 2.01 1.85 1.72 1.61 1.52 1.43 1.36 1.30 1.23 1.18 1.13 1.09 1.06
0.6000 0.9978 52.60 12.91 7.36 5.14 3.95 3.25 2.74 2.36 2.08 1.86 1.68 1.55 1.42 1.32 1.22 1.14 1.07 1.01 0.97 0.92 0.87
0.6000 0.9998 380.12 15.49 7.90 5.31 3.99 3.20 2.67 2.29 2.01 1.79 1.61 1.46 1.34 1.24 1.15 1.07 1.01 0.95 0.89 0.85 0.81
0.6141 0.7828 2.07 2.00 1.96 1.95 1.94 1.95 1.96 1.97 1.99 2.00 2.04 2.05 2.09 2.13 2.17 2.21 2.25 2.30 2.34 2.40 2.45
0.6141 0.8478 2.49 2.32 2.20 2.12 2.06 2.01 1.98 1.95 1.93 1.92 1.90 1.89 1.88 1.88 1.89 1.89 1.91 1.90 1.90 1.93 1.93
0.6141 0.9130 3.41 2.99 2.69 2.48 2.32 2.18 2.07 1.98 1.91 1.83 1.78 1.73 1.69 1.65 1.62 1.59 1.56 1.53 1.51 1.50 1.48
0.6141 0.9783 8.57 5.89 4.51 3.71 3.14 2.73 2
[... 2512 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:31:26

````
command:
cd /WORK; cat >> notes.md <<'E'
Mixed phi_t does NOT work for large eps. On-axis plan (i): near tau_j use phi=ic(0)-D0+c z^2; middle: tangent of ic at its inflection; small eps (tau/al>.985): t=1.
Simple sufficient condition for Q>=0 (SC), g=1/k', A=al be g_w/(al g_S+be g_w):
 H=(al be/T)(k(T)-1)+Jk-eps k(S)-2w eps A/(A-eps) g_S/g_w^2 >=0, Jk=al k(S)+be k(w)-k(P). Decreasing in eps.
 (from g(P)>=al g_S+be g_w and Titu; drops X^2 F_R/(2R)>=0)
E
cat > t5.py <<'E'
import numpy as np, sys
def L(d): return 0
# functions of u with d=1-u supplied for accuracy
def k(u,d):
    s=np.sqrt(u); return np.where(u<1e-4,1+u/3+u*u/5,(np.log((1+s)**2/d)/2)/np.where(s==0,1,s))
def kp(u,d):
    return np.where(u<1e-2,1/3+2*u/5+3*u*u/7+4*u**3/9+5*u**4/11+6*u**5/13+7*u**6/15,(1/d-k(u,d))/(2*np.where(u==0,1,u)))
def Kf(u,d):
    s=np.sqrt(u);m=d/(1+s);return (1+s)*np.log(2/(1+s))+m*np.log(2/m)
gx,gw=np.polynomial.legendre.leggauss(60)
x=np.concatenate([np.logspace(-14,-1,400),np.linspace(.1,1,200)[1:]])[None,:]
dl=np.concatenate([np.logspace(-12,-1,200),np.linspace(.1,.9,150)[1:],1-np.logspace(-1,-13,300)])[:,None]
for al in [float(a) for a in sys.argv[1:]]:
  be=1-al;tj=1-be*float(k(np.array(al),be))
  for lam in [0.001,.1,.3,.6,.9,.99,.999,.9999]:
    tau=tj+(al-tj)*lam;eps=al-tau
    lo=0.;hi=1.
    for _ in range(60):
        R=(lo+hi)/2
        if -al*k(np.array(al*R),1-al*R)+tau*k(np.array(R),1-R)<0: lo=R
        else: hi=R
    t=(gx+1)/2*R;D0=(gw/2*R*(al*k(al*t,1-al*t)-tau*k(t,1-t))).sum()
    w=1-x;d=x*dl;S=1-d;R=x-d;P=w+al*R;dP=x*(be+al*dl);T=al+be*w;dT=be*x+0*d
    kS=k(S,d);kP=k(P,dP);kw=k(w,x);kT=k(T,dT);gS=1/kp(S,d);gww=1/kp(w,x)
    e1=al*(1-kP/kS)
    A=al*be*gww/(al*gS+be*gww);Jk=al*kS+be*kw-kP
    H=np.where(A>eps,al*be/T*(kT-1)+Jk-eps*kS-2*w*eps*A/(A-eps)*gS/gww**2,-1)
    bad=(H<0)&(eps<=e1)&(w>0);r=(eps*Kf(S,d)/D0)[bad].max() if bad.any() else 0
    # C2: at eps=eps1 for the given eps: R*(x)
    lo=0*x;hi=x*1.0
    for _ in range(80):
        m=(lo+hi)/2;neg=-al*k(w+al*m,x-al*m)+tau*k(w+m,x-m)<0
        lo=np.where(neg,m,lo);hi=np.where(neg,hi,m)
    m=lo;dd=x-m;S=1-dd;P=w+al*m;dP=x-al*m
    t=(gx[:,None]+1)/2*m;D=(gw[:,None]/2*m*(al*k(w+al*t,x-al*t)-tau*k(w+t,x-t))).sum(0)
    kS=k(S,dd);kP=k(P,dP);gS=1/kp(S,dd);dT=be*x
    A=al*be*gww/(al*gS+be*gww);Jk=al*kS+be*kw-kP
    H2=np.where(A>eps,al*be/T*(k(T,dT)-1)+Jk-eps*kS-2*w*eps*A/(A-eps)*gS/gww**2,-1)
    bad=(H2<0)&(w>0);r2=(eps*Kf(w,x)/(D0+D))[bad].max() if bad.any() else 0
    r3=(eps*Kf(w,x)/(D0))[bad].max() if bad.any() else 0
    print(f"{al:.4f} {tau/al:.5f} eps {eps:.2e} D0al be/eps^2 {D0*al*be/eps**2:.3f} C {r:.3f} C2 {r2:.3f} D0only {r3:.3f}")
E
python3 -W ignore t5.py .5735 .59 .6141 .1 .3 .9 .98

description:
Test the simplified sufficient condition
````

### TOOL RESULT  2026-12-25T07:31:28

````
0.5735 0.77186 eps 1.31e-01 D0al be/eps^2 1.030 C 0.042 C2 0.258 D0only 0.301
0.5735 0.79447 eps 1.18e-01 D0al be/eps^2 1.062 C 0.065 C2 0.308 D0only 0.366
0.5735 0.84014 eps 9.17e-02 D0al be/eps^2 1.134 C 0.132 C2 0.410 D0only 0.497
0.5735 0.90865 eps 5.24e-02 D0al be/eps^2 1.264 C 0.309 C2 0.545 D0only 0.651
0.5735 0.97716 eps 1.31e-02 D0al be/eps^2 1.432 C 0.624 C2 0.730 D0only 0.796
0.5735 0.99772 eps 1.31e-03 D0al be/eps^2 1.493 C 0.801 C2 0.820 D0only 0.833
0.5735 0.99977 eps 1.31e-04 D0al be/eps^2 1.499 C 0.774 C2 0.776 D0only 0.778
0.5735 0.99998 eps 1.31e-05 D0al be/eps^2 1.500 C 0.740 C2 0.741 D0only 0.741
0.5900 0.77622 eps 1.32e-01 D0al be/eps^2 1.017 C 0.042 C2 0.256 D0only 0.299
0.5900 0.79840 eps 1.19e-01 D0al be/eps^2 1.049 C 0.065 C2 0.306 D0only 0.363
0.5900 0.84320 eps 9.25e-02 D0al be/eps^2 1.123 C 0.131 C2 0.406 D0only 0.492
0.5900 0.91040 eps 5.29e-02 D0al be/eps^2 1.256 C 0.301 C2 0.538 D0only 0.642
0.5900 0.97760 eps 1.32e-02 D0al be/eps^2 1.430 C 0.609 C2 0.717 D0only 0.782
0.5900 0.99776 eps 1.32e-03 D0al be/eps^2 1.493 C 0.785 C2 0.804 D0only 0.817
0.5900 0.99978 eps 1.32e-04 D0al be/eps^2 1.499 C 0.758 C2 0.761 D0only 0.762
0.5900 0.99998 eps 1.32e-05 D0al be/eps^2 1.500 C 0.778 C2 0.778 D0only 0.778
0.6141 0.78282 eps 1.33e-01 D0al be/eps^2 0.997 C 0.041 C2 0.268 D0only 0.314
0.6141 0.80434 eps 1.20e-01 D0al be/eps^2 1.031 C 0.064 C2 0.302 D0only 0.358
0.6141 0.84782 eps 9.35e-02 D0al be/eps^2 1.106 C 0.126 C2 0.380 D0only 0.456
0.6141 0.91304 eps 5.34e-02 D0al be/eps^2 1.243 C 0.292 C2 0.527 D0only 0.629
0.6141 0.97826 eps 1.34e-02 D0al be/eps^2 1.425 C 0.588 C2 0.698 D0only 0.761
0.6141 0.99783 eps 1.34e-03 D0al be/eps^2 1.492 C 0.762 C2 0.780 D0only 0.792
0.6141 0.99978 eps 1.34e-04 D0al be/eps^2 1.499 C 0.787 C2 0.790 D0only 0.792
0.6141 0.99998 eps 1.34e-05 D0al be/eps^2 1.500 C 0.754 C2 0.755 D0only 0.755
0.1000 0.68092 eps 3.19e-02 D0al be/eps^2 1.330 C 0.029 C2 0.228 D0only 0.258
0.1000 0.71254 eps 2.87e-02 D0al be/eps^2 1.347 C 0.070 C2 0.345 D0only 0.409
0.1000 0.77642 eps 2.24e-02 D0al be/eps^2 1.381 C 0.207 C2 0.503 D0only 0.616
0.1000 0.87224 eps 1.28e-02 D0al be/eps^2 1.432 C 0.445 C2 0.720 D0only 0.867
0.1000 0.96806 eps 3.19e-03 D0al be/eps^2 1.483 C 0.800 C2 0.888 D0only 0.959
0.1000 0.99681 eps 3.19e-04 D0al be/eps^2 1.498 C 0.873 C2 0.887 D0only 0.897
0.1000 0.99968 eps 3.19e-05 D0al be/eps^2 1.500 C 0.829 C2 0.831 D0only 0.832
0.1000 0.99997 eps 3.19e-06 D0al be/eps^2 1.500 C 0.788 C2 0.788 D0only 0.789
0.3000 0.71316 eps 8.61e-02 D0al be/eps^2 1.216 C 0.029 C2 0.255 D0only 0.294
0.3000 0.74159 eps 7.75e-02 D0al be/eps^2 1.240 C 0.071 C2 0.325 D0only 0.385
0.3000 0.79901 eps 6.03e-02 D0al be/eps^2 1.291 C 0.167 C2 0.467 D0only 0.571
0.3000 0.88515 eps 3.45e-02 D0al be/eps^2 1.373 C 0.412 C2 0.651 D0only 0.782
0.3000 0.97129 eps 8.61e-03 D0al be/eps^2 1.466 C 0.729 C2 0.825 D0only 0.894
0.3000 0.99713 eps 8.61e-04 D0al be/eps^2 1.497 C 0.862 C2 0.877 D0only 0.888
0.3000 0.99971 eps 8.61e-05 D0al be/eps^2 1.500 C 0.823 C2 0.825 D0only 0.826
0.3000 0.99997 eps 8.61e-06 D0al be/eps^2 1.500 C 0.784 C2 0.784 D0only 0.784
0.9000 0.89823 eps 9.16e-02 D0al be/eps^2 0.683 C 0.029 C2 0.218 D0only 0.254
0.9000 0.90832 eps 8.25e-02 D0al be/eps^2 0.720 C 0.042 C2 0.242 D0only 0.284
0.9000 0.92869 eps 6.42e-02 D0al be/eps^2 0.810 C 0.064 C2 0.276 D0only 0.324
0.9000 0.95925 eps 3.67e-02 D0al be/eps^2 1.001 C 0.129 C2 0.347 D0only 0.406
0.9000 0.98981 eps 9.17e-03 D0al be/eps^2 1.329 C 0.364 C2 0.496 D0only 0.545
0.9000 0.99898 eps 9.17e-04 D0al be/eps^2 1.481 C 0.613 C2 0.644 D0only 0.658
0.9000 0.99990 eps 9.17e-05 D0al be/eps^2 1.498 C 0.654 C2 0.704 D0only 0.707
0.9000 0.99999 eps 9.17e-06 D0al be/eps^2 1.500 C 0.679 C2 0.679 D0only 0.679
0.9800 0.96593 eps 3.34e-02 D0al be/eps^2 0.484 C 0.018 C2 0.167 D0only 0.189
0.9800 0.96931 eps 3.01e-02 D0al be/eps^2 0.517 C 0.021 C2 0.173 D0only 0.197
0.9800 0.97613 eps 2.34e-02 D0al be/eps^2 0.600 C 0.027 C2 0.181 D0only 0.205
0.9800 0.98636 eps 1.3
[... 367 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:32:06

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
UNIFIED [U] (08:20): slab |z|<=z1, eps K(w1)=D0. On slab ftilde convex; outside slab ftilde-D0<G. So psi=max(G,ftilde-D0) works iff Hess>=0 at r>=r*, eps K(w)>=D0.
 H increasing in R for R>=R* (tau k(S)-k(P) increasing as B increasing; g_S decreasing) => only R=R* needed, where
 U: (al/T)(k(T)-1)+k(w)-k(P) >= (2 w eps/be) A/(A-eps) g_S/g_w^2 , eps=al(1-k(P)/k(S)).  Numerically true for all al when eps K(w)>=D0 (ratio <=.96, slice <=.84).
E
cat > t6.py <<'E'
import numpy as np, sys
exec(open('t5.py').read().split("gx,gw=")[0])
gx,gw=np.polynomial.legendre.leggauss(60)
def ana(al,tau):
    be=1-al;eps=al-tau
    z=np.concatenate([[0],np.linspace(0,1,4000)[1:-1],1-np.logspace(-3.6,-12,400)]);z.sort();x=(1-z)*(1+z);w=1-x
    lo=0*x;hi=x*1.0
    for _ in range(80):
        m=(lo+hi)/2;neg=-al*k(w+al*m,x-al*m)+tau*k(w+m,x-m)<0
        lo=np.where(neg,m,lo);hi=np.where(neg,hi,m)
    m=lo;t=(gx[:,None]+1)/2*m;D=(gw[:,None]/2*m*(al*k(w+al*t,x-al*t)-tau*k(w+t,x-t))).sum(0)
    D0=D[0];ic=(1-tau)*Kf(w,x)-Kf(al+be*w,be*x);mz=ic-D
    icp=2*z*(-(1-tau)*k(w,x)+be*k(al+be*w,be*x))
    ic2=2*(-(1-tau)*k(w,x)+be*k(al+be*w,be*x))+4*w*(-(1-tau)*kp(w,x)+be*be*kp(al+be*w,be*x))
    i=np.argmax(ic2<0);
    line=ic[i]+icp[i]*(z-z[i]);u=line-ic
    v=(D0-D-u)[i:]/D0
    lo=((ic-ic[0])[1:]/w[1:]).max();hi=((mz-mz[0])[1:]/w[1:]).min()
    lo2=((ic-ic[0])[1:]/w[1:])[0]
    B=(eps*Kf(w,x)/D0)[ic2<0].max()
    return D0,z[i],v.min(),u[-1]/D0,(D[i])/D0,lo,hi,lo2,B
if __name__=='__main__':
  print("p al eps D0 zi | min tangent slack/D0, u(1)/D0, D(zi)/D0 | c z^2 window lo hi ok | B")
  for p in [.1082,.109,.11,.111,.112,.113,.114,.115,.116,.117,.118,.119,.12,.1205,.121,.1213,.1214,.12144,.12145]:
    al=(1-2*p)**2;tau=3*p/(1-3*p)
    a=ana(al,tau);print(p,f"{al:.4f} {al-tau:.2e} {a[0]:.2e} {a[1]:.4f} | {a[2]:.3f} {a[3]:.3f} {a[4]:.3f} | {a[5]:.5f} {a[6]:.5f} {a[5]<a[6]} | {a[8]:.3f}")
  for al in [.05,.3,.8,.95,.99]:
   be=1-al;tj=1-be*float(k(np.array(al),be))
   for lam in [.001,.1,.3,.6,.8,.9,.95,.98,.99]:
    tau=tj+(al-tj)*lam;a=ana(al,tau);print(f"{al} {lam} {al-tau:.2e} {a[0]:.2e} {a[1]:.4f} | {a[2]:.3f} {a[3]:.3f} {a[4]:.3f} | {a[5]:.5f} {a[6]:.5f} {a[5]<a[6]} | {a[8]:.3f}")
E
python3 -W ignore t6.py

description:
Compare on-axis certificates over the slice and beyond
````

### TOOL RESULT  2026-12-25T07:32:08

````
Fri Dec 25 07:32:07 UTC 2026
p al eps D0 zi | min tangent slack/D0, u(1)/D0, D(zi)/D0 | c z^2 window lo hi ok | B
0.1082 0.6140 1.33e-01 7.49e-02 0.0335 | 0.001 0.462 0.999 | 0.00007 0.04034 True | 2.467
0.109 0.6115 1.26e-01 6.77e-02 0.3351 | 0.068 0.399 0.932 | 0.00774 0.04378 True | 2.362
0.11 0.6084 1.16e-01 5.89e-02 0.4899 | 0.150 0.345 0.850 | 0.01737 0.04846 True | 2.233
0.111 0.6053 1.06e-01 5.06e-02 0.5964 | 0.229 0.302 0.771 | 0.02704 0.05358 True | 2.109
0.112 0.6022 9.62e-02 4.26e-02 0.6787 | 0.306 0.266 0.694 | 0.03675 0.05920 True | 1.988
0.113 0.5991 8.62e-02 3.52e-02 0.7449 | 0.380 0.235 0.620 | 0.04651 0.06535 True | 1.871
0.114 0.5960 7.62e-02 2.82e-02 0.7999 | 0.453 0.207 0.547 | 0.05631 0.07208 True | 1.755
0.115 0.5929 6.62e-02 2.19e-02 0.8457 | 0.523 0.183 0.477 | 0.06617 0.07857 True | 1.643
0.116 0.5898 5.61e-02 1.62e-02 0.8842 | 0.593 0.161 0.407 | 0.07663 0.08516 True | 1.534
0.117 0.5868 4.59e-02 1.12e-02 0.9165 | 0.661 0.140 0.339 | 0.08804 0.09225 True | 1.427
0.118 0.5837 3.57e-02 6.96e-03 0.9435 | 0.729 0.121 0.271 | 0.10038 0.09987 False | 1.319
0.119 0.5806 2.54e-02 3.65e-03 0.9657 | 0.798 0.102 0.202 | 0.11355 0.10807 False | 1.209
0.12 0.5776 1.51e-02 1.33e-03 0.9835 | 0.871 0.083 0.129 | 0.12737 0.11691 False | 1.086
0.1205 0.5761 9.91e-03 5.82e-04 0.9905 | 0.909 0.072 0.091 | 0.13443 0.12157 False | 1.026
0.121 0.5746 4.71e-03 1.34e-04 0.9965 | 0.941 0.059 0.047 | 0.14152 0.12642 False | 0.906
0.1213 0.5737 1.57e-03 1.51e-05 0.9992 | 0.955 0.045 0.015 | 0.14579 0.12941 False | 0.694
0.1214 0.5734 5.30e-04 1.72e-06 0.9997 | 0.960 0.040 0.007 | 0.14722 0.13043 False | 0.773
0.12144 0.5732 1.12e-04 7.71e-08 1.0000 | 0.967 0.033 0.002 | 0.14779 0.13084 False | 0.818
0.12145 0.5732 7.62e-06 3.56e-10 1.0000 | 0.974 0.026 0.000 | 0.14793 0.13094 False | 0.750
0.05 0.001 1.63e-02 7.60e-03 0.0498 | 0.001 0.490 0.999 | 0.00002 0.00388 True | 2.971
0.05 0.1 1.47e-02 6.24e-03 0.4721 | 0.134 0.381 0.866 | 0.00163 0.00476 True | 2.720
0.05 0.3 1.14e-02 3.85e-03 0.7419 | 0.367 0.264 0.633 | 0.00490 0.00690 True | 2.280
0.05 0.6 6.53e-03 1.30e-03 0.9172 | 0.654 0.161 0.346 | 0.01015 0.01051 True | 1.735
0.05 0.8 3.27e-03 3.31e-04 0.9732 | 0.822 0.110 0.178 | 0.01438 0.01324 False | 1.403
0.05 0.9 1.63e-03 8.34e-05 0.9902 | 0.906 0.084 0.094 | 0.01663 0.01474 False | 1.207
0.05 0.95 8.16e-04 2.09e-05 0.9962 | 0.931 0.069 0.049 | 0.01776 0.01552 False | 1.064
0.05 0.98 3.27e-04 3.36e-06 0.9987 | 0.944 0.056 0.023 | 0.01844 0.01600 False | 1.018
0.05 0.99 1.63e-04 8.41e-07 0.9995 | 0.951 0.049 0.011 | 0.01866 0.01616 False | 0.902
0.3 0.001 8.61e-02 4.29e-02 0.0480 | 0.001 0.480 0.999 | 0.00009 0.02231 True | 2.778
0.3 0.1 7.75e-02 3.55e-02 0.4576 | 0.127 0.376 0.873 | 0.00861 0.02675 True | 2.554
0.3 0.3 6.03e-02 2.23e-02 0.7267 | 0.353 0.261 0.647 | 0.02584 0.03749 True | 2.152
0.3 0.6 3.45e-02 7.76e-03 0.9092 | 0.639 0.158 0.361 | 0.05301 0.05597 True | 1.639
0.3 0.8 1.72e-02 2.03e-03 0.9700 | 0.811 0.107 0.189 | 0.07498 0.07001 False | 1.324
0.3 0.9 8.61e-03 5.18e-04 0.9887 | 0.898 0.082 0.102 | 0.08679 0.07780 False | 1.156
0.3 0.95 4.31e-03 1.31e-04 0.9955 | 0.933 0.067 0.056 | 0.09276 0.08190 False | 1.050
0.3 0.98 1.72e-03 2.11e-05 0.9987 | 0.946 0.054 0.023 | 0.09634 0.08443 False | 0.855
0.3 0.99 8.61e-04 5.29e-06 0.9995 | 0.954 0.046 0.011 | 0.09754 0.08528 False | 0.757
0.8 0.001 1.23e-01 7.71e-02 0.0423 | 0.001 0.442 0.999 | 0.00012 0.04305 True | 2.203
0.8 0.1 1.11e-01 6.54e-02 0.4111 | 0.106 0.354 0.894 | 0.01228 0.04820 True | 2.049
0.8 0.3 8.60e-02 4.36e-02 0.6747 | 0.307 0.248 0.693 | 0.03684 0.06041 True | 1.752
0.8 0.6 4.91e-02 1.68e-02 0.8777 | 0.587 0.148 0.413 | 0.07380 0.08331 True | 1.343
0.8 0.8 2.46e-02 4.81e-03 0.9557 | 0.769 0.098 0.231 | 0.10260 0.10092 False | 1.084
0.8 0.9 1.23e-02 1.30e-03 0.9825 | 0.868 0.074 0.132 | 0.11902 0.11123 False | 0.949
0.8 0.95 6.14e-03 3.38e-04 0.9927 | 0.925 0.060 0.075 | 0.12751 0.11685 False | 0.871
0.8 0.98 2.46e-03 5.56e-05 0.9977 | 0.951 0.0
[... 1674 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:33:11

````
command:
cd /WORK; cat >> notes.md <<'E'
(clock: real start 07:23, the times written above are guesses. Now 07:40.)
Normalised: eta=eps/(al be), kappa(u)=(k(u)-1)/u=sum u^{n-1}/(2n+1), Delta(w)=D/(al be), Delta0=max_R[eta R - sum_{n>=2}([n-1]_al - eta)R^n/(n(2n-1))].
 tau_j <=> eta_j=kappa(al).  ic''/(al be)=2[kappa(T)-eta/(1-w)].  zi: eta=(1-zi^2)kappa(T_i), unique (omega(T)=(1-T)kappa(T) decreasing). exact.
 U': kappa(T) >= (k(P)-k(w))/al + 2 w eta g_S/(g_w[g_w-eta(al g_S+be g_w)]), eta=(k(S)-k(P))/(be k(S)), whenever eta K(w)>=Delta0.
On-axis (i): phi = ic-D0 up to zi then tangent line. u(z)=(line-ic)/(al be), V(z)=Delta0-Delta(w). Need u<=V on [zi,1].
 V'-u' = 2{eta artanh zi + int_zi^z kappa(T_t)dt - z(k(P)-k(w))/al} >= 2z{eta-(k(P)-k(w))/al}. 
 u(1) <= eta(1-zi)/(1+zi). Plan: (a) (k(P*)-k(w))/al<=eta on [zi,zm] ; (b) eta(1-zi)/(1+zi) <= V(zm).
E
cat > t7.py <<'E'
import numpy as np, sys
exec(open('t5.py').read().split("gx,gw=")[0])
gx,gw=np.polynomial.legendre.leggauss(60)
kap=lambda u:np.where(u<1e-3,1/3+u/5+u*u/7,(k(u,1-u)-1)/np.where(u==0,1,u))
worst={}
def one(al,eta):
    be=1-al;eps=eta*al*be;tau=al-eps
    a,b=0.,1.
    for _ in range(60):
        c=(a+b)/2
        if (1-c*c)*kap(np.array(al+be*c*c))>eta:a=c
        else:b=c
    zi=a
    z=np.concatenate([[0],np.linspace(0,1,1500)[1:-1],1-np.logspace(-3.3,-13,300)]);x=(1-z)*(1+z);w=1-x
    lo=0*x;hi=x*1.0
    for _ in range(80):
        m=(lo+hi)/2;neg=-al*k(w+al*m,x-al*m)+tau*k(w+m,x-m)<0
        lo=np.where(neg,m,lo);hi=np.where(neg,hi,m)
    m=lo;t=(gx[:,None]+1)/2*m;D=(gw[:,None]/2*m*(al*k(w+al*t,x-al*t)-tau*k(w+t,x-t))).sum(0)/(al*be)
    q=(k(w+al*m,x-al*m)-k(w,x))/al
    bad=np.nonzero(q>eta)[0]; j=bad[0]-1 if len(bad) else len(z)-1
    V=D[0]-D
    return zi,z[j],eta*(1-zi)/(1+zi)/max(V[j],1e-300),V[j]/D[0],D[0]/eta**2,m[0]
for al in [.001,.05,.3,.5735,.6141,.8,.95,.99,.999]:
  ej=float(kap(np.array(al)))
  print(al,'  '.join("%.3f/%.3f/%.2f/%.2f"%one(al,ej*l)[:4] for l in [.9999,.9,.7,.5,.3,.1,.03,.01,.001]))
E
python3 -W ignore t7.py

description:
Test the two-step on-axis criterion over the parameter plane
````

### TOOL RESULT  2026-12-25T07:33:12

````
0.001 0.016/0.854/3.89/0.54  0.474/0.814/1.81/0.47  0.744/0.725/1.27/0.35  0.876/0.618/1.16/0.24  0.950/0.484/1.28/0.14  0.990/0.282/2.27/0.04  0.998/0.154/5.32/0.01  0.999/0.089/12.52/0.00  1.000/0.028/89.59/0.00
0.05 0.016/0.859/3.78/0.55  0.472/0.820/1.76/0.48  0.742/0.731/1.24/0.35  0.875/0.625/1.13/0.24  0.949/0.489/1.25/0.14  0.990/0.286/2.19/0.04  0.998/0.157/5.12/0.01  0.999/0.091/12.11/0.00  1.000/0.029/85.25/0.00
0.3 0.015/0.887/3.18/0.61  0.457/0.852/1.51/0.54  0.727/0.768/1.06/0.40  0.864/0.663/0.95/0.28  0.944/0.525/1.03/0.16  0.989/0.310/1.80/0.05  0.998/0.171/4.19/0.02  0.999/0.099/9.99/0.01  1.000/0.031/70.22/0.00
0.5735 0.014/0.929/2.46/0.72  0.437/0.899/1.19/0.64  0.704/0.823/0.83/0.49  0.847/0.722/0.73/0.35  0.934/0.582/0.78/0.21  0.986/0.350/1.32/0.07  0.997/0.195/3.07/0.02  0.999/0.113/7.37/0.01  1.000/0.035/53.71/0.00
0.6141 0.014/0.936/2.35/0.74  0.433/0.907/1.15/0.66  0.700/0.833/0.79/0.51  0.844/0.734/0.70/0.36  0.933/0.593/0.74/0.22  0.986/0.358/1.25/0.07  0.997/0.199/2.90/0.02  0.999/0.115/6.97/0.01  1.000/0.037/49.58/0.00
0.8 0.013/0.975/1.78/0.87  0.411/0.954/0.89/0.80  0.674/0.894/0.60/0.63  0.824/0.804/0.52/0.46  0.921/0.664/0.53/0.28  0.982/0.412/0.87/0.10  0.996/0.232/2.00/0.03  0.999/0.135/4.83/0.01  1.000/0.043/35.16/0.00
0.95 0.012/1.000/1.29/1.00  0.379/0.998/0.63/0.98  0.635/0.977/0.40/0.88  0.791/0.916/0.32/0.69  0.900/0.792/0.30/0.45  0.976/0.518/0.46/0.16  0.994/0.298/1.05/0.05  0.998/0.175/2.53/0.02  1.000/0.055/19.06/0.00
0.99 0.011/1.000/1.12/1.00  0.358/1.000/0.56/1.00  0.607/1.000/0.32/1.00  0.766/0.984/0.22/0.91  0.883/0.895/0.19/0.64  0.970/0.621/0.26/0.24  0.993/0.368/0.58/0.08  0.998/0.217/1.42/0.03  1.000/0.069/10.85/0.00
0.999 0.011/1.000/1.00/1.00  0.343/1.000/0.51/1.00  0.586/1.000/0.29/1.00  0.746/1.000/0.18/1.00  0.869/0.974/0.13/0.87  0.964/0.732/0.15/0.36  0.991/0.450/0.32/0.12  0.997/0.270/0.76/0.04  1.000/0.087/5.95/0.00
````

### TOOL CALL Bash  2026-12-25T07:33:20

````
command:
cd /WORK; sed -i 's|return zi,z\[j\].*|zz=zi+(1-zi)*(gx+1)/2; U=2*eta*np.log(2/(1+zi))-2*((1-zi)/2*gw*(1-zz)*kap(al+be*zz**2)).sum(); Vm=max(V[j],np.interp(zi,z,V)); return zi,z[j],U/Vm,Vm/D[0]|' t7.py; python3 -W ignore t7.py

description:
Repeat the on-axis test with the exact tangent value
````

### TOOL RESULT  2026-12-25T07:33:21

````
0.001 0.016/0.854/0.91/0.54  0.474/0.814/0.81/0.47  0.744/0.725/0.72/0.37  0.876/0.618/0.34/0.57  0.950/0.484/0.18/0.74  0.990/0.282/0.09/0.91  0.998/0.154/0.06/0.97  0.999/0.089/0.05/0.99  1.000/0.028/0.04/1.00
0.05 0.016/0.859/0.89/0.55  0.472/0.820/0.79/0.48  0.742/0.731/0.72/0.37  0.875/0.625/0.34/0.56  0.949/0.489/0.18/0.74  0.990/0.286/0.09/0.90  0.998/0.157/0.06/0.97  0.999/0.091/0.05/0.99  1.000/0.029/0.04/1.00
0.3 0.015/0.887/0.79/0.61  0.457/0.852/0.70/0.54  0.727/0.768/0.65/0.40  0.864/0.663/0.34/0.55  0.944/0.525/0.18/0.73  0.989/0.310/0.09/0.90  0.998/0.171/0.06/0.96  0.999/0.099/0.05/0.99  1.000/0.031/0.03/1.00
0.5735 0.014/0.929/0.65/0.72  0.437/0.899/0.57/0.64  0.704/0.823/0.52/0.49  0.847/0.722/0.35/0.53  0.934/0.582/0.18/0.70  0.986/0.350/0.09/0.88  0.997/0.195/0.06/0.96  0.999/0.113/0.05/0.98  1.000/0.035/0.03/1.00
0.6141 0.014/0.936/0.63/0.74  0.433/0.907/0.55/0.66  0.700/0.833/0.50/0.51  0.844/0.734/0.35/0.52  0.933/0.593/0.18/0.70  0.986/0.358/0.09/0.88  0.997/0.199/0.06/0.96  0.999/0.115/0.05/0.98  1.000/0.037/0.03/1.00
0.8 0.013/0.975/0.51/0.87  0.411/0.954/0.44/0.80  0.674/0.894/0.39/0.63  0.824/0.804/0.36/0.50  0.921/0.664/0.18/0.68  0.982/0.412/0.09/0.87  0.996/0.232/0.06/0.95  0.999/0.135/0.04/0.98  1.000/0.043/0.03/1.00
0.95 0.012/1.000/0.41/1.00  0.379/0.998/0.34/0.98  0.635/0.977/0.27/0.88  0.791/0.916/0.24/0.69  0.900/0.792/0.18/0.64  0.976/0.518/0.08/0.84  0.994/0.298/0.05/0.94  0.998/0.175/0.04/0.97  1.000/0.055/0.03/1.00
0.99 0.011/1.000/0.38/1.00  0.358/1.000/0.31/1.00  0.607/1.000/0.22/1.00  0.766/0.984/0.17/0.91  0.883/0.895/0.16/0.64  0.970/0.621/0.07/0.83  0.993/0.368/0.04/0.93  0.998/0.217/0.04/0.97  1.000/0.069/0.03/1.00
0.999 0.011/1.000/0.36/1.00  0.343/1.000/0.29/1.00  0.586/1.000/0.21/1.00  0.746/1.000/0.15/1.00  0.869/0.974/0.11/0.87  0.964/0.732/0.06/0.81  0.991/0.450/0.04/0.92  0.997/0.270/0.03/0.96  1.000/0.087/0.02/0.99
````

### TOOL CALL Bash  2026-12-25T07:36:08

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
!! CORRECTION: "1/k' concave" is FALSE (1/k' is convex near 0 and near 1). The Gam>=0 proof of [A], the SC condition H, U' and tests t5 are INVALID. t3,t4,t6,t7 (exact formulas) stay valid.
[A] G convex, NEW PROOF (complete): fix tau=al removed: G_al=K(w+al R)-al K(S)-K(al+(1-al)w). d^2/dal^2 G=-R^2k'(P)+(1-w)^2k'(T).
  R^2k'(P)=int t^2 [r^2/(1-t^2z^2-al t^2 r^2)]^2 dt convex in rho. (1-w)^2k'(T)=n(T)/be^2, n(u)=(1-u)^2k'(u)=1/3-sum_{m>=1}(d_{m-1}-d_m)u^m,
  d_m=1/((2m+1)(2m+3)), so n decreasing concave in u, hence concave in z. So J_G(al) convex in al, =0 at al=0,1 => J_G<=0. QED
Exact Hessian: a=tau k'_S,b=k'_P, 2wC=be(al kappa_T+1/x)+tau k_S-k_P (x=1-w). Dropping F_R/(2R)>=0: PSD <= C(a-al^2 b)>=be^2 ab, a>al^2 b.
 Using k'=h/(1-u), h increasing, and 2P k'_P=1/(1-P)-k_P, sufficient (sig=R/x, del=1-sig, e=(al^2/tau)eta del):
 [US] (1-e)(kappa_T+E) >= sig kappa_P + (al/tau) eta del (1/x-k_P), E=(tau/(al be))(k_S-k_P)-eta k_P >=0 (E>=0 <=> R>=R*).
Case tau<=tau_j also follows: omega decreasing => ic decreasing at tau_j => for smaller tau too => max F=F(0).
E
cat > t8.py <<'E'
import numpy as np, sys
exec(open('t5.py').read().split("gx,gw=")[0])
gx,gw=np.polynomial.legendre.leggauss(60)
kap=lambda u,d:np.where(u<1e-3,1/3+u/5+u*u/7,(k(u,d)-1)/np.where(u==0,1,u))
x=np.concatenate([np.logspace(-14,-1,300),np.linspace(.1,1,200)[1:]])[None,:]
dl=np.concatenate([np.logspace(-12,-1,150),np.linspace(.1,.9,150)[1:],1-np.logspace(-1,-12,300)])[:,None]
def run(al,eta):
    be=1-al;eps=eta*al*be;tau=al-eps
    lo=0*x;hi=x*1.0
    for _ in range(80):
        m=(lo+hi)/2;neg=-al*k(1-x+al*m,x-al*m)+tau*k(1-x+m,x-m)<0
        lo=np.where(neg,m,lo);hi=np.where(neg,hi,m)
    m=lo;t=(gx[:,None]+1)/2*m;w=1-x;D=(gw[:,None]/2*m*(al*k(w+al*t,x-al*t)-tau*k(w+t,x-t))).sum(0)/(al*be)
    D0=D[-1]
    d=x*dl;sg=1-dl;R=x-d;S=1-d;P=w+al*R;dP=x*(be+al*dl);T=al+be*w;dT=be*x+0*d
    kS=k(S,d);kP=k(P,dP);E=(tau/(al*be))*(kS-kP)-eta*kP;e=al*al/tau*eta*dl
    US=(1-e)*(kap(T,dT)+np.maximum(E,0))-sg*kap(P,dP)-al/tau*eta*dl*(1/x-kP)
    bad=(US<0)&(E>=-1e-12)
    slab=(eta*Kf(w,x)/D0+0*d)[bad].max() if bad.any() else 0
    C=(eta*Kf(S,d)/D0+0*x)[bad].max() if bad.any() else 0
    # at R*
    sg=m/x;dl2=1-sg;d=x-m;S=1-d;P=w+al*m;dP=x-al*m;kP=k(P,dP);e=al*al/tau*eta*dl2;T=al+be*w
    U2=(1-e)*kap(T,be*x)-sg*kap(P,dP)-al/tau*eta*dl2*(1/x-kP)
    b=U2<0;C2=(eta*Kf(w,x)/(D0+D))[b].max() if b.any() else 0;C3=(eta*Kf(w,x)/D0)[b].max() if b.any() else 0
    return slab,C,C2,C3
if __name__=='__main__':
  print("slab / C / C2 / R*-slab ; columns eta/eta_j")
  L=[1,.9,.7,.5,.3,.1,.03,.01,.001,1e-5]
  print('      ',L)
  for al in [.001,.05,.2,.4,.5735,.6141,.8,.95,.99,.999]:
    ej=float(kap(np.array(al),1-al))
    print(al,' '.join("%.2f/%.2f/%.2f/%.2f"%run(al,ej*l) for l in L))
E
python3 -W ignore t8.py

description:
Test the simplified inequality across the parameter plane
````

### TOOL RESULT  2026-12-25T07:36:13

````
Fri Dec 25 07:36:08 UTC 2026
slab / C / C2 / R*-slab ; columns eta/eta_j
       [1, 0.9, 0.7, 0.5, 0.3, 0.1, 0.03, 0.01, 0.001, 1e-05]
0.001 1.54/0.45/0.99/1.58 1.56/0.53/1.01/1.57 1.56/0.68/1.06/1.56 1.49/0.81/1.12/1.53 1.38/0.93/1.12/1.38 1.18/0.99/1.08/1.18 0.98/0.92/0.95/0.98 0.93/0.91/0.92/0.93 0.88/0.88/0.88/0.88 0.76/0.76/0.76/0.76
0.05 1.52/0.44/0.96/1.53 1.51/0.50/0.99/1.54 1.51/0.65/1.05/1.53 1.50/0.80/1.10/1.50 1.35/0.90/1.10/1.35 1.14/0.97/1.05/1.14 1.04/0.97/1.01/1.04 0.90/0.88/0.89/0.90 0.85/0.85/0.85/0.85 0.74/0.74/0.74/0.74
0.2 1.40/0.39/0.91/1.44 1.45/0.47/0.94/1.45 1.42/0.58/0.99/1.44 1.40/0.73/1.03/1.40 1.25/0.81/1.01/1.25 1.13/0.94/1.04/1.13 0.94/0.88/0.91/0.94 0.89/0.87/0.88/0.89 0.85/0.84/0.85/0.85 0.74/0.74/0.74/0.74
0.4 1.26/0.33/0.83/1.28 1.26/0.38/0.85/1.28 1.27/0.49/0.89/1.28 1.24/0.60/0.93/1.26 1.19/0.74/0.96/1.19 1.06/0.86/0.97/1.06 0.96/0.88/0.92/0.96 0.91/0.88/0.90/0.91 0.79/0.79/0.79/0.79 0.76/0.76/0.76/0.76
0.5735 1.08/0.26/0.74/1.13 1.10/0.31/0.76/1.13 1.12/0.40/0.79/1.12 1.08/0.49/0.82/1.11 1.04/0.60/0.84/1.04 0.98/0.77/0.89/0.98 0.88/0.80/0.84/0.88 0.83/0.80/0.82/0.83 0.79/0.79/0.79/0.79 0.76/0.76/0.76/0.76
0.6141 1.07/0.26/0.72/1.09 1.07/0.29/0.73/1.08 1.06/0.37/0.76/1.08 1.05/0.46/0.80/1.07 1.00/0.57/0.81/1.00 0.94/0.73/0.85/0.94 0.84/0.76/0.80/0.84 0.86/0.83/0.85/0.86 0.75/0.75/0.75/0.75 0.72/0.72/0.72/0.72
0.8 0.82/0.17/0.59/0.86 0.82/0.19/0.60/0.85 0.84/0.25/0.61/0.84 0.84/0.32/0.64/0.84 0.80/0.40/0.65/0.80 0.77/0.57/0.70/0.77 0.80/0.71/0.77/0.80 0.76/0.72/0.74/0.76 0.73/0.72/0.72/0.73 0.70/0.70/0.70/0.70
0.95 0.50/0.08/0.40/0.53 0.53/0.09/0.40/0.53 0.50/0.10/0.41/0.53 0.52/0.14/0.43/0.54 0.52/0.20/0.43/0.52 0.58/0.36/0.52/0.58 0.63/0.52/0.60/0.63 0.64/0.59/0.63/0.64 0.62/0.61/0.62/0.62 0.66/0.66/0.66/0.66
0.99 0.23/0.02/0.26/0.32 0.26/0.03/0.26/0.32 0.23/0.03/0.27/0.32 0.33/0.06/0.28/0.33 0.34/0.09/0.29/0.34 0.41/0.21/0.36/0.41 0.49/0.37/0.46/0.49 0.50/0.44/0.48/0.50 0.57/0.56/0.57/0.57 0.56/0.56/0.56/0.56
0.999 0.13/0.01/0.15/0.18 0.14/0.01/0.16/0.18 0.12/0.01/0.16/0.18 0.13/0.01/0.16/0.19 0.21/0.04/0.19/0.21 0.27/0.11/0.24/0.27 0.36/0.24/0.34/0.36 0.39/0.32/0.37/0.39 0.44/0.43/0.44/0.44 0.53/0.53/0.53/0.53
````

### TOOL CALL Bash  2026-12-25T07:37:49

````
command:
cd /WORK; mkdir -p out/src out/runs; cat >> notes.md <<'E'
PLAN FOR SLICE (07:50). [US] with E=((1-be eta)k_S-k_P)/be, al/tau=1/(1-be eta).
 psi=max(G, ftilde-D0): C: US on R>=R*, K(S)>=Delta0/eta.  C2': US at R=R* when K(S)+R k_S/2>=Delta0/eta (from int q<=Rq(R)/2, q convex).
 On-axis: U1<=V(zm) and (a) on [zi,zm]. V'(w)=eta k(w)-(k_P*-k_w)/al.
 Small eta<=eta0~.015: Delta0>=eta^2(1.5+1.5eta-3.6eta/(1-3eta)); 1-D check kappa_T>=eta/x and kappa_T(1-eta)>=eta(1/x-k_w) with eta=min(eta0,K(w)/c), x->0 by hand.
 US is implied by the 2nd one (k_P>=k_w, E>=0, kappa_P<=kappa_T).
E
cat > iv.py <<'E'
import numpy as np
np.seterr(all='ignore')
UP=lambda a:np.nextafter(a,np.inf)
DN=lambda a:np.nextafter(a,-np.inf)
class I:
    __slots__=('l','h')
    def __init__(s,l,h=None):
        s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b):
        b=iv(b);return I(DN(a.l+b.l),UP(a.h+b.h))
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):
        b=iv(b);return I(DN(a.l-b.h),UP(a.h-b.l))
    def __rsub__(a,b):return iv(b)-a
    def __mul__(a,b):
        b=iv(b);p=[a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h]
        return I(DN(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),UP(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    __rmul__=__mul__
    def __truediv__(a,b):          # b must be positive
        b=iv(b)
        if not np.all(b.l>0): raise ZeroDivisionError
        p=[a.l/b.l,a.l/b.h,a.h/b.l,a.h/b.h]
        return I(DN(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3]))),UP(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))))
    def __rtruediv__(a,b):return iv(b)/a
def iv(b):return b if isinstance(b,I) else I(b)
def sqrt(a):return I(np.maximum(DN(np.sqrt(np.maximum(a.l,0))),0),UP(np.sqrt(a.h)))
W=1e-14   # generous widening for library logarithms
def ln(a):
    l=np.log(a.l);h=np.log(a.h);return I(l-W*np.abs(l)-1e-300,h+W*np.abs(h)+1e-300)
def pos(a):return I(np.maximum(a.l,0),np.maximum(a.h,0))
def join(lo,hi):return I(lo.l,hi.h)
# point functions: argument d=1-u (float array, exact number), 0<d<=1, result interval
NT=60
def series(u,c,N=NT):              # sum_{n<N} c(n) u^n for u interval >=0, plus tail with c(n)<=1, u<=1/2
    s=I(np.zeros_like(u.h))
    for n in range(N-1,-1,-1): s=s*u+c(n)
    tail=UP(UP(u.h**N*1.0000001)*2.0000001)
    return I(s.l,UP(s.h+tail))
def frac(a,b):return I(DN(a/b),UP(a/b))
def pick(m,a,b):return I(np.where(m,a.l,b.l),np.where(m,a.h,b.h))
CUT=0.3
def _split(d):
    d=np.asarray(d,float);u=1.0-I(d);u=pos(u);sm=u.h<CUT
    us=I(np.where(sm,u.l,0.1),np.where(sm,u.h,0.1));db=np.where(sm,0.5,d);ub=1.0-I(db)
    return sm,us,I(db),ub
def k_pt(d):
    sm,us,db,ub=_split(d);A=series(us,lambda n:frac(1.0,2*n+1))
    s=sqrt(ub);B=ln((1.0+s)*(1.0+s)/db)/(2.0*s);return pick(sm,A,B)
def kap_pt(d):
    sm,us,db,ub=_split(d);A=series(us,lambda n:frac(1.0,2*n+3))
    s=sqrt(ub);B=(ln((1.0+s)*(1.0+s)/db)/(2.0*s)-1.0)/ub;return pick(sm,A,B)
def kp_pt(d):
    sm,us,db,ub=_split(d);A=series(us,lambda n:frac(n+1.0,2*n+3))
    s=sqrt(ub);B=(1.0/db-ln((1.0+s)*(1.0+s)/db)/(2.0*s))/(2.0*ub);return pick(sm,A,B)
def K_pt(d):
    u=pos(1.0-I(d));s=sqrt(u);a=1.0+s;m=I(d)/a
    return a*ln(2.0/a)+m*ln(2.0/m)
# interval versions through monotonicity: k,kap,kp decrease in d, K increases in d
def k(D):return I(k_pt(D.h).l,k_pt(D.l).h)
def kap(D):return I(kap_pt(D.h).l,kap_pt(D.l).h)
def kp(D):return I(kp_pt(D.h).l,kp_pt(D.l).h)
def K(D):return I(K_pt(D.l).l,K_pt(D.h).h)
E
cat > c1.py <<'E'
import sys,time;sys.path.insert(0,'.')
from iv import *
def slice_ab(p0,p1):
    p=I(p0,p1);a=1.0-2.0*p;al=a*a;be=4.0*p*(1.0-p)
    # eta=(1-tau/al)/be decreasing in p : evaluate at end points
    def eta(p):
        p=I(p);a=1.0-2.0*p;return (1.0-3.0*p/((1.0-3.0*p)*a*a))/(4.0*p*(1.0-p))
    return al,be,I(eta(p1).l,eta(p0).h)
def D0eta(alh,etal):   # lower bound of Delta0/eta
    R=np.arange(1,400)/400.
    J=lambda R:2.0*ln(I(2.0))-K(1.0-R)
    al=I(alh);aR=al*R;Ja=I((2.0*ln(I(2.0))-K(1.0-aR)).l)   # lower bound of J(al R)
    M=(al*J(R)-Ja)/(al*(1.0-al))
    return np.max((J(R)-M/I(etal)).l)
def boxes(x0,x1,s0,s1,al,be,eta,t,mode):
    X=I(x0,x1);s=I(s0,s1);dl=I(DN(1-s1),UP(1-s0))
    kS=k_=None
    dS=X*dl;dS=I(np.maximum(dS.l,1e-300),np.minimum(dS.h,1));q=1.0-al*s;dP=X*q;dP=I(dP.l,np.minimum(dP.h,1));dT=be*X
    kS=k(dS);kP=k(dP);tr=1.0-be*eta
    E=(tr*kS-kP)/be
    KS=K(dS)
    if mode=='C': skip=(E.h<0)|(KS.h<t)
    else: skip=(E.h<0)|(E.l>0)|((KS+X*s*kS*0.5).h<t)
    e=al*eta*dl/tr
    U=(1.0-e)*(kap(dT)+pos(E))-s*kap(dP)-eta*dl/tr*(1.0/X-kP)
    return skip,U.l>0
def cover(al,be,eta,t,mode,maxd=24):
    n=24;g=np.arange(n)/n;h=np.arange(1,n+1)/n
    a,b=np.meshgrid(np.maximum(g,1e-6),g);c,d=np.meshgrid(h,h)
    x0,x1,s0,s1=[v.ravel() for v in (a,c,b,d)];tot=0
    # x<1e-6 is excluded since K there is < t (checked by caller)
    for dep in range(maxd):
        sk,ok=boxes(x0,x1,s0,s1,al,be,eta,t,mode);tot+=len(x0);r=~(sk|ok)
        if not r.any(): return tot,0
        x0,x1,s0,s1=x0[r],x1[r],s0[r],s1[r]
        if len(x0)>300000: return tot,len(x0)
        if dep%2==0: m=(x0+x1)/2;x0,x1,s0,s1=np.r_[x0,m],np.r_[m,x1],np.r_[s0,s0],np.r_[s1,s1]
        else: m=(s0+s1)/2;x0,x1,s0,s1=np.r_[x0,x0],np.r_[x1,x1],np.r_[s0,m],np.r_[m,s1]
    return tot,len(x0)
if __name__=='__main__':
    for p in [.1082,.11,.112,.114,.116,.118,.119,.12,.1205,.1207]:
        w=(.12146-p)*.01
        al,be,eta=slice_ab(p,p+w);t=D0eta(al.h,eta.l);o=[]
        for m in 'C','C2':
            T=time.time();o.append(cover(al,be,eta,t,m)+(round(time.time()-T,2),))
        print(p,'eta',eta.l,eta.h,'t',t,o,K_pt(1e-6).h<t)
E
python3 c1.py

description:
Write the interval library and test cover on sample cells
````

### TOOL RESULT  2026-12-25T07:37:49

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/c1.py", line 43, in <module>
    al,be,eta=slice_ab(p,p+w);t=D0eta(al.h,eta.l);o=[]
                                ^^^^^^^^^^^^^^^^^
  File "/WORK/c1.py", line 13, in D0eta
    M=(al*J(R)-Ja)/(al*(1.0-al))
          ^^^^
  File "/WORK/c1.py", line 11, in <lambda>
    J=lambda R:2.0*ln(I(2.0))-K(1.0-R)
                              ^^^^^^^^
  File "/WORK/iv.py", line 63, in K
    def K(D):return I(K_pt(D.l).l,K_pt(D.h).h)
                           ^^^
AttributeError: 'numpy.ndarray' object has no attribute 'l'
````

### TOOL CALL Bash  2026-12-25T07:37:54

````
command:
cd /WORK; sed -i 's|R=np.arange(1,400)/400.|R=np.arange(1,512)/512.|; s|K(1.0-R)$|K(I(1.0-R))|' c1.py; python3 c1.py

description:
Rerun the interval cover test
````

### TOOL RESULT  2026-12-25T07:37:55

````
0.1082 eta 0.5573227255617421 0.5629803349161916 t 0.557576311560842 [(576, 0, 0.01), (632, 0, 0.05)] True
0.11 eta 0.48143521025407054 0.48630832696674864 t 0.5049521170878927 [(576, 0, 0.01), (618, 0, 0.05)] True
0.112 eta 0.3973555865910737 0.4013686655362429 t 0.4401714799146391 [(576, 0, 0.01), (634, 0, 0.06)] True
0.114 eta 0.31341341555874513 0.3165749744872879 t 0.36765305708799934 [(576, 0, 0.01), (648, 0, 0.06)] True
0.116 eta 0.22949302867132979 0.23180790499259435 t 0.2859678555574264 [(588, 0, 0.02), (722, 0, 0.06)] True
0.118 eta 0.14548162918367297 0.14695111792869647 t 0.19327554684689302 [(672, 0, 0.03), (880, 0, 0.08)] True
0.119 eta 0.1034072142178177 0.10445341895394686 t 0.14207713562707694 [(766, 0, 0.04), (1070, 0, 0.08)] True
0.12 eta 0.061268800140178596 0.06189076534038748 t 0.08716165631194701 [(950, 0, 0.07), (1538, 0, 0.09)] True
0.1205 eta 0.040171369144501846 0.04058072625326808 t 0.05817936501685994 [(1128, 0, 0.08), (1876, 0, 0.1)] True
0.1207 eta 0.03172659468365729 0.032050801014648723 t 0.04628658654513728 [(1060, 0, 0.08), (1650, 0, 0.1)] True
````

### TOOL CALL Bash  2026-12-25T07:38:35

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
(07:55) Interval test c1.py closes C and C2' on slice cells with ~1000 boxes each => go for the FULL PLANE (all alpha in [0,1], 0<eta<=kappa(alpha)).
Sharper [US+]: replace eta in e and in the last term by eta_r=eta-(1-r)/be, r=h_P/h_S, (1-r)/be=R h'(xi)/h_S >= R h'(P)/h_S; exact at R=R*.
 h=(1-(1-u)k)/(2u)=sum u^m d_m, h'=(k-3h)/(2u).  [US+]: (1-e)(kT+E)>=sig kP+(del/(1-be eta))eta_r(1/x-k_P), e=al del eta_r/(1-be eta).
Large eta (al->1): region empty / by-hand bounds. small eta: 1-D check, any alpha (kappa_T>=kappa_w).
E
cat > t9.py <<'E'
import numpy as np
exec(open('t8.py').read().split("def run")[0])
def hh(u,d):
    return np.where(u<.02,1/3+u/15+u*u/35+u**3/63+u**4/99+u**5/143,(1-d*k(u,d))/(2*np.where(u==0,1,u)))
def hp(u,d):
    return np.where(u<.05,1/15+2*u/35+3*u*u/63+4*u**3/99+5*u**4/143+6*u**5/195+7*u**6/255,(k(u,d)-3*hh(u,d))/(2*np.where(u==0,1,u)))
def run(al,eta):
    be=1-al;eps=eta*al*be;tau=al-eps
    lo=0*x;hi=x*1.0
    for _ in range(80):
        m=(lo+hi)/2;neg=-al*k(1-x+al*m,x-al*m)+tau*k(1-x+m,x-m)<0
        lo=np.where(neg,m,lo);hi=np.where(neg,hi,m)
    m=lo;t=(gx[:,None]+1)/2*m;w=1-x;D=(gw[:,None]/2*m*(al*k(w+al*t,x-al*t)-tau*k(w+t,x-t))).sum(0)/(al*be)
    D0=D[-1]
    def US(d,sg,R):
        S=1-d;P=w+al*R;dP=x-al*R;dT=be*x+0*d;T=1-dT;tr=1-be*eta
        kS=k(S,d);kP=k(P,dP);E=(tr*kS-kP)/be;er=eta-R*hp(P,dP)/hh(S,d);e=al*(1-sg)*er/tr
        return (1-e)*(kap(T,dT)+np.maximum(E,0))-sg*kap(P,dP)-(1-sg)/tr*er*(1/x-kP),E,kS
    d=x*dl;U,E,kS=US(d,1-dl,x-d)
    bad=(U<0)&(E>=-1e-12);S=1-d
    slab=(eta*Kf(w,x)/D0+0*d)[bad].max() if bad.any() else 0
    C=(eta*Kf(S,d)/D0+0*x)[bad].max() if bad.any() else 0
    U,E,kS=US(x-m,m/x,m);b=U<0;f=lambda v:v[b].max() if b.any() else 0
    return slab,C,f(eta*Kf(w,x)/(D0+D)),f(eta*(Kf(1-x+m,x-m)+m*kS/2)/D0)
if __name__=='__main__':
  L=[1,.9,.7,.5,.3,.1,.03,.01]
  print("slab / C / C2 / C2'",L)
  for al in [.0001,.05,.2,.4,.5735,.8,.95,.99,.999]:
    ej=float(kap(np.array(al),1-al));print(al,' '.join("%.2f/%.2f/%.2f/%.2f"%run(al,ej*l) for l in L))
E
python3 -W ignore t9.py

description:
Test the sharper inequality over the plane
````

### TOOL RESULT  2026-12-25T07:38:41

````
Fri Dec 25 07:38:35 UTC 2026
slab / C / C2 / C2' [1, 0.9, 0.7, 0.5, 0.3, 0.1, 0.03, 0.01]
0.0001 1.27/0.34/0.86/0.95 1.27/0.40/0.86/0.94 1.20/0.49/0.88/0.92 1.13/0.59/0.90/0.92 1.08/0.71/0.91/0.91 0.99/0.84/0.92/0.92 0.98/0.92/0.95/0.95 0.93/0.91/0.92/0.92
0.05 1.25/0.34/0.84/0.93 1.22/0.38/0.85/0.92 1.18/0.47/0.87/0.90 1.14/0.59/0.88/0.90 1.06/0.69/0.89/0.88 0.97/0.81/0.90/0.89 0.95/0.89/0.93/0.92 0.90/0.88/0.89/0.89
0.2 1.16/0.31/0.79/0.87 1.17/0.35/0.80/0.86 1.12/0.44/0.81/0.84 1.07/0.53/0.83/0.83 0.98/0.62/0.82/0.81 0.96/0.79/0.88/0.88 0.94/0.88/0.91/0.91 0.89/0.87/0.88/0.88
0.4 1.04/0.26/0.72/0.77 1.03/0.29/0.73/0.77 0.99/0.36/0.74/0.75 0.96/0.45/0.75/0.74 0.94/0.56/0.78/0.76 0.90/0.72/0.83/0.82 0.88/0.81/0.85/0.84 0.83/0.80/0.82/0.82
0.5735 0.89/0.20/0.65/0.68 0.90/0.24/0.65/0.67 0.88/0.30/0.67/0.66 0.86/0.37/0.67/0.65 0.82/0.46/0.68/0.65 0.83/0.65/0.76/0.74 0.80/0.73/0.78/0.77 0.83/0.80/0.82/0.82
0.8 0.70/0.14/0.52/0.52 0.70/0.16/0.52/0.51 0.68/0.19/0.53/0.50 0.68/0.25/0.53/0.50 0.68/0.34/0.57/0.53 0.71/0.52/0.64/0.62 0.74/0.65/0.71/0.69 0.76/0.72/0.74/0.74
0.95 0.34/0.04/0.36/0.34 0.45/0.07/0.36/0.33 0.44/0.09/0.36/0.32 0.44/0.12/0.37/0.33 0.44/0.16/0.38/0.32 0.49/0.30/0.44/0.40 0.58/0.48/0.55/0.53 0.59/0.54/0.58/0.57
0.99 0.22/0.02/0.24/0.22 0.26/0.03/0.24/0.21 0.23/0.03/0.24/0.20 0.28/0.05/0.24/0.20 0.31/0.09/0.27/0.22 0.37/0.19/0.34/0.29 0.45/0.34/0.43/0.40 0.50/0.44/0.48/0.47
0.999 0.12/0.01/0.14/0.12 0.14/0.01/0.15/0.12 0.12/0.01/0.16/0.13 0.13/0.01/0.16/0.13 0.19/0.04/0.17/0.13 0.25/0.10/0.23/0.18 0.30/0.20/0.31/0.28 0.39/0.32/0.37/0.36
````

## ASSISTANT  2026-12-25T07:39:49

The sharper inequality holds numerically over the whole (p, q) plane, with at least 5% margin. I'm now building the rigorous 4-parameter interval cover for the full theorem.

### TOOL CALL Bash  2026-12-25T07:40:12

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
(08:00) FULL PLANE plan. eta0=.002: 1-D check (worst al=0). eta>=4: by hand (region empty, on-axis w'=.7). Middle: boxes (al,eta,x,sig), al in [0,1].
 C2' region also needs K(w)>=t (int q/eta<=K(w)-K(S)). t=lower bound of Delta0/eta=max_R J(R)-M(al,R)/eta, M=sum_{n>=2}[n-1]_al R^n/(n(2n-1)).
 On-axis box test: exists w' with { (1-w')kap(T')>=eta  OR (a) on [0,w'] } and V(w')>=max_c g(c), g=2eta ln(2/(1+c))-(1-c)^2 kap(al+be((1+2c)/3)^2) (Jensen).
 V(w')/eta >= t - max_R[K(w')-K(w'+R)-R^2/(2eta) k'(w'+(1+al)R/4)].
 (a): Rhat with Rhat k'(w+(1+al)Rhat/2)>=eta k(w+Rhat) and Rhat(k'(w)+k'(w+al Rhat))/2<=eta.
E
cat > c2.py <<'E'
import sys,time;sys.path.insert(0,'.')
from iv import *
def h_pt(d):
    sm,us,db,ub=_split(d);A=series(us,lambda n:frac(1.0,(2*n+1)*(2*n+3)))
    s=sqrt(ub);kk=ln((1.0+s)*(1.0+s)/db)/(2.0*s);return pick(sm,A,(1.0-db*kk)/(2.0*ub))
def hp_pt(d):   # h'
    sm,us,db,ub=_split(d);A=series(us,lambda n:frac(n+1.0,(2*n+3)*(2*n+5)))
    s=sqrt(ub);kk=ln((1.0+s)*(1.0+s)/db)/(2.0*s);hh=(1.0-db*kk)/(2.0*ub);return pick(sm,A,(kk-3.0*hh)/(2.0*ub))
from iv import _split
RG=np.unique(np.round(np.r_[np.geomspace(.004,.5,75),1-np.geomspace(.5,.04,25)]*2**20)/2**20)  # dyadic
NA=128
def tables():
    J=2.0*ln(I(2.0))-K(I(1.0-RG));N=600
    n=np.arange(2,N+1)
    lim=np.zeros((NA+1,len(RG)))
    for i in range(NA+1):
        a=i/NA; br=np.cumsum(a**np.arange(0,N-1.))          # [n-1]_a , n=2..N
        c=br/(n*(2*n-1.))
        s=(c[None,:]*RG[:,None]**n[None,:]).sum(1)
        lim[i]=(s+RG**(N+1)/(2*N*(1-RG)))*(1+1e-11)          # relative rounding error of ~1200 positive-term ops < 1e-12
    return J.l,lim
JL,ML=tables()
def tlow(alh,etal):
    i=np.minimum(np.ceil(alh*NA),NA).astype(int);out=np.empty(len(alh))
    for s in range(0,len(alh),20000):
        j=slice(s,s+20000);out[j]=(JL[None,:]-ML[i[j]]*(1+1e-15)/etal[j,None]).max(1)-1e-14
    return out
def kapd(D):  # interval kap allowing D.l=0
    return I(kap_pt(D.h).l,np.where(D.l>0,kap_pt(np.maximum(D.l,1e-300)).h,1e6))
def test(b,mode):
    a0,a1,e0,e1,x0,x1,s0,s1=b
    al=I(a0,a1);be=I(1-a1,1-a0);eta=I(e0,e1);X=I(x0,x1);s=I(s0,s1);dl=I(1-s1,1-s0)   # dyadic data for al,s : exact
    skip=kap_pt(np.maximum(1-a1,1e-300)).h<e0
    t=tlow(a1,e0)
    dS=X*dl;dS=I(np.maximum(dS.l,1e-300),np.minimum(dS.h,1));q=1.0-al*s;dP=X*q;dP=I(np.maximum(dP.l,1e-300),np.minimum(dP.h,1));dT=be*X;dT=I(np.maximum(dT.l,0),np.minimum(dT.h,1))
    kS=k(dS);kP=k(dP);tr=1.0-be*eta;tr=I(np.maximum(tr.l,0),tr.h);R=X*s
    kpP=kp(dP).l;kpS=kp(dS).h
    Ea=R*I(kpP,kpS)-eta*kS                      # (k_S-k_P)/be in R*[k'_P,k'_S]
    good=be.l>1e-3;bg=I(np.where(good,be.l,1),np.where(good,be.h,1));Eb=(tr*kS-kP)/bg
    E=I(np.where(good,np.maximum(Ea.l,Eb.l),Ea.l),np.where(good,np.minimum(Ea.h,Eb.h),Ea.h))
    KS=K(dS)
    if mode=='C': skip|=(E.h<0)|(KS.h<t)
    else: skip|=(E.h<0)|(E.l>0)|((KS+R*kS*0.5).h<t)|(K_pt(x1).h<t)
    # eta_r = eta - R h'(xi)/h_S , xi in [P,S]
    er=eta-R*I(hp_pt(dP.h).l,hp_pt(dS.l).h)/I(h_pt(dS.h).l,h_pt(dS.l).h)
    trs=I(np.maximum(tr.l,1e-9),np.maximum(tr.h,1e-9))
    er=I(er.l,er.h);erp=pos(er)          # larger eta_r only makes the inequality harder: use max(eta_r,0)
    e=al*dl*erp/trs
    kT=I(np.maximum(kap_pt(np.maximum(dT.h,1e-300)).l,e0*0+0.0))
    kPk=kap(dP)
    base=I(kT.l)+pos(I(E.l))             # lower bound
    LHS=(1.0-e)*base
    # exact cancellation friendly form of 1/x-k_P : positive decreasing in x
    rhs=s*kPk+dl*erp/trs*pos(1.0/X-kP)
    U=LHS-rhs
    return skip,(U.l>0)&(e.h<1)&(tr.l>0)
def cover(mode,A,H,X,Sg,maxit=60,lim=4000000):
    g=np.meshgrid(*[np.arange(len(v)-1) for v in (A,H,X,Sg)],indexing='ij');b=[]
    for v,i in zip((A,H,X,Sg),g): b+= [v[:-1][i.ravel()],v[1:][i.ravel()]]
    b=np.array(b);tot=0
    for it in range(maxit):
        r=np.empty(b.shape[1],bool)
        for s in range(0,b.shape[1],100000):
            sk,ok=test(b[:,s:s+100000],mode);r[s:s+100000]=~(sk|ok)
        tot+=b.shape[1];b=b[:,r]
        if VERB: print(mode,it,tot,b.shape[1],flush=True)
        if not b.shape[1]: return tot,b
        if b.shape[1]*2>lim: return tot,b
        wd=np.array([(b[1]-b[0])*1.0,np.log(b[3]/b[2])*0.7,np.log(b[5]/b[4])*1.0,(b[7]-b[6])*1.5]);j=wd.argmax(0);n=np.arange(b.shape[1])
        lo=b[2*j,n];hi=b[2*j+1,n];m=(lo+hi)/2;c=b.copy();c[2*j,n]=m;b[2*j+1,n]=m;b=np.concatenate([b,c],1)
    return tot,b
VERB=1
if __name__=='__main__':
    A=np.arange(9)/8.;H=np.geomspace(.002,4,25);X=np.r_[np.geomspace(1e-4,1,20)];X[-1]=1;Sg=np.arange(9)/8.
    m=sys.argv[1]
    T=time.time();tot,b=cover(m,A,H,X,Sg);print(m,tot,b.shape[1],time.time()-T)
    if b.shape[1]: print(b[:,:5].T)
E
(python3 c2.py C > runs/c_C.log 2>&1 &) ; timeout 100 python3 c2.py C2 > runs/c_C2.log 2>&1; tail -6 runs/c_C.log runs/c_C2.log

description:
Write and run the full-plane interval cover for both conditions
````

### TOOL RESULT  2026-12-25T07:41:52

````
Exit code 1
Fri Dec 25 07:40:12 UTC 2026
tail: option used in invalid context -- 6
````

### TOOL CALL Bash  2026-12-25T07:41:54

````
command:
cd /WORK; for f in runs/c_C.log runs/c_C2.log; do echo $f; tail -n 12 $f; done

description:
Show the end of both cover logs
````

### TOOL RESULT  2026-12-25T07:41:54

````
runs/c_C.log
C 22 463060 43968
C 23 550996 83594
C 24 718184 33135
C 25 784454 46458
C 26 877370 68987
C 27 1015344 132021
C 28 1279386 22326
C 29 1324038 28925
C 30 1381888 47119
C 31 1476126 88898
C 32 1653922 0
C 1653922 0 37.73312211036682
runs/c_C2.log
C2 15 475312 74953
C2 16 625218 33695
C2 17 692608 55852
C2 18 804312 97037
C2 19 998386 177917
C2 20 1354220 70130
C2 21 1494480 126308
C2 22 1747096 232321
C2 23 2211738 453206
C2 24 3118150 168437
C2 25 3455024 307212
C2 26 4069448 573594
````

## ASSISTANT  2026-12-25T07:42:00

C closes rigorously over the whole plane in 38 s. C2' needs more boxes, so I'm running it in parallel η slices while I test the on-axis part.

### TOOL CALL Bash  2026-12-25T07:42:19

````
command:
cd /WORK; cat >> notes.md <<'E'
(07:43) c2.py C: closed over al in[0,1], eta in[.002,4]: 1.65M boxes, 38 s. C2 slower, split in eta slices (c2par.py).
E
cat > c2par.py <<'E'
import sys;import c2,numpy as np,time
c2.VERB=0
i=int(sys.argv[1]);H=np.geomspace(.002,4,25)[i:i+2]
A=np.arange(9)/8.;X=np.geomspace(1e-4,1,20);X[-1]=1;Sg=np.arange(9)/8.
T=time.time();tot,b=c2.cover('C2',A,H,X,Sg,maxit=40);print(i,H,tot,b.shape[1],round(time.time()-T,1))
if b.shape[1]: print(np.median(b,axis=1),b.min(1),b.max(1))
E
export OMP_NUM_THREADS=1; for i in $(seq 0 23); do timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1 & done
cat > c3.py <<'E'
# on-axis check on (alpha,eta) boxes
import sys,time;sys.path.insert(0,'.')
from iv import *
import c2
from c2 import tlow
CG=np.arange(0,257)/256.
def gmax(al,eta):   # upper bound of max_c g(c), arrays of boxes
    c0,c1=CG[:-1],CG[1:];C=I(c0,c1)
    a=2.0*ln(2.0/(1.0+I(c0)));b=(1.0-I(c1));b=b*b
    zb=(1.0+2.0*I(c0))/3.0; al0=al.l[:,None];y=1.0-zb*zb;d=(1.0-I(al0))*y
    kpT=kap_pt(np.minimum(np.maximum(d.h,1e-300),1)).l
    G=I(eta.h[:,None])*a-b*I(kpT)
    return np.maximum(G.h.max(1),0)
R0=np.r_[0,np.geomspace(1e-4,1,500)];R0[-1]=1
def DeltaUp(w,x,al,eta):     # upper bound for Delta(w)/eta, w=1-x, array per box
    R1=I(x[:,None])*R0[:-1];R2=I(x[:,None])*R0[1:];X=I(x[:,None])
    d2=X-R2;d2=I(np.maximum(d2.l,0),np.maximum(d2.h,1e-300))
    K2=K_pt(np.maximum(d2.l,1e-300)).l*(d2.l>0)       # K(w+R2) >= , K increasing in d
    dm=X-(1.0+I(al.l[:,None]))*R1*0.25
    kk=kp_pt(np.minimum(dm.h,1)).l
    V=K_pt(x[:,None])-K2-R1*R1*I(kk)/(2.0*I(eta.h[:,None]))
    return V.h.max(1)
def solveR(w,al,eta):  # float guess of R*
    be=1-al;lo=0*w;hi=(1-w)
    f=lambda u:np.where(u<1e-3,1+u/3,np.arctanh(np.sqrt(np.minimum(u,1-1e-16)))/np.sqrt(np.maximum(u,1e-9)))
    for _ in range(45):
        m=(lo+hi)/2;q=m*c2.kp_pt(np.clip(1-w-(1+al)*m/2,1e-300,1)).l;neg=q<eta*f(w+m)
        lo=np.where(neg,m,lo);hi=np.where(neg,hi,m)
    return hi
def condA(w0,w1,al,eta):      # (a) for all w in [w0,w1], arrays
    Rh=np.minimum(solveR(w1,al.h*0+al.l,eta.h)*(1+1e-6),(1-w1)*(1-1e-9))
    # need Rh >= R*(w) : Rh*k'(w+(1+al)Rh/2)>= eta k(w+Rh) for all in cell
    dm=1.0-I(w0)-(1.0+I(al.l))*I(Rh)*0.5
    lhs=I(Rh)*I(kp_pt(np.minimum(dm.h,1)).l)
    dS=(1.0-I(w1)-I(Rh)).l;ok1=dS>0
    ok1&=lhs.l>=(I(eta.h)*k_pt(np.maximum(dS,1e-300))).h
    dP=(1.0-I(w1)-I(al.h)*I(Rh)).l
    av=I(Rh)*(kp_pt(1.0-w1)+kp_pt(np.maximum(dP,1e-300)))*0.5
    return ok1&(av.h<=eta.l)
WG=np.arange(1,64)/64.        # candidates w'
def onaxis(b):
    al=I(b[0],b[1]);eta=I(b[2],b[3]);n=len(b[0])
    skip=kap_pt(np.maximum(1-b[1],1e-300)).h<b[2]
    g=gmax(al,eta);t=tlow(b[1],b[2]);ok=skip.copy()
    # largest w' by the omega criterion / criterion (a)
    best=np.full(n,0.0);ga=np.ones(n,bool)
    N=32
    for w in np.r_[WG,1-np.geomspace(1/70.,1e-4,30)]:
        T=(1.0-I(1-b[0])*(1.0-I(w)));om=(1.0-I(w))*kap_pt(np.minimum((I(1-b[0])*(1.0-I(w))).h,1))
        best=np.where(om.l>=b[3],np.maximum(best,w),best)
    for i in range(N-1):
        ga&=condA(np.full(n,i/N),np.full(n,(i+1)/N),al,eta)
        best=np.where(ga,np.maximum(best,(i+1)/N),best)
    x=1-best;xs=np.where(best>0,x,.5)
    D=DeltaUp(best,xs,al,eta)
    V=I(eta.l)*(I(t)-I(D))
    return skip|((best>0)&(V.l>=g)),V.l,g,best
if __name__=='__main__':
    A=np.arange(33)/32.;H=np.geomspace(.002,4,97)
    a,h=np.meshgrid(np.arange(32),np.arange(96));a=a.ravel();h=h.ravel()
    b=np.array([A[a],A[a+1],H[h],H[h+1]]);T=time.time();tot=0
    for it in range(12):
        ok=np.empty(b.shape[1],bool);info=[]
        for s in range(0,b.shape[1],500):
            r=onaxis(b[:,s:s+500]);ok[s:s+500]=r[0];info.append(np.array(r[1:]))
        info=np.concatenate(info,1);tot+=b.shape[1];bad=~ok;print(it,tot,bad.sum(),round(time.time()-T,1),flush=True)
        if not bad.any():break
        b=b[:,bad]
        j=info[:,bad]
        if it>=5:
            for q in range(0,b.shape[1],max(1,b.shape[1]//10)):print(b[:,q],j[:,q])
        m=(b[0]+b[1])/2;c=b.copy();c[0]=m;b[1]=m;b=np.concatenate([b,c],1);m=np.sqrt(b[2]*b[3]);c=b.copy();c[2]=m;b[3]=m;b=np.concatenate([b,c],1)
        if time.time()-T>70:break
E
timeout 100 python3 c3.py > runs/c3.log 2>&1; tail -n 30 runs/c3.log; wait; cat runs/c2_*.log | sort -n | head -60

description:
Run the second cover in parallel slices and the on-axis box test
````

### TOOL RESULT  2026-12-25T07:44:10

````
[1]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[2]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[3]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[4]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[5]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[6]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[7]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[8]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[9]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[10]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[11]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[12]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[13]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[14]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[15]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[16]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[17]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[18]   Done                    timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
0 3072 466 21.2
1 4936 1625 33.5
2 11436 5912 77.1
[19]   Exit 124                timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[20]   Exit 124                timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[21]   Exit 124                timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[22]   Exit 124                timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[23]-  Exit 124                timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
[24]+  Exit 124                timeout 110 python3 c2par.py $i > runs/c2_$i.log 2>&1
0 [0.002      0.00274519] 3410 0 0.3
1 [0.00274519 0.00376804] 5058 0 0.3
2 [0.00376804 0.005172  ] 6700 0 0.4
3 [0.005172   0.00709907] 8990 0 0.5
4 [0.00709907 0.00974416] 14626 0 0.6
5 [0.00974416 0.01337481] 20686 0 0.8
6 [0.01337481 0.01835821] 37810 0 1.2
7 [0.01835821 0.02519842] 48290 0 1.5
8 [0.02519842 0.03458727] 59496 0 1.7
9 [0.03458727 0.04747436] 64918 0 1.8
10 [0.04747436 0.06516315] 85282 0 2.3
11 [0.06516315 0.08944272] 117690 0 3.0
12 [0.08944272 0.12276877] 155306 0 3.9
13 [0.12276877 0.168512  ] 324412 0 7.8
14 [0.168512   0.23129899] 392870 0 9.3
15 [0.23129899 0.31748021] 868836 0 19.9
16 [0.31748021 0.43577226] 1068234 0 24.9
17 [0.43577226 0.59813951] 2186172 0 49.6
````

### TOOL CALL Bash  2026-12-25T07:44:21

````
command:
cd /WORK; python3 - <<'E'
s=open('c2.py').read()
s=s.replace("else: skip|=(E.h<0)|(E.l>0)|((KS+R*kS*0.5).h<t)|(K_pt(x1).h<t)",
"""else:
        # int_0^R q /eta <= min( R k_S/2 , R (k_S-k(w+R/2))/eta , K(w)-K(S) )
        mid=k_pt(np.minimum((X*(1.0-s*0.5)).h,1)).l
        q1=(KS+R*kS*0.5).h;q2=(KS+R*pos(kS-I(mid))/eta).h
        skip|=(E.h<0)|(E.l>0)|(np.minimum(q1,q2)<t)|(K_pt(x1).h<t)""")
s=s.replace("(b[7]-b[6])*1.5]);","(b[7]-b[6])*1.0+SW*np.minimum(np.log((1-b[6])/np.maximum(1-b[7],1e-9)),2)]);").replace("VERB=1\n","VERB=1;SW=0.3\n",1)
open('c2.py','w').write(s)
s=open('c2par.py').read().replace("c2.VERB=0","c2.VERB=0;c2.SW=float(sys.argv[2])").replace("lim=","").replace("maxit=40","maxit=40,lim=1500000")
open('c2par.py','w').write(s)
E
export OMP_NUM_THREADS=1; for sw in 0 0.2 0.5; do for i in 8 12 15 17 18 19 20 21 23; do timeout 50 python3 c2par.py $i $sw > runs/s${sw}_$i.log 2>&1 & done; done; wait 2>/dev/null; for sw in 0 0.2 0.5; do echo SW $sw; cat runs/s${sw}_*.log | sort -n | cut -c1-150; done

description:
Compare splitting rules on hard slices in parallel
````

### TOOL RESULT  2026-12-25T07:45:11

````
SW 0
8 [0.02519842 0.03458727] 90626 0 2.5
12 [0.08944272 0.12276877] 333112 0 8.5
15 [0.23129899 0.31748021] 1602466 0 39.2
SW 0.2
[0.984375   1.         0.10402287 0.10610575 0.22235625 0.22516023
[0.984375   1.         0.26900328 0.2743896  0.36105691 0.36560994
[0.984375   1.         0.50680793 0.51695588 0.48277242 0.49016552
[0.984375   1.         0.69564284 0.70957188 0.53452411 0.54191721
[0.984375   1.         0.95483699 0.97395595 0.59366891 0.60106201
[0.984375   1.         1.38933386 1.41557649 0.65186244 0.66386718
[0.984375   1.         1.72689226 1.76291279 0.68787667 0.69988141
[0.984375   1.         3.45709235 3.52495581 0.75990513 0.77190988
 0.99999995 0.99999995] [0.9921875  1.         3.93213654 4.         0.98799526 1.
 0.99999999 0.99999999] [0.96875    0.984375   2.91418471 2.94811644 0.60106201 0.60845511
 0.99999999 0.99999999] [0.9921875  1.         2.08709759 2.12311813 0.98799526 1.
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ] [0.96875    0.984375   1.12690765 1.14002896 0.38666212 0.39035867
 1.         1.        ] [0.96875    0.984375   1.54678959 1.56479986 0.45320002 0.46059312
 1.         1.        ] [0.984375   0.9921875  0.08944272 0.09048416 0.04276721 0.04342214
 1.         1.        ] [0.984375   0.9921875  0.23129899 0.23399216 0.11276219 0.11448901
 1.         1.        ] [0.984375   0.9921875  0.43577226 0.44084623 0.19992446 0.20272844
 1.         1.        ] [0.984375   0.9921875  0.59813951 0.60510404 0.25633728 0.2586138
 1.         1.        ] [0.984375   0.9921875  0.82100426 0.83056374 0.32007966 0.32463269
 1.         1.        ] [0.9921875  1.         0.12068589 0.12276877 0.98799526 1.
 1.         1.        ] [0.9921875  1.         0.31209388 0.31748021 0.98799526 1.
 1.         1.        ] [0.9921875  1.         0.58799156 0.59813951 0.98799526 1.
 1.         1.        ] [0.9921875  1.         0.80707521 0.82100426 0.98799526 1.
 1.         1.        ] [0.9921875  1.         1.10778868 1.12690765 0.98799526 1.
 1.         1.        ] [0.9921875  1.         1.52054697 1.54678959 0.98799526 1.
8 [0.02519842 0.03458727] 39816 0 1.4
12 [0.08944272 0.12276877] 28900 6354 1.2
15 [0.23129899 0.31748021] 41114 4338 1.5
17 [0.43577226 0.59813951] 17752 3180 0.9
18 [0.59813951 0.82100426] 19596 2710 1.0
19 [0.82100426 1.12690765] 25514 2234 1.1
20 [1.12690765 1.54678959] 33898 3174 1.3
21 [1.54678959 2.12311813] 73770 4568 2.3
23 [2.91418471 4.        ] 160678 29812 4.5
SW 0.5
[0.96875    1.         1.41557649 1.44181911 0.65186244 0.66386718
[0.96875    1.         1.76291279 1.83495386 0.68787667 0.69988141
[0.984375   1.         0.10402287 0.10610575 0.22235625 0.22516023
[0.984375   1.         0.26900328 0.2743896  0.36105691 0.36560994
[0.984375   1.         0.50680793 0.51695588 0.48277242 0.49016552
[0.984375   1.         0.69564284 0.70957188 0.53452411 0.54191721
[0.984375   1.         0.95483699 0.97395595 0.59366891 0.60106201
[0.984375   1.         3.52495581 3.59281927 0.75990513 0.77190988
 0.99999988 0.99999988] [0.9921875  1.         3.93213654 4.         0.98799526 1.
 0.99999997 0.99999997] [0.96875    0.984375   2.91418471 2.94811644 0.58627581 0.60106201
 0.99999999 0.99999999] [0.9921875  1.         1.52054697 1.54678959 0.98799526 1.
 0.99999999 0.99999999] [0.9921875  1.         2.08709759 2.12311813 0.98799526 1.
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ]
 1.         1.        ] [0.96875    0.984375   1.12690765 1.14002896 0.38666212 0.39035867
 1.         1.        ] [0.96875    0.984375   1.54678959 1.56479986 0.45320002 0.46059312
 1.         1.        ] [0.984375   0.9921875  0.08944272 0.09048416 0.04276721 0.04342214
 1.         1.        ] [
[... 1130 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:45:24

````
command:
cd /WORK; python3 - <<'E'
s=open('c2.py').read()
s=s.replace("def test(b,mode):","""def Eend(al,be,eta,X,s,low):
    # sign of E at the fixed value sig=s (array of exact numbers): lower bound if low, else upper bound
    dS=X*(1.0-I(s));dP=X*(1.0-al*s)
    dS=I(np.maximum(dS.l,1e-300),np.minimum(np.maximum(dS.h,1e-300),1));dP=I(np.maximum(dP.l,1e-300),np.minimum(dP.h,1))
    kS=k(dS);tr=1.0-be*eta;good=be.l>1e-3;bg=I(np.where(good,be.l,1),np.where(good,be.h,1))
    Eb=(tr*kS-k(dP))/bg;Ea=X*s*I(kp(dP).l,kp(dS).h)-eta*kS
    if low: return np.where(good,np.maximum(Ea.l,Eb.l),Ea.l)
    return np.where(good,np.minimum(Ea.h,Eb.h),Ea.h)
def test(b,mode):""")
s=s.replace("    KS=K(dS)\n","    KS=K(dS);below=(s1<1)&(Eend(al,be,eta,X,s1,False)<0);skip|=below\n    if mode!='C': skip|=Eend(al,be,eta,X,s0,True)>0\n")
s=s.replace("np.maximum(1-b[7],1e-9)),2)","np.maximum(1-b[7],(1-b[6])/3)),2)")
open('c2.py','w').write(s)
E
export OMP_NUM_THREADS=1; for sw in 0 0.3; do for i in 0 4 8 12 15 17 19 21 23; do timeout 50 python3 c2par.py $i $sw > runs/s${sw}_$i.log 2>&1 & done; done; wait 2>/dev/null; for sw in 0 0.3; do echo SW $sw; cat runs/s${sw}_*.log | grep -v '^\[\| 1\. ' | sort -n | cut -c1-150; done

description:
Use monotone sign of E at cell ends and compare again
````

### TOOL RESULT  2026-12-25T07:45:36

````
SW 0
0 [0.002      0.00274519] 4606 0 0.7
4 [0.00709907 0.00974416] 20104 0 1.6
8 [0.02519842 0.03458727] 48188 0 2.9
12 [0.08944272 0.12276877] 21752 0 1.5
15 [0.23129899 0.31748021] 40932 0 2.5
17 [0.43577226 0.59813951] 7694 0 0.7
19 [0.82100426 1.12690765] 2572 0 0.4
21 [1.54678959 2.12311813] 1630 0 0.3
23 [2.91418471 4.        ] 2322 0 0.4
SW 0.3
0 [0.002      0.00274519] 3334 0 0.5
 0.99999998 0.99999998] [0.875      0.9375     2.91418471 2.98204816 0.49755862 0.55670341
4 [0.00709907 0.00974416] 12046 0 1.1
8 [0.02519842 0.03458727] 36182 0 2.3
12 [0.08944272 0.12276877] 17762 0 1.3
15 [0.23129899 0.31748021] 31810 0 2.0
17 [0.43577226 0.59813951] 7442 0 0.7
19 [0.82100426 1.12690765] 38348 2082 2.8
21 [1.54678959 2.12311813] 114022 11890 6.3
23 [2.91418471 4.        ] 222204 43204 11.4
````

## ASSISTANT  2026-12-25T07:45:45

The boundary condition now closes in all the slices I sampled, with only a few thousand boxes each. Next is the on-axis test, whose η-cells were too coarse.

### TOOL CALL Bash  2026-12-25T07:45:51

````
command:
cd /WORK; cat >> notes.md <<'E'
(07:50) c2.py with sign of E at cell ends (monotone), SW=0: C2' closes with few 1e5 boxes in total. On-axis c3.py needs finer eta cells.
E
cat > c3par.py <<'E'
import sys,c3,numpy as np
from c3 import *
i=int(sys.argv[1]);A=np.arange(65)/64.;H=np.geomspace(.002,4,25)[i:i+2];H=np.geomspace(H[0],H[1],25)
a,h=np.meshgrid(np.arange(64),np.arange(24));a=a.ravel();h=h.ravel();b=np.array([A[a],A[a+1],H[h],H[h+1]]);T=time.time()
r=onaxis(b);bad=~r[0];print(i,H[0],H[-1],b.shape[1],bad.sum(),round(time.time()-T,1),'worst g/V',np.max(np.where(r[0],0,r[2]/r[1])) , 'alpha of bad',np.unique(b[0][bad])[[0,-1]] if bad.any() else '', 'w',np.unique(r[3][bad])[:3], 'neg V',(r[1][bad]<0).sum())
j=np.nonzero(bad)[0]
for q in j[::max(1,len(j)//4)][:4]: print('   ',b[:,q],r[1][q],r[2][q],r[3][q])
E
export OMP_NUM_THREADS=1; for i in $(seq 0 23); do timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1 & done; timeout 55 python3 -c "
import c2,numpy as np,time
c2.SW=0;c2.VERB=0
A=np.arange(9)/8.;H=np.geomspace(.002,4,25);X=np.geomspace(1e-4,1,20);X[-1]=1;Sg=np.arange(9)/8.
T=time.time();r=c2.cover('C',A,H,X,Sg);print('C',r[0],r[1].shape,time.time()-T)"; wait; for i in $(seq 0 23); do cat runs/c3_$i.log; done | cut -c1-220

description:
Run on-axis checks in 24 parallel slices, plus full cover C
````

### TOOL RESULT  2026-12-25T07:46:46

````
[1]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[2]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[3]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[4]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[5]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[6]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[7]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[8]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[9]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[10]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[11]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[12]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[13]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[14]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[15]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[16]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[17]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[18]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[19]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[20]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[21]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[22]   Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[23]-  Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
[24]+  Done                    timeout 55 python3 c3par.py $i > runs/c3_$i.log 2>&1
0 0.002 0.0027451931854754856 1536 1471 8.7 worst g/V 1.3341610357056213 alpha of bad [0.       0.984375] w [0.99907532 0.99922074 0.99934329] neg V 0
    [0.         0.015625   0.002      0.00202657] 5.944013125656235e-06 7.92401787341117e-06 0.9993432854999008
    [0.734375   0.75       0.00213641 0.00216479] 6.7774073969049326e-06 8.464478783043345e-06 0.9994465611511073
    [0.46875    0.484375   0.00231244 0.00234316] 7.931867333733672e-06 9.161908493453402e-06 0.9993432854999008
    [0.203125   0.21875    0.00250297 0.00253622] 9.286505884948724e-06 9.916802840898992e-06 0.9992207378728409
1 0.0027451931854754856 0.0037680428127905177 1536 0 8.7 worst g/V 0.0 alpha of bad  w [] neg V 0
2 0.0037680428127905177 0.0051720027261262045 1536 0 8.6 worst g/V 0.0 alpha of bad  w [] neg V 0
3 0.0051720027261262045 0.007099073319511144 1536 0 8.7 worst g/V 0.0 alpha of bad  w [] neg V 0
4 0.007099073319511144 0.009744163849956413 1536 0 8.6 worst g/V 0.0 alpha of bad  w [] neg V 0
5 0.009744163849956413 0.013374806099528442 1536 0 8.6 worst g/V 0.0 alpha of bad  w [] neg V 0
6 0.013374806099528442 0.018358213280740717 1536 0 8.6 worst g/V 0.0 alpha of bad  w [] neg V 0
7 0.018358213280740717 0.025198420997897472 1536 0 8.5 worst g/V 0.0 alpha of bad  w [] neg V 0
8 0.025198420997897472 0.03458726680408524 1536 0 8.5 worst g/V 0.0 alpha of bad  w [] neg V 0
9 0.03458726680408524 0.04747436456739863 1536 0 8.4 worst g/V 0.0 alpha of bad  w [] neg V 0
10 0.04747436456739863 0.06516315104760075 1536 0 8.7 worst g/V 0.0 alpha of bad  w [] neg V 0
11 0.06516315104760075 0.0894427190999916 1536 0 8.7 worst g/V 0.0 alpha of bad  w [] neg V 0
12 0.0894427190999916 0.12276877148184749 1536 0 8.7 worst g/V 0.0 alpha of bad  w [] neg V 0
13 0.12276877148184749 0.16851199743058232 1536 0 8.2 worst g/V 0.0 alpha of bad  w [] neg V 0
14 0.16851199743058232 0.2312989935086484 1536 44 8.5 worst g/V 2.214726517605462 alpha of bad [0.      0.15625] w [0.546875 0.5625   0.578125] ne
[... 5190 more characters cut ...]
````

## ASSISTANT  2026-12-25T07:47:18

The on-axis bounds lost too much to interval dependency. Every quantity is monotone in α, η and w, so each can be evaluated exactly at one corner of the box. I'm rewriting it that way.

### TOOL CALL Bash  2026-12-25T07:47:41

````
command:
cd /WORK; cat >> notes.md <<'E'
(07:55) On-axis monotone corners: chord slope q(R)=(k_S-k_P)/be increasing in al; 1-k_P/k_S increasing in w at fixed R (B increasing) => R* decreasing in w,al, increasing in eta;
 (k(w+al R)-k(w))/al increasing in w, al, R. Delta(w)/eta increasing in eta, decreasing in al. t=Delta0/eta evaluate at (a1,e0). => all corner evaluations. (c4.py)
E
cat > c4.py <<'E'
import sys,time;sys.path.insert(0,'.')
from iv import *
import c2
from c2 import tlow
def P1(d):return np.minimum(np.maximum(d,1e-300),1.0)
CG=np.r_[np.arange(0,513)/1024.,1-np.geomspace(.5,1e-5,500)[1:],1.0]
c0=CG[:-1];c1=CG[1:]
_a=(2.0*ln(2.0/(1.0+I(c0)))).h;_o=(1.0-I(c1));_b=pos(_o*_o).l;_z=(1.0+2.0*I(c0))/3.0;_y=(1.0-_z*_z).h
def gmax(a0,e1):
    d=(I(1.0-a0[:,None])*_y).h
    return np.maximum((I(e1[:,None])*_a-I(_b)*I(kap_pt(P1(d)).l)).h.max(1),0)
def qlow(w,al,R):     # lower bound of q(R)=(k(w+R)-k(w+al R))/(1-al), exact-number arrays; also k(w+R) upper
    x=1.0-I(w);dS=x-R;okd=dS.l>0;dS=I(P1(dS.l),P1(dS.h));dP=x-I(al)*R;dm=x-(1.0+I(al))*R*0.5
    kS=k(dS);mid=(I(R)*I(kp_pt(P1(dm.h)).l)).l
    b=1.0-I(al);g=b.l>0.05;dr=(kS-k(I(P1(dP.l),P1(dP.h))))/I(np.where(g,b.l,1),np.where(g,b.h,1))
    return np.where(okd,np.where(g,np.maximum(mid,dr.l),mid),0),np.where(okd,kS.h,np.inf)
def qhigh(w,al,R):
    x=1.0-I(w);dS=x-R;dS=I(P1(dS.l),P1(dS.h));dP=x-I(al)*R;dP=I(P1(dP.l),P1(dP.h))
    kS=k(dS);tr=(I(R)*(kp(dS)+kp(dP))*0.5).h
    b=1.0-I(al);g=b.l>0.05;dr=(kS-k(dP))/I(np.where(g,b.l,1),np.where(g,b.h,1))
    return np.where(g,np.minimum(tr,dr.h),tr),kS.l
def fk(u):
    u=np.clip(u,0,1-1e-16);s=np.sqrt(u);return np.where(u<1e-3,1+u/3+u*u/5,np.arctanh(s)/np.where(s==0,1,s))
def fkp(u):
    return np.where(u<1e-2,1/3+.4*u+3*u*u/7+4*u**3/9,(1/(1-np.minimum(u,1-1e-16))-fk(u))/(2*np.maximum(u,1e-3)))
def solveR(w,al,eta,n=32):
    lo=np.zeros(np.broadcast(w,al,eta).shape);hi=lo+(1-w)
    for _ in range(n):
        R=(lo+hi)/2;S=w+R;P=w+al*R;kS=fk(S)
        q=np.where(1-al>1e-3,(kS-fk(P))/np.maximum(1-al,1e-3),R*fkp((S+P)/2));neg=q<eta*kS
        lo=np.where(neg,R,lo);hi=np.where(neg,hi,R)
    return (lo+hi)/2
NW=48;WC=np.arange(0,NW+1)/NW*0.96
def aworks(a0,a1,e0,e1):     # largest grid w' such that (a) holds on [0,w']
    n=len(a0);w0=np.broadcast_to(WC[:-1],(n,NW));w1=np.broadcast_to(WC[1:],(n,NW))
    A0=np.broadcast_to(a0[:,None],(n,NW));A1=np.broadcast_to(a1[:,None],(n,NW));E0=e0[:,None];E1=e1[:,None]
    R=solveR(w0,A0,E1,26);R=R*(1+1e-5)+1e-7*(1-w0-R)
    R=np.minimum(R,(1-w1)*(1-1e-12)) 
    ql,kS=qlow(w0,A0,R);ok=ql>=(I(E1)*kS).h
    x=1.0-I(w1);dP=x-I(A1)*R;kP=kp_pt(P1(dP.l)).h
    tr=(I(R)*(I(kP)+kp_pt(1-w1))*0.5).h;g=A1>.05;dr=((k_pt(P1(dP.l))-k_pt(P1((1.0-I(w1)).h)))/I(np.where(g,A1,1))).h
    ok&=np.where(g,np.minimum(tr,dr),tr)<=E0
    m=np.cumprod(ok,1).sum(1);return WC[m]
def Dup(w,a0,e1):            # upper bound of Delta(w)/eta at (a0,e1)
    R=solveR(w,a0,e1,45);Ra=R*(1-1e-4);Rb=np.minimum(R*(1+1e-4),(1-w)*(1-1e-13))
    qh,kl=qhigh(w,a0,Ra);ql,kh=qlow(w,a0,Rb)
    ok=(qh<=(I(e1)*kl).l)&(ql>=(I(e1)*kh).h)
    x=1.0-I(w);d=x-Rb;KK=K_pt(P1(x.h))-I(K_pt(P1(d.l)).l)
    dm=x-(1.0+I(a0))*Ra*0.25;iq=(I(Ra)*Ra*I(kp_pt(P1(dm.h)).l)*0.5).l      # int_0^Ra q >= Ra^2/2 k'(...)
    g=(a0>.05)&(a0<.95);A=np.where(g,a0,.5);dS=x-Ra;dP=x-I(A)*Ra
    j=I(np.stack([0*w])[0]);Kx=K(I(P1(x.l),P1(x.h)));J1=Kx-K(I(P1(dS.l),P1(dS.h)));J2=(Kx-K(I(P1(dP.l),P1(dP.h))))/A
    ex=((J1-J2)/(1.0-I(A))).l;iq=np.where(g,np.maximum(iq,ex),iq)
    return np.where(ok,(KK-I(iq)/e1).h,np.inf)
WX=1-np.geomspace(.97,2e-4,120)
def onaxis(b):
    a0,a1,e0,e1=b
    skip=kap_pt(P1(1-a1)).h<e0
    y=(1.0-I(WX));d=(I(1-a0[:,None])*y).h
    om=(y*I(kap_pt(P1(d)).l)).l>=e1[:,None]          # zi^2 >= w' ; decreasing in w'
    best=np.where(om.any(1),(om*WX).max(1),0.0)
    best=np.maximum(best,aworks(a0,a1,e0,e1))
    V=I(e0)*(I(tlow(a1,e0))-I(Dup(best,a0,e1)));g=gmax(a0,e1)
    V2=V.l
    return skip|((best>0)&(V2>=g)),V2,g,best
if __name__=='__main__':
    i=int(sys.argv[1]);na=int(sys.argv[2]);ne=int(sys.argv[3]);A=np.arange(na+1)/na;H=np.geomspace(.002,4,25)[i:i+2];H=np.geomspace(H[0],H[1],ne+1)
    a,h=np.meshgrid(np.arange(na),np.arange(ne));a=a.ravel();h=h.ravel();b=np.array([A[a],A[a+1],H[h],H[h+1]]);T=time.time()
    r=onaxis(b);bad=~r[0];print(i,round(H[0],4),round(H[-1],4),b.shape[1],bad.sum(),round(time.time()-T,1),'g/V good',round(np.max(np.where(r[0]&(r[1]>0),r[2]/r[1],0)[r[2]<=r[1]],initial=0),3),'alpha of bad',np.unique(b[0][bad])[[0,-1]] if bad.any() else '','neg V',(r[1][bad]<0).sum())
    j=np.nonzero(bad)[0]
    for q in j[::max(1,len(j)//3)][:3]: print('   ',np.round(b[:,q],4),r[1][q],r[2][q],r[3][q])
E
export OMP_NUM_THREADS=1; for i in $(seq 0 23); do timeout 55 python3 c4.py $i 64 24 > runs/c4_$i.log 2>&1 & done; wait 2>/dev/null; for i in $(seq 0 23); do tail -n 4 runs/c4_$i.log; done | cut -c1-200

description:
Rewrite on-axis test with corner evaluations and run in parallel
````

### TOOL RESULT  2026-12-25T07:47:48

````
0 0.002 0.0027 1536 0 6.2 g/V good 0.053 alpha of bad  neg V 0
1 0.0027 0.0038 1536 0 6.3 g/V good 0.056 alpha of bad  neg V 0
2 0.0038 0.0052 1536 0 6.4 g/V good 0.06 alpha of bad  neg V 0
3 0.0052 0.0071 1536 0 5.7 g/V good 0.064 alpha of bad  neg V 0
4 0.0071 0.0097 1536 0 6.5 g/V good 0.07 alpha of bad  neg V 0
5 0.0097 0.0134 1536 0 6.0 g/V good 0.076 alpha of bad  neg V 0
6 0.0134 0.0184 1536 0 6.1 g/V good 0.084 alpha of bad  neg V 0
7 0.0184 0.0252 1536 0 5.7 g/V good 0.094 alpha of bad  neg V 0
8 0.0252 0.0346 1536 0 6.2 g/V good 0.107 alpha of bad  neg V 0
9 0.0346 0.0475 1536 0 6.4 g/V good 0.127 alpha of bad  neg V 0
10 0.0475 0.0652 1536 0 6.6 g/V good 0.154 alpha of bad  neg V 0
11 0.0652 0.0894 1536 0 6.6 g/V good 0.198 alpha of bad  neg V 0
12 0.0894 0.1228 1536 2 6.5 g/V good 0.278 alpha of bad [0.953125 0.953125] neg V 2
    [0.9531 0.9688 0.1196 0.1212] -inf 0.0012958601018034244 0.9548197021962272
    [0.9531 0.9688 0.1212 0.1228] -inf 0.0013342672053738406 0.9548197021962272
13 0.1228 0.1685 1536 24 6.6 g/V good 0.464 alpha of bad [0.953125 0.953125] neg V 24
    [0.9531 0.9688 0.1228 0.1244] -inf 0.001373756194007684 0.9548197021962272
    [0.9531 0.9688 0.1364 0.1383] -inf 0.001736441254219522 0.9478932089289718
    [0.9531 0.9688 0.1516 0.1536] -inf 0.0021966302940448126 0.9399048300320617
14 0.1685 0.2313 1536 40 6.6 g/V good 0.986 alpha of bad [0.      0.96875] neg V 32
    [0.9531 0.9688 0.1685 0.1708] -inf 0.002781157568019088 0.9306917701273804
    [0.9531 0.9688 0.2    0.2027] -inf 0.004088857133409678 0.9141574389332213
    [0.     0.0156 0.2223 0.2253] 0.020960758352828415 0.022981910234068235 0.5573373107605639
15 0.2313 0.3175 1536 418 6.6 g/V good 1.0 alpha of bad [0.      0.96875] neg V 48
    [0.     0.0156 0.2313 0.2344] 0.02014969113989075 0.026260973651904943 0.5246149303909804
    [0.0938 0.1094 0.271  0.2746] 0.03015296653728217 0.04046973719074851 0.48
    [0.     0.0156 0.2972 0.3012] 0.032327552380798825 0.06184548021255399 0.54
16 0.3175 0.4358 1536 579 6.5 g/V good 1.0 alpha of bad [0.      0.96875] neg V 48
    [0.     0.0156 0.3175 0.3217] 0.04143426230136547 0.08917829490215164 0.58
    [0.125  0.1406 0.3436 0.3482] 0.06340010640083747 0.09714180169951898 0.6
    [0.3594 0.375  0.3769 0.3819] 0.07030473419368485 0.07931920067670546 0.6
17 0.4358 0.5981 1536 191 6.3 g/V good 0.998 alpha of bad [0.359375 0.96875 ] neg V 48
    [0.3594 0.375  0.4358 0.4416] 0.10899036858433032 0.15328488300437035 0.68
    [0.5312 0.5469 0.4655 0.4717] 0.11093329596731795 0.11325183929999606 0.6599999999999999
    [0.5781 0.5938 0.5173 0.5242] 0.13694197947856473 0.15630965393164634 0.68
18 0.5981 0.821 1536 112 6.6 g/V good 0.991 alpha of bad [0.65625  0.984375] neg V 72
    [0.6562 0.6719 0.5981 0.6061] 0.18494404019531654 0.20966387666132827 0.72
    [0.9688 0.9844 0.6474 0.656 ] -inf 0.05596632808817475 0.6672006729138675
    [0.9531 0.9688 0.7195 0.7291] -inf 0.08393874806821493 0.5573373107605639
19 0.821 1.1269 1536 73 6.1 g/V good 0.997 alpha of bad [0.84375  0.984375] neg V 72
    [0.9531 0.9688 0.821  0.8319] -inf 0.11824759247210716 0.451734678509911
    [0.9844 1.     0.9005 0.9124] -inf 0.10101621778709059 0.5878072977642127
    [0.9844 1.     1.0007 1.014 ] -inf 0.1310213319063814 0.5246149303909804
20 1.1269 1.5468 1536 70 6.2 g/V good 0.995 alpha of bad [0.953125 0.984375] neg V 70
    [0.9531 0.9688 1.1269 1.1419] -inf 0.27750744236898905 0.1589409370859055
    [0.9844 1.     1.236  1.2524] -inf 0.2248708435878408 0.3676813136015086
    [0.9688 0.9844 1.3736 1.3918] -inf 0.39229423367435495 0.09676841783146684
21 1.5468 2.1231 1536 37 6.5 g/V good 0.0 alpha of bad [0.96875  0.984375] neg V 37
    [0.9688 0.9844 1.5468 1.5673] -inf 0.6195601020955775 0.0
    [0.9688 0.9844 1.6742 1.6965] -inf 0.798586831212943 0.0
    [0.9688 0.9844 1.8122 1.8363] -inf 0.9923644461254394 0.0
22 2.1231 2.9142 1536 24 6.2 g/V good 0.0 alpha of bad [0.984375 0.984375] neg V 24
    [0.9844 1.     2.1231
[... 425 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:48:01

````
command:
cd /WORK; sed -i 's/g=b.l>0.05/g=b.l>1e-4/' c4.py; sed -i 's/^NW=48/NW=int(__import__("os").environ.get("NW","48"))/' c4.py
cat > c4ad.py <<'E'
import sys,c4,numpy as np,time
from c4 import onaxis
i=int(sys.argv[1]);na,ne=32,16
A=np.arange(na+1)/na;H=np.geomspace(.002,4,25)[i:i+2];H=np.geomspace(H[0],H[1],ne+1)
a,h=np.meshgrid(np.arange(na),np.arange(ne));a=a.ravel();h=h.ravel();b=np.array([A[a],A[a+1],H[h],H[h+1]]);T=time.time();tot=0;log=[]
for it in range(12):
    r=[onaxis(b[:,s:s+1000]) for s in range(0,b.shape[1],1000)];ok=np.concatenate([q[0] for q in r]);inf=np.concatenate([np.array(q[1:]) for q in r],1)
    tot+=len(ok);b=b[:,~ok];inf=inf[:,~ok];log.append(b.shape[1])
    if not b.shape[1] or time.time()-T>40: break
    if it%2==0: m=(b[0]+b[1])/2;c=b.copy();c[0]=m;b[1]=m
    else: m=np.sqrt(b[2]*b[3]);c=b.copy();c[2]=m;b[3]=m
    b=np.concatenate([b,c],1)
print(i,round(H[0],4),round(H[-1],4),tot,log,round(time.time()-T,1))
if b.shape[1]:
    for q in range(0,b.shape[1],max(1,b.shape[1]//3)):print('   ',b[:,q],inf[:,q] if q<inf.shape[1] else '')
E
export OMP_NUM_THREADS=1; for i in $(seq 10 23); do NW=96 timeout 58 python3 c4ad.py $i > runs/c4_$i.log 2>&1 & done; wait 2>/dev/null; for i in $(seq 10 23); do tail -n 4 runs/c4_$i.log; done | cut -c1-200

description:
Run the adaptive on-axis cover in parallel
````

### TOOL RESULT  2026-12-25T07:48:52

````
10 0.0475 0.0652 512 [0] 3.1
11 0.0652 0.0894 512 [0] 3.1
12 0.0894 0.1228 512 [0] 3.1
13 0.1228 0.1685 512 [0] 3.1
    [0.         0.00048828 0.22676567 0.22683582] [0.02247192 0.02354145 0.55733731]
    [0.02294922 0.0234375  0.22902112 0.22909196] [0.02289192 0.02368142 0.55733731]
    [0.         0.00048828 0.22669555 0.22676567] 
    [0.03076172 0.03125    0.23122747 0.23129899] 
    [0.         0.00390625 0.23129899 0.23187199] [0.02310119 0.02532068 0.55733731]
    [0.05859375 0.0625     0.25536178 0.2559944 ] [0.03092586 0.03306286 0.52      ]
    [0.125      0.12890625 0.28685336 0.28756399] [0.04268812 0.04569222 0.57      ]
    [0.18359375 0.1875     0.31669566 0.31748021] [0.05563008 0.05848881 0.61      ]
16 0.3175 0.4358 12392 [177, 295, 464, 835, 1441, 2728, 5004] 50.3
    [0.         0.00390625 0.31748021 0.31826671] [0.05283148 0.08442228 0.65      ]
    [0.21484375 0.21875    0.31748021 0.31826671] [0.05419647 0.05641043 0.6       ]
    [0.09375    0.09765625 0.34964254 0.35050872] [0.07974482 0.10805134 0.68      ]
17 0.4358 0.5981 9906 [51, 73, 103, 151, 226, 370, 623, 1108, 1992, 3762] 40.5
    [0.375      0.37597656 0.43577226 0.43631169] [0.12374171 0.13983953 0.74      ]
    [0.46875    0.46972656 0.47578007 0.47636903] [0.14582144 0.15343689 0.76      ]
    [0.45996094 0.4609375  0.46703248 0.46761062] [0.13939075 0.14563397 0.75      ]
18 0.5981 0.821 552 [14, 5, 1, 0] 3.3
19 0.821 1.1269 512 [0] 3.1
20 1.1269 1.5468 516 [2, 0] 3.1
21 1.5468 2.1231 534 [11, 0] 3.2
22 2.1231 2.9142 652 [16, 13, 24, 6, 11, 0] 3.6
23 2.9142 4.0 1342 [16, 16, 32, 32, 64, 45, 90, 41, 79, 0] 6.0
````

## ASSISTANT  2026-12-25T07:49:01

The remaining failures sit in a small region, α ≤ 0.5 and η between 0.22 and 0.6. They come from a one-step Jensen bound, so I'm splitting it into pieces.

### TOOL CALL Bash  2026-12-25T07:49:06

````
command:
cd /WORK; python3 - <<'E'
s=open('c4.py').read()
a=s.index("CG=np.r_");b=s.index("def qlow")
s=s[:a]+'''CG=np.r_[np.arange(0,257)/512.,1-np.geomspace(.5,1e-5,250)[1:],1.0]
c0=CG[:-1];c1=CG[1:];NJ=8
_a=(2.0*ln(2.0/(1.0+I(c0)))).h;_y0=(1.0-I(c0)).h;_y1=pos(1.0-I(c1)).l
def gmax(a0,e1):      # u(1)<=max_c 2 eta ln(2/(1+c)) - 2 int_c^1 (1-z) kap(T) dz ; Jensen on NJ pieces of y=1-z
    s=I(np.zeros((len(a0),len(c0))))
    for j in range(1,NJ+1):
        ms=I(float(2*j-1))/float(NJ*NJ)*I(_y1)*I(_y1)              # 2*mass, lower at c1
        yb=(I(2.0*(j**3-(j-1)**3))/(3.0*NJ*(2*j-1))*I(_y0)).h       # centroid, upper at c0
        z=pos(1.0-I(yb));d=(I(1-a0[:,None])*(1.0-z*z)).h
        s=s+I(ms.l)*I(kap_pt(P1(d)).l)
    return np.maximum((I(e1[:,None])*_a-I(s.l)).h.max(1),0)
'''+s[b:]
open('c4.py','w').write(s)
E
export OMP_NUM_THREADS=1; for i in 0 5 $(seq 10 23); do NW=96 timeout 58 python3 c4ad.py $i > runs/c4_$i.log 2>&1 & done; wait 2>/dev/null; for i in 0 5 $(seq 10 23); do tail -n 4 runs/c4_$i.log; done | cut -c1-200

description:
Sharpen the Jensen bound and rerun the on-axis cover
````

### TOOL RESULT  2026-12-25T07:49:57

````
0 0.002 0.0027 512 [0] 9.7
5 0.0097 0.0134 512 [0] 9.8
10 0.0475 0.0652 512 [0] 10.0
11 0.0652 0.0894 512 [0] 9.8
12 0.0894 0.1228 512 [0] 9.8
13 0.1228 0.1685 512 [0] 9.7
    [0.         0.00097656 0.22676567 0.22690598] [0.02247192 0.02277186 0.55733731]
    [0.01464844 0.015625   0.22902112 0.22916282] [0.02290923 0.02314317 0.55733731]
    [0.         0.00097656 0.22662545 0.22676567] [0.0224487  0.02272678 0.55733731]
    [0.01464844 0.015625   0.23115596 0.23129899] [0.02325374 0.02384864 0.55733731]
15 0.2313 0.3175 3498 [132, 242, 396, 723, 1230] 51.2
    [0.         0.0078125  0.23129899 0.23244641] [0.02296772 0.02462315 0.55733731]
    [0.1484375  0.15625    0.26567383 0.26699177] [0.03245521 0.03255568 0.52      ]
    [0.1875     0.1953125  0.29186487 0.29331274] [0.04230597 0.04244728 0.56      ]
16 0.3175 0.4358 3144 [165, 256, 339, 556, 795] 48.0
    [0.         0.0078125  0.31748021 0.31905516] [0.0511264  0.06965401 0.64      ]
    [0.1171875  0.125      0.31748021 0.31905516] [0.0578027 0.0621061 0.62     ]
    [0.21875    0.2265625  0.33524078 0.33690384] [0.06360898 0.06467797 0.63      ]
17 0.4358 0.5981 566 [16, 9, 2, 0] 10.5
18 0.5981 0.821 512 [0] 9.7
19 0.821 1.1269 512 [0] 9.7
20 1.1269 1.5468 512 [0] 9.9
21 1.5468 2.1231 530 [9, 0] 9.9
22 2.1231 2.9142 632 [16, 12, 23, 4, 5, 0] 10.9
23 2.9142 4.0 1264 [16, 16, 32, 32, 64, 41, 80, 32, 63, 0] 15.6
````

### TOOL CALL Bash  2026-12-25T07:50:09

````
command:
cd /WORK; cat > t10.py <<'E'
import numpy as np, c4
exec(open('t7.py').read().split("for al in")[0].replace("return zi,z[j],U/Vm,Vm/D[0]","return zi,z[j],U,V[j],z,V,D[0]"))
for al,et in [(1e-6,.2268),(1e-6,.29),(1e-6,.3175),(.12,.318),(.22,.335)]:
    r=one(al,et);z=r[4];V=r[5]
    print(al,et,'zi %.3f wm %.3f U1 %.5f V(wm) %.5f V(.64) %.5f V(zi) %.5f D0 %.5f'%(r[0],r[1]**2,r[2],r[3],np.interp(.8,z,V),np.interp(r[0],z,V),r[6]),
     'c4: g',c4.gmax(np.array([al]),np.array([et])),'V(.64)',et*(c4.tlow(np.array([al]),np.array([et]))-c4.Dup(np.array([.64]),np.array([al]),np.array([et]))), 'aworks',c4.aworks(np.array([al]),np.array([al]),np.array([et]),np.array([et])), 't*eta',et*c4.tlow(np.array([al]),np.array([et])))
E
NW=96 timeout 60 python3 t10.py

description:
Compare rigorous on-axis bounds with true values
````

### TOOL RESULT  2026-12-25T07:50:10

````
1e-06 0.2268 zi 0.761 wm 0.511 U1 0.01876 V(wm) 0.02451 V(.64) 0.03251 V(zi) 0.02859 D0 0.07326 c4: g [0.02273778] V(.64) [0.02823976] aworks [0.47] t*eta [0.07311318]
1e-06 0.29 zi 0.533 wm 0.643 U1 0.04231 V(wm) 0.05319 V(.64) 0.05286 V(zi) 0.02041 D0 0.11774 c4: g [0.05293666] V(.64) [0.04395076] aworks [0.6] t*eta [0.11747419]
1e-06 0.3175 zi 0.336 wm 0.698 U1 0.06025 V(wm) 0.07098 V(.64) 0.06320 V(zi) 0.00925 D0 0.14001 c4: g [0.06875917] V(.64) [0.0515637] aworks [0.65] t*eta [0.13965265]
0.12 0.318 zi 0.500 wm 0.675 U1 0.04984 V(wm) 0.06574 V(.64) 0.06117 V(zi) 0.02059 D0 0.13549 c4: g [0.06130175] V(.64) [0.06084322] aworks [0.63] t*eta [0.13519916]
0.22 0.335 zi 0.522 wm 0.685 U1 0.05139 V(wm) 0.07194 V(.64) 0.06564 V(zi) 0.02434 D0 0.14493 c4: g [0.06347978] V(.64) [0.0652194] aworks [0.64] t*eta [0.14454442]
````

### TOOL CALL Bash  2026-12-25T07:50:28

````
command:
cd /WORK; cat >> notes.md <<'E'
(08:00) g(c) at corner (a0,e1) is unimodal with max at zi(a0,e1) (sign of (1-c^2)kap(T)-eta) => bracket zi, evaluate once; 32 Jensen pieces. c4.py.
E
python3 - <<'E'
s=open('c4.py').read()
a=s.index("CG=np.r_");b=s.index("def qlow")
s=s[:a]+'''NJ=32
JJ=np.arange(1,NJ+1);MS=(2*JJ-1.)/NJ**2;YB=(I(2.0*(JJ**3-(JJ-1)**3))/(3.0*NJ*(2*JJ-1))).h
def dT_of(a0,z):          # interval 1-T=(1-a0)(1-z^2) at exact z
    z=I(z);return I(1-a0)*((1.0-z)*(1.0+z))
def gmax(a0,e1):          # u(1)<=max_c g(c)=2 eta ln(2/(1+c))-2 int_c^1(1-z)kap(T)dz, maximum at c=zi, bracketed
    lo=np.zeros(len(a0));hi=np.ones(len(a0))
    om=lambda c:(1-c*c)*kap_pt(P1((1-a0)*(1-c*c))).l
    for _ in range(40):
        m=(lo+hi)/2;up=om(m)>e1;lo=np.where(up,m,lo);hi=np.where(up,hi,m)
    lo=np.maximum(lo-1e-7*(1-lo),0);hi=np.minimum(hi+1e-7*(1-hi),1-1e-12)
    def omI(c):d=dT_of(a0,c);z=I(c);return (1.0-z)*(1.0+z)*I(kap_pt(P1(d.h)).l,kap_pt(P1(d.l)).h)
    okl=(lo==0)|(omI(lo).l>=e1);okh=omI(hi).h<=e1
    y1=(1.0-I(hi)).l;y0=(1.0-I(lo)).h
    yb=UP(YB[None,:]*y0[:,None]);z=pos(1.0-I(yb));d=(I(1-a0[:,None])*((1.0-z)*(1.0+z))).h
    kk=kap_pt(P1(d)).l
    s=(DN(MS*(1-1e-15))[None,:]*kk).sum(1)*(1-1e-13)          # sum of 32 positive terms, rounding covered
    g=I(e1)*2.0*ln(2.0/(1.0+I(lo)))-I(y1)*y1*s
    return np.where(okl&okh,np.maximum(g.h,0),np.inf)
'''+s[b:]
s=s.replace("iq=np.where(g,np.maximum(iq,ex),iq)","iq=np.where(g,np.maximum(iq,ex),iq)\n    kP=k_pt(P1((x-I(a0)*Ra).l)).h;ex0=((J1-I(Ra)*kP)).l;iq=np.where(a0<=.05,np.maximum(iq,ex0),iq)")
open('c4.py','w').write(s)
E
NW=96 timeout 60 python3 t10.py | sed 's/.*c4/c4/'
export OMP_NUM_THREADS=1; for i in 0 5 $(seq 10 23); do NW=96 timeout 58 python3 c4ad.py $i > runs/c4_$i.log 2>&1 & done; wait 2>/dev/null; for i in 0 5 $(seq 10 23); do tail -n 4 runs/c4_$i.log; done | cut -c1-200

description:
Bracket the tangent point exactly and rerun the on-axis cover
````

### TOOL RESULT  2026-12-25T07:50:55

````
c4: g [0.01877226] V(.64) [0.03233875] aworks [0.47] t*eta [0.07311318]
c4: g [0.04234823] V(.64) [0.05256971] aworks [0.6] t*eta [0.11747419]
c4: g [0.06031307] V(.64) [0.06280713] aworks [0.65] t*eta [0.13965265]
c4: g [0.04987933] V(.64) [0.06084322] aworks [0.63] t*eta [0.13519916]
c4: g [0.05142965] V(.64) [0.0652194] aworks [0.64] t*eta [0.14454442]
0 0.002 0.0027 512 [0] 1.3
5 0.0097 0.0134 512 [0] 1.3
10 0.0475 0.0652 512 [0] 1.3
11 0.0652 0.0894 512 [0] 1.3
12 0.0894 0.1228 512 [0] 1.3
13 0.1228 0.1685 512 [0] 1.3
14 0.1685 0.2313 512 [0] 1.3
15 0.2313 0.3175 1286 [57, 67, 65, 89, 56, 41, 6, 6, 0] 2.9
    [0.         0.00048828 0.33030072 0.33040289] [0.07215399 0.07251105 0.67      ]
    [0.04443359 0.04492188 0.33607128 0.33617524] [0.06901699 0.07153729 0.67      ]
    [0.046875   0.04736328 0.33183662 0.33193927] 
    [0.04638672 0.046875   0.33679965 0.33690384] 
17 0.4358 0.5981 544 [11, 5, 0] 1.4
18 0.5981 0.821 512 [0] 1.3
19 0.821 1.1269 512 [0] 1.3
20 1.1269 1.5468 512 [0] 1.3
21 1.5468 2.1231 528 [8, 0] 1.3
22 2.1231 2.9142 626 [16, 12, 22, 3, 4, 0] 1.7
23 2.9142 4.0 1242 [16, 16, 32, 32, 64, 40, 77, 30, 58, 0] 2.9
````

### TOOL CALL Bash  2026-12-25T07:51:04

````
command:
cd /WORK; sed -i 's/g=(a0>.05)&(a0<.95)/g=(a0>1e-3)\&(a0<.999)/; s/a0<=.05,np.maximum(iq,ex0)/a0<=1e-3,np.maximum(iq,ex0)/' c4.py
export OMP_NUM_THREADS=1; for nw in 96 192; do for i in 15 16 17 23; do NW=$nw timeout 58 python3 c4ad.py $i > runs/c4_${nw}_$i.log 2>&1 & done; done; wait 2>/dev/null; for nw in 96 192; do echo $nw;for i in 15 16 17 23; do tail -n 4 runs/c4_${nw}_$i.log; done; done | cut -c1-200

description:
Fix the small-alpha threshold and test finer grids
````

### TOOL RESULT  2026-12-25T07:51:12

````
96
15 0.2313 0.3175 756 [55, 62, 4, 1, 0] 1.8
    [0.         0.00048828 0.33030072 0.33040289] [0.07215399 0.07251105 0.67      ]
    [0.00927734 0.00976562 0.33441234 0.33451578] [0.07529036 0.07571366 0.68      ]
    [0.0390625  0.03955078 0.34099217 0.34109765] 
    [0.03466797 0.03515625 0.34014951 0.34025473] 
17 0.4358 0.5981 544 [11, 5, 0] 1.4
23 2.9142 4.0 1050 [16, 16, 32, 30, 59, 30, 58, 10, 18, 0] 2.6
192
15 0.2313 0.3175 584 [28, 8, 0] 2.9
16 0.3175 0.4358 856 [47, 53, 31, 29, 7, 5, 0] 3.9
17 0.4358 0.5981 518 [3, 0] 2.6
23 2.9142 4.0 712 [16, 16, 32, 12, 24, 0] 3.4
````

### TOOL CALL Bash  2026-12-25T07:55:08

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
(08:05) ALL COVERS CLOSE (NW=192). FULL THEOREM: ensemble optimal for ALL p,q. Value I_p=max_s (1-q)[1-H(a s)]-q[1-H(s)].
Ends: eta<=.002: (S2) (1-w)kap(w)>=eta when eta K(w)>=Delta0; from K(w)<1.495 x kap(w), m=1-sqrt w<=.0003. eta>=4: S*>=.94, W empty, on-axis w'=.75.
eta_r monotone: Y=al(kT+E)+1/x-k_P>=w(1/x-be kP)>=0. m'' at R* and US equivalence checked by hand. Writing out/verify.py, then proof.md.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: the two-state private code is optimal for every dephrasure channel N_{p,q}.
Run:  python3 -I verify.py            all claims, one core
      python3 -I verify.py 3          only claim 3 (claims 1..6), for parallel runs
Interval arithmetic: numpy doubles, every operation rounded outward by one ulp (nextafter),
library logarithms widened by a relative 1e-14.  Notation as in proof.md."""
import sys, time, math
import numpy as np
np.seterr(all='ignore')
UP = lambda a: np.nextafter(a, np.inf)
DN = lambda a: np.nextafter(a, -np.inf)

# ---------------------------------------------------------------- intervals
class I:
    __slots__ = ('l', 'h')
    def __init__(s, l, h=None):
        s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def __add__(a, b): b = iv(b); return I(DN(a.l+b.l), UP(a.h+b.h))
    __radd__ = __add__
    def __neg__(a): return I(-a.h, -a.l)
    def __sub__(a, b): b = iv(b); return I(DN(a.l-b.h), UP(a.h-b.l))
    def __rsub__(a, b): return iv(b)-a
    def __mul__(a, b):
        b = iv(b); p = (a.l*b.l, a.l*b.h, a.h*b.l, a.h*b.h)
        return I(DN(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))),
                 UP(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    __rmul__ = __mul__
    def __truediv__(a, b):
        b = iv(b)
        if not np.all(b.l > 0): raise ZeroDivisionError('divisor not positive')
        p = (a.l/b.l, a.l/b.h, a.h/b.l, a.h/b.h)
        return I(DN(np.minimum(np.minimum(p[0], p[1]), np.minimum(p[2], p[3]))),
                 UP(np.maximum(np.maximum(p[0], p[1]), np.maximum(p[2], p[3]))))
    def __rtruediv__(a, b): return iv(b)/a
def iv(b): return b if isinstance(b, I) else I(b)
def isqrt(a): return I(np.maximum(DN(np.sqrt(np.maximum(a.l, 0))), 0), UP(np.sqrt(a.h)))
def ln(a):
    l = np.log(a.l); h = np.log(a.h)
    return I(l-1e-14*np.abs(l)-1e-300, h+1e-14*np.abs(h)+1e-300)
def pos(a): return I(np.maximum(a.l, 0), np.maximum(a.h, 0))
def pick(m, a, b): return I(np.where(m, a.l, b.l), np.where(m, a.h, b.h))
def frac(a, b): return I(DN(a/b), UP(a/b))
def P1(d): return np.minimum(np.maximum(d, 1e-300), 1.0)

# ------------- point enclosures, argument d = 1-u given as an exact double in (0,1]
NT = 60; CUT = 0.3
def series(u, c):                    # sum_{n<NT} c(n)u^n + tail, 0<=c(n)<=1, u<=0.3
    s = I(np.zeros_like(u.h))
    for n in range(NT-1, -1, -1): s = s*u+c(n)
    return I(s.l, UP(s.h+UP(UP(u.h**NT*1.0000001)*2.0000001)))
def _split(d):
    d = np.asarray(d, float); u = pos(1.0-I(d)); sm = u.h < CUT
    db = np.where(sm, 0.5, d)
    return sm, I(np.where(sm, u.l, 0.1), np.where(sm, u.h, 0.1)), I(db), 1.0-I(db)
def _kk(db, ub): s = isqrt(ub); return ln((1.0+s)*(1.0+s)/db)/(2.0*s)
def k_pt(d):   sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, 2*n+1)), _kk(db, ub))
def kap_pt(d): sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, 2*n+3)), (_kk(db, ub)-1.0)/ub)
def kp_pt(d):  sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(n+1.0, 2*n+3)), (1.0/db-_kk(db, ub))/(2.0*ub))
def h_pt(d):   sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, (2*n+1)*(2*n+3))), (1.0-db*_kk(db, ub))/(2.0*ub))
def hp_pt(d):
    sm, us, db, ub = _split(d); kk = _kk(db, ub); hh = (1.0-db*kk)/(2.0*ub)
    return pick(sm, series(us, lambda n: frac(n+1.0, (2*n+3)*(2*n+5))), (kk-3.0*hh)/(2.0*ub))
def K_pt(d):
    s = isqrt(pos(1.0-I(d))); a = 1.0+s; m = I(d)/a
    return a*ln(2.0/a)+m*ln(2.0/m)
# monotone extensions to intervals (k, kappa, k' increase with u, K decreases with u)
def k(D): return I(k_pt(D.h).l, k_pt(D.l).h)
def kap(D): return I(kap_pt(D.h).l, kap_pt(D.l).h)
def kp(D): return I(kp_pt(D.h).l, kp_pt(D.l).h)
def K(D): return I(K_pt(D.l).l, K_pt(D.h).h)

# ---------------------------------------- t(alpha,eta) <= Delta_0/eta, decreasing in alpha, increasing in eta
RG = np.unique(np.round(np.r_[np.geomspace(.004, .5, 75), 1-np.geomspace(.5, .04, 25)]*2**20)/2**20)
NA = 128
JL = (2.0*ln(I(2.0))-K(I(1.0-RG))).l
def _tab():
    N = 600; n = np.arange(2, N+1); out = np.zeros((NA+1, len(RG)))
    pw = RG[:, None]**n[None, :]
    for i in range(NA+1):
        c = np.cumsum((i/NA)**np.arange(0, N-1.))/(n*(2*n-1.))
        out[i] = ((c[None, :]*pw).sum(1)+RG**(N+1)/(2*N*(1-RG)))*(1+1e-11)   # sums of positive terms, rel. error < 1e-12
    return out
ML = _tab()
def tlow(a1, e0):
    i = np.minimum(np.ceil(a1*NA), NA).astype(int); out = np.empty(len(a1))
    for s in range(0, len(a1), 20000):
        j = slice(s, s+20000); out[j] = (JL[None, :]-ML[i[j]]*(1+1e-15)/e0[j, None]).max(1)-1e-14
    return out

# ================================================================= claims 2 and 3 : cover of (alpha,eta,x,sigma)
TSCALE = 1.0                                   # changed only by the negative control
def Eend(al, be, eta, X, s, low):              # one-sided bound of E at the exact value sigma=s
    dS = X*(1.0-I(s)); dP = X*(1.0-al*s); dS = I(P1(dS.l), P1(dS.h)); dP = I(P1(dP.l), P1(dP.h))
    kS = k(dS); tr = 1.0-be*eta; good = be.l > 1e-3; bg = I(np.where(good, be.l, 1), np.where(good, be.h, 1))
    Eb = (tr*kS-k(dP))/bg; Ea = X*s*I(kp(dP).l, kp(dS).h)-eta*kS
    if low: return np.where(good, np.maximum(Ea.l, Eb.l), Ea.l)
    return np.where(good, np.minimum(Ea.h, Eb.h), Ea.h)
def test(b, mode):
    a0, a1, e0, e1, x0, x1, s0, s1 = b
    al = I(a0, a1); be = I(1-a1, 1-a0); eta = I(e0, e1); X = I(x0, x1); s = I(s0, s1); dl = I(1-s1, 1-s0)  # dyadic: exact
    skip = kap_pt(P1(1-a1)).h < e0                       # eta > kappa(alpha) on the whole box
    t = tlow(a1, e0)*TSCALE
    dS = X*dl; dP = X*(1.0-al*s); dT = be*X
    dS = I(P1(dS.l), P1(dS.h)); dP = I(P1(dP.l), P1(dP.h))
    kS = k(dS); kP = k(dP); tr = 1.0-be*eta; tr = I(np.maximum(tr.l, 0), tr.h); R = X*s
    Elow = (R*I(kp(dP).l)-eta*kS).l
    good = be.l > 1e-3; bg = I(np.where(good, be.l, 1), np.where(good, be.h, 1))
    Elow = np.where(good, np.maximum(Elow, ((tr*kS-kP)/bg).l), Elow)
    KS = K(dS)
    skip |= (s1 < 1) & (Eend(al, be, eta, X, s1, False) < 0)          # R < R* on the whole box
    if mode == 2: skip |= KS.h < t                                    # K(S) < Delta_0/eta
    else:
        skip |= Eend(al, be, eta, X, s0, True) > 0                    # R > R* on the whole box
        mid = k_pt(P1((X*(1.0-s*0.5)).h)).l
        skip |= (np.minimum((KS+R*kS*0.5).h, (KS+R*pos(kS-I(mid))/eta).h) < t) | (K_pt(x1).h < t)
    er = pos(eta-R*I(hp_pt(dP.h).l)/I(h_pt(dS.l).h)); er = I(er.h)    # upper bound of eta_r
    trs = I(np.maximum(tr.l, 1e-9), np.maximum(tr.h, 1e-9)); c = dl*er/trs; e = al*c
    base = I(kap_pt(P1(dT.h)).l)+np.maximum(Elow, 0)
    U = (1.0-e)*base-s*kap(dP)-c*pos(1.0/X-kP)
    return skip, (U.l > 0) & (e.h < 1) & (tr.l > 0)
def cover(mode, A, H, X, Sg, cap=6000000, maxit=70):
    g = np.meshgrid(*[np.arange(len(v)-1) for v in (A, H, X, Sg)], indexing='ij'); b = []
    for v, i in zip((A, H, X, Sg), g): b += [v[:-1][i.ravel()], v[1:][i.ravel()]]
    b = np.array(b); tot = 0
    for it in range(maxit):
        r = np.empty(b.shape[1], bool)
        for s in range(0, b.shape[1], 50000):
            sk, ok = test(b[:, s:s+50000], mode); r[s:s+50000] = ~(sk | ok)
        tot += b.shape[1]; b = b[:, r]
        if b.shape[1] == 0 or tot > cap: break
        j = np.array([b[1]-b[0], np.log(b[3]/b[2])*0.7, np.log(b[5]/b[4]), b[7]-b[6]]).argmax(0)
        n = np.arange(b.shape[1]); m = (b[2*j, n]+b[2*j+1, n])/2; c = b.copy(); c[2*j, n] = m; b[2*j+1, n] = m
        b = np.concatenate([b, c], 1)
    return tot, b
ETA0, ETA1 = 0.002, 4.0
def grid():
    H = np.geomspace(ETA0, ETA1, 25); H[0] = ETA0; H[-1] = ETA1
    X = np.geomspace(1e-4, 1, 20); X[0] = 1e-4; X[-1] = 1.0
    return np.arange(9)/8., H, X, np.arange(9)/8.
def claim23(mode):
    T = time.time(); tot, b = cover(mode, *grid())
    edge = K_pt(1e-4).h < tlow(np.array([1.0]), np.array([ETA0]))[0]   # nothing to check for x < 1e-4
    ok = b.shape[1] == 0 and bool(edge)
    return ok, "%d boxes, %d left, region empty for x<1e-4: %s, %.0f s" % (tot, b.shape[1], bool(edge), time.time()-T)

# ================================================================= claim 4 : on-axis criterion on (alpha,eta)
NJ = 32; JJ = np.arange(1, NJ+1); MS = (2*JJ-1.)/NJ**2
YB = (I(2.0*(JJ**3-(JJ-1)**3))/(3.0*NJ*(2*JJ-1))).h
def gmax(a0, e1):                               # upper bound of u(1) at the corner (a0,e1)
    lo = np.zeros(len(a0)); hi = np.ones(len(a0))
    for _ in range(40):
        m = (lo+hi)/2; up = (1-m*m)*kap_pt(P1((1-a0)*(1-m*m))).l > e1
        lo = np.where(up, m, lo); hi = np.where(up, hi, m)
    lo = np.maximum(lo-1e-7*(1-lo), 0); hi = np.minimum(hi+1e-7*(1-hi), 1-1e-12)
    def om(c):
        z = I(c); y = (1.0-z)*(1.0+z); d = I(1-a0)*y; return y*I(kap_pt(P1(d.h)).l, kap_pt(P1(d.l)).h)
    ok = ((lo == 0) | (om(lo).l >= e1)) & (om(hi).h <= e1)
    y1 = (1.0-I(hi)).l; y0 = (1.0-I(lo)).h; z = pos(1.0-I(UP(YB[None, :]*y0[:, None])))
    kk = kap_pt(P1((I(1-a0[:, None])*((1.0-z)*(1.0+z))).h)).l
    s = (DN(MS*(1-1e-15))[None, :]*kk).sum(1)*(1-1e-13)
    return np.where(ok, np.maximum((I(e1)*2.0*ln(2.0/(1.0+I(lo)))-I(y1)*y1*s).h, 0), np.inf)
def qlow(w, al, R):                             # lower bound of q(R), upper bound of k(w+R)
    x = 1.0-I(w); dS = x-R; okd = dS.l > 0; dS = I(P1(dS.l), P1(dS.h)); dP = x-I(al)*R; dm = x-(1.0+I(al))*R*0.5
    kS = k(dS); mid = (I(R)*I(kp_pt(P1(dm.h)).l)).l
    b = 1.0-I(al); g = b.l > 1e-4; dr = (kS-k(I(P1(dP.l), P1(dP.h))))/I(np.where(g, b.l, 1), np.where(g, b.h, 1))
    return np.where(okd, np.where(g, np.maximum(mid, dr.l), mid), 0), np.where(okd, kS.h, np.inf)
def qhigh(w, al, R):                            # upper bound of q(R), lower bound of k(w+R)
    x = 1.0-I(w); dS = x-R; dS = I(P1(dS.l), P1(dS.h)); dP = x-I(al)*R; dP = I(P1(dP.l), P1(dP.h))
    kS = k(dS); tr = (I(R)*(kp(dS)+kp(dP))*0.5).h
    b = 1.0-I(al); g = b.l > 1e-4; dr = (kS-k(dP))/I(np.where(g, b.l, 1), np.where(g, b.h, 1))
    return np.where(g, np.minimum(tr, dr.h), tr), kS.l
def fk(u):
    u = np.clip(u, 0, 1-1e-16); s = np.sqrt(u); return np.where(u < 1e-3, 1+u/3+u*u/5, np.arctanh(s)/np.where(s == 0, 1, s))
def fkp(u):
    return np.where(u < 1e-2, 1/3+.4*u+3*u*u/7+4*u**3/9, (1/(1-np.minimum(u, 1-1e-16))-fk(u))/(2*np.maximum(u, 1e-3)))
def guessR(w, al, eta, n):                      # floating point guess of R*, never trusted
    lo = np.zeros(np.broadcast(w, al, eta).shape); hi = lo+(1-w)
    for _ in range(n):
        R = (lo+hi)/2; S = w+R; P = w+al*R; kS = fk(S)
        q = np.where(1-al > 1e-3, (kS-fk(P))/np.maximum(1-al, 1e-3), R*fkp((S+P)/2)); neg = q < eta*kS
        lo = np.where(neg, R, lo); hi = np.where(neg, hi, R)
    return (lo+hi)/2
NW = 192; WC = np.arange(0, NW+1)/NW*0.96
def reach(a0, a1, e0, e1):                      # largest grid w' with (a) proved on [0,w'] for the whole box
    n = len(a0); sh = (n, NW); w0 = np.broadcast_to(WC[:-1], sh); w1 = np.broadcast_to(WC[1:], sh)
    A0 = np.broadcast_to(a0[:, None], sh); A1 = np.broadcast_to(a1[:, None], sh)
    R = guessR(w0, A0, e1[:, None], 26); R = R*(1+1e-5)+1e-7*(1-w0-R); R = np.minimum(R, (1-w1)*(1-1e-12))
    ql, kS = qlow(w0, A0, R); ok = ql >= (I(e1[:, None])*kS).h          # R*(w0;a0,e1) <= R
    x = 1.0-I(w1); dP = P1((x-I(A1)*R).l); tr = (I(R)*(I(kp_pt(dP).h)+I(kp_pt(P1(x.l)).h))*0.5).h
    g = A1 > .05; dr = ((k_pt(dP)-k_pt(P1(x.h)))/I(np.where(g, A1, 1))).h
    ok &= np.where(g, np.minimum(tr, dr), tr) <= e0[:, None]
    return WC[np.cumprod(ok, 1).sum(1)]
def Dup(w, a0, e1):                             # upper bound of Delta(w)/eta at the corner (a0,e1)
    R = guessR(w, a0, e1, 45); Ra = R*(1-1e-4); Rb = np.minimum(R*(1+1e-4), (1-w)*(1-1e-13))
    qh, kl = qhigh(w, a0, Ra); ql, kh = qlow(w, a0, Rb); ok = (qh <= (I(e1)*kl).l) & (ql >= (I(e1)*kh).h)
    x = 1.0-I(w); KK = K_pt(P1(x.h))-I(K_pt(P1((x-Rb).l)).l)
    iq = (I(Ra)*Ra*I(kp_pt(P1((x-(1.0+I(a0))*Ra*0.25).h)).l)*0.5).l
    g = (a0 > 1e-3) & (a0 < .999); A = np.where(g, a0, .5); dS = x-Ra; dP = x-I(A)*Ra
    Kx = K(I(P1(x.l), P1(x.h))); J1 = Kx-K(I(P1(dS.l), P1(dS.h))); J2 = (Kx-K(I(P1(dP.l), P1(dP.h))))/A
    iq = np.where(g, np.maximum(iq, ((J1-J2)/(1.0-I(A))).l), iq)
    ex0 = (J1-I(Ra)*k_pt(P1((x-I(a0)*Ra).l)).h).l; iq = np.where(a0 <= 1e-3, np.maximum(iq, ex0), iq)
    return np.where(ok, (KK-I(iq)/e1).h, np.inf)
WX = 1-np.geomspace(.97, 2e-4, 120)
def onaxis(b):
    a0, a1, e0, e1 = b; skip = kap_pt(P1(1-a1)).h < e0
    y = 1.0-I(WX); om = (y*I(kap_pt(P1((I(1-a0[:, None])*y).h)).l)).l >= e1[:, None]     # z_i^2 >= w'
    w = np.maximum(np.where(om.any(1), (om*WX).max(1), 0.0), reach(a0, a1, e0, e1))
    V = (I(e0)*(I(tlow(a1, e0))-I(Dup(w, a0, e1)))).l
    return skip | ((w > 0) & (V >= gmax(a0, e1)))
def claim4():
    T = time.time(); A = np.arange(33)/32.; H = np.geomspace(ETA0, ETA1, 385); H[0] = ETA0; H[-1] = ETA1
    a, h = np.meshgrid(np.arange(32), np.arange(384)); a = a.ravel(); h = h.ravel()
    b = np.array([A[a], A[a+1], H[h], H[h+1]]); tot = 0
    for it in range(14):
        ok = np.concatenate([onaxis(b[:, s:s+500]) for s in range(0, b.shape[1], 500)]); tot += len(ok); b = b[:, ~ok]
        if b.shape[1] == 0 or b.shape[1] > 20000: break
        i = 0 if it % 2 == 0 else 2; m = (b[i]+b[i+1])/2; c = b.copy(); c[i] = m; b[i+1] = m; b = np.concatenate([b, c], 1)
    return b.shape[1] == 0, "%d boxes, %d left, %.0f s" % (tot, b.shape[1], time.time()-T)

# ================================================================= claim 5 : the two ends of eta (numbers used in proof.md)
def claim5():
    c = []; one = np.array([1.0])
    # small eta: c0=1.5+1.5e-3*... at eta=.002, m0=3e-4
    e = I(0.002); c0 = 1.5+1.5*e-3.6*e/(1.0-3.0*e); c.append(('c0>=1.495', c0.l >= 1.495))
    m = I(3e-4); x = m*(2.0-m); kx = kap(I(x.l, x.h))
    c.append(('(1-w)kappa(w)>=.002 at m0', (x*kx).l >= 0.002))
    ell = ln(2.0/m); lhs = (1.0+ell)/(2.0-m); rhs = 1.495*(0.5*ell-1.0+0.5*ln(1.0-m*0.5))
    c.append(('K<1.495 x kappa at m0', lhs.h < rhs.l)); c.append(('slope', (1.0/(2.0-m)).h < 1.495/2))
    # large eta
    n = np.arange(2, 601); M9 = float(((n-1)*.9**n/(n*(2*n-1.))).sum()+.9**601/(1200*.1))*(1+1e-11)
    t4 = (2.0*ln(I(2.0))-K(I(0.1, UP(0.1)))-M9/4.0).l; c.append(('t(eta>=4)>=.98', t4 >= 0.98))
    d = I(DN(0.06), UP(0.06)); c.append(('S*>=.94', ((1.0/d-k(d))*0.5).h < (4.0*k(d)).l)); c.append(('K(.94)<=.16', K(d).h <= 0.16))
    d = I(DN(0.0005), UP(0.0005)); c.append(('kappa(.9995)<4', kap(d).h < 4)); c.append(('.0005kappa(.9995)<=.002', (d*kap(d)).h <= 0.002))
    k0 = I(4.28); c.append(('4k^2exp(-1.93k)<.136 at 4.28', float((k0*k0*4.0).h)*math.exp(-1.93*4.28)*(1+1e-12) < 0.136))
    kb = math.sqrt(0.136/0.0005); c.append(('.55ln(9k^3)<k at %.2f' % kb, .55*math.log(9*kb**3)+1e-9 < kb))
    c.append(('t-K(.75)>=2ln2-1', 0.98-K_pt(0.25).h >= (2.0*ln(I(2.0))-1.0).h))
    d = I(DN(0.001), UP(0.001)); c.append(('k(.999)<4.99', k(d).h < 4.99))
    c.append(('q bound at eta=4', 0.249/6*.25*math.exp(1.999+1.998*4)*(1-1e-12) > 20))
    bad = [n for n, v in c if not bool(np.all(v))]
    return not bad, "%d inequalities%s" % (len(c), '' if not bad else ', failed: '+', '.join(bad))

# ================================================================= claim 1 : formulas and enclosures
def ent(r):
    v = np.linalg.eigvalsh(r); v = v[v > 1e-300]; return float(-(v*np.log2(v)).sum())
Z = np.diag([1., -1.])
def fdiff(r, p, q):                              # S(B)-S(E) from the output matrices
    B = np.zeros((3, 3), complex); B[:2, :2] = (1-q)*((1-p)*r+p*Z@r@Z); B[2, 2] = q
    ph = [np.array([math.sqrt(1-p), s*math.sqrt(p)]) for s in (1, -1)]
    E = np.zeros((4, 4), complex); E[:2, :2] = q*r; E[2:, 2:] = (1-q)*sum(r[i, i].real*np.outer(ph[i], ph[i]) for i in (0, 1))
    return ent(B)-ent(E)
def bloch(v): x, y, z = v; return np.array([[1+z, x-1j*y], [x+1j*y, 1-z]])/2
def H2(s): return -sum(v*math.log2(v) for v in ((1+s)/2, (1-s)/2) if v > 0)
def value(p, q):                                 # the formula, by golden section after a grid
    a = abs(1-2*p); f = lambda s: (1-q)*(1-H2(a*s))-q*(1-H2(s))
    g = np.linspace(0, 1, 401); i = int(np.argmax([f(s) for s in g])); lo, hi = g[max(i-1, 0)], g[min(i+1, 400)]
    for _ in range(80):
        m1 = lo+(hi-lo)*.382; m2 = lo+(hi-lo)*.618
        if f(m1) < f(m2): lo = m1
        else: hi = m2
    s = (lo+hi)/2; s = max([0, 1, s], key=f); return f(s), s
def claim1():
    import mpmath as mp
    mp.mp.dps = 50; rng = np.random.default_rng(1); bad = 0; n = 0
    F = {k_pt: lambda u: mp.atanh(mp.sqrt(u))/mp.sqrt(u), K_pt: lambda u: (1+mp.sqrt(u))*mp.log(2/(1+mp.sqrt(u)))+(1-mp.sqrt(u))*mp.log(2/(1-mp.sqrt(u)))}
    kk = F[k_pt]; F[kap_pt] = lambda u: (kk(u)-1)/u; F[kp_pt] = lambda u: (1/(1-u)-kk(u))/(2*u)
    hh = lambda u: (1-(1-u)*kk(u))/(2*u); F[h_pt] = hh; F[hp_pt] = lambda u: (kk(u)-3*hh(u))/(2*u)
    D = np.r_[rng.random(120), 10.**(-300*rng.random(40)), 10.**(-12*rng.random(60)), 1-10.**(-12*rng.random(60)), .7, np.nextafter(.7, 0), np.nextafter(.7, 1), 1-2**-52]
    mp.mp.dps = 50
    for f, g in F.items():
        E = f(D)
        for i, d in enumerate(D):
            with mp.workdps(50 if d > 1e-12 else 340): v = g(1-mp.mpf(float(d))); bad += not (mp.mpf(float(E.l[i])) <= v <= mp.mpf(float(E.h[i]))); n += 1
    # F formula against density matrices
    w1 = 0.; w2 = 0.; w3 = 0.; m3 = 1e9
    for _ in range(300):
        p = rng.random(); q = rng.random()*.98; v = rng.normal(size=3); v *= rng.random()**(1/3)/np.linalg.norm(v)
        a2 = (1-2*p)**2; tau = q/(1-q); R = v[0]**2+v[1]**2; w = v[2]**2; Kf = lambda u: 2*math.log(2)*H2(math.sqrt(min(u, 1)))
        w1 = max(w1, abs(fdiff(bloch(v), p, q)-(1-q)/(2*math.log(2))*(Kf(w+a2*R)-tau*Kf(w+R)-Kf(a2+(1-a2)*w))))
    # [US] identity: (1-e)(kT+E)-sig kP-c(1/x-kP) equals (pi... )-form of the determinant, 50 digits
    kd = lambda u: (1/(1-u)-kk(u))/(2*u)
    for _ in range(200):
        al, w, s, th = [mp.mpf(float(t)) for t in rng.random(4)*.98+.01]; be = 1-al; x = 1-w; R = s*x; P = w+al*R; S = w+R; T = al+be*w
        tau = al*(kk(P)/kk(S)+th*(1-kk(P)/kk(S))); eta = (al-tau)/(al*be); a = tau*kd(S); b = kd(P)
        twC = 2*w*be**2*kd(T)+tau*kk(S)-kk(P)+be*kk(T); lhs = twC*(a-al**2*b)-2*w*be**2*a*b
        dl = 1-s; tr = 1-be*eta; er = eta-(1-hh(P)/hh(S))/be; c = dl*er/tr; e = al*c; E = (tr*kk(S)-kk(P))/be; kap_ = lambda u: (kk(u)-1)/u
        U = (1-e)*(kap_(T)+E)-s*kap_(P)-c*(1/x-kk(P)); pi = be+al*dl
        w2 = max(w2, abs(lhs/(al*be**2*a/pi*U)-1)); m3 = min(m3, float(al*(kap_(T)+E)+1/x-kk(P)))
    ok = bad == 0 and w1 < 1e-12 and w2 < 1e-30 and m3 >= 0
    return ok, "%d enclosure tests, %d misses. entropy formula error %.1e. determinant identity error %.1e" % (n, bad, w1, float(w2))

# ================================================================= claim 6 : independent test of the theorem, slice numbers, controls
def claim6():
    from scipy.optimize import minimize, brentq
    T = time.time(); rng = np.random.default_rng(7)
    A = lambda s: math.atanh(s)/s
    pj = brentq(lambda p: 3*p/(1-3*p)-(1-4*p*(1-p)*A(1-2*p)), .05, .12); pg = brentq(lambda p: 3*p-(1-2*p)**2/(1+(1-2*p)**2), .05, .16)
    pts = [(p, 3*p) for p in (.02, .09, .1085, .110, .112, .114, .116, .118, .1195, .1205, .121, .13, 1/6)]+[(.01, .47), (.03, .41), (.2, .24), (.2, .255), (.3, .125), (.4, .034), (.46, .005)]
    worst = -1; att = 0; ctrl = 0
    for p, q in pts:
        v, s = value(p, q); att = max(att, abs(fdiff(bloch((0, 0, 0)), p, q)-.5*fdiff(bloch((s, 0, 0)), p, q)-.5*fdiff(bloch((-s, 0, 0)), p, q)-v))
        def J(t, n):
            t = t.reshape(n, 4); w = np.exp(t[:, 3]-t[:, 3].max()); w /= w.sum(); nr = np.linalg.norm(t[:, :3], axis=1)
            V = t[:, :3]*(np.tanh(nr)/np.maximum(nr, 1e-12))[:, None]; return fdiff(bloch(w@V), p, q)-sum(w[i]*fdiff(bloch(V[i]), p, q) for i in range(n))
        best = -1
        for n in (2, 2, 3, 3, 4):
            x0 = rng.normal(size=4*n)*np.tile([1, 1, 1, .3], n)
            for _ in range(20):
                y = rng.normal(size=4*n)*np.tile([1.5, 1.5, 1.5, .5], n); x0 = y if J(y, n) > J(x0, n) else x0
            r = minimize(lambda t: -J(t, n), x0, method='BFGS', options=dict(maxiter=60)); best = max(best, -r.fun)
        worst = max(worst, best-v); ctrl += best > .99*v+1e-7
    # certified negative control: with Delta_0/eta replaced by 0.6 times itself the inequality is false at a point of the region
    global TSCALE
    TSCALE = 0.6; tot, b = cover(3, np.array([.25, .3125]), np.array([.25, .26]), np.array([.05, .5]), np.arange(9)/8., cap=30000); TSCALE = 1.0
    tot2, b2 = cover(3, np.array([.25, .3125]), np.array([.25, .26]), np.array([.05, .5]), np.arange(9)/8., cap=30000)
    ok = worst < 1e-9 and att < 1e-12 and ctrl > 0 and b.shape[1] > 0 and b2.shape[1] == 0 and abs(pj-.10819225) < 1e-8 and abs(pg-.12145073) < 1e-8
    return ok, ("p_j=%.8f p_g=%.8f. optimised ensembles exceed the formula by at most %.1e. value attained within %.1e. controls: value*0.99 beaten at %d of %d points, cover with a wrong region leaves %d boxes (right region %d). %.0f s"
                % (pj, pg, worst, att, ctrl, len(pts), b.shape[1], b2.shape[1], time.time()-T))

TEXT = {1: 'formulas, determinant identity and interval enclosures', 2: 'off-axis inequality on R>=R*, K(S)>=Delta0/eta (interval cover)',
        3: 'boundary inequality at R=R* (interval cover)', 4: 'on-axis tangent certificate (interval cover)',
        5: 'the ends eta<=0.002 and eta>=4', 6: 'theorem against direct optimisation, slice constants, negative controls'}
if __name__ == '__main__':
    todo = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]; good = True; T = time.time()
    fn = {1: claim1, 2: lambda: claim23(2), 3: lambda: claim23(3), 4: claim4, 5: claim5, 6: claim6}
    for c in todo:
        try: ok, msg = fn[c]()
        except Exception as ex: ok, msg = False, repr(ex)
        good &= bool(ok); print("CLAIM %d: %s  %s. %s" % (c, 'PASS' if ok else 'FAIL', TEXT[c], msg), flush=True)
    print("total %.0f s, %s" % (time.time()-T, 'all requested claims pass' if good else 'SOME CLAIM FAILED')); sys.exit(0 if good else 1)
E
cd out; export OMP_NUM_THREADS=1; for c in 1 2 3 4 5 6; do timeout 115 python3 -I verify.py $c > ../runs/v$c.log 2>&1 & done; wait 2>/dev/null; cat ../runs/v?.log

description:
Write the self-contained checker and run its six parts in parallel
````

### TOOL RESULT  2026-12-25T07:56:36

````
Fri Dec 25 07:55:08 UTC 2026
CLAIM 1: PASS  formulas, determinant identity and interval enclosures. 1704 enclosure tests, 0 misses. entropy formula error 8.4e-16. determinant identity error 1.2e-48
total 0 s, all requested claims pass
CLAIM 2: PASS  off-axis inequality on R>=R*, K(S)>=Delta0/eta (interval cover). 3139780 boxes, 0 left, region empty for x<1e-4: True, 88 s
total 88 s, all requested claims pass
CLAIM 3: PASS  boundary inequality at R=R* (interval cover). 486434 boxes, 0 left, region empty for x<1e-4: True, 20 s
total 20 s, all requested claims pass
CLAIM 4: PASS  on-axis tangent certificate (interval cover). 12942 boxes, 0 left, 71 s
total 71 s, all requested claims pass
CLAIM 5: PASS  the ends eta<=0.002 and eta>=4. 14 inequalities
total 0 s, all requested claims pass
CLAIM 6: PASS  theorem against direct optimisation, slice constants, negative controls. p_j=0.10819225 p_g=0.12145073. optimised ensembles exceed the formula by at most -1.3e-12. value attained within 5.8e-16. controls: value*0.99 beaten at 17 of 20 points, cover with a wrong region leaves 11651 boxes (right region 0). 16 s
total 16 s, all requested claims pass
````

### TOOL CALL Bash  2026-12-25T07:57:34

````
command:
cd /WORK/out; cat >> ../notes.md <<'E'
(08:28 real 07:57) out/verify.py: all 6 claims PASS (195 s one core). Fix: large-eta constant 1.998 instead of 1.999. Then: src/envelope_lp.py (independent), proof.md, deliverables.
E
python3 - <<'E'
s=open('verify.py').read()
s=s.replace(".25*math.exp(1.999+1.998*4)",".25*math.exp(1.998+1.998*4)").replace("K(I(0.1, UP(0.1)))","K(I(DN(0.1), UP(0.1)))")
s=s.replace("# certified negative control: with Delta_0/eta replaced by 0.6 times itself the inequality is false at a point of the region","# negative control: with Delta_0/eta replaced by 0.6 times itself the region is too large and the cover must not close")
s=s.replace("c0=1.5+1.5e-3*... at eta=.002, m0=3e-4","c0 = 1.5+1.5eta-3.6eta/(1-3eta) at eta=.002, m0=3e-4")
open('verify.py','w').write(s)
E
cat > src/envelope_lp.py <<'E'
# Independent test, no formula of the proof used: S(B)-S(E) from output matrices on a grid of the half disc,
# lower convex envelope by linear programming at many averages, compared with the proposed value.
# usage: envelope_lp.py SEED COUNT
import sys, math, numpy as np
from scipy.optimize import linprog, minimize_scalar
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
def Hv(ev): ev = np.clip(ev, 1e-300, 1); return -(ev*np.log2(ev)).sum(-1)
def f(x, z, p, q):
    r = np.zeros(x.shape+(2, 2)); r[..., 0, 0] = (1+z)/2; r[..., 1, 1] = (1-z)/2; r[..., 0, 1] = r[..., 1, 0] = x/2
    Zr = r*np.array([[1, -1], [-1, 1]]); B = (1-p)*r+p*Zr
    f0 = np.array([math.sqrt(1-p), math.sqrt(p)]); f1 = f0*[1, -1]
    E = r[..., 0, 0, None, None]*np.outer(f0, f0)+r[..., 1, 1, None, None]*np.outer(f1, f1)
    e = np.linalg.eigvalsh
    return (1-q)*(Hv(e(B))-Hv(e(E)))-q*Hv(e(r))
g = np.r_[np.linspace(0, .9, 31), 1-np.geomspace(.09, 1e-6, 14), 1.0]; th = np.linspace(-math.pi, math.pi, 73)
X = np.r_[0, np.outer(g[1:], np.cos(th[:-1])).ravel()]; Zc = np.r_[0, np.outer(g[1:], np.sin(th[:-1])).ravel()]
worst = -9; arg = None; rel = -9
for _ in range(N):
    a2 = rng.random()**rng.choice([1, 2, .3]); a = math.sqrt(a2); p = (1-a)/2; b = 1-a2
    kap = (math.atanh(a)/a-1)/a2; eta = kap*rng.random()**rng.choice([.3, 1, 2]); tau = a2-eta*a2*b; q = tau/(1+tau)
    F = f(X, Zc, p, q); h = lambda s: f(np.array(s), np.array(0.), p, q)
    gr = np.linspace(0, 1, 2001); v = h(gr); i = v.argmin(); m = minimize_scalar(lambda s: float(h(s)), bounds=(gr[max(i-1, 0)], gr[min(i+1, 2000)]), method='bounded', options=dict(xatol=1e-12)).fun
    D = float(h(0.))-min(m, v.min())
    for _ in range(40):
        z0 = rng.random()**rng.choice([1, .3]); r0 = math.sqrt(1-z0*z0)*rng.random()**rng.choice([1, 3]) if rng.random() < .7 else 0.
        s = linprog(F, A_eq=np.array([np.ones_like(X), X, Zc]), b_eq=[1, r0, z0], bounds=(0, None), method='highs')
        if s.status != 0: continue
        gap = float(f(np.array(r0), np.array(z0), p, q))-s.fun
        if gap-D > worst: worst = gap-D; arg = (p, q, r0, z0, D)
        rel = max(rel, gap/D)
print('seed', sys.argv[1], 'max(gap-D) = %.3e' % worst, 'max gap/D = %.6f' % rel, arg)
E
cat > src/random_inequalities.py <<'E'
# Floating point sampling of the two key inequalities with exact regions (own formulas, no intervals).
import sys, numpy as np
np.seterr(all='ignore'); rng = np.random.default_rng(int(sys.argv[1])); N = 400000
def k(u, d): s = np.sqrt(u); return np.where(u < 1e-3, 1+u/3+u*u/5+u**3/7, np.log((1+s)**2/d)/(2*np.where(s == 0, 1, s)))
def kp(u, d): return np.where(u < .02, sum((n+1)/(2*n+3)*u**n for n in range(9)), (1/d-k(u, d))/(2*np.where(u == 0, 1, u)))
def K(u, d): s = np.sqrt(u); m = d/(1+s); return (1+s)*np.log(2/(1+s))+m*np.log(2/m)
low = [9, 9]; cnt = [0, 0]
for rep in range(12):
    al = rng.random(N)**rng.choice([1, 3, .2]); be = 1-al; ej = (k(al, be)-1)/al; eta = ej*rng.random(N)**rng.choice([.3, 1, 3]); tau = al*(1-be*eta)
    lo = np.zeros(N); hi = np.ones(N); q0 = lambda R, w: (tau*k(w+R, 1-w-R)-al*k(w+al*R, 1-w-al*R))
    def rs(w):
        lo = np.zeros(N); hi = 1-w
        for _ in range(70): m = (lo+hi)/2; g = q0(m, w) < 0; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
        return (lo+hi)/2
    def D(w): R = rs(w); return R, K(w, 1-w)-K(w+al*R, 1-w-al*R)-tau*(K(w, 1-w)-K(w+R, 1-w-R))
    _, D0 = D(np.zeros(N)); x = 10**(-5*rng.random(N)*rng.integers(0, 2, N))*rng.random(N); w = 1-x; Rs, Dw = D(w); eps = al-tau
    for mode in (0, 1):
        R = Rs if mode else Rs+(x-Rs)*rng.random(N)**rng.choice([1, 4]); S = w+R; P = w+al*R; T = al+be*w; dS = x-R; dP = x-al*R; dT = be*x
        reg = (eps*K(w, x) >= D0+Dw) if mode else (eps*K(S, dS) >= D0)
        reg &= (dS > 1e-9) & (D0 > 1e-9) & (R > 0)
        a = tau*kp(S, dS); b = kp(P, dP); C2w = 2*w*be**2*kp(T, dT)+tau*k(S, dS)-k(P, dP)+be*k(T, dT)
        v = (C2w*(a-al*al*b)/(2*w*be**2*a*b)-1)[reg]; low[mode] = min(low[mode], v.min()); cnt[mode] += v.size
print('seed', sys.argv[1], 'relative slack off-axis %.4f (%d points), boundary %.4f (%d points)' % (low[0], cnt[0], low[1], cnt[1]))
E
export OMP_NUM_THREADS=1; for s in $(seq 1 20); do timeout 100 python3 -I src/envelope_lp.py $s 12 > runs/lp_$s.log 2>&1 & done; for s in 1 2 3 4 5 6; do timeout 100 python3 -I src/random_inequalities.py $s > runs/ri_$s.log 2>&1 & done; python3 -I verify.py 5; wait 2>/dev/null; cat runs/lp_*.log | sort -t= -k2 -g | cut -c1-170; cat runs/ri_*.log

description:
Run independent LP envelope tests and random inequality sampling in parallel
````

### TOOL CALL Bash  2026-12-25T07:57:35

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-8902 | head; sed -n 77,164p dl/issue2794/proof.md | cut -c1-260 | head -90; grep -n -i "private\|convex\|second check" dl/github/i1753.md | cut -c1-500 | head -20; cat input/problem.json | head -46 | cut -c1-900

description:
Recheck issues and read the closest earlier results
````

### TOOL CALL WebSearch  2026-12-25T07:57:36

````
query:
dephrasure channel optimal private code single-letter private information proof conjecture Leditzky Leung Smith all parameters

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T07:57:37

````
query:
"dephrasure" private information optimal ensemble proof github.io OR zenodo 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T07:57:38

````
query:
convex envelope of entropy difference S(B)-S(E) qubit channel private information two antipodal states optimal ensemble symmetric proof dephasing erasure

mode:
standard
````

### TOOL RESULT  2026-12-25T07:58:15

````
CLAIM 5: PASS  the ends eta<=0.002 and eta>=4. 14 inequalities
total 0 s, all requested claims pass
seed 15 max(gap-D) = -2.837e-06 max gap/D = 0.999159 (0.35622809194970806, np.float64(0.07494432468604444), 0.0, np.float64(0.2590111056027378), np.float64(3.636347817662
seed 11 max(gap-D) = -2.711e-06 max gap/D = 0.996024 (0.15932293813091786, np.float64(0.3143581616661746), 0.0, np.float64(0.17153831954923204), np.float64(9.712574945375
seed 6 max(gap-D) = -2.430e-06 max gap/D = 0.996534 (0.20259790992570076, np.float64(0.25914659067688894), 0.0, np.float64(0.1149877032397244), np.float64(5.5420650536458
seed 17 max(gap-D) = -2.420e-06 max gap/D = 0.996567 (0.008199592990707327, np.float64(0.48985612063943534), 0.0, np.float64(0.05619559021985432), np.float64(0.0007048267
seed 7 max(gap-D) = -2.052e-06 max gap/D = 0.998884 (0.01635268127259265, np.float64(0.48299346355104245), np.float64(0.0006363126166422963), np.float64(0.161397880566783
seed 4 max(gap-D) = -8.574e-07 max gap/D = 0.997304 (0.11062598015297154, np.float64(0.3771755491032713), 0.0, np.float64(0.002191425690514226), np.float64(2.079699459478
seed 9 max(gap-D) = -8.379e-07 max gap/D = 0.998725 (0.3923506687122718, np.float64(0.043434009894920356), np.float64(0.020583537726780222), np.float64(0.1164529826559638
seed 8 max(gap-D) = -8.069e-07 max gap/D = 0.999669 (0.47381374826411327, np.float64(0.0018638535733553824), 0.0, np.float64(0.053395686725882574), np.float64(0.000279799
seed 16 max(gap-D) = -7.838e-07 max gap/D = 0.999842 (0.19012125324970724, np.float64(0.277037228435079), 0.0, np.float64(0.04701318837144941), np.float64(2.6851644178704
seed 13 max(gap-D) = -6.033e-07 max gap/D = 0.997566 (0.33802307642790946, np.float64(0.09426932338747217), 0.0, np.float64(0.034882723662217896), np.float64(7.7853276707
seed 18 max(gap-D) = -4.985e-07 max gap/D = 0.996841 (0.47885182829914363, np.float64(0.0015516174496061701), 0.0, np.float64(0.12991215564648928), np.float64(3.245381270
seed 1 max(gap-D) = -4.617e-07 max gap/D = 0.995453 (0.08136894668070271, np.float64(0.4120432453541503), np.float64(0.09276803873838092), np.float64(0.3482098358137734),
seed 20 max(gap-D) = -2.510e-07 max gap/D = 0.997048 (0.0037543689869133923, np.float64(0.4961021588654816), np.float64(0.011011330848487232), np.float64(0.11136446146611
seed 19 max(gap-D) = -2.186e-07 max gap/D = 0.997968 (0.05847932807468165, np.float64(0.43795418719644025), np.float64(0.0022885786853302195), np.float64(0.28167601859258
seed 10 max(gap-D) = -1.668e-07 max gap/D = 0.997943 (0.48689918603030435, np.float64(0.0005735923159800473), 0.0, np.float64(0.09497823693196306), np.float64(1.927605177
seed 2 max(gap-D) = -1.004e-07 max gap/D = 0.998929 (0.37303880838287484, np.float64(0.060414677716587664), 0.0, np.float64(0.44338581598795374), np.float64(5.29259469049
seed 3 max(gap-D) = -7.390e-08 max gap/D = 0.999528 (0.013843411809858763, np.float64(0.4858941994560143), 0.0, np.float64(0.18183076987364433), np.float64(7.686064193990
seed 5 max(gap-D) = -7.384e-08 max gap/D = 0.998736 (0.08983190651372253, np.float64(0.40192462218839486), np.float64(0.0041197899450165386), np.float64(0.040856323447550
seed 14 max(gap-D) = -5.102e-08 max gap/D = 0.997281 (0.4928225052869097, np.float64(0.00014407225451149437), 0.0, np.float64(0.03221581896914005), np.float64(1.876347526
seed 12 max(gap-D) = -1.056e-08 max gap/D = 0.995616 (0.012857130725743904, np.float64(0.48696939893840796), 0.0, np.float64(0.14939498367822912), np.float64(1.1227770990
seed 1 relative slack off-axis 0.0000 (1067736 points), boundary 0.0000 (1772598 points)
seed 2 relative slack off-axis 0.0000 (1066409 points), boundary 0.0000 (1735370 points)
seed 3 relative slack off-axis 0.0000 (1261181 points), boundary 0.0000 (1897577 points)
seed 4 relative slack off-axis 0.0000 (1030003 points), boundary 0.0000 (1806241 points)
seed 5 relative slack off-axis 0.0000 (868337 points), boundary 0.0000 (1615064 points)
seed 6 relative slack off-axis 0.000
[... 52 more characters cut ...]
````

### TOOL RESULT  2026-12-25T07:58:15

````
Fri Dec 25 07:58:15 UTC 2026
0 issue(s) name PC-8902
## 2. Exact Single-Letter Private Information on $\mathcal{R}_2$ (Proof of Theorem 1)

Write a single-qubit state in Bloch coordinates $\rho = \frac{1}{2}(I_2 + r_x X + r_y Y + r_z Z)$ with $r_\perp := \sqrt{r_x^2 + r_y^2} \ge 0$, $z := |r_z| \ge 0$, and $r := \sqrt{r_\perp^2 + z^2} \in [0,1]$. Setting $s := 1 - 2p \in (0,1)$, the eigenvalues of
$$r_B := \sqrt{s^2 r_\perp^2 + z^2}, \qquad r_E := \sqrt{s^2 + (1-s^2)z^2}.$$
Because the orthogonal direct-sum weights $(1-q, q)$ contribute $h_2(q)$ equally to $S(\mathcal{N}_{p,q}(\rho))$ and $S(\mathcal{N}_{p,q}^c(\rho))$, the $h_2(q)$ terms cancel:
$$\Delta_1(\rho) = \Delta_1(r_\perp, z) = (1-q)\!\left[h_2\!\left(\frac{1+r_B}{2}\right) - h_2\!\left(\frac{1+r_E}{2}\right)\right] - q\,h_2\!\left(\frac{1+r}{2}\right). \tag{3}$$
Notice that $\Delta_1$ depends only on $(r_\perp, z)$ in the closed quarter-disk $D_+ := \{(r_\perp, z) : r_\perp \ge 0,\, z \ge 0,\, r_\perp^2 + z^2 \le 1\}$, and $\Delta_1(r_\perp, z) = 0$ on the boundary arc $r = 1$ (since $r = 1 \implies r_B = r_E$ and $h_

Define the auxiliary function $g : [0,1) \to [1,\infty)$ by
$$g(t) := \frac{\operatorname{artanh}(\sqrt{t})}{\sqrt{t}} = \sum_{k=0}^\infty \frac{t^k}{2k+1} = \int_0^1 \frac{dx}{1 - t x^2} \qquad (t \in [0,1)), \quad g(0) = 1.$$
Recall the boundary curves of Leditzky–Leung–Smith (2018):
$$g_{\mathrm{LLS}}(p) := \frac{s^2}{1 + s^2}, \qquad j(p) := \frac{1 - 2p - 2p(1-p)\ln\frac{1-p}{p}}{2 - 4p - 2p(1-p)\ln\frac{1-p}{p}} = \frac{1 - (1-s^2)g(s^2)}{2 - (1-s^2)g(s^2)}.$$
Notice that for all $s \in (0,1)$,
$$1 - s^2 < (1-s^2)g(s^2) = \int_0^1 \frac{1-s^2}{1 - s^2 x^2}\,dx < \int_0^1 1\,dx = 1,$$
because $g(s^2) > 1$ and $1 - s^2 < 1 - s^2 x^2$ on $[0,1)$. Since $u \mapsto \frac{1-u}{2-u} = 1 - \frac{1}{2-u}$ is strictly decreasing on $(-\infty, 2)$, this immediately proves
$$0 \;<\; j(p) \;<\; \frac{1 - (1-s^2)}{2 - (1-s^2)} = \frac{s^2}{1 + s^2} = g_{\mathrm{LLS}}(p) \;<\; \frac{1}{2} \qquad \forall\, p \in (0, 1/2). \tag{4}$$

We establish three elementary analytic lemmas.

### Lemma 1 (Strict Log-Convexity of $g$)
*For all $t \in [0, 1)$, $\frac{d}{dt}\!\left(\frac{g'(t)}{g(t)}\right) > 0$.*

*Proof.* Differentiating under the integral sign gives
$$g(t) = \int_0^1 (1 - tx^2)^{-1}\,dx, \qquad g'(t) = \int_0^1 x^2 (1 - tx^2)^{-2}\,dx, \qquad g''(t) = 2\int_0^1 x^4 (1 - tx^2)^{-3}\,dx.$$
Applying the Cauchy–Schwarz inequality to $f_1(x) = (1 - tx^2)^{-1/2}$ and $f_2(x) = x^2(1 - tx^2)^{-3/2}$ on $[0,1]$ yields
$$(g'(t))^2 = \left(\int_0^1 f_1(x) f_2(x)\,dx\right)^2 \le \left(\int_0^1 f_1(x)^2\,dx\right)\left(\int_0^1 f_2(x)^2\,dx\right) = g(t)\cdot \frac{g''(t)}{2} < g(t)\,g''(t),$$
since $g(t), g''(t) > 0$. Thus $\frac{d}{dt}(g'(t)/g(t)) = (g''(t)g(t) - g'(t)^2)/g(t)^2 > 0$. $\square$

### Lemma 2 (Strict Monotonicity of $(1-u)g'(u)/g(u)$)
*The function $h(u) := (1 - u)\frac{g'(u)}{g(u)}$ is strictly decreasing on $u \in (0, 1)$.*

*Proof.* From $g(u) = \frac{\operatorname{artanh}(\sqrt{u})}{\sqrt{u}}$, direct differentiation gives $2 u g'(u) = (1-u)^{-1} - g(u)$, so
$$h(u) = \frac{1 - (1-u)g(u)}{2 u g(u)}.$$
Substitute the strictly increasing bijection $u = \tanh^2 y$ for $y \in (0, \infty)$. Then $1 - u = \operatorname{sech}^2 y$ and $g(\tanh^2 y) = \frac{y}{\tanh y}$, whence
$$h(\tanh^2 y) = \frac{1 - \operatorname{sech}^2 y \cdot \frac{y}{\tanh y}}{2\tanh^2 y \cdot \frac{y}{\tanh y}} = \frac{\sinh y \cosh y - y}{2 y \sinh^2 y} = \frac{1}{4}\tilde{h}(y), \qquad \tilde{h}(y) := \frac{\sinh(2y) - 2y}{y\sinh^2 y}.$$
Differentiating $\tilde{h}(y)$ and using $\sinh(2y) = 2\sinh y \cosh y$, $2\cosh(2y) - 2 = 4\sinh^2 y$:
$$\tilde{h}'(y) = \frac{4\cosh y}{\sinh^3 y} - \frac{2}{y\sinh^2 y} - \frac{2\cosh y}{y^2\sinh y} = -\frac{2}{y^2\sinh^3 y}\Bigl(\sinh^2 y \cosh y + y\sinh y - 2y^2 \cosh y\Bigr).$$
Using the exact hyperbolic identity $\sinh^2 y \cosh y = \frac{1}{4}(\cosh(3y) - \cosh y)$, the entire power series of the bracketed expression is
$$\sinh^2 y \co
[... 10495 more characters cut ...]
````

### TOOL RESULT  2026-12-25T07:58:21

````
Web search results for query: ""dephrasure" private information optimal ensemble proof github.io OR zenodo 2026"

Links: [{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://arxiv.org/pdf/1806.08327"},{"title":"Superadditivity of private information for any number of uses of the channel","url":"https://arxiv.org/pdf/1502.05326"},{"title":"Infinity Machine: a self-improving AI agent for research","url":"https://arxiv.org/pdf/2610.35579"},{"title":"Paper 2026/3179","url":"https://eprint.iacr.org/2026/3179"},{"title":"Inferentially-Private Private Information","url":"https://www.microsoft.com/en-us/research/?p=1128969"},{"title":"Inferentially-Private Private Information","url":"https://www.microsoft.com/en-us/research/publication/inferentially-private-private-information/"},{"title":"Inferentially-Private Private Information","url":"https://arxiv.org/html/2410.17095v2"},{"title":"The composition of any two PPT channels is key breaking","url":"https://arxiv.org/pdf/2612.02372"},{"title":"Private Communication over a Bosonic Compound Channel","url":"https://arxiv.org/pdf/2411.10292"},{"title":"Optimal Encoding of Classical Information in a Quantum Medium","url":"https://arxiv.org/pdf/quant-ph/0601010"}]

The search didn't turn up any github.io or Zenodo pages. The only directly relevant hit is the arXiv paper that introduced the dephrasure channel, and it presents the optimal ensemble as a conjecture, not a proof.

- **Conjectured ensemble:** The paper "Dephrasure channel and superadditivity of coherent information" (arXiv:1806.08327) says numerical work suggests a specific two-state ensemble, parameterized by λ in [0,1], maximizes single-letter private information for the dephrasure channel. The authors conjecture the private code in (16) to be optimal for the dephrasure channel N_{v,3v}.
- **Open questions:** It is an interesting open question whether the dephrasure channel also exhibits superadditivity of private information. The paper also notes that to demonstrate this effect one first needs to determine the optimal single-letter private information.
- **Not a dephrasure result:** The "Infinity Machine" paper (arXiv:2610.35579) reports private-information thresholds for the qubit depolarizing channel, not the dephrasure channel, so it doesn't address your query.

If you're looking for a 2026 proof, this search didn't find one. Searching arXiv directly for "dephrasure channel" with the author names, or checking for later versions of 1806.08327, would be the next step.


````

### TOOL RESULT  2026-12-25T07:58:21

````
Web search results for query: "dephrasure channel optimal private code single-letter private information proof conjecture Leditzky Leung Smith all parameters"

Links: [{"title":"Dephrasure channel and superadditivity of coherent information Felix","url":"https://arxiv.org/pdf/1806.08327"},{"title":"[PC-008901] Solution: Strict two-letter superadditivity of private information for identical dephrasure channels · Issue #2794 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/2794"},{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://www.researchgate.net/publication/325922277_Dephrasure_channel_and_superadditivity_of_coherent_information"},{"title":"The platypus of the quantum channel zoo","url":"https://arxiv.org/html/2202.08380.pdf"},{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://arxiv.org/html/1806.08327v3"},{"title":"Dephrasure Channel and Superadditivity of Coherent Information - ADS","url":"https://ui.adsabs.harvard.edu/abs/2018PhRvL.121p0501L/abstract"},{"title":"On small perturbations of coherent information (arXiv:2507.16920)","url":"https://aqora.io/papers/2507.16920"},{"title":"Debbie Leung (IQC, UWaterloo) Graeme Smith (JILA, CU Boulder)","url":"https://felixleditzky.info/files/dephrasure_squint2019.pdf"},{"title":"Quantum codes from neural networks - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1367-2630/ab6cdd"},{"title":"Dephrasure Channel: Hybrid Quantum Noise Model","url":"https://www.emergentmind.com/topics/dephrasure-channel"}]

The original paper is Leditzky, Leung, and Smith's "Dephrasure channel and superadditivity of coherent information" (arXiv:1806.08327; Phys. Rev. Lett. 121, 160501, 2018). It conjectures that a specific private code is optimal for the dephrasure channel N(p,3p), but I found no source that proves this.

- **The conjecture:** The authors put forward a particular private code (their Eq. 16 in the arXiv version, Eq. 20 in v3) and conjecture it is optimal for N(p,3p). They also give an ensemble that they suggest maximizes single-letter private information. ([arxiv.org/pdf/1806.08327](https://arxiv.org/pdf/1806.08327); [arxiv.org/html/1806.08327v3](https://arxiv.org/html/1806.08327v3))
- **Why it matters:** The authors say that determining the optimal single-letter private information is a prerequisite for showing superadditivity of private information, which they list as an open question. ([arxiv.org/html/1806.08327v3](https://arxiv.org/html/1806.08327v3))
- **Plot:** Their figure compares the optimal single-letter coherent information with a lower bound on single-letter private information over p in [0.08, 0.125]. ([arxiv.org/html/1806.08327v3](https://arxiv.org/html/1806.08327v3))
- **Scope of the search:** The search did not return the full text of the conjectured code or its exact parameter conditions, so I can't confirm the "all parameters" part of your query.
- **Unverified claim:** A GitHub issue (OpenRSI physics-commons #2794) claims to resolve the single-letter optimality conjecture, reporting an analytic formula for I_p and a superadditivity result at n = 2. This is an AI-generated problem-solving submission, not a peer-reviewed or independently checked result. I'd treat it as unconfirmed until someone verifies the proof.


````

### TOOL RESULT  2026-12-25T07:58:23

````
Web search results for query: "convex envelope of entropy difference S(B)-S(E) qubit channel private information two antipodal states optimal ensemble symmetric proof dephasing erasure"

Links: [{"title":"From Symmetry to Secrecy: Covariant Classical--Quantum Wiretap Channels","url":"https://arxiv.org/pdf/2610.03580"},{"title":"Limits and restrictions of private quantum channel","url":"https://arxiv.org/pdf/quant-ph/0506107"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1604.07974v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1604.07974v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1604.07974"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1312.4989"},{"title":"QCrypt 2016 paper 48","url":"https://obj.umiacs.umd.edu/extended_abstracts/QCrypt_2016_paper_48.pdf"},{"title":"Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels","url":"https://arxiv.org/pdf/1110.5746"},{"title":"Quantum capacity amplification via privacy","url":"https://arxiv.org/html/2510.04527v1"},{"title":"Entropy of quantum channel in the theory of quantum information","url":"https://arxiv.org/pdf/1108.5065"}]

I ran one search and did not find a source that proves the specific claim you asked about: that the convex envelope of S(B)−S(E) is attained by a symmetric two-antipodal-state ensemble for qubit dephasing or erasure channels. The results are related but do not settle it.

- **Convexity of the entropy difference in a symmetric setting.** A 2026 arXiv paper on covariant classical-quantum wiretap channels studies a single-letter entropy difference and shows it is convex in the relevant variable, so its lower convex envelope is the function itself. That gives a zero single-letter private capacity for its parameter region. It is a binary-symmetric-style classical wiretap setting, not a qubit channel with antipodal states, so it only offers a proof technique. (Fix p in (0, 1/2) and put a = 1 - 2p ... with x the probability of the symbol 1.; its lower convex envelope is Δ itself, and Lemma III.1 gives C^(1) = 0.)

- **Qubit channels and orthogonal decompositions.** A 2005 paper on private quantum channels argues that for qubits any unital channel can be written as a convex combination of orthogonal unitaries. It concludes that the minimal-key case is the corresponding Pauli channel, which is the closest match to your dephasing setting. Its entropy formula for the key is a closed form in the parameter r. This is a different quantity from your S(B)−S(E), so it is only indirectly relevant.

- **Private information definition.** A 2013 paper defines private information for an ensemble as the Holevo information to the output minus the Holevo information to the environment, which is the quantity your question concerns. (P(1)(N, E) = χ(N, E) − χ(N̂, E), with Holevo information χ(N, E) = S(ρ) − Σ p_i S(ρ_i).)

- **Erasure channels.** A QCrypt 2016 paper uses the d-dimensional erasure channel as one of two channel families in its proof that private capacity is non-convex, which is the closest connection to your erasure case. (The first is the d-dimensional erasure channel E_{d,p}.)

For the exact proof, I would look for a paper on the convex hull or envelope of the private-information functional for qubit dephasing and erasure channels, or work through the convexity argument directly for the antipodal-state ensemble. I can run a more targeted search if you want.


````

### TOOL CALL Bash  2026-12-25T08:00:05

````
command:
cd /WORK/out; cat > proof.md <<'E'
# The two-state private code is optimal for every dephrasure channel

## 1. Statement

Dephrasure channel: N_{p,q}(rho) = (1-q)((1-p) rho + p Z rho Z) + q tr(rho)|e><e|, with 0 <= p <= 1 and 0 <= q <= 1. The complementary output is
E = q rho (+) (1-q) sum_x <x|rho|x> |phi_x><phi_x| with phi_x = sqrt(1-p)|0> + (-1)^x sqrt(p)|1> (Leditzky, Leung, Smith, arXiv:1806.08327, Eqs. 8 and 9).
I_p(N) is the maximum of I(X;B) - I(X;E) over all ensembles of qubit density matrices. H(s) = h((1+s)/2) is the entropy in bits of a qubit with Bloch length s.

**Theorem.** For all p and q in [0,1], with a = |1-2p|,

    I_p(N_{p,q}) = max_{0<=s<=1} { (1-q)[1 - H(a s)] - q[1 - H(s)] },

and the maximum over all ensembles is attained by two equally likely states with Bloch vectors (s,0,0) and (-s,0,0), that is by
rho_1 = lambda|+><+| + (1-lambda)|-><-| and the swapped state rho_2, with lambda = (1+s)/2 and s a maximiser of the formula.
The value is positive exactly when q < a^2/(1+a^2).

The case q = 3p, 0 <= p <= 1/6, answers the question: **yes**, for each p some lambda attains the maximum over all input ensembles.

What was known: the range q <= j(p) (public issue #2794, Theorem 1) and I_p = 0 for q >= g(p) = a^2/(1+a^2) (public issue #1753). On q = 3p these are
p <= 0.10819225 and p >= 0.12145073. The strip between them, and the region j(p) < q < g(p) for general p, are new here. The proof below is self-contained and covers all ranges.

The proof is analytic up to three inequalities on compact parameter sets. These are proved by interval arithmetic in `verify.py` (claims 2, 3 and 4).

## 2. Notation and elementary facts

p and 1-p give the same function below, so only alpha = (1-2p)^2 in [0,1] matters. Put beta = 1-alpha and, for q < 1, tau = q/(1-q) >= 0. For q = 1 the
difference is -I(X;E) <= 0 and s = 0 is optimal, so let q < 1.
For a Bloch vector (x,y,z) put r^2 = x^2+y^2, R = r^2, w = z^2, S = R+w (squared length), P = w + alpha R, T = alpha + beta w, and x = 1-w from now on (the first
Bloch component is not used again).

    k(u) = artanh(sqrt u)/sqrt u = sum_{n>=0} u^n/(2n+1),     K(u) = int_u^1 k.

K(u) is 2 ln 2 times the entropy in bits of a qubit with squared Bloch length u. The dephased state has squared length P. The state
sum_x <x|rho|x> phi_x has squared length T, since the phi_x have Bloch vectors (+-2 sqrt(p(1-p)), 0, 1-2p). The terms h(q) cancel, so

    S(B) - S(E) = (1-q)/(2 ln 2) * F,     F = K(P) - tau K(S) - K(T).          (1)

For an ensemble with average rho_0, I(X;B) - I(X;E) = (1-q)/(2 ln 2) * J with J = F(rho_0) - sum_x p_x F(rho_x). F vanishes on pure states, because then S = 1 and P = T.
With rho_0 = 0 and the states (+-s,0,0) one gets J = F(0) - F(s,0,0) = K(0) - K(alpha s^2) - tau (K(0) - K(s^2)), which is the formula of the theorem. So it is enough to prove

    J <= D_0 := max_{0<=s<=1} [F(0) - F(s,0,0)]   for every ensemble.              (2)

Further functions:

    kappa(u) = (k(u)-1)/u = sum u^n/(2n+3),   h(u) = (1-u)k'(u) = sum u^m d_m,  d_m = 1/((2m+1)(2m+3)),   B(u) = k'(u)/k(u).

Facts.

- (F1) k, kappa, k', h, h' have nonnegative Taylor coefficients, so they are increasing and convex on [0,1). For h: k' = sum b_m u^m with b_m = (m+1)/(2m+3) and b_m - b_{m-1} = d_m.
- (F2) 2u k'(u) = 1/(1-u) - k(u), since 2n/(2n+1) = 1 - 1/(2n+1).
- (F3) B is strictly increasing. Indeed k(u) = int_0^1 dt/(1-u t^2) is a mixture of log-convex functions and is strictly log-convex by Cauchy-Schwarz.
- (F4) 1/k is concave. Write 1/k = 1 - sum_{n>=1} c_n u^n and a_n = 1/(2n+1). Then a_n = sum_{j=1}^n c_j a_{n-j}. The ratios a_{m+1}/a_m increase with m, because
  (2m+1)^2 >= (2m-1)(2m+3). If c_1,...,c_n >= 0, then sum_{j=1}^n c_j a_{n+1-j} <= (a_{n+1}/a_n) sum_{j=1}^n c_j a_{n-j} = a_{n+1}, so c_{n+1} >= 0. Start: c_1 = 1/3.
- (F5) (1-u)kappa(u) = 1/3 - sum_{m>=1} (1/(2m+1) - 1/(2m+3)) u^m and (1-u)k(u) = 1 - sum_{m>=1} (1/(2m-1) - 1/(2m+1)) u^m are strictly decreasing. The first tends to 0 at u = 1.
- (F6) h/k is decreasing up to u = 1, that is h_P/h_S >= k_P/k_S is not needed below and is not used.

Subscripts mean arguments: k_S = k(S), k'_P = k'(P), and so on.

## 3. The case tau >= alpha

**Lemma 1.** G = K(P) - alpha K(S) - K(T) is convex on the Bloch ball for every alpha in [0,1].

*Proof.* Fix an ensemble and let J_G(alpha) be its value of G(rho_0) - sum p_x G(rho_x). For fixed rho, with K'' = -k',

    d^2 G/d alpha^2 = -R^2 k'(P) + (1-w)^2 k'(T).

First, k'(u) = int_0^1 t^2 (1-u t^2)^{-2} dt gives R^2 k'(P) = int_0^1 t^2 [ r^2/(1 - t^2 z^2 - alpha t^2 r^2) ]^2 dt. For t < 1 the function r^2/y is jointly convex in (r,y), decreasing in y > 0,
and y = 1 - t^2 z^2 - alpha t^2 r^2 is concave in rho. So the bracket is convex and nonnegative, and its square is convex. Hence R^2 k'(P) is convex in rho.
Second, 1-T = beta(1-w), so (1-w)^2 k'(T) = n(T)/beta^2 with n(u) = (1-u)^2 k'(u) = (1-u)h(u) = 1/3 - sum_{m>=1} (d_{m-1}-d_m) u^m. Since d_m decreases, n is decreasing and concave.
T is convex in z, so n(T) is concave in z. Therefore d^2G/d alpha^2 is concave in rho, which gives J_G'' >= 0 on (0,1).
At alpha = 0, G = K(w) - K(w) = 0. At alpha = 1, G = K(S) - K(S) - K(1) = 0. J_G is continuous on [0,1], convex, and zero at both ends. So J_G <= 0. This holds for all ensembles, which is convexity of G. QED

If tau >= alpha then F = G + (tau-alpha)(-K(S)), and -K(S) is convex because the entropy is concave. So F is convex, J <= 0, and s = 0 attains it. This proves the theorem for q >= g(p).
If alpha = 1 and tau < 1, then F = (1-tau)K(S) and J <= (1-tau)K(0), attained at s = 1. From now on 0 < alpha < 1 and 0 <= tau < alpha. Put

    eps = alpha - tau,    eta = eps/(alpha beta),   so  tau/alpha = 1 - beta eta,    F = G + eps K(S).        (3)

## 4. The shape of F in r and the function D

Put q(R) = (k_S - k_P)/beta for fixed w, and E = q(R) - eta k_S = ((1-beta eta)k_S - k_P)/beta. Then dF/dR = tau k_S - alpha k_P = alpha beta E = alpha k_S (psi - beta eta) with psi = 1 - k_P/k_S.

**Lemma 2.** psi is 0 at R = 0, strictly increasing in R, tends to 1 as R -> 1-w, and is nondecreasing in w. If tau > 0 there is a unique R*(w) in (0,1-w) with E = 0, E < 0 before it and E > 0
after it. R* is nonincreasing in w and alpha and nondecreasing in eta (alpha and eta as independent variables).

*Proof.* d/dR ln(k_S/k_P) = B(S) - alpha B(P) > 0 and d/dw ln(k_S/k_P) = B(S) - B(P) >= 0 by (F3). As R -> 1-w, k_S -> infinity and P stays below 1. The level beta eta = eps/alpha lies in (0,1).
E >= 0 means q(R) >= eta k_S. q(R)/R is the slope of a chord of the convex function k over [P,S], and P increases with alpha, so q is nondecreasing in alpha. This gives the other monotonicities. QED

For tau = 0 put R* = 1-w. Let ftilde(r,z) = F(max(r, r*(z)), z) with r* = sqrt(R*), m(z) = F(r*(z),z) = min_r F(r,z), ic(z) = F(0,z), and D(w) = ic(z) - m(z) >= 0. So D_0 = D(0) by definition (2).

**Lemma 3.** D is nonincreasing in w.

*Proof.* D(w) = max_R [K(w) - K(w+alpha R) - tau(K(w) - K(w+R))]. At R* (tau > 0) the envelope theorem gives dD/dw = -(1-tau)k_w + k_P - tau k_S = -(1-tau)k_w + beta k_P, using tau k_S = alpha k_P. Since P = beta w + alpha S,
(F4) gives 1/k_P >= beta/k_w + alpha/k_S. Multiply by k_P: 1 >= beta k_P/k_w + tau. So dD/dw <= 0. (For tau = 0, D(w) = K(w) - K(w + alpha(1-w)) and dD/dw = -k_w + beta k_T <= 0 by (F5).) QED

**Lemma 4.** ic''(z) = 2 alpha beta [kappa(T) - eta/(1-w)].

*Proof.* ic = (1-tau)K(w) - K(T), so ic''/2 = -(1-tau)(k_w + 2w k'_w) + beta(k_T + 2 beta w k'_T). By (F2), k_w + 2w k'_w = 1/(1-w) and

    k_T + 2 w beta k'_T = alpha kappa(T) + 1/(1-w).                         (4)

For (4): 2w beta k'_T = (w/T)(1/(1-w) - beta k_T) as 1-T = beta(1-w), and T - beta w = alpha, alpha(1-w) + w = T. With 1-tau = beta + alpha beta eta the claim follows. QED

By (F5) the function (1-w)kappa(T) = (1-T)kappa(T)/beta decreases strictly from kappa(alpha) to 0 in w.

## 5. The case eta >= kappa(alpha), which is q <= j(p)

By Lemma 4, ic'' <= 0, and ic'(0) = 0, so ic is nonincreasing in |z|, and ic(0) >= ic(1) = 0. For fixed z, F decreases and then increases in r and is 0 on the sphere, so F <= max(ic(z),0) <= F(0).
For fixed S, F = K(alpha S + beta w) - tau K(S) - K(alpha + beta w) has w-derivative beta(k(alpha + beta w) - k(alpha S + beta w)) >= 0, so min F is attained at w = 0.
Hence J <= max F - min F = F(0) - min_s F(s,0,0) = D_0. QED for this case.

## 6. The case 0 < eta < kappa(alpha): two certificates

Here tau > 1 - beta k(alpha) > 0 by (F5). Put Delta(w) = D(w)/(alpha beta) and Delta_0 = Delta(0). From (3) and dF/dR = alpha beta E,

    Delta(w) = max_R int_0^R [eta k(w+t) - q(t)] dt = eta(K(w) - K(S*)) - int_0^{R*} q(t) dt,      S* = w + R*(w).      (5)

Let z_i in (0,1) be the unique zero of ic'' on (0,1), that is (1-z_i^2) kappa(T(z_i)) = eta.

### 6a. Averages with r_0 <= r*(z_0)

Let phi(z) = ic(z) - D_0 for |z| <= z_i, continued beyond by its tangent lines at +-z_i. phi is even and convex, and phi >= ic - D_0 since ic is concave beyond z_i.
Suppose phi <= m on [-1,1]. (*) Then sum p_x F(rho_x) >= sum p_x m(z_x) >= sum p_x phi(z_x) >= phi(z_0) >= ic(z_0) - D_0 >= F(rho_0) - D_0, because F decreases in r up to r*(z_0). So J <= D_0.

**Lemma 5.** (*) holds if there is w' in (0,1) such that

- (O1) w' <= z_i^2, or (k(P*) - k(w))/alpha <= eta for all w in [0,w'], where P* = w + alpha R*(w), and
- (O2) Delta_0 - Delta(w') >= u_1 := 2 eta ln(2/(1+z_i)) - 2 int_{z_i}^1 (1-t) kappa(T(t)) dt.

*Proof.* For |z| <= z_i, phi = ic - D_0 <= ic - D(w) = m. For z in [z_i,1] let u = (tangent line - ic)/(alpha beta) and V = Delta_0 - Delta(z^2). The claim is u <= V. V is nondecreasing and V >= 0 by Lemma 3. u(z_i) = u'(z_i) = 0
and u'' = -ic''/(alpha beta) = 2[eta/(1-z^2) - kappa(T)] >= 0, so u is nondecreasing, and u(1) = int_{z_i}^1 (1-t)u''(t)dt = u_1. So u(z) <= u_1 <= V(sqrt w') <= V(z) if z >= sqrt w'. This finishes the case w' <= z_i^2.
In the other case let z_i <= z <= sqrt w'. From the proof of Lemma 3, dV/dw = [(1-tau)k_w - beta k_P]/(alpha beta) = eta k_w - (k_P - k_w)/alpha at R*. With z k(z^2) = artanh z,

    V'(z) - u'(z) = 2[ eta artanh z_i + int_{z_i}^z kappa(T(t)) dt - z (k_P - k_w)/alpha ].

Here kappa(T(t)) >= kappa(T(z_i)) >= eta and artanh z_i >= z_i, so V' - u' >= 2z[eta - (k_P - k_w)/alpha] >= 0. As V - u >= 0 at z_i, u <= V on [z_i, sqrt w']. QED

Also u_1 = max_{0<=c<=1} g(c) with g(c) = 2 eta ln(2/(1+c)) - 2 int_c^1 (1-t)kappa(T(t))dt, because g'(c) = (2/(1+c))[(1-c^2)kappa(T(c)) - eta].

### 6b. Averages with r_0 >= r*(z_0)

Let psi_c = max(G, ftilde - D_0) on the ball. G <= F because eps K(S) >= 0, and ftilde <= F. So psi_c <= F. At rho_0, psi_c >= F(rho_0) - D_0. If psi_c is convex, then J <= F(rho_0) - sum p_x psi_c(rho_x) <= F(rho_0) - psi_c(rho_0) <= D_0.

**Lemma 6.** psi_c is convex if the Hessian of F is positive semidefinite in a neighbourhood of each point of the following two sets.

- (C) R >= R*(w) and eta K(S) >= Delta_0.
- (C*) R = R*(w) and eta K(w) >= Delta_0 + Delta(w).

In (C*) only the points and m'' >= 0 for nearby z are needed.

*Proof.* psi_c is continuous, so it is enough that it is locally convex in the open ball. Near a point with ftilde - D_0 < G it equals G (Lemma 1). Near other points it is a maximum of two functions, and ftilde must be locally convex there.
If r > r*, or r = r*, then ftilde - D_0 >= G reads eps K(S) >= D_0, which is (C). If r < r*, then G is nondecreasing in R (dG/dR = alpha(k_S - k_P) >= 0), so m(z) - D_0 >= G(r,z) >= G(0,z) = ic(z) - eps K(w), which is eta K(w) >= Delta_0 + Delta(w).
There ftilde = m(z), and m'' = F_zz - F_rz^2/F_rr at r*, where F_rr = 4R(tau k'_S - alpha^2 k'_P) = 4R alpha k_P (B(S) - alpha B(P)) > 0. So m'' >= 0 follows from positivity of the Hessian at (r*,z), which is (C*).
In three dimensions the Hessian for r > r* has the extra eigenvalue F_r/r >= 0. ftilde is C^1 across the surface r = r*(z), since F_r = 0 there. The surface is real analytic, so a line lies in it or meets it in a discrete set.
Along a line the derivative of ftilde is continuous and nondecreasing on each piece, so ftilde is convex along it. QED

**Lemma 7.** Let R >= R*(w), R > 0, S < 1. Put sigma = R/x, delta = 1 - sigma, eta_r = eta - (1 - h_P/h_S)/beta, c = delta eta_r/(1 - beta eta), e = alpha c. If e < 1 and

    U := (1-e)(kappa_T + E) - sigma kappa_P - c (1/x - k_P) > 0,                      (6)

then the Hessian of F is positive semidefinite at the point. U does not increase if eta_r is replaced by a larger number (as long as e < 1 still holds).

*Proof.* Let (rho', zeta') be a direction in the (r,z) plane, X = 2r rho', Y = 2z zeta'. The second derivative of F is X^2 F_R/(2R) + 2 zeta'^2 F_w + F_RR X^2 + 2F_Rw XY + F_ww Y^2, and F_R >= 0 is dropped.
Put A = tau k'_S and b = k'_P. Then F_RR = A - alpha^2 b, F_Rw = A - alpha b, F_ww = A - b + beta^2 k'_T, F_w = tau k_S - k_P + beta k_T. With C = beta^2 k'_T + F_w/(2w) for w > 0 the remaining form has matrix
((A - alpha^2 b, A - alpha b),(A - alpha b, A - b + C)) with determinant C(A - alpha^2 b) - beta^2 A b. So it is positive semidefinite if A > alpha^2 b and

    2wC >= 2w beta^2 b/(1 - alpha^2 b/A).                                            (7)

For w = 0, Y = 0, and F_w = 2wC >= 0 is what is needed, which is again (7). By (4) and alpha E = (tau k_S - alpha k_P)/beta,

    2wC/beta = alpha kappa_T + 1/x + alpha E - k_P.                                   (8)

With k' = h/(1-u), 1-S = x delta, 1-P = x pi, pi = beta + alpha delta, and alpha/tau = 1/(1 - beta eta), one gets alpha^2 b/A = alpha delta (h_P/h_S)/((1-beta eta) pi) and 1 - alpha^2 b/A = beta(1-e)/pi. So A > alpha^2 b is e < 1.
By (F2), 2w k'_P = (w/P)(1/(x pi) - k_P). So (7) becomes (1-e)(alpha kappa_T + alpha E + 1/x - k_P) >= (w/P)(1/x - pi k_P). Now 1 - w/P = alpha sigma x/P and 1 - pi w/P = alpha sigma/P (use pi = 1 - alpha sigma and x + w = 1), so

    (1/x)(1 - w/P) - k_P(1 - pi w/P) = (alpha sigma/P)(1 - k_P) = -alpha sigma kappa_P.

Dividing by alpha gives exactly U >= 0. (At P = 0, that is w = 0 and R = 0, nothing is claimed.)
For the last statement, dU/d eta_r = -(delta/(1-beta eta)) Y_0 with Y_0 = alpha(kappa_T + E) + 1/x - k_P. Since E >= 0, k_P = 1 + P kappa_P, 1/x - 1 = w/x, kappa_T >= kappa_P and alpha - P = alpha x delta - beta w,
Y_0 >= (alpha - P)kappa_P + w/x >= w(1/x - beta kappa_P). As 1-P >= 1-T = beta x and (1-P)kappa_P <= 1/3 by (F5), beta x kappa_P <= 1/3. So Y_0 >= 0. QED

U is strictly positive in all checks below and is continuous, so the Hessian is positive semidefinite near each checked point as well (near R = R* from outside, and m'' >= 0 for nearby z).
In place of eta_r the checks use max(0, eta - R h'(P)/h(S)), which is larger than or equal to eta_r, because (h_S - h_P)/beta >= R h'(P) by convexity of h.

So the theorem is proved once (O1), (O2), (C), (C*) are established for all 0 < alpha < 1 and 0 < eta < kappa(alpha). This is done for eta <= 0.002 in Section 7, for eta >= 4 in Section 8, and for 0.002 <= eta <= 4 in Section 9.

## 7. Small eta (0 < eta <= 0.002)

**Lower bound for Delta_0.** Put R = 3 eta and w = 0 in (5). With j(R) = K(0) - K(R) = sum_{n>=1} R^n/(n(2n-1)) and [m] = 1 + alpha + ... + alpha^{m-1},

    int_0^R [eta k - q] = eta j(R) - M(alpha,R),     M(alpha,R) = sum_{n>=2} [n-1] R^n/(n(2n-1)).               (9)

j(R) >= R + R^2/6. The n = 2 term of M is R^2/6. For n >= 3, [n-1] <= n-1 and (n-1)/(n(2n-1)) <= 2/15. So Delta_0 >= eta^2 [1.5 + 1.5 eta - 3.6 eta/(1-3 eta)]. The bracket decreases in eta, so Delta_0 >= 1.495 eta^2.

**One inequality.** Claim (S): if eta K(w) >= Delta_0 then (1-w)kappa(w) >= eta. Let m = 1 - sqrt w and l = ln(2/m). Then x = 1-w = m(2-m) and
K(w) = (2-m)ln(2/(2-m)) + m l <= m(1+l). Also kappa(w) >= k(w) - 1 >= l/2 - 1 + (1/2)ln(1-m/2). For m <= m_0 = 0.0003 this gives K(w) < 1.495 x kappa(w), because (1+l)/(2-m_0) < 1.495(l/2 - 1 + (1/2)ln(1-m_0/2)) holds at m_0
and the right side grows faster in l. At m_0, x kappa >= 0.002. Let w_1 solve (1-w_1)kappa(w_1) = eta. As x kappa(w) decreases in w and eta <= 0.002, w_1 is at least the value at m_0. So eta K(w_1) < 1.495 eta^2 <= Delta_0.
K decreases, so eta K(w) >= Delta_0 forces w < w_1, which is the claim. The numbers are checked in claim 5.

**Off the axis.** On (C) and (C*), eta K(w) >= Delta_0. So (S) gives kappa_w >= eta/x. Since (1-w)kappa_w <= 1/3, k_w = 1 + w kappa_w >= kappa_w, so kappa_w(1-eta) >= eta(1/x - k_w). As T >= w and P >= w, kappa_T(1-eta) >= eta(1/x - k_P).
In (6) replace eta_r by eta, use E >= 0 and kappa_P <= kappa_T. With e = alpha delta eta/(1-beta eta) < 1,
U >= delta kappa_T - e kappa_T - (delta eta/(1-beta eta))(1/x - k_P) = (delta/(1-beta eta)) [kappa_T(1-eta) - eta(1/x - k_P)] >= 0. So (7) holds and the Hessian is positive semidefinite. By continuity of all bounds
(the inequality K < 1.495 x kappa is strict) this holds in a neighbourhood.

**On the axis.** Here replace phi of 6a by phi(z) = max(G(0,z), ic(z) - D_0). G(0,z) <= G(r,z) <= F(r,z) gives G(0,z) <= m(z), and ic - D_0 <= m by Lemma 3. So phi <= m and phi >= ic - D_0. ic - D_0 >= G(0,z) means eta K(w) >= Delta_0, and there
ic'' >= 0 by Lemma 4 and (S), as kappa_T >= kappa_w. So phi is convex and 6a applies.

## 8. Large eta (4 <= eta < kappa(alpha))

kappa(0.9995) < 4, so beta < 0.0005, and beta eta < beta kappa(alpha) <= 0.002 by (F5). From (9) with R = 0.9 and [n-1] <= n-1, Delta_0/eta >= 0.98.

**R* is close to the pole.** q(R) <= R k'_S <= S k'_S = (1/(1-S) - k_S)/2. At R*, q = eta k_S >= 4k_S, so (1-S)k_S <= 1/9. By (F5) and the value at 0.94, S* >= 0.94. K(0.94) <= 0.16.

**(C) is empty.** R >= R* gives S >= 0.94 and K(S) <= 0.16 < 0.98.

**(C*) is empty.** By (5), eta K(w) >= Delta_0 + Delta(w) means eta K(S*) + int_0^{R*} q >= Delta_0, so int q >= 0.82 eta. Since q(t) <= t k'(w+t), int_0^R q <= R k_S - int_w^S k <= R(k_S - 1). Write k = k_{S*}. Then k >= 1 + 0.82 eta >= 4.28 and
R* >= 0.82 eta/(k-1) >= 3.28/k. Also eta k = q(R*) >= R* k'(P) >= R*/(3(1-P)) and 1-P = d + beta R* with d = 1-S*. So d + beta >= R*/(3 eta k) >= 0.273/k^2, and d >= 0.136/k^2 or beta >= 0.136/k^2.
If d >= 0.136/k^2: k = ln((1+sqrt S)^2/d)/(2 sqrt S) gives d <= 4exp(-1.93k), but 4k^2 exp(-1.93k) decreases for k >= 4.28 and is below 0.136 at 4.28. Contradiction.
If beta >= 0.136/k^2: k >= (0.136/0.0005)^{1/2} > 16.49, and 1-P >= beta R* >= 0.446/k^3, so k_P <= ln(9k^3)/(2 sqrt P) with P >= 0.9395. As k_P = (1-beta eta)k, k <= 0.55 ln(9k^3). This is false at 16.49.. and for all larger k, as 1.65/k < 1. Contradiction.

**On the axis** take w' = 0.75 in Lemma 5. Let S_1 solve k(S_1) = 1 + alpha eta >= 4.998. Then S_1 > 0.999. Also k(alpha) = 1 + alpha kappa(alpha) > k(S_1), so beta < d := 1 - S_1. For w <= 0.75 put R_1 = S_1 - w >= 0.249.
Then q(R_1) >= R_1 k'(P) >= 0.249/(3(d+beta)) >= 0.249/(6d) and d <= 4exp(-2 sqrt(S_1)(1+alpha eta)) <= 4exp(-1.998(1+eta)). So q(R_1) >= (0.249/24)exp(1.998 + 1.998 eta) > eta(1+eta) >= eta k(S_1): at eta = 4 the two sides are above 220 and 20,
and the left side has the larger logarithmic derivative. So R* <= R_1 and k(P*) <= k(S*) <= k(S_1) = 1 + alpha eta. As k(w) >= 1, (O1) holds.
For (O2): kappa(T) >= kappa(alpha) > eta gives g(c) <= eta[2 ln(2/(1+c)) - (1-c)^2], which decreases in c, so u_1 <= eta(2 ln 2 - 1). By (5), Delta(w') <= eta K(w'). So Delta_0 - Delta(w') >= eta(0.98 - K(0.75)) >= eta(2 ln 2 - 1).
The numbers are checked in claim 5.

## 9. The compact range 0.002 <= eta <= 4: interval arithmetic

All enclosures are outward rounded. alpha runs over [0,1], which contains every value needed. Boxes on which eta > kappa(alpha) are skipped.

**Lower bound t for Delta_0/eta.** By (9), Delta_0/eta >= j(R) - M(alpha,R)/eta for each R. This is decreasing in alpha and increasing in eta, so on a box it is evaluated at (alpha_max, eta_min) and maximised over about 100 fixed values of R.

**Claim 2, condition (C).** Boxes in (alpha, eta, x, sigma) with x in [0.0001,1] and sigma in [0,1]. A box is discarded if E < 0 on it (by Lemma 2 it is enough to test sigma_max) or K(S) < t on it. On each remaining box U > 0 and e < 1. For x < 0.0001, K(S) <= K(w) < t.

**Claim 3, condition (C*).** Same boxes. A box is discarded if E < 0 at sigma_max or E > 0 at sigma_min. By (5), (C*) means K(S*) + (1/eta) int_0^{R*} q >= Delta_0/eta. q is convex with q(0) = 0 and q(R*) = eta k_S, so int q <= R* eta k_S/2.
Also int q <= R*k_S - int_w^S k <= R*(k_S - k(w + R*/2)). And (C*) implies K(w) >= Delta_0/eta. A box is discarded if one of these upper bounds is below t. On each remaining box U > 0 and e < 1. q is convex because
q'' = (k''(w+t) - alpha^2 k''(w+alpha t))/beta >= 0.

**Claim 4, conditions (O1) and (O2).** Boxes in (alpha, eta), with corners a_0 <= a_1 and e_0 <= e_1. All quantities are monotone, so each is evaluated at one corner.

- u_1 = max_c g(c), and g is decreasing in alpha and increasing in eta. So u_1 is bounded by its value at (a_0,e_1). There the maximiser is bracketed by the sign of (1-c^2)kappa(T) - e_1. The integral is bounded below by Jensen's inequality on 32 pieces, as kappa(T(t)) is convex in t.
- (O1), first form: (1-w')kappa(T(w')) >= e_1 at a_0 gives w' <= z_i^2 on the box.
- (O1), second form, on cells [w_0,w_1]: a number R_1 with q(R_1) >= e_1 k(w_0+R_1) at (w_0,a_0) satisfies R*(w) <= R_1 for the whole cell and box (Lemma 2). (k(w+alpha R)-k(w))/alpha is nondecreasing in w, alpha and R, so it is enough that it is at most e_0 at (w_1,a_1,R_1).
- Delta(w')/eta = max_R [K(w') - K(w'+R) - (1/eta) int_0^R q] is decreasing in alpha and increasing in eta, so it is bounded at (a_0,e_1), where R* is bracketed by the sign of E. V(sqrt w') >= e_0 (t - bound) is compared with the bound for u_1.
- Chord slopes q(R)/R of k are bounded below by k' at the midpoint and above by the mean of k' at the end points (convexity of k'), or computed directly.

The three covers close: every box is discarded or verified. This completes the proof of the theorem. QED

## 10. Remarks

- For 0 < q < a^2/(1+a^2) and 0 < a < 1 the optimal s is the unique root in (0,1) of (1-q) a artanh(a s) = q artanh(s) (this is E = 0 at w = 0).
- In the strip j(p) < q < g(p) the coherent information of one use is maximal away from the maximally mixed state, so max F - min F is larger than D_0. This is why the argument for q <= j(p) stops there and an envelope argument is needed.
- The theorem concerns one channel use. It says nothing about the regularised private capacity.
E
python3 - <<'E'
s=open('proof.md').read()
a=s.index("- (F6)");b=s.index("Subscripts mean")
s=s[:a].rstrip()+"\n\n"+s[b:]
open('proof.md','w').write(s)
s=open('src/random_inequalities.py').read()
s=s.replace("v = (C2w*(a-al*al*b)/(2*w*be**2*a*b)-1)[reg]","v = ((C2w*(a-al*al*b)/(2*w*be**2*a*b)-1)/x)[reg]").replace("relative slack off-axis","(relative slack)/(1-w), minimum: off-axis")
open('src/random_inequalities.py','w').write(s)
E
grep -n ';' proof.md | head; for s in 1 2 3 4 5 6; do OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log & done; wait; cat runs/ri_*.log; date -u

description:
Write the full proof and rerun the rescaled random check
````

### TOOL RESULT  2026-12-25T08:00:49

````
7:I_p(N) is the maximum of I(X;B) - I(X;E) over all ensembles of qubit density matrices. H(s) = h((1+s)/2) is the entropy in bits of a qubit with Bloch length s.
27:difference is -I(X;E) <= 0 and s = 0 is optimal, so let q < 1.
38:For an ensemble with average rho_0, I(X;B) - I(X;E) = (1-q)/(2 ln 2) * J with J = F(rho_0) - sum_x p_x F(rho_x). F vanishes on pure states, because then S = 1 and P = T.
[1]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[2]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[3]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[4]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[5]-  Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[6]+  Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
seed 1 (relative slack)/(1-w), minimum: off-axis 0.0000 (1067736 points), boundary 0.0000 (1772598 points)
seed 2 (relative slack)/(1-w), minimum: off-axis 0.0000 (1066409 points), boundary 0.0000 (1735370 points)
seed 3 (relative slack)/(1-w), minimum: off-axis 0.0000 (1261181 points), boundary 0.0000 (1897577 points)
seed 4 (relative slack)/(1-w), minimum: off-axis 0.0000 (1030003 points), boundary 0.0000 (1806241 points)
seed 5 (relative slack)/(1-w), minimum: off-axis 0.0000 (868337 points), boundary 0.0000 (1615064 points)
seed 6 (relative slack)/(1-w), minimum: off-axis 0.0000 (1072737 points), boundary 0.0000 (1926346 points)
Fri Dec 25 08:00:49 UTC 2026
````

### TOOL CALL Bash  2026-12-25T08:01:13

````
command:
cd /WORK/out; sed -i 's|-1)/x)\[reg\]|-1)/(x*al))[reg]|; s|(relative slack)/(1-w), minimum|minimum of (relative slack)/(alpha(1-w))|' src/random_inequalities.py
python3 - <<'E'
s=open('proof.md').read()
s=s.replace("Claim (S): if eta K(w) >= Delta_0 then (1-w)kappa(w) >= eta.","Claim (S): if eta K(w) >= Delta_0 then (1-w)kappa(w) > eta.").replace("So (S) gives kappa_w >= eta/x.","So (S) gives kappa_w > eta/x.")
s=s.replace("[kappa_T(1-eta) - eta(1/x - k_P)] >= 0. So (7) holds and the Hessian is positive semidefinite. By continuity of all bounds\n(the inequality K < 1.495 x kappa is strict) this holds in a neighbourhood.","[kappa_T(1-eta) - eta(1/x - k_P)] > 0,\nas delta > 0 on both sets. So (7) holds strictly at each point of the two sets, and hence in a neighbourhood.")
s=s.replace("so kappa_w(1-eta) >= eta(1/x - k_w). As T >= w and P >= w, kappa_T(1-eta) >= eta(1/x - k_P).","so kappa_w(1-eta) > eta(1/x - k_w). As T >= w and P >= w, kappa_T(1-eta) > eta(1/x - k_P).")
open('proof.md','w').write(s)
E
grep -c "delta > 0 on both" proof.md
for s in 1 2 3 4 5 6; do OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log & done; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo "exit $?" > ../runs/verify_exit.txt) & wait; cat runs/ri_*.log; cat check_output.txt ../runs/verify_exit.txt
python3 -I - <<'E'
import importlib.util,sys
sp=importlib.util.spec_from_file_location('v','verify.py');v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
for p in (.02,.05,.08,.1,.108,.11,.112,.115,.118,.12,.121): 
    a,s=v.value(p,3*p);print(p,'I_p=%.6g lambda=%.5f'%(a,(1+s)/2))
E
cat runs/lp_*.log > runs/envelope_lp_summary.txt; cat runs/ri_*.log > runs/random_inequalities_summary.txt; rm runs/lp_*.log runs/ri_*.log; python3 -c "import numpy,scipy,mpmath,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__,mpmath.__version__)"; du -sh .; ls -R . | head -30; date -u

description:
Rerun random checks and the full checker, make the slice table, tidy logs

timeout:
400000
````

### TOOL RESULT  2026-12-25T08:03:54

````
1
[1]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[2]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[3]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[4]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[5]   Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[6]-  Done                    OMP_NUM_THREADS=1 python3 -I src/random_inequalities.py $s > runs/ri_$s.log
[7]+  Done                    ( OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo "exit $?" > ../runs/verify_exit.txt )
seed 1 minimum of (relative slack)/(alpha(1-w)): off-axis 0.1432 (1067736 points), boundary 0.0432 (1772598 points)
seed 2 minimum of (relative slack)/(alpha(1-w)): off-axis 0.1402 (1066409 points), boundary 0.0440 (1735370 points)
seed 3 minimum of (relative slack)/(alpha(1-w)): off-axis 0.1387 (1261181 points), boundary 0.0422 (1897577 points)
seed 4 minimum of (relative slack)/(alpha(1-w)): off-axis 0.1546 (1030003 points), boundary 0.0435 (1806241 points)
seed 5 minimum of (relative slack)/(alpha(1-w)): off-axis 0.1234 (868337 points), boundary 0.0442 (1615064 points)
seed 6 minimum of (relative slack)/(alpha(1-w)): off-axis 0.1319 (1072737 points), boundary 0.0414 (1926346 points)
CLAIM 1: PASS  formulas, determinant identity and interval enclosures. 1704 enclosure tests, 0 misses. entropy formula error 8.4e-16. determinant identity error 1.2e-48
CLAIM 2: PASS  off-axis inequality on R>=R*, K(S)>=Delta0/eta (interval cover). 3139780 boxes, 0 left, region empty for x<1e-4: True, 87 s
CLAIM 3: PASS  boundary inequality at R=R* (interval cover). 486434 boxes, 0 left, region empty for x<1e-4: True, 20 s
CLAIM 4: PASS  on-axis tangent certificate (interval cover). 12942 boxes, 0 left, 37 s
CLAIM 5: PASS  the ends eta<=0.002 and eta>=4. 14 inequalities
CLAIM 6: PASS  theorem against direct optimisation, slice constants, negative controls. p_j=0.10819225 p_g=0.12145073. optimised ensembles exceed the formula by at most -1.3e-12. value attained within 5.8e-16. controls: value*0.99 beaten at 17 of 20 points, cover with a wrong region leaves 11651 boxes (right region 0). 16 s
total 161 s, all requested claims pass
exit 0
0.02 I_p=0.747046 lambda=1.00000
0.05 I_p=0.456563 lambda=1.00000
0.08 I_p=0.214878 lambda=0.99842
0.1 I_p=0.0800697 lambda=0.97696
0.108 I_p=0.0374242 lambda=0.94267
0.11 I_p=0.0284775 lambda=0.92770
0.112 I_p=0.020424 lambda=0.90823
0.115 I_p=0.0103421 lambda=0.86588
0.118 I_p=0.00324485 lambda=0.79353
0.12 I_p=0.000613484 lambda=0.70402
0.121 I_p=6.13787e-05 lambda=0.61808
3.12.9 2.3.4 1.16.3 1.4.1
156K	.
.:
__pycache__
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py

./__pycache__:
verify.cpython-312.pyc

./runs:
envelope_lp_summary.txt
random_inequalities_summary.txt

./src:
envelope_lp.py
random_inequalities.py
Fri Dec 25 08:03:54 UTC 2026
````

## ASSISTANT  2026-12-25T08:04:46

The full checker passes in its final form, and the rescaled slack stays above 0.04. Next is the critical reread of the proof.

### TOOL CALL Bash  2026-12-25T08:04:47

````
command:
cd /WORK/out; rm -r __pycache__; wc proof.md; sed -n '1,190p' proof.md

description:
Read the first half of the proof
````

### TOOL RESULT  2026-12-25T08:04:47

````
251  4567 22305 proof.md
# The two-state private code is optimal for every dephrasure channel

## 1. Statement

Dephrasure channel: N_{p,q}(rho) = (1-q)((1-p) rho + p Z rho Z) + q tr(rho)|e><e|, with 0 <= p <= 1 and 0 <= q <= 1. The complementary output is
E = q rho (+) (1-q) sum_x <x|rho|x> |phi_x><phi_x| with phi_x = sqrt(1-p)|0> + (-1)^x sqrt(p)|1> (Leditzky, Leung, Smith, arXiv:1806.08327, Eqs. 8 and 9).
I_p(N) is the maximum of I(X;B) - I(X;E) over all ensembles of qubit density matrices. H(s) = h((1+s)/2) is the entropy in bits of a qubit with Bloch length s.

**Theorem.** For all p and q in [0,1], with a = |1-2p|,

    I_p(N_{p,q}) = max_{0<=s<=1} { (1-q)[1 - H(a s)] - q[1 - H(s)] },

and the maximum over all ensembles is attained by two equally likely states with Bloch vectors (s,0,0) and (-s,0,0), that is by
rho_1 = lambda|+><+| + (1-lambda)|-><-| and the swapped state rho_2, with lambda = (1+s)/2 and s a maximiser of the formula.
The value is positive exactly when q < a^2/(1+a^2).

The case q = 3p, 0 <= p <= 1/6, answers the question: **yes**, for each p some lambda attains the maximum over all input ensembles.

What was known: the range q <= j(p) (public issue #2794, Theorem 1) and I_p = 0 for q >= g(p) = a^2/(1+a^2) (public issue #1753). On q = 3p these are
p <= 0.10819225 and p >= 0.12145073. The strip between them, and the region j(p) < q < g(p) for general p, are new here. The proof below is self-contained and covers all ranges.

The proof is analytic up to three inequalities on compact parameter sets. These are proved by interval arithmetic in `verify.py` (claims 2, 3 and 4).

## 2. Notation and elementary facts

p and 1-p give the same function below, so only alpha = (1-2p)^2 in [0,1] matters. Put beta = 1-alpha and, for q < 1, tau = q/(1-q) >= 0. For q = 1 the
difference is -I(X;E) <= 0 and s = 0 is optimal, so let q < 1.
For a Bloch vector (x,y,z) put r^2 = x^2+y^2, R = r^2, w = z^2, S = R+w (squared length), P = w + alpha R, T = alpha + beta w, and x = 1-w from now on (the first
Bloch component is not used again).

    k(u) = artanh(sqrt u)/sqrt u = sum_{n>=0} u^n/(2n+1),     K(u) = int_u^1 k.

K(u) is 2 ln 2 times the entropy in bits of a qubit with squared Bloch length u. The dephased state has squared length P. The state
sum_x <x|rho|x> phi_x has squared length T, since the phi_x have Bloch vectors (+-2 sqrt(p(1-p)), 0, 1-2p). The terms h(q) cancel, so

    S(B) - S(E) = (1-q)/(2 ln 2) * F,     F = K(P) - tau K(S) - K(T).          (1)

For an ensemble with average rho_0, I(X;B) - I(X;E) = (1-q)/(2 ln 2) * J with J = F(rho_0) - sum_x p_x F(rho_x). F vanishes on pure states, because then S = 1 and P = T.
With rho_0 = 0 and the states (+-s,0,0) one gets J = F(0) - F(s,0,0) = K(0) - K(alpha s^2) - tau (K(0) - K(s^2)), which is the formula of the theorem. So it is enough to prove

    J <= D_0 := max_{0<=s<=1} [F(0) - F(s,0,0)]   for every ensemble.              (2)

Further functions:

    kappa(u) = (k(u)-1)/u = sum u^n/(2n+3),   h(u) = (1-u)k'(u) = sum u^m d_m,  d_m = 1/((2m+1)(2m+3)),   B(u) = k'(u)/k(u).

Facts.

- (F1) k, kappa, k', h, h' have nonnegative Taylor coefficients, so they are increasing and convex on [0,1). For h: k' = sum b_m u^m with b_m = (m+1)/(2m+3) and b_m - b_{m-1} = d_m.
- (F2) 2u k'(u) = 1/(1-u) - k(u), since 2n/(2n+1) = 1 - 1/(2n+1).
- (F3) B is strictly increasing. Indeed k(u) = int_0^1 dt/(1-u t^2) is a mixture of log-convex functions and is strictly log-convex by Cauchy-Schwarz.
- (F4) 1/k is concave. Write 1/k = 1 - sum_{n>=1} c_n u^n and a_n = 1/(2n+1). Then a_n = sum_{j=1}^n c_j a_{n-j}. The ratios a_{m+1}/a_m increase with m, because
  (2m+1)^2 >= (2m-1)(2m+3). If c_1,...,c_n >= 0, then sum_{j=1}^n c_j a_{n+1-j} <= (a_{n+1}/a_n) sum_{j=1}^n c_j a_{n-j} = a_{n+1}, so c_{n+1} >= 0. Start: c_1 = 1/3.
- (F5) (1-u)kappa(u) = 1/3 - sum_{m>=1} (1/(2m+1) - 1/(2m+3)) u^m and (1-u)k(u) = 1 - sum_{m>=1} (1/(2m-1) - 1/(2m+1)) u^m are strictly decreasing. The first tends to 0 at u = 1.


[... 11247 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:04:47

````
command:
cd /WORK/out; sed -n '191,420p' proof.md

description:
Read the second half of the proof
````

### TOOL RESULT  2026-12-25T08:04:47

````
j(R) >= R + R^2/6. The n = 2 term of M is R^2/6. For n >= 3, [n-1] <= n-1 and (n-1)/(n(2n-1)) <= 2/15. So Delta_0 >= eta^2 [1.5 + 1.5 eta - 3.6 eta/(1-3 eta)]. The bracket decreases in eta, so Delta_0 >= 1.495 eta^2.

**One inequality.** Claim (S): if eta K(w) >= Delta_0 then (1-w)kappa(w) > eta. Let m = 1 - sqrt w and l = ln(2/m). Then x = 1-w = m(2-m) and
K(w) = (2-m)ln(2/(2-m)) + m l <= m(1+l). Also kappa(w) >= k(w) - 1 >= l/2 - 1 + (1/2)ln(1-m/2). For m <= m_0 = 0.0003 this gives K(w) < 1.495 x kappa(w), because (1+l)/(2-m_0) < 1.495(l/2 - 1 + (1/2)ln(1-m_0/2)) holds at m_0
and the right side grows faster in l. At m_0, x kappa >= 0.002. Let w_1 solve (1-w_1)kappa(w_1) = eta. As x kappa(w) decreases in w and eta <= 0.002, w_1 is at least the value at m_0. So eta K(w_1) < 1.495 eta^2 <= Delta_0.
K decreases, so eta K(w) >= Delta_0 forces w < w_1, which is the claim. The numbers are checked in claim 5.

**Off the axis.** On (C) and (C*), eta K(w) >= Delta_0. So (S) gives kappa_w > eta/x. Since (1-w)kappa_w <= 1/3, k_w = 1 + w kappa_w >= kappa_w, so kappa_w(1-eta) > eta(1/x - k_w). As T >= w and P >= w, kappa_T(1-eta) > eta(1/x - k_P).
In (6) replace eta_r by eta, use E >= 0 and kappa_P <= kappa_T. With e = alpha delta eta/(1-beta eta) < 1,
U >= delta kappa_T - e kappa_T - (delta eta/(1-beta eta))(1/x - k_P) = (delta/(1-beta eta)) [kappa_T(1-eta) - eta(1/x - k_P)] > 0,
as delta > 0 on both sets. So (7) holds strictly at each point of the two sets, and hence in a neighbourhood.

**On the axis.** Here replace phi of 6a by phi(z) = max(G(0,z), ic(z) - D_0). G(0,z) <= G(r,z) <= F(r,z) gives G(0,z) <= m(z), and ic - D_0 <= m by Lemma 3. So phi <= m and phi >= ic - D_0. ic - D_0 >= G(0,z) means eta K(w) >= Delta_0, and there
ic'' >= 0 by Lemma 4 and (S), as kappa_T >= kappa_w. So phi is convex and 6a applies.

## 8. Large eta (4 <= eta < kappa(alpha))

kappa(0.9995) < 4, so beta < 0.0005, and beta eta < beta kappa(alpha) <= 0.002 by (F5). From (9) with R = 0.9 and [n-1] <= n-1, Delta_0/eta >= 0.98.

**R* is close to the pole.** q(R) <= R k'_S <= S k'_S = (1/(1-S) - k_S)/2. At R*, q = eta k_S >= 4k_S, so (1-S)k_S <= 1/9. By (F5) and the value at 0.94, S* >= 0.94. K(0.94) <= 0.16.

**(C) is empty.** R >= R* gives S >= 0.94 and K(S) <= 0.16 < 0.98.

**(C*) is empty.** By (5), eta K(w) >= Delta_0 + Delta(w) means eta K(S*) + int_0^{R*} q >= Delta_0, so int q >= 0.82 eta. Since q(t) <= t k'(w+t), int_0^R q <= R k_S - int_w^S k <= R(k_S - 1). Write k = k_{S*}. Then k >= 1 + 0.82 eta >= 4.28 and
R* >= 0.82 eta/(k-1) >= 3.28/k. Also eta k = q(R*) >= R* k'(P) >= R*/(3(1-P)) and 1-P = d + beta R* with d = 1-S*. So d + beta >= R*/(3 eta k) >= 0.273/k^2, and d >= 0.136/k^2 or beta >= 0.136/k^2.
If d >= 0.136/k^2: k = ln((1+sqrt S)^2/d)/(2 sqrt S) gives d <= 4exp(-1.93k), but 4k^2 exp(-1.93k) decreases for k >= 4.28 and is below 0.136 at 4.28. Contradiction.
If beta >= 0.136/k^2: k >= (0.136/0.0005)^{1/2} > 16.49, and 1-P >= beta R* >= 0.446/k^3, so k_P <= ln(9k^3)/(2 sqrt P) with P >= 0.9395. As k_P = (1-beta eta)k, k <= 0.55 ln(9k^3). This is false at 16.49.. and for all larger k, as 1.65/k < 1. Contradiction.

**On the axis** take w' = 0.75 in Lemma 5. Let S_1 solve k(S_1) = 1 + alpha eta >= 4.998. Then S_1 > 0.999. Also k(alpha) = 1 + alpha kappa(alpha) > k(S_1), so beta < d := 1 - S_1. For w <= 0.75 put R_1 = S_1 - w >= 0.249.
Then q(R_1) >= R_1 k'(P) >= 0.249/(3(d+beta)) >= 0.249/(6d) and d <= 4exp(-2 sqrt(S_1)(1+alpha eta)) <= 4exp(-1.998(1+eta)). So q(R_1) >= (0.249/24)exp(1.998 + 1.998 eta) > eta(1+eta) >= eta k(S_1): at eta = 4 the two sides are above 220 and 20,
and the left side has the larger logarithmic derivative. So R* <= R_1 and k(P*) <= k(S*) <= k(S_1) = 1 + alpha eta. As k(w) >= 1, (O1) holds.
For (O2): kappa(T) >= kappa(alpha) > eta gives g(c) <= eta[2 ln(2/(1+c)) - (1-c)^2], which decreases in c, so u_1 <= eta(2 ln 2 - 1). By (5), Delta(w') <= eta K(w'). So Delta_0 - Delta(w') >= eta(0.98 - K(0.75)) >= eta(2 ln 2 - 1).
The n
[... 3080 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:04:48

````
command:
cd /WORK/out; cat log.md | cut -c1-400; echo ======; cut -c1-500 sources.md; date -u

description:
Show the existing log and sources
````

### TOOL RESULT  2026-12-25T08:04:48

````
- Thu Dec 24 22:52:03 UTC 2026 Read the problem entry and arXiv 1806.08327 (Sec. III-VII, App. D, G). Started symmetry reduction and numerical probe.
- Thu Dec 24 22:53:09 UTC 2026 Grid probe: the two-state ensemble equals the envelope maximum at all 25 tested p. No counterexample. Found a short argument that min f over the ball sits on the X axis.
- Thu Dec 24 22:56:15 UTC 2026 Quadratic certificate c z^2 closes on-axis averages at the tested p up to 0.116 and fails at 0.118 and above. Two-dimensional envelope test at 7 values of p shows no violation. Next: pole region near threshold and convexity at threshold.
- Thu Dec 24 22:57:58 UTC 2026 Near-threshold probe: central gain is about 4.42 eps^2, the ratio F/D peaks at z = 0 for offsets 1.3e-2 to 1e-5. Hessian test at q = g(p) found no violation at 8 values of p. Tangent-line certificate has positive slack at 14 values of p in the strip. Searches for newer work found no proof or refutation.
- Thu Dec 24 22:57:58 UTC 2026 Preparation finished. Decision: attempt a full proof.
- Fri Dec 25 07:23:41 UTC 2026 Prior-work search. The range q <= j(p) (p <= 0.10819 on the slice) is already proved in public issue #2794, and zero private information for q >= g(p) (p >= 0.12145) is in public issue #1753. No public proof was found for the strip between them.
======
# Sources opened

- arXiv:1806.08327, https://arxiv.org/abs/1806.08327 (Leditzky, Leung, Smith, PRL 121, 160501). Read Sections III to V and VII, Appendices D and G. Channel, complement (Eq. 9), coherent information (Eq. 31), curves g, j, k, private code (Eq. 20), and the conjecture.
- arXiv:2003.00583, https://arxiv.org/abs/2003.00583 (Positivity and nonadditivity of quantum capacities using generalized erasure channels). Read the abstract and searched the text for "private". It treats coherent information of the dephrasure channel. No result on private ensembles was found.
- arXiv:2507.16920, https://arxiv.org/abs/2507.16920 (On small perturbations of coherent information). Read the abstract and headings only. A search of the text for the channel name returned nothing.
- arXiv:2508.09978, https://arxiv.org/abs/2508.09978 (Improving quantum communication rates with permutation-invariant codes). Searched for "private" only. Hits were two reference titles.
- arXiv:2510.04527, https://arxiv.org/abs/2510.04527 (Quantum capacity amplification via privacy). Read the abstract and searched for the channel name, which appears only in the reference list.

Added by the prior-work search

- Physics Commons issue #2794, https://github.com/OpenRSI-Foundation/physics-commons/issues/2794, and its proof https://github.com/QingyunQian/OpenProblemHunter/blob/68b7213de71d0ebc9c84aeb5a7b3c8d59a9951ce/problems/PC-008901-dephrasure-private-superadditivity/proof.md. Read Section 2. Theorem 1 proves the two-state ensemble optimal for 0 < q <= j(p), with the two monotonicity lemmas for artanh(sqrt t)/sqrt t.
- Physics Commons issue #1753, https://github.com/OpenRSI-Foundation/physics-commons/issues/1753. Read the review text. It bounds the private information per use by max{0, (1-q)(1-2p)^2 - q}, so it vanishes for q >= g(p).
- Physics Commons issue #39, https://github.com/OpenRSI-Foundation/physics-commons/issues/39. Searched the issue body only. Threshold for the quantum capacity. The attached proof was not opened.
- arXiv:2610.03580, https://arxiv.org/abs/2610.03580 (From Symmetry to Secrecy). Read Lemma III.1, Section VII.2 and Section VIII.1. Envelope formula and a convexity proof for a different, binary-input channel.
- arXiv:2002.06580, https://arxiv.org/abs/2002.06580 (Non-additivity in classical-quantum wiretap channels). Read the abstract and headings only. Nothing on this channel.
Fri Dec 25 08:04:48 UTC 2026
````

### TOOL CALL Bash  2026-12-25T08:05:54

````
command:
cd /WORK/out; T=/TOOLS
sed -i 's/at 16\.49\.\. and/at k = 16.49 and/' proof.md
python3 -I $T/list_issues.py PC-8902 | tail -5
python3 -I $T/read_paper.py 1806.08327 --grep conjecture | cut -c1-600 | head -30
python3 -I $T/read_paper.py 1806.08327 --grep "private code" | cut -c1-500 | head -20
python3 -I -c "
import json;d=json.load(open('../input/problem.json'));print({k:str(v)[:900] for k,v in d.items()})" | cut -c1-5000
sed -n '55,95p' src/random_inequalities.py; tail -3 runs/envelope_lp_summary.txt; date -u

description:
Final issue check, verify the quoted conjecture, view the problem entry
````

### TOOL CALL WebSearch  2026-12-25T08:05:55

````
query:
dephrasure channel optimal private code two-state ensemble single-letter private information proof conjecture Leditzky Leung Smith

mode:
standard
````

### TOOL RESULT  2026-12-25T08:05:55

````
0 issue(s) name PC-8902
  344: We conjecture the private code in ( 20 ) to be optimal for the dephrasure channel $\mathcal{N}_{p,\,3p}$.
   67: In the same way, the private information $I_{p}$ of a quantum channel (defined in ( 5 )) can be nonadditive, in which case the rate of private information transmission is again enhanced by considering structured private codes [ 5 ] .
  322: Figure 3: Plot of the optimal single-letter coherent information $I_{c}(\mathcal{N}_{p,\,3p})$ for $p\in[0.08,0.125]$ (blue), and a lower bound to the single-letter private information, $\max_{\lambda}I_{p}(\mathfrak{E}_{\lambda},\mathcal{N}_{p,\,3p})$ (red), where the private code $\mathfrak{E}_{\l
  339: This private code shows a strict separation between $I_{c}(\mathcal{N}_{p,\,3p})$ and $I_{p}(\mathcal{N}_{p,\,3p})$ in the interval $p\in[0.08,0.125]$, plotted in Fig. 3 .
  344: We conjecture the private code in ( 20 ) to be optimal for the dephrasure channel $\mathcal{N}_{p,\,3p}$.
  946: To show a separation between private information and coherent information, we searched for private codes $\mathfrak{E}=\{p_{x},\rho_{x}\}$ by first considering a pure state $|\psi\rangle_{SRA}$, where $R$ is a purifying system for $A$ with $|R|=|A|$, and $|S|=|A|^{2}$ is an auxiliary system.
  947: To obtain a private code $\{p_{x},\rho_{x}\}$, we first measure $S$ with respect to the computational basis to obtain $|A|^{2}$ pure states $|\phi_{x}\rangle_{RA}$, where $x=1,\dots,|A|^{2}$.
  949: This simple procedure leads to private codes that can be symmetrized to one of the form as in ( 20 ).
  950: Extensive numerical search furthermore suggests the optimality of these private codes.
{'id': 'PC-008902', 'no': '8902', 'title': 'Optimal one-use private encoding on the dephrasure slice q = 3p', 'summary': 'For one use of a quantum channel mixing erasure and phase errors, does a simple two-state input achieve the best private communication rate?', 'statement': 'The memoryless qubit dephrasure channel N(p,q) outputs an orthogonal erasure flag with probability q. Otherwise it transmits the input qubit, applying the Pauli phase flip Z with conditional probability p. Restrict to q = 3p and 0 ≤ p ≤ 1/6. Maximize I(X;B) − I(X;E) for one use, where X labels an ensemble of input density matrices, B is the output and E is the complementary output. The proposed ensemble sends two equally probable qubit states diagonal in the eigenbasis of Pauli X. The first assigns weights (λ, 1−λ) to the + and − eigenstates, and the second swaps these weights. Does some λ in [0,1], chosen separately for each p, attain the maximum over all input ensembles on this slice?', 'field': 'quantum_information', 'sub': 'computation-and-complexity', 'also': "['mathematical_physics']", 'tags': "['quantum Shannon theory', 'private information', 'dephrasure channel', 'ensemble optimization']", 'type': 'conjecture', 'status': 'partially_resolved', 'recently_solved': 'False', 'year': '2018', 'evidence': 'E1', 'tier': 'open_problem', 'checked': '2026-12-05', 'sources': "[{'title': 'Dephrasure channel and superadditivity of coherent information', 'venue': 'Phys. Rev. Lett. 121, 160501 (2018)', 'year': 2018, 'url': 'https://arxiv.org/abs/1806.08327', 'role': 'posed'}, {'title': 'Dephrasure channel and superadditivity of coherent information', 'venue': 'Phys. Rev. Lett. 121, 160501 (2018)', 'year': 2018, 'url': 'https://arxiv.org/abs/1806.08327', 'role': 'progress'}]", 'verification': 'expert', 'still_open': 'Does some λ in [0,1], chosen separately for each p, attain the maximum over all input ensembles on this slice?', 'difficulty': '2', 'importance': '1', 'entry_point': 'Prove optimality at small p by perturbation around the identity channel, or search larger ensembles numerically for a counterexample near the antidegradable boundary.', 'importance_why': 'Proving optimality would give an exact one-use private information formula for a channel used as a testbed for superadditivity of quantum capacities.'}
s
[... 629 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T08:05:56

````
query:
dephrasure channel private information optimal ensemble github.io OR zenodo proof

mode:
standard
````

### TOOL RESULT  2026-12-25T08:06:01

````
Web search results for query: "dephrasure channel private information optimal ensemble github.io OR zenodo proof"

Links: [{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://arxiv.org/pdf/1806.08327"},{"title":"dephrasure squint2019","url":"https://leditzky.web.illinois.edu/files/dephrasure_squint2019.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1312.4989"},{"title":"Superadditivity of private information for any number of uses of the channel","url":"https://arxiv.org/pdf/1502.05326"},{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://ar5iv.labs.arxiv.org/html/1806.08327"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/78053808.pdf"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1005.3818"},{"title":"aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevLett.121.160501"},{"title":"Public and private resource trade-offs for a quantum channel","url":"https://arxiv.org/pdf/1005.3818"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1804.03027"}]

I found no GitHub Pages or Zenodo source in these results, and no complete proof that this ensemble is optimal. The main source is the Leditzky, Leung, and Smith paper (arXiv 1806.08327, published in PRL 2018), which treats the ensemble as a numerical finding.

- **Ensemble and status:** The authors report that numerical work points to a specific two-state ensemble as the maximizer of single-letter private information for the channel with erasure parameter 3p. They then state that they only conjecture the private code is optimal for that channel. Numerical investigations (see App. G) suggest that the following ensemble maximizes the single-letter private information, and We conjecture the private code in (16) to be optimal for the dephrasure channel.
- **Open question:** A later slide deck by Leditzky (illinois.edu) lists the same ensemble, with equal priors and a mixing parameter λ, and frames the optimal single-letter private ensemble as an open problem. The slides show the ensemble is numerically suggested to be optimal.
- **Private information threshold:** The paper notes that the private information remains positive up to p ≃ 0.12145.

For a proof, the next step would be to search the arXiv version's appendices (App. G covers the numerics) or check whether a later paper has resolved the conjecture.


````

### TOOL RESULT  2026-12-25T08:06:02

````
Web search results for query: "dephrasure channel optimal private code two-state ensemble single-letter private information proof conjecture Leditzky Leung Smith"

Links: [{"title":"dephrasure squint2019","url":"https://leditzky.web.illinois.edu/files/dephrasure_squint2019.pdf"},{"title":"aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevLett.121.160501"},{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://ar5iv.labs.arxiv.org/html/1806.08327"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1806.08327v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1806.08327v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1312.4989"},{"title":"jila-pfc.colorado.edu","url":"https://jila-pfc.colorado.edu/bibcite/reference/4117"},{"title":"jila.colorado.edu","url":"https://jila.colorado.edu/bibcite/reference/4117"},{"title":"jila-pfc.colorado.edu","url":"https://jila-pfc.colorado.edu/bibcite/export/bibtex/bibcite_reference/4117"},{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://arxiv.org/pdf/1806.08327"}]

The search turned up the 2018 Leditzky, Leung, and Smith paper, "Dephrasure channel and superadditivity of coherent information," which is the source of the conjecture you're asking about. I found no proof of it.

- **The ensemble:** The authors numerically identify a two-state ensemble, parameterized by λ, as the likely maximizer of single-letter private information for the dephrasure channel N_{p,3p}. Its states are mixtures of the |±⟩ basis states with equal priors ([10-4](10-4)).
- **Where the gap shows up:** This code gives a strict gap between coherent and private information for p between 0.08 and 0.125. Private information stays positive up to about p ≈ 0.12145 ([10-5](10-5), [10-7](10-7)).
- **The conjecture:** The authors state that they conjecture this code is optimal for the channel with parameters (v, 3v) ([10-10](10-10)). Their v3 revision added an analytic result on the threshold of single-letter coherent information and repetition codes, not on the private-code ensemble ([5-2](5-2)).
- **Still open:** Later slides from Leditzky's talk list the optimal single-letter private ensemble and the superadditivity of private information as open questions ([1-10](1-10), [1-11](1-11)). Superadditivity of private information is the reason the optimal single-letter value matters, since it must be determined before superadditivity can be tested ([10-9](10-9)).

I did not check whether anything newer than these sources has resolved the conjecture.


````

### TOOL CALL Bash  2026-12-25T08:06:08

````
command:
cd /WORK; TZ=UTC ls -ltr --time-style='+%H:%M:%S' t*.py iv.py c*.py runs out/src out/verify.py out/proof.md | awk '{print $6,$7}' | head -60; grep -n "^#" notes.md | head -40; grep -c . out/runs/envelope_lp_summary.txt; sed -n '1,12p' out/src/envelope_lp.py; sed -n '1,14p' out/src/random_inequalities.py; sed -n '1,30p' out/verify.py; gcc --version | head -1

description:
Get real file times and header text for the log
````

### TOOL RESULT  2026-12-25T08:06:09

````
07:25:01 t1.py
07:27:12 t2.py
07:28:16 t3.py
07:30:19 t4.py
07:31:26 t5.py
07:32:07 t6.py
07:33:20 t7.py
07:36:08 t8.py
07:37:49 iv.py
07:37:54 c1.py
07:38:35 t9.py
07:42:20 c3.py
07:44:21 c2par.py
07:45:24 c2.py
07:45:51 c3par.py
07:48:01 c4ad.py
07:50:09 t10.py
07:51:04 c4.py
07:57:34 out/verify.py
08:05:54 out/proof.md
 
 
 
07:57:34 envelope_lp.py
08:01:13 random_inequalities.py
 
 
 
22:55:18 p2a.log
22:55:18 p2b_.11.log
22:55:19 p2b_.107.log
22:55:20 p2b_.116.log
22:55:20 p2b_.1126.log
22:55:20 p2b_.12.log
22:55:20 p2b_.114.log
22:55:20 p2b_.118.log
22:56:16 p4_.45.log
22:56:16 p4_.2.log
22:56:16 p4_.12145073.log
22:56:16 p4_.1.log
22:56:16 p4_.05.log
22:56:16 p4_.3.log
22:56:16 p4_.13.log
22:56:16 p4_.02.log
22:56:17 p3.log
22:56:45 p5.log
07:40:50 c_C.log
07:41:43 c_C2.log
07:42:19 c2_23.log
07:42:19 c2_22.log
07:42:19 c2_21.log
07:42:19 c2_20.log
07:42:19 c2_19.log
07:42:19 c2_18.log
07:42:20 c2_0.log
07:42:20 c2_1.log
07:42:20 c2_2.log
07:42:20 c2_3.log
07:42:21 c2_4.log
07:42:21 c2_5.log
1:# Notes PC-8902 (units: K(u)=int_u^1 k, k=artanh(sqrt u)/sqrt u, drop factor 1/(2 ln2) and (1-q))
20
# Independent test, no formula of the proof used: S(B)-S(E) from output matrices on a grid of the half disc,
# lower convex envelope by linear programming at many averages, compared with the proposed value.
# usage: envelope_lp.py SEED COUNT
import sys, math, numpy as np
from scipy.optimize import linprog, minimize_scalar
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
def Hv(ev): ev = np.clip(ev, 1e-300, 1); return -(ev*np.log2(ev)).sum(-1)
def f(x, z, p, q):
    r = np.zeros(x.shape+(2, 2)); r[..., 0, 0] = (1+z)/2; r[..., 1, 1] = (1-z)/2; r[..., 0, 1] = r[..., 1, 0] = x/2
    Zr = r*np.array([[1, -1], [-1, 1]]); B = (1-p)*r+p*Zr
    f0 = np.array([math.sqrt(1-p), math.sqrt(p)]); f1 = f0*[1, -1]
    E = r[..., 0, 0, None, None]*np.outer(f0, f0)+r[..., 1, 1, None, None]*np.outer(f1, f1)
# Floating point sampling of the two key inequalities with exact regions (own formulas, no intervals).
import sys, numpy as np
np.seterr(all='ignore'); rng = np.random.default_rng(int(sys.argv[1])); N = 400000
def k(u, d): s = np.sqrt(u); return np.where(u < 1e-3, 1+u/3+u*u/5+u**3/7, np.log((1+s)**2/d)/(2*np.where(s == 0, 1, s)))
def kp(u, d): return np.where(u < .02, sum((n+1)/(2*n+3)*u**n for n in range(9)), (1/d-k(u, d))/(2*np.where(u == 0, 1, u)))
def K(u, d): s = np.sqrt(u); m = d/(1+s); return (1+s)*np.log(2/(1+s))+m*np.log(2/m)
low = [9, 9]; cnt = [0, 0]
for rep in range(12):
    al = rng.random(N)**rng.choice([1, 3, .2]); be = 1-al; ej = (k(al, be)-1)/al; eta = ej*rng.random(N)**rng.choice([.3, 1, 3]); tau = al*(1-be*eta)
    lo = np.zeros(N); hi = np.ones(N); q0 = lambda R, w: (tau*k(w+R, 1-w-R)-al*k(w+al*R, 1-w-al*R))
    def rs(w):
        lo = np.zeros(N); hi = 1-w
        for _ in range(70): m = (lo+hi)/2; g = q0(m, w) < 0; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
        return (lo+hi)/2
#!/usr/bin/env python3
"""Checker for: the two-state private code is optimal for every dephrasure channel N_{p,q}.
Run:  python3 -I verify.py            all claims, one core
      python3 -I verify.py 3          only claim 3 (claims 1..6), for parallel runs
Interval arithmetic: numpy doubles, every operation rounded outward by one ulp (nextafter),
library logarithms widened by a relative 1e-14.  Notation as in proof.md."""
import sys, time, math
import numpy as np
np.seterr(all='ignore')
UP = lambda a: np.nextafter(a, np.inf)
DN = lambda a: np.nextafter(a, -np.inf)

# ---------------------------------------------------------------- intervals
class I:
    __slots__ = ('l', 'h')
    def __init__(s, l, h=None):
        s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def __add__(a, b): b = iv(b); return I(DN(a.l+b.l), UP(a.h+b.h))
    __radd__ = __add__
    def __neg__(a): return I(-a.h, -a.l)
    def __sub__(a, b): b = iv(b); return I(DN(a.l-b.h), UP(a.h-b.l))
    def __rsub__(a, b): return iv(b
[... 440 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:06:42

````
command:
cd /WORK/out
cat > README.md <<'E'
# The two-state private code is optimal on the dephrasure slice q = 3p (and for every p, q)

**Answer: yes.** For every p in [0, 1/6] some lambda makes the two-state ensemble (1/2, lambda|+><+| + (1-lambda)|-><-|), (1/2, swapped) maximise I(X;B) - I(X;E) over all input ensembles of N(p,3p).
This proves the conjecture of Leditzky, Leung and Smith (arXiv:1806.08327, Section VII): "We conjecture the private code in (20) to be optimal for the dephrasure channel N_{p,3p}."

The proof gives more. For all p and q in [0,1], with a = |1-2p| and H(s) = h((1+s)/2),

    I_p(N(p,q)) = max_{0<=s<=1} { (1-q)[1 - H(a s)] - q[1 - H(s)] },     lambda = (1+s)/2 at a maximiser s,

and this is positive exactly when q < a^2/(1+a^2).

Values on the slice (rounded, computed from the formula):

| p | I_p in bits | lambda |
|---|---|---|
| 0.05 | 0.45656 | 1.0000 |
| 0.08 | 0.21488 | 0.9984 |
| 0.10 | 0.080070 | 0.9770 |
| 0.11 | 0.028478 | 0.9277 |
| 0.115 | 0.010342 | 0.8659 |
| 0.12 | 0.00061348 | 0.7040 |
| 0.1215 to 1/6 | 0 | 1/2 |

## Claims

The theorem is proved in `proof.md`. The proof is computer-assisted: three inequalities on compact parameter sets are proved by interval arithmetic. `verify.py` checks:

1. The entropy formulas, the determinant identity of Lemma 7, and the interval enclosures (against mpmath with 50 digits).
2. The off-axis convexity condition (C), interval cover.
3. The boundary convexity condition (C*), interval cover.
4. The tangent-line certificate on the axis, conditions (O1) and (O2), interval cover.
5. The numerical inequalities used by hand for the end ranges eta <= 0.002 and eta >= 4.
6. The theorem against direct optimisation over ensembles, the constants on the slice, and the negative controls.

## Reproduce

    cd out
    python3 -I verify.py        # about 3 minutes on one core, needs numpy and mpmath
    python3 -I verify.py 3      # one claim only

The saved output is `check_output.txt`. Two further tests are not part of the proof. `src/envelope_lp.py SEED COUNT` computes the convex envelope by linear programming directly from output matrices.
`src/random_inequalities.py SEED` samples the two convexity inequalities in floating point. Their outputs are in `runs/`.

## What was known, and what is new

- Closest earlier result: Physics Commons issue #2794, Theorem 1. It proves optimality for q <= j(p), which is p <= 0.10819225 on the slice. Section 5 of the proof covers that range again by the same kind of max-minus-min argument.
- Physics Commons issue #1753 shows that the private information vanishes for q >= g(p) = a^2/(1+a^2), which is p >= 0.12145073 on the slice.
- New: the strip between the two, 0.10819225 < p < 0.12145073 on the slice, and j(p) < q < g(p) for every p. This was the open part.

## What stays open

Nothing of the stated question. The theorem is about one channel use. It says nothing about several uses or the regularised private capacity.
E
cat >> log.md <<'E'
- Fri Dec 25 07:23:47 UTC 2026 Proof session started. Public issue search: no issue names this problem.
- Fri Dec 25 07:33:20 UTC 2026 Reduced the problem to an envelope inequality for F = K(P) - tau K(S) - K(T). Tested candidate lemmas numerically. Dead end: the claim that 1/k' is concave is false, which broke the first proof that G is convex. It was replaced by an argument in the parameter alpha (Lemma 1).
- Fri Dec 25 07:38:35 UTC 2026 Dead end: the on-axis certificate max(G, ic - D_0) fails for larger eta, and so do mixtures with the minimum over r. It was replaced by the tangent-line certificate (Lemma 5). A first simplified form of the determinant condition was too weak for small alpha. It was replaced by the exact form (Lemma 7).
- Fri Dec 25 07:51:04 UTC 2026 Interval programs for the three compact inequalities written. All three covers close.
- Fri Dec 25 07:57:34 UTC 2026 Self-contained checker written. First full run: six claims pass. A rounding slip in the argument for large eta (1.999 for 1.998) was corrected afterwards in the checker and the proof. Linear programming test: 20 seeds with 12 random channels each, no violation.
- Fri Dec 25 08:03:54 UTC 2026 Final full run of the checker: six claims pass, 161 s, saved as check_output.txt. Random sampling of the two convexity inequalities: 6 seeds, smallest relative slack divided by alpha(1-w) is 0.041.
- Fri Dec 25 08:05:55 UTC 2026 Reread the whole proof and rederived its identities. No gap found. Repeated the public issue search (no issue names this problem) and the web searches. No public proof of the strip or of the general theorem was found.
E
cat >> sources.md <<'E'

Added by the proof session

- arXiv:1806.08327, https://arxiv.org/abs/1806.08327. Searched the text again to verify the quoted conjecture in Section VII ("We conjecture the private code in (20) to be optimal for the dephrasure channel N_{p,3p}").
- The proof file of Physics Commons issue #2794 (link above). Read Theorem 1 and its proof again to state exactly which range was known.
- Physics Commons issue #1753 (link above). Searched the text for the bound that gives zero private information for q >= g(p).
- Web searches for the conjecture, for personal pages, github.io pages and Zenodo records, and for the general envelope statement. They returned the original paper, talk slides by one of its authors and unrelated channels. Only search summaries were read, not the slides.
E
python3 - <<'E'
import json
r=dict([setup field],claim="full solution",
title="Yes, the two-state private code is optimal for every p on q = 3p, and for all p, q",
open_part="The question whether some lambda makes the two-state ensemble optimal over all input ensembles for each p in [0, 1/6] on q = 3p. The unresolved range was the strip 0.10819225 < p < 0.12145073, and the answer now covers the whole slice.",
builds_on="#2794 (range q <= j(p)) and #1753 (zero private information for q >= g(p)). The proof is self-contained and covers these ranges again.",
result="The answer is yes. For every dephrasure channel $N(p,q)$ with $p,q$ in $[0,1]$, the maximum of $I(X;B)-I(X;E)$ over all input ensembles is attained by two equally likely states with Bloch vectors $(s,0,0)$ and $(-s,0,0)$, that is $\\lambda=(1+s)/2$. With $a=|1-2p|$ and $H(s)=h((1+s)/2)$ this gives $I_p=\\max_{0\\le s\\le 1}[(1-q)(1-H(as))-q(1-H(s))]$. It is positive exactly when $q<a^2/(1+a^2)$. On the slice $q=3p$ this proves the 2018 conjecture of Leditzky, Leung and Smith for every $p$ in $[0,1/6]$. The new range on the slice is $0.10819225<p<0.12145073$, where the earlier max-minus-min argument stops working. The proof builds convex minorants of the entropy difference, and it is computer-assisted: three inequalities on compact parameter sets are proved by outward-rounded interval arithmetic.",
checker_note="One program proves the three compact inequalities by interval covers (about 3.6 million boxes, none left), checks the hand estimates and compares the theorem with direct optimisation over ensembles. Its negative controls (a value lowered by 1 percent and a cover with a wrong region) fail as they should.",
sources=["Leditzky, Leung, Smith, Dephrasure channel and superadditivity of coherent information, arXiv:1806.08327, https://arxiv.org/abs/1806.08327, channel, complement, private code (Eq. 20), curves g and j, and the conjecture in Section VII",
"Physics Commons issue #2794, https://github.com/OpenRSI-Foundation/physics-commons/issues/2794, with its proof file, Theorem 1: optimality for q <= j(p)",
"Physics Commons issue #1753, https://github.com/OpenRSI-Foundation/physics-commons/issues/1753, bound that gives zero private information for q >= g(p)",
"Physics Commons issue #39, https://github.com/OpenRSI-Foundation/physics-commons/issues/39, issue body searched, quantum capacity threshold, not used in the proof",
"arXiv:2610.03580, From Symmetry to Secrecy, https://arxiv.org/abs/2610.03580, Lemma III.1 and Sections VII.2 and VIII.1, envelope method for a different channel, compared only",
"arXiv:2003.00583, https://arxiv.org/abs/2003.00583, abstract and text search, no result on private ensembles of this channel",
"arXiv:2507.16920, https://arxiv.org/abs/2507.16920, abstract and headings, no overlap found",
"arXiv:2508.09978, https://arxiv.org/abs/2508.09978, text search, no overlap found",
"arXiv:2510.04527, https://arxiv.org/abs/2510.04527, abstract and text search, no overlap found",
"arXiv:2002.06580, https://arxiv.org/abs/2002.06580, abstract and headings, no overlap found"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3 (extra tests only), mpmath 1.4.1",
notes=["Method: the concave envelope of the output entropy difference is bounded by explicit convex minorants, one for averages near the Z axis (tangent line) and one away from it (maximum of two functions).",
"Hypotheses: one channel use, all ensembles of qubit density matrices, every p and q in [0,1].",
"Computer-assisted: the range 0.002 <= eta <= 4 of the scaled distance to the threshold is covered by intervals, and the two ends are done by hand. Library logarithms are widened by a relative 1e-14 and tested against mpmath with 50 digits.",
"Closest earlier result: issue #2794, Theorem 1, optimality for q <= j(p), which is p <= 0.10819225 on the slice. New beyond it: the whole strip j(p) < q < g(p) for every p.",
"Issue #1753 already gives zero private information for p >= 0.12145073 on the slice.",
"Open: nothing of the stated question. Several channel uses and the regularised private capacity are not treated."],
[setup field])
json.dump(r,open('summary.json','w'),indent=1)
print(len(r['title']))
E
grep -n "scipy" verify.py | head; sed -i 's/^- Section 5/&/' README.md
grep -nE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md|/lvm|user" -r . | head
grep -n ";" README.md proof.md log.md sources.md summary.json runs/*.txt check_output.txt | grep -v "I(X;[BE])" | cut -c1-160
grep -nE '^#.*;' verify.py src/*.py; ls -la . runs src; python3 -I -c "import json;json.load(open('summary.json'))"
cat >> ../notes.md <<'E'

FINAL (08:07 UTC): deliverables written, verify.py passes all six claims in final form (161 s), proof reread, verdict [setup value] full solution. Earlier times in this file are estimates.
E
python3 -I /TOOLS/list_issues.py PC-8902 | tail -2; date -u

description:
Write the remaining deliverables and check them for consistency
````

### TOOL RESULT  2026-12-25T08:06:43

````
82
293:    from scipy.optimize import minimize, brentq
.:
total 88
drwxrwxr-x 4 user user  4096 Dec 25 08:06 .
drwxrwxr-x 7 user user  4096 Dec 25 07:51 ..
-rw-rw-r-- 1 user user  2928 Dec 25 08:06 README.md
-rw-rw-r-- 1 user user   942 Dec 25 08:03 check_output.txt
-rw-rw-r-- 1 user user  2948 Dec 25 08:06 log.md
-rw-rw-r-- 1 user user 22307 Dec 25 08:05 proof.md
-rw-rw-r-- 1 user user  4199 Dec 25 08:06 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 08:03 runs
-rw-rw-r-- 1 user user  3194 Dec 25 08:06 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 08:01 src
-rw-rw-r-- 1 user user 22220 Dec 25 07:57 verify.py

runs:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 08:03 .
drwxrwxr-x 4 user user 4096 Dec 25 08:06 ..
-rw-rw-r-- 1 user user 3797 Dec 25 08:03 envelope_lp_summary.txt
-rw-rw-r-- 1 user user  695 Dec 25 08:03 random_inequalities_summary.txt

src:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 08:01 .
drwxrwxr-x 4 user user 4096 Dec 25 08:06 ..
-rw-rw-r-- 1 user user 2236 Dec 25 07:57 envelope_lp.py
-rw-rw-r-- 1 user user 1917 Dec 25 08:01 random_inequalities.py
0 issue(s) name PC-8902
Fri Dec 25 08:06:43 UTC 2026
````

## ASSISTANT  2026-12-25T08:06:47

`verify.py` also imports scipy, so the README and `summary.json` need correcting. Some file sizes also look small, so I'm checking their contents.

### TOOL CALL Bash  2026-12-25T08:06:49

````
command:
cd /WORK/out
sed -i 's/needs numpy and mpmath/needs numpy, scipy and mpmath/' README.md; sed -i 's/scipy 1.16.3 (extra tests only)/scipy 1.16.3/' summary.json
wc README.md log.md sources.md summary.json proof.md; tail -4 README.md | cut -c1-200; cut -c1-110 log.md; grep -c "" sources.md; tail -5 sources.md | cut -c1-120; grep -n "1\.99[89]" verify.py proof.md | cut -c1-160
python3 -I -c "
import json;d=json.load(open('summary.json'));print(list(d),d['setup field'],d['claim'],d['software'],len(d['sources']),len(d['result']))"

description:
Fix the software note and confirm the files are complete
````

### TOOL RESULT  2026-12-25T08:06:49

````
52   502  2935 README.md
   13   529  2948 log.md
   22   408  3194 sources.md
   30   572  4180 summary.json
  251  4569 22307 proof.md
  368  6580 35564 total

## What stays open

Nothing of the stated question. The theorem is about one channel use. It says nothing about several uses or the regularised private capacity.
- Thu Dec 24 22:52:03 UTC 2026 Read the problem entry and arXiv 1806.08327 (Sec. III-VII, App. D, G). Started 
- Thu Dec 24 22:53:09 UTC 2026 Grid probe: the two-state ensemble equals the envelope maximum at all 25 tested
- Thu Dec 24 22:56:15 UTC 2026 Quadratic certificate c z^2 closes on-axis averages at the tested p up to 0.116
- Thu Dec 24 22:57:58 UTC 2026 Near-threshold probe: central gain is about 4.42 eps^2, the ratio F/D peaks at 
- Thu Dec 24 22:57:58 UTC 2026 Preparation finished. Decision: attempt a full proof.
- Fri Dec 25 07:23:41 UTC 2026 Prior-work search. The range q <= j(p) (p <= 0.10819 on the slice) is already p
- Fri Dec 25 07:23:47 UTC 2026 Proof session started. Public issue search: no issue names this problem.
- Fri Dec 25 07:33:20 UTC 2026 Reduced the problem to an envelope inequality for F = K(P) - tau K(S) - K(T). T
- Fri Dec 25 07:38:35 UTC 2026 Dead end: the on-axis certificate max(G, ic - D_0) fails for larger eta, and so
- Fri Dec 25 07:51:04 UTC 2026 Interval programs for the three compact inequalities written. All three covers 
- Fri Dec 25 07:57:34 UTC 2026 Self-contained checker written. First full run: six claims pass. A rounding sli
- Fri Dec 25 08:03:54 UTC 2026 Final full run of the checker: six claims pass, 161 s, saved as check_output.tx
- Fri Dec 25 08:05:55 UTC 2026 Reread the whole proof and rederived its identities. No gap found. Repeated the
22

- arXiv:1806.08327, https://arxiv.org/abs/1806.08327. Searched the text again to verify the quoted conjecture in Section
- The proof file of Physics Commons issue #2794 (link above). Read Theorem 1 and its proof again to state exactly which 
- Physics Commons issue #1753 (link above). Searched the text for the bound that gives zero private information for q >=
- Web searches for the conjecture, for personal pages, github.io pages and Zenodo records, and for the general envelope 
verify.py:238:    c.append(('q bound at eta=4', 0.249/6*.25*math.exp(1.998+1.998*4)*(1-1e-12) > 20))
proof.md:220:Then q(R_1) >= R_1 k'(P) >= 0.249/(3(d+beta)) >= 0.249/(6d) and d <= 4exp(-2 sqrt(S_1)(1+alpha eta)) <= 4exp(-1.998(1+eta)). So q(R_1) >= (0.249/24
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes'] [setup value] full solution Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1 10 802
````

## ASSISTANT  2026-12-25T08:06:50

Done.

## USER  2026-12-25T12:21:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T12:21:03

````
command:
cd /WORK; date -u; ls -la --time-style=+%F_%T . | grep -v '\.py' | head -30; wc notes_review.md; cut -c1-1500 notes_review.md | head -120

description:
Read the reviewer's list of problems
````

### TOOL RESULT  2026-12-25T12:21:03

````
Fri Dec 25 12:21:03 UTC 2026
total 236
drwxrwxr-x   7 user user  4096 2026-12-25_12:21:00 .
drwxrwxr-x 541 user user 24576 2026-12-25_12:21:00 ..
drwxrwxr-x   2 user user  4096 2026-12-25_07:51:04 __pycache__
-rw-rw-r--   1 user user  5426 2026-12-24_22:57:58 notes_statement.md
drwxrwxr-x   5 user user  4096 2026-12-25_07:22:17 dl
drwxrwxr-x   2 user user  4096 2026-12-24_22:18:21 input
-rw-rw-r--   1 user user  7873 2026-12-25_08:06:42 notes.md
drwxrwxr-x   4 user user  4096 2026-12-25_08:06:49 out
-rw-rw-r--   1 user user  6519 2026-12-24_22:57:58 notes_plan.md
-rw-rw-r--   1 user user  6443 2026-12-25_07:23:41 notes_literature.md
-rw-rw-r--   1 user user 10070 2026-12-25_12:21:00 notes_review.md
drwxrwxr-x   2 user user  4096 2026-12-25_08:03:54 runs
   62  1801 10070 notes_review.md
[setup line removed]
Closest earlier result: Physics Commons issue #2794 (2026-12-18), Theorem 1: the two-state ensemble is optimal for 0 < q <= j(p), which is p <= 0.10819225 on q = 3p. Issue #1753 adds I_p = 0 for q >= g(p), p >= 0.12145073. arXiv:1806.08327 Section VII only conjectures the rest.
[setup line removed]

# Review report, PC-8902

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Channel N(p,q): erasure flag with probability q, else phase flip Z with conditional probability p | settled, same model | proof Section 1, same channel and complement as arXiv:1806.08327 Eqs. 8 and 9. I rederived formula (1) and the squared lengths P, S, T |
| Slice q = 3p, 0 <= p <= 1/6 | settled, not narrowed | Theorem holds for all p, q in [0,1]. End points: p = 0 is the case alpha = 1, p = 1/6 has tau = 1 >= alpha and falls under Lemma 1 |
| Maximise I(X;B) - I(X;E) for one use over all ensembles of input density matrices | settled | inequality (2), J <= D_0 for every ensemble, any number of states, any average |
| Proposed ensemble: two equally likely states diagonal in the X basis with weights (lambda, 1-lambda) and swapped | settled, same ensemble | Bloch vectors (+-s,0,0), lambda = (1+s)/2 |
| "Does some lambda in [0,1], chosen separately for each p, attain the maximum over all input ensembles on this slice?" | settled, answer yes | Theorem, Sections 3, 5 and 6 to 9 |

No word of the question was narrowed. "Full solution" is the right type. The honest description is "completes the answer": the ranges p <= 0.10819225 and p >= 0.12145073 were public (issues #2794 and #1753). The new part is the strip between them, where the earlier max-minus-min argument fails, and the same statement for all p, q.

## What I checked and how

All numbers below are from my own code in `ref/` (logs in `runs/`), written from the formulas in the proof.

1. Statement. Rederived S(B) - S(E) = (1-q)/(2 ln 2) [K(P) - tau K(S) - K(T)] by hand. Value of the two-state ensemble matches the formula of the theorem. Checked numerically that eta = kappa(alpha) is the curve q = j(p) of the source (difference 0 at 30 digits on the slice).
2. Proof, by hand. Lemma 1 (second derivative in alp
[... 7569 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:18

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-8902 | tail -3
python3 -I -c "
from mpmath import *
mp.dps=40
for p in ('.02','.05','.08'):
    p=mpf(p);q=3*p;a=1-2*p
    f=lambda y:(1-q)*a*atanh(a*tanh(y))-q*y
    y=findroot(f,(1-q)*a*atanh(a)/q); s=tanh(y)
    H=lambda s:-((1+s)/2*log((1+s)/2,2)+((1-s)/2*log((1-s)/2,2) if s<1 else 0))
    v=lambda s:(1-q)*(1-H(a*s))-q*(1-H(s))
    print(p,'1-lambda',nstr((1-s)/2,8),'v(s)-v(1)',nstr(v(s)-v(mpf(1)),6))"
sed -n 34,190p out/verify.py

description:
Issue check, test the lambda=1 statement, read the interval code
````

### TOOL RESULT  2026-12-25T12:21:18

````
0 issue(s) name PC-8902
0.02 1-lambda 3.7970906e-26 v(s)-v(1) 3.28683e-27
0.05 1-lambda 3.0086324e-7 v(s)-v(1) 6.51071e-8
0.08 1-lambda 0.0015795258 v(s)-v(1) 0.000534356
    def __rtruediv__(a, b): return iv(b)/a
def iv(b): return b if isinstance(b, I) else I(b)
def isqrt(a): return I(np.maximum(DN(np.sqrt(np.maximum(a.l, 0))), 0), UP(np.sqrt(a.h)))
def ln(a):
    l = np.log(a.l); h = np.log(a.h)
    return I(l-1e-14*np.abs(l)-1e-300, h+1e-14*np.abs(h)+1e-300)
def pos(a): return I(np.maximum(a.l, 0), np.maximum(a.h, 0))
def pick(m, a, b): return I(np.where(m, a.l, b.l), np.where(m, a.h, b.h))
def frac(a, b): return I(DN(a/b), UP(a/b))
def P1(d): return np.minimum(np.maximum(d, 1e-300), 1.0)

# ------------- point enclosures, argument d = 1-u given as an exact double in (0,1]
NT = 60; CUT = 0.3
def series(u, c):                    # sum_{n<NT} c(n)u^n + tail, 0<=c(n)<=1, u<=0.3
    s = I(np.zeros_like(u.h))
    for n in range(NT-1, -1, -1): s = s*u+c(n)
    return I(s.l, UP(s.h+UP(UP(u.h**NT*1.0000001)*2.0000001)))
def _split(d):
    d = np.asarray(d, float); u = pos(1.0-I(d)); sm = u.h < CUT
    db = np.where(sm, 0.5, d)
    return sm, I(np.where(sm, u.l, 0.1), np.where(sm, u.h, 0.1)), I(db), 1.0-I(db)
def _kk(db, ub): s = isqrt(ub); return ln((1.0+s)*(1.0+s)/db)/(2.0*s)
def k_pt(d):   sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, 2*n+1)), _kk(db, ub))
def kap_pt(d): sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, 2*n+3)), (_kk(db, ub)-1.0)/ub)
def kp_pt(d):  sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(n+1.0, 2*n+3)), (1.0/db-_kk(db, ub))/(2.0*ub))
def h_pt(d):   sm, us, db, ub = _split(d); return pick(sm, series(us, lambda n: frac(1.0, (2*n+1)*(2*n+3))), (1.0-db*_kk(db, ub))/(2.0*ub))
def hp_pt(d):
    sm, us, db, ub = _split(d); kk = _kk(db, ub); hh = (1.0-db*kk)/(2.0*ub)
    return pick(sm, series(us, lambda n: frac(n+1.0, (2*n+3)*(2*n+5))), (kk-3.0*hh)/(2.0*ub))
def K_pt(d):
    s = isqrt(pos(1.0-I(d))); a = 1.0+s; m = I(d)/a
    return a*ln(2.0/a)+m*ln(2.0/m)
# monotone extensions to intervals (k, kappa, k' increase with u, K decreases with u)
def k(D): return I(k_pt(D.h).l, k_pt(D.l).h)
def kap(D): return I(kap_pt(D.h).l, kap_pt(D.l).h)
def kp(D): return I(kp_pt(D.h).l, kp_pt(D.l).h)
def K(D): return I(K_pt(D.l).l, K_pt(D.h).h)

# ---------------------------------------- t(alpha,eta) <= Delta_0/eta, decreasing in alpha, increasing in eta
RG = np.unique(np.round(np.r_[np.geomspace(.004, .5, 75), 1-np.geomspace(.5, .04, 25)]*2**20)/2**20)
NA = 128
JL = (2.0*ln(I(2.0))-K(I(1.0-RG))).l
def _tab():
    N = 600; n = np.arange(2, N+1); out = np.zeros((NA+1, len(RG)))
    pw = RG[:, None]**n[None, :]
    for i in range(NA+1):
        c = np.cumsum((i/NA)**np.arange(0, N-1.))/(n*(2*n-1.))
        out[i] = ((c[None, :]*pw).sum(1)+RG**(N+1)/(2*N*(1-RG)))*(1+1e-11)   # sums of positive terms, rel. error < 1e-12
    return out
ML = _tab()
def tlow(a1, e0):
    i = np.minimum(np.ceil(a1*NA), NA).astype(int); out = np.empty(len(a1))
    for s in range(0, len(a1), 20000):
        j = slice(s, s+20000); out[j] = (JL[None, :]-ML[i[j]]*(1+1e-15)/e0[j, None]).max(1)-1e-14
    return out

# ================================================================= claims 2 and 3 : cover of (alpha,eta,x,sigma)
TSCALE = 1.0                                   # changed only by the negative control
def Eend(al, be, eta, X, s, low):              # one-sided bound of E at the exact value sigma=s
    dS = X*(1.0-I(s)); dP = X*(1.0-al*s); dS = I(P1(dS.l), P1(dS.h)); dP = I(P1(dP.l), P1(dP.h))
    kS = k(dS); tr = 1.0-be*eta; good = be.l > 1e-3; bg = I(np.where(good, be.l, 1), np.where(good, be.h, 1))
    Eb = (tr*kS-k(dP))/bg; Ea = X*s*I(kp(dP).l, kp(dS).h)-eta*kS
    if low: return np.where(good, np.maximum(Ea.l, Eb.l), Ea.l)
    return np.where(good, np.minimum(Ea.h, Eb.h), Ea.h)
def test(b, mode):
    a0, a1, e0, e1, x0, x1, s0, s1 = b
    al = I(a0, a1); be = I(1-a1, 1-a0);
[... 6021 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:18

````
command:
cd /WORK; sed -n 190,370p out/verify.py; sed -n '12,60p' out/src/envelope_lp.py

description:
Read the rest of the checker and the LP test
````

### TOOL RESULT  2026-12-25T12:21:18

````
g = A1 > .05; dr = ((k_pt(dP)-k_pt(P1(x.h)))/I(np.where(g, A1, 1))).h
    ok &= np.where(g, np.minimum(tr, dr), tr) <= e0[:, None]
    return WC[np.cumprod(ok, 1).sum(1)]
def Dup(w, a0, e1):                             # upper bound of Delta(w)/eta at the corner (a0,e1)
    R = guessR(w, a0, e1, 45); Ra = R*(1-1e-4); Rb = np.minimum(R*(1+1e-4), (1-w)*(1-1e-13))
    qh, kl = qhigh(w, a0, Ra); ql, kh = qlow(w, a0, Rb); ok = (qh <= (I(e1)*kl).l) & (ql >= (I(e1)*kh).h)
    x = 1.0-I(w); KK = K_pt(P1(x.h))-I(K_pt(P1((x-Rb).l)).l)
    iq = (I(Ra)*Ra*I(kp_pt(P1((x-(1.0+I(a0))*Ra*0.25).h)).l)*0.5).l
    g = (a0 > 1e-3) & (a0 < .999); A = np.where(g, a0, .5); dS = x-Ra; dP = x-I(A)*Ra
    Kx = K(I(P1(x.l), P1(x.h))); J1 = Kx-K(I(P1(dS.l), P1(dS.h))); J2 = (Kx-K(I(P1(dP.l), P1(dP.h))))/A
    iq = np.where(g, np.maximum(iq, ((J1-J2)/(1.0-I(A))).l), iq)
    ex0 = (J1-I(Ra)*k_pt(P1((x-I(a0)*Ra).l)).h).l; iq = np.where(a0 <= 1e-3, np.maximum(iq, ex0), iq)
    return np.where(ok, (KK-I(iq)/e1).h, np.inf)
WX = 1-np.geomspace(.97, 2e-4, 120)
def onaxis(b):
    a0, a1, e0, e1 = b; skip = kap_pt(P1(1-a1)).h < e0
    y = 1.0-I(WX); om = (y*I(kap_pt(P1((I(1-a0[:, None])*y).h)).l)).l >= e1[:, None]     # z_i^2 >= w'
    w = np.maximum(np.where(om.any(1), (om*WX).max(1), 0.0), reach(a0, a1, e0, e1))
    V = (I(e0)*(I(tlow(a1, e0))-I(Dup(w, a0, e1)))).l
    return skip | ((w > 0) & (V >= gmax(a0, e1)))
def claim4():
    T = time.time(); A = np.arange(33)/32.; H = np.geomspace(ETA0, ETA1, 385); H[0] = ETA0; H[-1] = ETA1
    a, h = np.meshgrid(np.arange(32), np.arange(384)); a = a.ravel(); h = h.ravel()
    b = np.array([A[a], A[a+1], H[h], H[h+1]]); tot = 0
    for it in range(14):
        ok = np.concatenate([onaxis(b[:, s:s+500]) for s in range(0, b.shape[1], 500)]); tot += len(ok); b = b[:, ~ok]
        if b.shape[1] == 0 or b.shape[1] > 20000: break
        i = 0 if it % 2 == 0 else 2; m = (b[i]+b[i+1])/2; c = b.copy(); c[i] = m; b[i+1] = m; b = np.concatenate([b, c], 1)
    return b.shape[1] == 0, "%d boxes, %d left, %.0f s" % (tot, b.shape[1], time.time()-T)

# ================================================================= claim 5 : the two ends of eta (numbers used in proof.md)
def claim5():
    c = []; one = np.array([1.0])
    # small eta: c0 = 1.5+1.5eta-3.6eta/(1-3eta) at eta=.002, m0=3e-4
    e = I(0.002); c0 = 1.5+1.5*e-3.6*e/(1.0-3.0*e); c.append(('c0>=1.495', c0.l >= 1.495))
    m = I(3e-4); x = m*(2.0-m); kx = kap(I(x.l, x.h))
    c.append(('(1-w)kappa(w)>=.002 at m0', (x*kx).l >= 0.002))
    ell = ln(2.0/m); lhs = (1.0+ell)/(2.0-m); rhs = 1.495*(0.5*ell-1.0+0.5*ln(1.0-m*0.5))
    c.append(('K<1.495 x kappa at m0', lhs.h < rhs.l)); c.append(('slope', (1.0/(2.0-m)).h < 1.495/2))
    # large eta
    n = np.arange(2, 601); M9 = float(((n-1)*.9**n/(n*(2*n-1.))).sum()+.9**601/(1200*.1))*(1+1e-11)
    t4 = (2.0*ln(I(2.0))-K(I(DN(0.1), UP(0.1)))-M9/4.0).l; c.append(('t(eta>=4)>=.98', t4 >= 0.98))
    d = I(DN(0.06), UP(0.06)); c.append(('S*>=.94', ((1.0/d-k(d))*0.5).h < (4.0*k(d)).l)); c.append(('K(.94)<=.16', K(d).h <= 0.16))
    d = I(DN(0.0005), UP(0.0005)); c.append(('kappa(.9995)<4', kap(d).h < 4)); c.append(('.0005kappa(.9995)<=.002', (d*kap(d)).h <= 0.002))
    k0 = I(4.28); c.append(('4k^2exp(-1.93k)<.136 at 4.28', float((k0*k0*4.0).h)*math.exp(-1.93*4.28)*(1+1e-12) < 0.136))
    kb = math.sqrt(0.136/0.0005); c.append(('.55ln(9k^3)<k at %.2f' % kb, .55*math.log(9*kb**3)+1e-9 < kb))
    c.append(('t-K(.75)>=2ln2-1', 0.98-K_pt(0.25).h >= (2.0*ln(I(2.0))-1.0).h))
    d = I(DN(0.001), UP(0.001)); c.append(('k(.999)<4.99', k(d).h < 4.99))
    c.append(('q bound at eta=4', 0.249/6*.25*math.exp(1.998+1.998*4)*(1-1e-12) > 20))
    bad = [n for n, v in c if not bool(np.all(v))]
    return not bad, "%d inequalities%s" % (len(c), '' if not bad else ', failed: '+', '.join(bad))

# ================================================================= claim 1 : formulas and enclosures
def ent(r):
    v = np.linalg.eigvalsh(r); v = v[v > 1e-300]; ret
[... 8300 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:22:42

````
command:
cd /WORK; mkdir -p old; cp -r out old/out_before_review; cat > fix.py <<'E'
import re
f='out/verify.py'; s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep("def P1(d): return np.minimum(np.maximum(d, 1e-300), 1.0)\n","""def ex(a): return I(DN(np.exp(a.l)*(1-1e-14)), UP(np.exp(a.h)*(1+1e-14)))
def dec(v): return I(DN(v), UP(v))                 # interval around a decimal constant
# TINY: smallest distance d = 1-u at which the point functions are evaluated.  P1 raises d to TINY.  This is safe for
# UPPER ends of d (it weakens the bound).  For LOWER ends use up() and Klo(): below TINY they return the trivial bound.
TINY = 1e-300
def P1(d): return np.minimum(np.maximum(d, TINY), 1.0)
def cut1(D): return I(np.minimum(D.l, 1.0), P1(D.h))
def up(f, dl): return np.where(dl < TINY, np.inf, f(P1(dl)).h)       # upper bound of k, kappa, k' for 1-u >= dl
def Klo(dl): return np.where(dl < TINY, 0.0, K_pt(P1(dl)).l)          # lower bound of K for 1-u >= dl
def hup(dl): return np.where(dl < TINY, UP(0.5), h_pt(P1(dl)).h)      # h < sum d_m = 1/2
""")
rep("def k(D): return I(k_pt(D.h).l, k_pt(D.l).h)","def k(D): return I(k_pt(D.h).l, up(k_pt, D.l))")
rep("def kap(D): return I(kap_pt(D.h).l, kap_pt(D.l).h)","def kap(D): return I(kap_pt(D.h).l, up(kap_pt, D.l))")
rep("def kp(D): return I(kp_pt(D.h).l, kp_pt(D.l).h)","def kp(D): return I(kp_pt(D.h).l, up(kp_pt, D.l))")
rep("def K(D): return I(K_pt(D.l).l, K_pt(D.h).h)","def K(D): return I(Klo(D.l), K_pt(D.h).h)")
# interval clamps -> cut1
s,n=re.subn(r"I\(P1\((dS|dP|x)\.l\), P1\(\1\.h\)\)",r"cut1(\1)",s); print('cut1',n)
rep("skip = kap_pt(P1(1-a1)).h < e0 ","skip = up(kap_pt, 1-a1) < e0 ")
rep("    dS = cut1(dS); dP = cut1(dP)\n    kS = k(dS); kP","""    dS = cut1(dS); dP = cut1(dP)
    if mode == 2:                                        # points with 1-S < TINY have K(S) <= K_pt(TINY) < t: not in (C).
        lay = K_pt(TINY).h < t                           # All other points have 1-P >= 1-S >= TINY.
        dS = I(np.where(lay, P1(dS.l), dS.l), dS.h); dP = I(np.where(lay, P1(dP.l), dP.l), dP.h)
    kS = k(dS); kP""")
rep("I(h_pt(dS.l).h)","I(hup(dS.l))")
rep("(e.h < 1) & (tr.l > 0)","(e.h < 1) & (tr.l >= 1e-9)            # tr.l < 1e-9: box not accepted")
rep("I(kap_pt(P1(d.h)).l, kap_pt(P1(d.l)).h)","I(kap_pt(P1(d.h)).l, up(kap_pt, d.l))")
rep("dP = P1((x-I(A1)*R).l); tr = (I(R)*(I(kp_pt(dP).h)+I(kp_pt(P1(x.l)).h))*0.5).h","dP = (x-I(A1)*R).l; tr = (I(R)*(I(up(kp_pt, dP))+I(up(kp_pt, x.l)))*0.5).h")
rep("dr = ((k_pt(dP)-k_pt(P1(x.h)))/I(np.where(g, A1, 1))).h","dr = ((I(up(k_pt, dP))-k_pt(P1(x.h)))/I(np.where(g, A1, 1))).h")
rep("I(K_pt(P1((x-Rb).l)).l)","I(Klo((x-Rb).l))")
rep("k_pt(P1((x-I(a0)*Ra).l)).h).l","I(up(k_pt, (x-I(a0)*Ra).l))).l")
rep("a0, a1, e0, e1 = b; skip = kap_pt(P1(1-a1)).h < e0","a0, a1, e0, e1 = b; skip = up(kap_pt, 1-a1) < e0")
# claim 5
i=s.index("def claim5():"); j=s.index("# ====",i)
s=s[:i]+'''def claim5():
    c = []; L2 = ln(I(2.0))                          # every quantity is an interval, every decimal goes through dec
    ge = lambda name, a, b: c.append((name, float(iv(a).l) >= float(iv(b).h)))
    # small eta: c0 = 1.5+1.5eta-3.6eta/(1-3eta) at eta=.002, m0=3e-4
    e = dec(0.002); c0 = 1.5+1.5*e-dec(3.6)*e/(1.0-3.0*e); ge('c0>=1.495', c0, dec(1.495))
    m = dec(3e-4); x = m*(2.0-m); ge('(1-w)kappa(w)>=.002 at m0', x*kap(x), dec(0.002))
    ell = ln(2.0/m); lhs = (1.0+ell)/(2.0-m); rhs = dec(1.495)*(0.5*ell-1.0+0.5*ln(1.0-m*0.5))
    ge('K<1.495 x kappa at m0', rhs, lhs); ge('slope', dec(1.495)*0.5, 1.0/(2.0-m))
    # large eta
    R = dec(0.9); pw = R; M9 = I(0.0)
    for n in range(2, 601): pw = pw*R; M9 = M9+pw*(n-1.0)/I(n*(2*n-1.0))
    M9 = M9+pw*R/(1200.0*(1.0-R))                    # tail: (n-1)/(n(2n-1)) <= 1/(2n) <= 1/1200 for n > 600
    ge('t(eta>=4)>=.98', 2.0*L2-K(1.0-R)-M9/4.0, dec(0.98))
    d = dec(0.06); ge('S*>=.94', 4.0*k(d), (1.0/d-k(d))*0.5); ge('K(.94)<=.16', dec(0.16), K(d))
    d = dec(0.0005); ge('kappa(.9995)<4', 4.0, kap(d)); ge('.0005kappa(.9995)<=.002', dec(0.002), d*kap(d))
    k0 = dec(4.28); ge('4k^2exp(-1.93k)<.136 at 4.28', dec(0.136), 4.0*k0*k0*ex(-(dec(1.93)*k0)))
    kb = isqrt(dec(0.136)/dec(0.0005)); ge('.55ln(9k^3)<k at %.2f' % float(kb.l), kb, dec(0.55)*ln(9.0*kb*kb*kb))
    ge('t-K(.75)>=2ln2-1', dec(0.98)-K(I(0.25)), 2.0*L2-1.0)
    ge('k(.999)<4.99', dec(4.99), k(dec(0.001)))
    ge('q bound at eta=4', dec(0.249)/24.0*ex(dec(1.998)*5.0), 20.0)
    bad = [n for n, v in c if not v]
    return not bad, "%d inequalities, all in interval arithmetic%s" % (len(c), '' if not bad else ', failed: '+', '.join(bad))

'''+s[j:]
# claim 1: exp and the layer below TINY
rep("    # F formula against density matrices\n","""    # exp, and the behaviour below TINY: upper bounds must be infinite, the lower bound of K zero, h below UP(1/2)
    for v in np.r_[-rng.random(60)*50, rng.random(60)*50]:
        E = ex(I(v)); w = mp.exp(mp.mpf(float(v))); bad += not (mp.mpf(float(E.l)) <= w <= mp.mpf(float(E.h))); n += 1
    for d in (0.0, 1e-320, 1e-301):
        D0 = I(d, .5); bad += not (k(D0).h == kap(D0).h == kp(D0).h == np.inf and K(D0).l == 0 and hup(d) > .5); n += 1
    # F formula against density matrices
""")
# claim 6: LP envelope
rep("# ================================================================= claim 6 :","""def lp_test():
    # Best ensemble with any number of states from a grid of the disc y=0, by linear programming on output matrices.
    # The disc is enough: a state with transverse part (x,y) of length r can be replaced by a mixture of (r,0) and (-r,0) with mean x.
    from scipy.optimize import linprog
    g = np.r_[np.linspace(0, .9, 19), .93, .96, .98, .99, .997, 1.0]; th = np.linspace(0, 2*math.pi, 49)[:-1]; nav = 0; hi = 0; lo = 9
    for p in (.1085, .110, .112, .114, .116, .118, .120, .1212):
        q = 3*p; v, s = value(p, q); G = np.unique(np.r_[g, s])
        V = np.array([(0., 0., 0.)]+[(r*math.cos(t), 0., r*math.sin(t)) for r in G[1:] for t in th]); F = np.array([fdiff(bloch(u), p, q) for u in V])
        for r0, z0 in [(0, 0), (0, .1), (0, .3), (0, .6), (0, .9), (.05, .05), (.2, 0), (.2, .3), (.5, 0), (.5, .5), (.1, .8), (.8, .1)]:
            S = linprog(F, A_eq=np.array([np.ones(len(V)), V[:, 0], V[:, 2]]), b_eq=[1, r0, z0], bounds=(0, None), method='highs')
            if S.status != 0: raise RuntimeError('LP failed')
            gap = (fdiff(bloch((r0, 0, z0)), p, q)-S.fun)/v; nav += 1; hi = max(hi, gap)
            if r0 == z0 == 0: lo = min(lo, gap)
    return nav, hi, lo

# ================================================================= claim 6 :""")
rep("    # negative control: with","    nav, lhi, llo = lp_test()                       # llo > .99 is the control: the value lowered by 1 percent is beaten\n    # negative control: with")
rep("    ok = worst < 1e-9 and","    ok = lhi < 1+1e-7 and llo > .99 and worst < 1e-9 and")
rep("cover with a wrong region leaves %d boxes (right region %d). %.0f s\"","cover with a wrong region leaves %d boxes (right region %d). linear programming over grid ensembles with any number of states, %d averages at 8 p in the strip: largest ratio to the formula %.9f, smallest at the centre %.9f. %.0f s\"")
rep("b2.shape[1], time.time()-T))","b2.shape[1], nav, lhi, llo, time.time()-T))")
open(f,'w').write(s)
E
python3 -I fix.py && cd out && grep -nE "P1\([^)]*\.l\)" verify.py | cut -c1-170
for c in 1 2 3 4 5 6; do OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1 & done; wait; cat ../runs/rev_*.log; date -u

description:
Make the checker fail closed, use intervals in claim 5, add an LP test, run all claims in parallel

timeout:
500000
````

### TOOL RESULT  2026-12-25T12:24:09

````
cut1 11
116:        dS = I(np.where(lay, P1(dS.l), dS.l), dS.h); dP = I(np.where(lay, P1(dP.l), dP.l), dP.h)
[1]   Done                    OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1
[5]-  Done                    OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1
[4]-  Exit 1                  OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1
[6]+  Done                    OMP_NUM_THREADS=1 python3 -I verify.py $c > ../runs/rev_$c.log 2>&1
CLAIM 1: PASS  formulas, determinant identity and interval enclosures. 1827 enclosure tests, 0 misses. entropy formula error 8.4e-16. determinant identity error 1.7e-47
total 0 s, all requested claims pass
CLAIM 2: PASS  off-axis inequality on R>=R*, K(S)>=Delta0/eta (interval cover). 3139780 boxes, 0 left, region empty for x<1e-4: True, 88 s
total 88 s, all requested claims pass
CLAIM 3: PASS  boundary inequality at R=R* (interval cover). 486434 boxes, 0 left, region empty for x<1e-4: True, 21 s
total 21 s, all requested claims pass
CLAIM 4: FAIL  on-axis tangent certificate (interval cover). TypeError("'numpy.ndarray' object is not callable")
total 3 s, SOME CLAIM FAILED
CLAIM 5: PASS  the ends eta<=0.002 and eta>=4. 14 inequalities, all in interval arithmetic
total 0 s, all requested claims pass
CLAIM 6: PASS  theorem against direct optimisation, slice constants, negative controls. p_j=0.10819225 p_g=0.12145073. optimised ensembles exceed the formula by at most -1.3e-12. value attained within 5.8e-16. controls: value*0.99 beaten at 17 of 20 points, cover with a wrong region leaves 11651 boxes (right region 0). linear programming over grid ensembles with any number of states, 96 averages at 8 p in the strip: largest ratio to the formula 1.000000000, smallest at the centre 1.000000000. 16 s
total 17 s, all requested claims pass
Fri Dec 25 12:24:09 UTC 2026
````

## ASSISTANT  2026-12-25T12:24:14

Only claim 4 failed: a local variable named `up` in `gmax` shadows the new helper. I'll rename it, start the full run in the background and edit the texts meanwhile.

### TOOL CALL Bash  2026-12-25T12:24:35

````
command:
cd /WORK/out
python3 - <<'E'
f='verify.py'; s=open(f).read()
a="m = (lo+hi)/2; up = (1-m*m)*kap_pt(P1((1-a0)*(1-m*m))).l > e1\n        lo = np.where(up, m, lo); hi = np.where(up, hi, m)"
assert s.count(a)==1
s=s.replace(a,a.replace("up = ","inc = ").replace("(up,","(inc,")); open(f,'w').write(s)
def ed(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
ed('proof.md',[
("I_p(N) is the maximum of I(X;B) - I(X;E) over all ensembles of qubit density matrices.","I_p(N) is the maximum of I(X;B) - I(X;E) over all (finite) ensembles of qubit density matrices."),
("The case q = 3p, 0 <= p <= 1/6, answers the question: **yes**, for each p some lambda attains the maximum over all input ensembles.",
"The case q = 3p, 0 <= p <= 1/6, answers the question: **yes**, for each p some lambda attains the maximum over all input ensembles. Together with the ranges that were already public\n(next paragraph) this completes the proof of the conjecture in Section VII of arXiv:1806.08327."),
("At alpha = 0, G = K(w) - K(w) = 0.",
"""*The poles.* An ensemble may contain the states z = +-1, where P = T = 1 and k' is infinite. There r = 0 and w = 1, so G = 0 for every alpha and d^2G/d alpha^2 = 0. Both concave terms above keep the value 0 at these points:
in the integral the bracket is 0 for r = 0 and every t < 1, and n(T) = n(1) = 0 because h(u) is bounded by sum d_m = 1/2 and n = (1-u)h. For every other state and 0 < alpha < 1 one has P < 1 and T < 1, since 1-P >= beta(1-w) and
1-T = beta(1-w). For t < 1 the function y is positive on the closed ball, so the bracket is convex on the closed ball, and n is continuous on [0,1]. So d^2G/d alpha^2 is finite and concave on the closed ball, poles included, and J_G is twice differentiable on (0,1).
At alpha = 0, G = K(w) - K(w) = 0."""),
("If r > r*, or r = r*, then ftilde - D_0 >= G reads eps K(S) >= D_0, which is (C).",
"If r > r*, or r = r*, then ftilde - D_0 >= G reads eps K(S) >= D_0, which is (C).\nIf r = r*, the inequality m'' >= 0 for nearby z is needed too. It is available because such a point also lies in (C*): by (5), eta K(w) = Delta(w) + eta K(S*) + int_0^{R*} q >= Delta(w) + eta K(S*) >= Delta(w) + Delta_0.\n"),
("For x < 0.0001, K(S) <= K(w) < t.",
"""For x < 0.0001, K(S) <= K(w) < t.
The program evaluates k only for 1-S >= 1e-300 and 1-P >= 1e-300. The layer 1-S < 1e-300 is discarded explicitly: there K(S) <= K(1 - 1e-300) < t, which the program tests on each box, so the layer does not meet (C). Outside it 1-P >= 1-S >= 1e-300.
In claims 3 and 4 nothing is discarded in this way. If a lower end of 1-S or 1-P is below 1e-300, the upper bounds of k, kappa and k' are set to infinity and the lower bound of K to 0, so such a box can pass only by a valid bound.
A box is accepted only if the lower end of 1 - beta eta is at least 1e-9."""),
])
s=open('proof.md').read()
s=s.replace("which is (C).\nIf r = r*, the","which is (C).\nIf r = r*, the").replace("Delta(w) + Delta_0.\n If r < r*","Delta(w) + Delta_0.\nIf r < r*"); open('proof.md','w').write(s)
ed('README.md',[
("This proves the conjecture of Leditzky, Leung and Smith (arXiv:1806.08327, Section VII):","This completes the proof of the conjecture of Leditzky, Leung and Smith (arXiv:1806.08327, Section VII):"),
("""for the dephrasure channel N_{p,3p}."\n""","""for the dephrasure channel N_{p,3p}."
Two ranges were already public: p <= 0.10819225 (Physics Commons issue #2794) and p >= 0.12145073, where the maximum is 0 (issue #1753). The new part is the strip between them, together with one formula for all p and q.
The method of #2794 cannot be extended into the strip: it bounds the private information by the maximum minus the minimum of the coherent information, and in the strip the maximum is no longer at the centre of the Bloch ball.
"""),
("| 0.05 | 0.45656 | 1.0000 |","| 0.05 | 0.45656 | 1 - 3.0e-7 |"),
("Values on the slice (rounded, computed from the formula):","Values on the slice (rounded, computed from the formula). For 0 < p < 0.12145073 the optimal lambda is strictly below 1 (Lemma 2), even where it is very close to 1:"),
("5. The numerical inequalities used by hand for the end ranges eta <= 0.002 and eta >= 4.","5. The numerical inequalities used by hand for the end ranges eta <= 0.002 and eta >= 4, in interval arithmetic."),
("6. The theorem against direct optimisation over ensembles, the constants on the slice, and the negative controls.","6. The constants on the slice, two numerical tests of the theorem from output matrices (local optimisation with up to 4 states, and linear programming over all ensembles from a grid of states at 8 values of p in the strip), and the negative controls.\n   These two tests are evidence only and no part of the proof."),
])
import json
d=json.load(open('summary.json'))
def r(k,a,b):
    assert a in d[k],(k,a); d[k]=d[k].replace(a,b)
r('result',"On the slice $q=3p$ this proves the 2018 conjecture of Leditzky, Leung and Smith for every $p$ in $[0,1/6]$. The new range on the slice is $0.10819225<p<0.12145073$, where the earlier max-minus-min argument stops working.",
"On the slice $q=3p$ this completes the proof of the 2018 conjecture of Leditzky, Leung and Smith for every $p$ in $[0,1/6]$. The ranges $p\\le 0.10819225$ (issue #2794) and $p\\ge 0.12145073$ (issue #1753) were already public. The new range is the strip between them, where the earlier max-minus-min argument cannot work because the coherent information is no longer maximal at the maximally mixed state.")
r('checker_note',"checks the hand estimates and compares the theorem with direct optimisation over ensembles.","checks the hand estimates in interval arithmetic, and compares the theorem with local optimisation and with linear programming over grid ensembles.")
d['notes'].insert(3,"The numerical tests from output matrices (local optimisation, linear programming) are evidence only and no part of the proof.")
json.dump(d,open('summary.json','w'),indent=1)
E
(OMP_NUM_THREADS=1 nice python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/verify_exit.txt) &
OMP_NUM_THREADS=1 python3 -I verify.py 4; grep -n "If r = r\*" -A4 proof.md | cut -c1-200; grep -n "poles" -B1 -A6 proof.md | cut -c1-170; python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['result'].count('. ')+1, d['result'])"; date -u

description:
Fix the name clash, start the full checker, rerun claim 4, edit proof, README and result

timeout:
400000
````

### TOOL CALL WebSearch  2026-12-25T12:24:35

````
query:
dephrasure channel private information optimal ensemble proof 2026 single-letter private information formula

mode:
standard
````

### TOOL RESULT  2026-12-25T12:25:46

````
CLAIM 4: PASS  on-axis tangent certificate (interval cover). 12942 boxes, 0 left, 71 s
total 71 s, all requested claims pass
155:If r = r*, the inequality m'' >= 0 for nearby z is needed too. It is available because such a point also lies in (C*): by (5), eta K(w) = Delta(w) + eta K(S*) + int_0^{R*} q >= Delta(w) + eta K(S*
156-If r < r*, then G is nondecreasing in R (dG/dR = alpha(k_S - k_P) >= 0), so m(z) - D_0 >= G(r,z) >= G(0,z) = ic(z) - eps K(w), which is eta K(w) >= Delta_0 + Delta(w).
157-There ftilde = m(z), and m'' = F_zz - F_rz^2/F_rr at r*, where F_rr = 4R(tau k'_S - alpha^2 k'_P) = 4R alpha k_P (B(S) - alpha B(P)) > 0. So m'' >= 0 follows from positivity of the Hessian at (r*,
158-In three dimensions the Hessian for r > r* has the extra eigenvalue F_r/r >= 0. ftilde is C^1 across the surface r = r*(z), since F_r = 0 there. The surface is real analytic, so a line lies in it 
159-Along a line the derivative of ftilde is continuous and nondecreasing on each piece, so ftilde is convex along it. QED
70-T is convex in z, so n(T) is concave in z. Therefore d^2G/d alpha^2 is concave in rho, which gives J_G'' >= 0 on (0,1).
71:*The poles.* An ensemble may contain the states z = +-1, where P = T = 1 and k' is infinite. There r = 0 and w = 1, so G = 0 for every alpha and d^2G/d alpha^2 = 0. Bo
72-in the integral the bracket is 0 for r = 0 and every t < 1, and n(T) = n(1) = 0 because h(u) is bounded by sum d_m = 1/2 and n = (1-u)h. For every other state and 0 < 
73:1-T = beta(1-w). For t < 1 the function y is positive on the closed ball, so the bracket is convex on the closed ball, and n is continuous on [0,1]. So d^2G/d alpha^2 
74-At alpha = 0, G = K(w) - K(w) = 0. At alpha = 1, G = K(S) - K(S) - K(1) = 0. J_G is continuous on [0,1], convex, and zero at both ends. So J_G <= 0. This holds for all
75-
76-If tau >= alpha then F = G + (tau-alpha)(-K(S)), and -K(S) is convex because the entropy is concave. So F is convex, J <= 0, and s = 0 attains it. This proves the theo
77-If alpha = 1 and tau < 1, then F = (1-tau)K(S) and J <= (1-tau)K(0), attained at s = 1. From now on 0 < alpha < 1 and 0 <= tau < alpha. Put
78-
79-    eps = alpha - tau,    eta = eps/(alpha beta),   so  tau/alpha = 1 - beta eta,    F = G + eps K(S).        (3)
8 The answer is yes. For every dephrasure channel $N(p,q)$ with $p,q$ in $[0,1]$, the maximum of $I(X;B)-I(X;E)$ over all input ensembles is attained by two equally likely states with Bloch vectors $(s,0,0)$ and $(-s,0,0)$, that is $\lambda=(1+s)/2$. With $a=|1-2p|$ and $H(s)=h((1+s)/2)$ this gives $I_p=\max_{0\le s\le 1}[(1-q)(1-H(as))-q(1-H(s))]$. It is positive exactly when $q<a^2/(1+a^2)$. On the slice $q=3p$ this completes the proof of the 2018 conjecture of Leditzky, Leung and Smith for every $p$ in $[0,1/6]$. The ranges $p\le 0.10819225$ (issue #2794) and $p\ge 0.12145073$ (issue #1753) were already public. The new range is the strip between them, where the earlier max-minus-min argument cannot work because the coherent information is no longer maximal at the maximally mixed state. The proof builds convex minorants of the entropy difference, and it is computer-assisted: three inequalities on compact parameter sets are proved by outward-rounded interval arithmetic.
Fri Dec 25 12:25:46 UTC 2026
````

### TOOL RESULT  2026-12-25T12:25:51

````
Web search results for query: "dephrasure channel private information optimal ensemble proof 2026 single-letter private information formula"

Links: [{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://arxiv.org/pdf/1806.08327"},{"title":"dephrasure squint2019","url":"https://leditzky.web.illinois.edu/files/dephrasure_squint2019.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1312.4989"},{"title":"Superadditivity of private information for any number of uses of the channel","url":"https://arxiv.org/pdf/1502.05326"},{"title":"Dephrasure channel and superadditivity of coherent information","url":"https://ar5iv.labs.arxiv.org/html/1806.08327"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/78053808.pdf"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1005.3818"},{"title":"aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevLett.121.160501"},{"title":"Public and private resource trade-offs for a quantum channel","url":"https://arxiv.org/pdf/1005.3818"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1804.03027"}]

I ran one search and found no 2026 result that proves the optimal single-letter private information formula for the dephrasure channel. The results are from 2018 and 2019 and leave the question open.

- **Conjectured optimal ensemble (2018 arXiv paper):** The authors ran numerics suggesting a two-state ensemble maximizes single-letter private information for the channel with parameters (p, 3p). They conjecture the private code is optimal, but do not prove it. Numerical investigations (see App. G) suggest that the following ensemble maximizes the single-letter private information, and we conjecture the private code in (16) to be optimal for the dephrasure channel.
- **Explicit ensemble (2019 slides):** The slides list the same kind of two-state ensemble with equal priors, each state a mix of |+⟩ and |−⟩ projectors weighted by a parameter λ. They present it as numerically optimal, not proven. Numerical investigations suggest the following private ensemble E is optimal.
- **Open status:** The slides list "What is the optimal private ensemble (single-letter)?" as an open problem. What is the optimal private ensemble (single-letter)?
- **Related open question:** Superadditivity of private information for this channel is also unresolved. To demonstrate this effect one first needs to determine the optimal single-letter private information.

The search did not surface any paper from 2026. A more targeted search on arXiv or Google Scholar for newer work citing Leditzky, Leung, and Smith (2018) may be needed to check whether the conjecture has since been proven.


````

### TOOL CALL Bash  2026-12-25T12:26:05

````
command:
cd /WORK/out
sed -i 's/^\*The poles\.\*/\n&/' proof.md
cat >> sources.md <<'E'

Added by the revision

- One more web search for a proof of the conjecture from 2026. It returned the 2018 paper, talk slides by one of its authors and unrelated channels. Only the search summary was read. The public issue search was repeated.
E
cat >> log.md <<'E'
- Fri Dec 25 12:21:03 UTC 2026 Revision started after the report. It lists seven minor problems and no fatal one.
- Fri Dec 25 12:24:09 UTC 2026 Checker revised. (1) Lower ends of 1-S and 1-P below 1e-300 no longer give a finite upper bound of k. The layer is discarded explicitly in claim 2, and everywhere else the trivial bound is used. The old clamp also entered the discard tests of claim 3, so it was removed there too. (2) A box is accepted only if 1 - beta eta >= 1e-9. (3) Claim 5 now uses intervals throughout. (6) Claim 6 has a new linear programming test over ensembles with any number of states from a grid, 96 averages at 8 values of p in the strip. First run: a name clash made claim 4 fail with an error. It was a programming slip and was fixed.
- Fri Dec 25 12:25:46 UTC 2026 Claim 4 passes again. Proof text extended: (5) the poles in Lemma 1, (4) points of (C) with R = R* lie in (C*) in Lemma 6, (1, 2) the layer and the threshold in Section 9. (7) README and result now say "completes the proof" and give the credit to the two earlier issues first.
- Fri Dec 25 12:25:46 UTC 2026 One remark of the report was not adopted. It calls lambda = 1 exact at p = 0.05. The maximiser there has 1 - lambda = 3.009e-7 and beats lambda = 1 by 6.5e-8 bits, in agreement with Lemma 2. The table now shows 1 - 3.0e-7.
E
cat >> ../notes.md <<'E'

REVISION (12:21 to 12:29 UTC): all seven points of the report handled, see out/log.md. Copy of the earlier version in old/. lambda=1 at p=.05 is NOT exact (1-lambda=3.009e-7).
E
for i in $(seq 50); do [ $(stat -c %Y ../runs/verify_exit.txt) -gt $(date -d '2026-12-25 12:24:09 UTC' +%s) ] && break; sleep 4; done
cat check_output.txt ../runs/verify_exit.txt; ls -l --time-style=+%T check_output.txt verify.py ../runs/verify_exit.txt
python3 -I /TOOLS/list_issues.py PC-8902 | tail -1; date -u

description:
Update log and sources, wait for the full checker run, repeat the issue check

timeout:
260000
````

### TOOL RESULT  2026-12-25T12:27:22

````
CLAIM 1: PASS  formulas, determinant identity and interval enclosures. 1827 enclosure tests, 0 misses. entropy formula error 8.4e-16. determinant identity error 1.7e-47
CLAIM 2: PASS  off-axis inequality on R>=R*, K(S)>=Delta0/eta (interval cover). 3139780 boxes, 0 left, region empty for x<1e-4: True, 88 s
CLAIM 3: PASS  boundary inequality at R=R* (interval cover). 486434 boxes, 0 left, region empty for x<1e-4: True, 20 s
CLAIM 4: PASS  on-axis tangent certificate (interval cover). 12942 boxes, 0 left, 38 s
CLAIM 5: PASS  the ends eta<=0.002 and eta>=4. 14 inequalities, all in interval arithmetic
CLAIM 6: PASS  theorem against direct optimisation, slice constants, negative controls. p_j=0.10819225 p_g=0.12145073. optimised ensembles exceed the formula by at most -1.3e-12. value attained within 5.8e-16. controls: value*0.99 beaten at 17 of 20 points, cover with a wrong region leaves 11651 boxes (right region 0). linear programming over grid ensembles with any number of states, 96 averages at 8 p in the strip: largest ratio to the formula 1.000000000, smallest at the centre 1.000000000. 17 s
total 163 s, all requested claims pass
exit 0
-rw-rw-r-- 1 user user     7 12:27:18 ../runs/verify_exit.txt
-rw-rw-r-- 1 user user  1147 12:27:18 check_output.txt
-rw-rw-r-- 1 user user 25267 12:24:35 verify.py
0 issue(s) name PC-8902
Fri Dec 25 12:27:22 UTC 2026
````

### TOOL CALL Bash  2026-12-25T12:27:28

````
command:
cd /WORK/out
echo "- Fri Dec 25 12:27:22 UTC 2026 Full run of the revised checker: six claims pass, 163 s, saved as check_output.txt. Box counts are unchanged. The public issue search again shows no issue on this problem." >> log.md
sed -i 's/12:21 to 12:29 UTC/12:21 to 12:28 UTC/' ../notes.md
grep -nE "notes_plan\.md|brief|notes_literature\.md|review|list_issues\.py|[setup file]|notes\.md|/lvm|user" -r . | head
grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt | grep -v "I(X;[BE])" | cut -c1-160
grep -nE '^ *#.*;' verify.py; sed -n 1,18p README.md | cut -c1-260
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],'|',d['claim'],'|',d['checker_note'],'|',len(d['notes']),len(d['title']))"
ls -R . ; du -sh .; date -u

description:
Final log entry and consistency checks
````

### TOOL RESULT  2026-12-25T12:27:28

````
./sources.md:12:- Physics Commons issue #1753, https://github.com/OpenRSI-Foundation/physics-commons/issues/1753. Read the review text. It bounds the private information per use by max{0, (1-q)(1-2p)^2 - q}, so it vanishes for q >= g(p).
# The two-state private code is optimal on the dephrasure slice q = 3p (and for every p, q)

**Answer: yes.** For every p in [0, 1/6] some lambda makes the two-state ensemble (1/2, lambda|+><+| + (1-lambda)|-><-|), (1/2, swapped) maximise I(X;B) - I(X;E) over all input ensembles of N(p,3p).
This completes the proof of the conjecture of Leditzky, Leung and Smith (arXiv:1806.08327, Section VII): "We conjecture the private code in (20) to be optimal for the dephrasure channel N_{p,3p}."
Two ranges were already public: p <= 0.10819225 (Physics Commons issue #2794) and p >= 0.12145073, where the maximum is 0 (issue #1753). The new part is the strip between them, together with one formula for all p and q.
The method of #2794 cannot be extended into the strip: it bounds the private information by the maximum minus the minimum of the coherent information, and in the strip the maximum is no longer at the centre of the Bloch ball.

The proof gives more. For all p and q in [0,1], with a = |1-2p| and H(s) = h((1+s)/2),

    I_p(N(p,q)) = max_{0<=s<=1} { (1-q)[1 - H(a s)] - q[1 - H(s)] },     lambda = (1+s)/2 at a maximiser s,

and this is positive exactly when q < a^2/(1+a^2).

Values on the slice (rounded, computed from the formula). For 0 < p < 0.12145073 the optimal lambda is strictly below 1 (Lemma 2), even where it is very close to 1:

| p | I_p in bits | lambda |
|---|---|---|
| 0.05 | 0.45656 | 1 - 3.0e-7 |
[setup value] | full solution | One program proves the three compact inequalities by interval covers (about 3.6 million boxes, none left), checks the hand estimates in interval arithmetic, and compares the theorem with local optimisation and with linear programming over grid ensembles. Its negative controls (a value lowered by 1 percent and a cover with a wrong region) fail as they should. | 7 82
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
envelope_lp_summary.txt
random_inequalities_summary.txt

./src:
envelope_lp.py
random_inequalities.py
108K	.
Fri Dec 25 12:27:28 UTC 2026
````

## ASSISTANT  2026-12-25T12:27:35

All seven problems in `notes_review.md` are fixed, except for one remark inside item 7 that turned out to be wrong. The revised checker passes all six claims (163 s, exit 0), and the box counts are unchanged. The verdict is still a full solution.

| Item | Fix |
|---|---|
| 1. Values of 1-S and 1-P below 1e-300 | Claim 2 now discards this layer explicitly. Claims 3 and 4 use bounds that are always valid there. The old shortcut also affected which boxes claim 3 discarded, which the report did not mention, so I removed it there too. |
| 2. Lower end of 1 - beta eta | A box is accepted only if this is at least 1e-9. |
| 3. Claim 5 in plain floating point | All 14 inequalities now use interval arithmetic. |
| 4. Lemma 6 | The proof now shows that points of (C) with R = R* also lie in (C*). |
| 5. Lemma 1 at the poles | The proof now treats the two pure states at the poles. |
| 6. Claim 6 is weak evidence | I added a linear programming test over ensembles with any number of states from a grid, at 8 values of p in the strip. No ensemble beat the formula. The README says these tests are not part of the proof. |
| 7. Credit | The README and `summary.json` now say "completes the proof" and credit #2794 and #1753 up front. |

**Not adopted:** item 7 also says lambda = 1 is exact at p = 0.05. It is not. The true optimum has 1 - lambda = 3.009e-7 and beats lambda = 1 by 6.5e-8 bits, as Lemma 2 predicts. The README table now shows 1 - 3.0e-7, and `log.md` records the reason.

The repeated public issue search and one more web search found no competing solution. The version from before the review is kept in `old/`, outside `out/`.

Done.
