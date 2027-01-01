# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91675. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T01:02:16 to 2026-12-29T01:31:02.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T01:02:16

[Instruction text removed. It starts the work on PC-91675 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T01:02:18

````
command:
cd /WORK/PC-9012368; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-9012368 | head -40
````

### TOOL RESULT  2026-12-29T01:02:19

````
Tue Dec 29 01:02:19 UTC 2026
.:
total 148
drwxrwxr-x    7 user user  4096 Dec 29 01:02 .
drwxrwxr-x 1278 user user 57344 Dec 29 00:59 ..
-rw-rw-r--    1 user user  7597 Dec 28 23:58 notes_statement.md
-rw-rw-r--    1 user user  7282 Dec 28 23:59 code_search.md
drwxrwxr-x    8 user user  4096 Dec 29 00:02 dl
drwxrwxr-x    2 user user  4096 Dec 28 23:52 input
drwxrwxr-x    2 user user  4096 Dec 28 23:58 out
-rw-rw-r--    1 user user  6167 Dec 28 23:58 notes_plan.md
-rw-rw-r--    1 user user  7982 Dec 29 00:06 notes_literature.md
drwxrwxr-x    3 user user  4096 Dec 29 00:00 runs
drwxrwxr-x    2 user user  4096 Dec 28 23:57 scripts

input:
total 32
drwxrwxr-x 2 user user 4096 Dec 28 23:52 .
drwxrwxr-x 7 user user 4096 Dec 29 01:02 ..
-rw-rw-r-- 1 user user    2 Dec 28 23:52 accepted_results.json
-rw-rw-r-- 1 user user 2014 Dec 28 23:52 problem.json
-rw-rw-r-- 1 user user 2045 Dec 28 23:52 proposal_comments.md
-rw-rw-r-- 1 user user 1713 Dec 28 23:52 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 23:52 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 23:52 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 23:58 .
drwxrwxr-x 7 user user 4096 Dec 29 01:02 ..
-rw-rw-r-- 1 user user  886 Dec 29 00:06 log.md
-rw-rw-r-- 1 user user 1608 Dec 29 00:06 sources.md
   75  1003  6167 notes_plan.md
   75  1243  7597 notes_statement.md
   65  1286  7982 notes_literature.md
  215  3532 21746 total
[setup line removed]

## Main target
Theorem to prove. Let (B,p) be a smooth, nowhere vanishing solution of (curl B) x B = grad p, div B = 0 on a solid torus with nested
flux surfaces, and let the surfaces with irrational rotational transform be dense. If the mean first-order radial drift vanishes for
every trapped orbit, then B is quasisymmetric on every flux surface, hence axisymmetric.
So the answer to the question is NO: such an equilibrium cannot be both non-axisymmetric and exactly omnigenous.

## What counts as settled
A complete written proof of "bounce condition implies quasisymmetry on every surface" in the smooth class, with no analyticity assumed and no
genericity assumption (degenerate maxima, several wells and inflection points included), followed by a correct use of the published
rigidity theorem (Rudolph, arXiv:2612.38852, Theorem 1). A result for analytic B only does not settle it (Cary and Shasharina have that step).

## Routes
Route A (best): bounce condition -> quasisymmetry -> axisymmetry. Details of each step are in notes_statement.md.
1. Radial drift mean = alpha-derivative of the bounce action. Known, short to rederive.
2. Averaging over energy and Abel inversion: the distribution of |B| inside a well does not depend on the field line. Routine (worked out).
3. Every extremum of |B| along a line has zero alpha-derivative. Worked out here with Sard, needs a careful write-up.
4. Regular level curves are graphs over alpha, adjacent ones bounding a well keep a constant distance. Routine after 3.
5. Curves of maximal |B| are straight and closed (irrational rotation). Routine.
6. All Taylor coefficients of |B| at a maximum are the same on every line. Worked out here (ergodicity plus semicontinuity). The most delicate step.
7. t -> |B|(Phi_t(x)) is real-analytic for a smooth equilibrium. Known: Rudolph Lemma 1 (local version of a known Euler fact).
   This is the key: it turns equal Taylor coefficients into equality of the functions on whole l
[... 4165 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:02:19

````
command:
cd /WORK/PC-9012368; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-29T01:02:20

````
# Brief: exactly omnigenous smooth equilibria (PC-9012368)

## Exact statement (from the proposal)
"Decide, by theorem or verified example, whether a smooth non-axisymmetric scalar-pressure magnetohydrostatic equilibrium on nested tori (with dense
irrational winding) can be exactly omnigenous, i.e. have zero mean first-order radial drift for every trapped orbit."
Success = a full proof of NO (target below), or a verified example. Field: plasma physics. Suggested check: proof, Lean optional.

## Target theorem
B in C^inf(U,R^3), p in C^inf(U), nowhere zero B, (curl B)xB = grad p, div B = 0, nested flux surfaces in Rudolph's sense (smooth label s on U minus
axis, B.grad s = 0, grad s != 0, level sets are embedded tori around the axis Gamma, shrinking to it). Surfaces with irrational iota are dense.
Zero mean radial drift for all trapped orbits on irrational surfaces. Then B is axisymmetric.

## Setup on one irrational surface S
- Boozer angles (theta,phi): B|_S = I dtheta + G dphi, I,G constant on S. They exist because J.grad s = 0 closes the 1-form.
- alpha = theta - iota phi. f_a(phi) = |B|(theta=a+iota phi, phi). P = d_alpha f at fixed phi, Q = d_phi f at fixed alpha.
- dphi/dt = |B|^2/(G+iota I) along Phi_t (flow of B). Line element dl = |G+iota I| dphi/|B|.
- Orbit parameter h = E/mu. Well at level h = bounded component of {f_a < h}. min B < h < max B = M. Irrational winding makes every component bounded.
- v_d.grad s is proportional to (v_par^2+v_perp^2/2) (BxgradB).grad s, and BxgradB.grad s to (G d_theta - I d_phi)|B| = (G+iota I)P - I Q.
  The Q part integrates to zero over a well. Mean drift = const * d_alpha J_h, J_h = int sqrt(1-f/h)/f dphi.
  Check: d/df[sqrt(1-f/h)/f] = -(2-f/h)/(2 f^2 sqrt(1-f/h)).
- If f is constant on a line then |B| is constant on S (density), which is trivially quasisymmetric. Assume not.

## Proof steps
(1) Analyticity. Rudolph Lemma 1: Phi_t(x) analytic in t. |B(Phi_t)| = |d_t Phi_t|, phi'(t) = |B|^2/(G+iota I) != 0, so f_a is real-analytic in phi
    for every a. Hence critical points of f_a are isolated, finitely many on compact intervals.
(2) Averaging. Fix h0 < M and a well U of f_a at a regular level h0. For chi in C_c(-inf,h0): K(a) = int_U Psi(f_a) dphi, Psi(b)=int chi(h) sqrt(1-b/h)_+ /b dh.
    K is C^1, and K' = int chi(h) d_alpha J_h dh = 0 by Fubini (for each a all but finitely many h are regular, (h-b)^(-1/2) is integrable).
    No generic assumption is needed. Abel inversion gives, for all continuous g supported below h0,
      (*) int_U g(f_a) P dphi = 0,   and   (**) sum over roots f_a=b in U of P/|Q| = 0 for regular b.
(3) Lemma A. If e is a local extremum of f_a along the line, then P(e)=0. Suppose P(e)=p>0, f(e)=H<M. By (**) as b->H the two branches at e
    diverge to +inf, so another critical point e' of the same line in the same well has f(e')=H, P(e')<=0. The extremum persists for
    all nearby a (Q changes sign), so this holds for an interval of a. Set N={(a,x,y): Q(a,x)=Q(a,y)=0, f_a(x)=f_a(y), P(a,x)>p/2, P(a,y)<=0}.
    w=f_a(x)-f_a(y) has d_a w>0, so {w=0} is locally a graph a=A(x,y), and grad A=0 on N. Sard: the a-projection of N has measure zero. Contradiction.
    (Inflection points along the line are NOT covered and are not needed.)
(4) Regular level h of |B| on S (Sard). {|B|=h} is finitely many smooth closed curves. Where Q=0 on it, P!=0, so by (3) the point is not an
    extremum, and the curve crosses the line direction monotonically. So each curve is a continuous graph phi=r(a) over all a. Wells persist
    for all a. (*) with g->1 gives constant width D(h) of each well strip.
(5) Z={|B|=M}. Component of {|B|>=h} at z in Z shrinks as h->M to a set with one point per line (analyticity), so a continuous graph.
    Finitely many such curves on S (accumulation would give non-isolated zeros). Consecutive lifts satisfy g_{j+1}=g_j+D_j. Deck maps
    (a,phi)->(a+2pi,phi) and (a-2pi iota,phi+2pi) permute the g_j. So g_0(a+2pi)-g_0(a) and g_0(a+2pi iota)-g_0(a) a
[... 11587 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:02:23

````
command:
cd /WORK/PC-9012368; cat input/problem.json; echo; cat input/proposal_comments.md input/proposal_issue.md; cat out/log.md out/sources.md; ls -R dl scripts | head -60; head -c 2500 code_search.md; which python3; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; nproc
````

### TOOL RESULT  2026-12-29T01:02:24

````
{
 "no": 9012368,
 "id": "PC-9012368",
 "title": "[New problem] Exactly omnigenic smooth stellarator equilibria with scalar pressure",
 "type": "pending proposal",
 "proposal_issue": 12368,
 "note": "Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.",
 "statement": "### Field\n\nPlasma physics\n\n### Statement\n\nDecide, by theorem or verified example, whether a smooth non-axisymmetric scalar-pressure magnetohydrostatic equilibrium on nested tori (with dense irrational winding) can be exactly omnigenous, i.e. have zero mean first-order radial drift for every trapped orbit.\n\n### Best known result\n\nBurby, MacKay and Naik (Nonlinearity 36, 2023, Sec. 1) pose the question; Cary–Shasharina construct omnigenous fields without force balance; Garren–Boozer and near-axis analyses give obstructions for quasisymmetry.\n\n### Why it matters\n\nOmnigenity is the design target of modern stellarators; whether exact omnigenity is compatible with force balance away from axisymmetry decides what optimized devices can achieve in principle.\n\n### How an answer can be checked\n\nProof; the new implication (bounce means to quasisymmetry) is formalized in Lean 4 against the pinned external library; interval certificate for the sheared example.\n\n### Sources\n\n- J. W. Burby, R. S. MacKay, S. Naik, Nonlinearity 36 (2023), Sec. 1\n- F. Rudolph, arXiv:2612.38852 (Theorem 1)\n- Zhang, arXiv:2612.23286 (Theorem A)\n\n### Origin\n\nFrom the literature (open question stated in the first source)\n\n### Contributors\n\nYixiong Chen | Johns Hopkins University | | Schuture | solver\n\n### Tools used\n\nGPT-6.3 Astra selected and stated the problem from the literature; Claude Opus edited the text.\n\n### Credit consent\n\n- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).\n- [x] The website may show contributors' names and affiliations.\n"
}
# Comments on proposal #12368 (2)

## Schuture, 2026-12-28T23:18:15Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>

## Schuture, 2026-12-28T23:18:18Z

Thank you. To credit the contributors correctly, a few details are still missing:
- the box *I agree to be credited as an author ...* is not ticked
- the box *The website may show contributors' names and affiliations* is not ticked

Please edit the issue ("..." menu, then "Edit") and complete the **Contributors** field and the two **Credit consent** boxes (in a plain-text issue, the two lines `- [x] I agree to be credited as an author ...` and `- [x] The website may show contributors' names and affiliations`, as in join.txt). The intake reads the issue again automatically. This does not hold up the review of the submission.

Please do not post email addresses in the issue; we will contact contributors here on GitHub, and before a paper is finalized we will confirm each accepted contributor's name and affiliation in this issue.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; p
[... 7558 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:02:24

````
command:
P="python3 -I /TOOLS/read_paper.py 2612.38852"; $P --lines 60-160; echo ------; $P --lines 295-345; echo -----; $P --lines 505-600
````

### TOOL RESULT  2026-12-29T01:02:24

````
60: [ 14 , Appendix F] .
   61: 
   62: While I was preparing this overview, Zhang and Li posted two preprints stating results
   63: similar to Theorem 1 below [ 18 , 12 ] .
   64: The results stated here have been obtained independently.
   65: Both works assume the existence of a smooth global quasisymmetry field, while we formulate
   66: quasisymmetry on each flux surface independently using Boozer angles.
   67: 
   68: ## 2. The main result
   69: 
   70: The magnetic axis $\Gamma\subset U$ is a closed field line of ${\bm{B}}$. The terms used in the following theorem are
   71: defined precisely below.
   72: 
   73: ###### Theorem 1 .
   74: 
   75: Let ${\bm{B}}\in C^{\infty}(U;\mathbb{R}^{3})$ and $p\in C^{\infty}(U)$ solve the ideal MHD equilibrium equations.
   76: If ${\bm{B}}$ has nested flux surfaces, vanishes nowhere and is quasisymmetric, then $\Gamma$ is a circle and the
   77: rotation around its center preserves ${\bm{B}}$ and every flux surface.
   78: 
   79: A regular flux surface label is a bounded, smooth function $s:U\setminus\Gamma\to(0,\infty)$
   80: such that
   81: 
   82: (1)
   83: 
   84: ${\bm{B}}\cdot\nabla s=0$ in $U\setminus\Gamma$,
   85: 
   86: (2)
   87: 
   88: $\nabla s\neq 0$ in $U\setminus\Gamma$,
   89: 
   90: (3)
   91: 
   92: every level set of $s$ is an embedded torus surrounding $\Gamma$,
   93: 
   94: (4)
   95: 
   96: these tori shrink to $\Gamma$ as $s\to 0$.
   97: 
   98: We say that ${\bm{B}}$ has nested flux surfaces if there exists a regular flux surface label for ${\bm{B}}$.
   99: Neither the toroidal flux nor the pressure is required to be a regular flux surface label.
  100: In particular, either may be constant on an interval of flux surfaces.
  101: 
  102: Let $S_{s}$ be a flux surface and define the 1-forms
  103: 
  104: $\displaystyle\beta\coloneqq{\bm{B}}\cdot d{\bm{x}}\,|_{S_{s}}\qquad\gamma\coloneq\frac{\nabla s\times{\bm{B}}}{\lvert\nabla s\rvert^{2}}\cdot d{\bm{x}}\,|_{S_{s}}\,.$
  105: 
  106: ###### Definition 1 (Boozer angles) .
  107: 
  108: A $C^{1}$-diffeomorphism $(\vartheta,\varphi):S_{s}\to{\mathbb{T}^{2}}$ is a system of Boozer angles
  109: on $S_{s}$ if
  110: 
  111: $\displaystyle\beta$
  112: $\displaystyle=I\,d\vartheta+G\,d\varphi$
  113: 
  114: $\displaystyle\gamma$
  115: $\displaystyle=O\,d\varphi-R\,d\vartheta$
  116: 
  117: for some constants $I,G,O,R\in\mathbb{R}$.
  118: 
  119: This definition of Boozer angles works entirely on a single flux surface, no smooth
  120: dependence of the four coefficients on $s$ is assumed. The classical definition is recovered
  121: if $R=1,\,O=\iota$ and $s=\psi$, the toroidal flux divided by $2\pi$.
  122: The covariant representation ${\bm{B}}(\psi,\vartheta,\varphi)=I(\psi)\nabla\vartheta+G(\psi)\nabla\varphi+K(\psi,\vartheta,\varphi)\nabla\psi$
  123: gives the formula for $\beta$.
  124: Using the
  125: contravariant representation ${\bm{B}}=\nabla\psi\times\nabla\vartheta-\iota\nabla\psi\times\nabla\varphi$
  126: and the triple product identity gives the formula for $\gamma$:
  127: 
  128: $\displaystyle\frac{\nabla\psi\times{\bm{B}}}{|\nabla\psi|^{2}}\cdot d{\bm{x}}\,\bigg|_{S_{s}}=-d\vartheta+\iota\,d\varphi\,.$
  129: 
  130: ###### Definition 2 (Quasisymmetry) .
  131: 
  132: Assume that $(\vartheta,\varphi)$ are Boozer angles on $S_{s}$. The field ${\bm{B}}$ is quasisymmetric
  133: on $S_{s}$ if there are coprime integers $M,N$ and a smooth, $2\pi$-periodic function $b$
  134: such that
  135: 
  136: $S_{s}$ $\displaystyle|{\bm{B}}(s,\vartheta,\varphi)|=b(M\vartheta-N\varphi)\quad\text{on $ $.}$
  137: 
  138: We say ${\bm{B}}$ is quasisymmetric on $U$ if ${\bm{B}}$ is quasisymmetric on every flux surface.
  139: 
  140: The definition works entirely on a single flux surface, too.
  141: $M,N$ and the Boozer angles may be chosen independently on each flux surface.
  142: Even isodynamic surfaces are allowed, on which the helicity is undetermined.
  143: In Definitions 1 an
[... 9078 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:05:05

````
command:
cd /WORK/PC-9012368; date -u; cat > notes.md <<'E'
# Notes (started 2026-12-29 01:05 UTC)
Improved proof skeleton (all steps thought through, to be written in out/proof.md):
L1 time analyticity, own proof: cutoff flow eta_tau(x)=Phi_{tau zeta(x)}(x), v=u(eta), A=D eta. div/curl of u at eta: tr(Dv A^-1)=0,
   ax(Dv A^-1)=(A - tau v(x)grad zeta) omega. Left inverse R of (div,curl) by Newton potential in C^{gamma}->C^{1,gamma}. w=v-u solves affine fixed pt =>
   analytic function of (tau,eta) => Banach ODE d eta/d tau = zeta (u+W(tau,eta)) analytic => t->Phi_t(x) analytic.
L2 inversion exact: int_b^c (2h-b)/(sqrt(h-b)sqrt(c-h)) dh = pi c. So drift zero => pushforward of P dx by f on well is 0. No action J needed.
L3 extrema P=0 by Sard on w=f(a,x)-f(a,y).
L4 regular levels are graphs over a; widths constant. L5 top curves. L6 Puiseux coefficients, order constancy by semicontinuity. L7 analytic continuation.
L8 rational surfaces. L9 Rudolph Thm 1.
E
P="python3 -I /TOOLS/read_paper.py"; $P 2612.38852 --lines 18-60; echo -----; $P 2612.38852 --lines 160-296; echo ---- ZHANG; $P 2612.23286 --lines 205-300
````

### TOOL RESULT  2026-12-29T01:05:06

````
Tue Dec 29 01:05:06 UTC 2026
   18: Email address: [email redacted]
   19: 
   20: Date: December 23, 2026
   21: 
   22: I give an overview of a proof that every smooth, quasisymmetric, nowhere vanishing MHD
   23: equilibrium with nested flux surfaces is axisymmetric. I also present a solution to
   24: the third-order system of Taylor coefficients for quasisymmetric near-axis expansions.
   25: This system is overdetermined, which led Garren and Boozer (1991) to conclude that
   26: exact quasisymmetric, non-axisymmetric MHD equilibria do not exist.
   27: 
   28: The Lean formalization is available at
   29: github.com/finn-rudolph/quasisymmetry-lean .
   30: All proofs and the Lean code were written by AI. This document was written entirely
   31: by me (figures were created using AI).
   32: 
   33: ## 1. Introduction
   34: 
   35: Throughout, smooth means $C^{\infty}$, and analytic means real-analytic.
   36: Let $S^{1}$ be the circle and $D^{2}$ the open unit disk.
   37: We denote by $U\subset\mathbb{R}^{3}$ a solid torus (the image of a smooth embedding
   38: $S^{1}\times D^{2}\to\mathbb{R}^{3}$). The ideal MHD equilibrium equations on $U$ are
   39: 
   40: $U$ $\displaystyle(\nabla\times{\bm{B}})\times{\bm{B}}=\nabla p,\quad\nabla\cdot{\bm{B}}=0\qquad\text{in $ $,}$
   41: 
   42: (1)
   43: 
   44: where ${\bm{B}}$ is the magnetic field and $p$ is pressure.
   45: Grad conjectured that apart from certain symmetric configurations, there are no smooth
   46: families of solutions to ( 1 ) if the level sets of $p$ form nested toroidal
   47: surfaces [ 5 , 6 ] .
   48: In fall 2026, several counterexamples to this conjecture were discovered.
   49: Gómez-Serrano et al. proved the existence of smooth, non-axisymmetric solutions with nested
   50: flux surfaces, and Landreman described two explicit families [ 4 , 11 ] .
   51: Later, explicit examples without stellarator symmetry and examples with $\nabla\times{\bm{B}}=0$
   52: were discovered, too [ 8 , 13 , 16 ] .
   53: 
   54: A natural question is now whether there are any quasisymmetric solutions of ( 1 )
   55: that are not axisymmetric. Several arguments have suggested that this is not the case:
   56: Garren and Boozer showed that the system of Taylor coefficients in an expansion around
   57: the magnetic axis becomes overdetermined at third order [ 3 ] .
   58: Plunk and Helander found that, to first order in the deviation from axisymmetry,
   59: quasi-axisymmetric deformations of an axisymmetric vacuum field preserve axisymmetry
   60: [ 14 , Appendix F] .
-----
  160: that quasihelically symmetric equilibria do not exist [ 3 ] . The example shows
  161: that counting equations alone does not suffice for this conclusion.
  162: 
  163: ### 3.1. Overview
  164: 
  165: A writeup of the agents’ notes is estimated to be around 290 pages. In addition,
  166: the proof relies on computer-generated certificates. 1 1
  167: 1
  168: 
  169: A “certificate” is, in
  170: the broadest sense, a file proving a statement about an explicit system of equations.
  171: One common type is a “Nullstellensatz certificate”: Given a system of polynomial equations
  172: $f_{1}=\cdots=f_{n}=0$, it contains polynomials $g_{1},\dots,g_{n}$ such that $\sum_{i}g_{i}f_{i}=1$,
  173: which shows that the system has no solutions.
  174: 
  175: Step 1: The magnetic axis is a circle.
  176: Estimates put Step 1 at roughly 200 pages, and most of the algebraic certificates enter here.
  177: Let $B_{0}$ be the magnetic field strength on $\Gamma$.
  178: The strategy is to show that the compatibility conditions at some order in $r=\sqrt{2\psi/B_{0}}$
  179: force the curvature and torsion to be constant. This is much in the spirit of Garren
  180: and Boozer [ 3 ] . However, considering the third-order equations is not sufficient.
  181: Even at fourth order, there are local solutions with nonconstant curvature.
  182: Since the proof works locally on a small arc of the axis, it canno
[... 10245 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:05:06

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2612.27180 --lines 60-185; cd /WORK/PC-9012368/dl/chiba; sed -n 1480,1600p eq.txt
````

### TOOL RESULT  2026-12-29T01:05:06

````
60: Here $n$ denotes the outward unit normal. A flux label $\psi$ is smooth, $B\psi=0$ in $\Omega$, and $\psi$ has one value on the whole boundary. Its critical set in $\overline{\Omega}$ is a single smoothly embedded closed curve $\Gamma\subset\Omega$. The Hessian restricted to each normal plane of $\Gamma$ is definite, with either sign allowed. We require $p=P\circ\psi$ on $\overline{\Omega}$ for some function $P$ with no prescribed regularity.
   61: 
   62: A strong pair $(\psi,u)$ consists of such a label and a smooth field $u$ nonzero somewhere on $\overline{\Omega}$. In $\Omega$ they satisfy
   63: 
   64: (1.3)
   65: 
   66: $\operatorname{div}u=0,\qquad B\times u=\nabla\psi,\qquad J\times u+\nabla(B\cdot u)=0.$
   67: 
   68: Write $\mathcal{Q}(\psi,u)$ for all the conditions on the pair.
   69: 
   70: We call $\Gamma$ the magnetic axis . It is a field line of $B$. Each other nonempty level of $\psi$ is a torus, called a magnetic surface or flux surface . We prove these facts in Section 2 . The definite normal Hessian means that the label varies quadratically to leading order as one leaves the axis. In particular a constant label is inadmissible. We allow flat pressure profiles, closed magnetic field lines and surfaces with no dense field line. There is no analyticity assumption on the spatial data.
   71: 
   72: ### 1.3. The strong and weak symmetry equations
   73: 
   74: Write $\beta=B^{\flat}=B\cdot dx$, the one-form that assigns the scalar $B\cdot v$ to a displacement $v$. The generator $u$ moves points along magnetic surfaces since $u\psi=0$. Taking the curl of the cross-product equation and using both divergence equations gives $[u,B]=0$. The last equation of ( 1.3 ) is $\mathcal{L}_{u}\beta=0$, by Cartan’s formula. Evaluating on $B$ gives $u|B|^{2}=0$.
   75: 
   76: The weak equations replace the last equation of ( 1.3 ) by $u|B|=0$, keeping the other two [ 29 , eqs. (15a)–(15c)] . Thus a strong pair is weak. The strong equations control the action on every displacement through $\beta$. This invariance will force a common return time on a transverse disc. The theorem below assumes the strong equations and a single global flux label.
   77: 
   78: #### Relation to the angular formulation.
   79: 
   80: To pass from ( 1.1 ) to a smooth vector field one needs more than the expression for a scalar in a coordinate chart. For example, the sufficient criterion in [ 3 , Theorem 9.14] uses magnetohydrostatic balance, pressure constant on flux surfaces and a dense set of irrational surfaces. Here ( 1.3 ) is imposed directly, including smooth extension of the pair to the magnetic axis and the boundary. No density hypothesis enters the theorem. We do not infer this global extension from ( 1.1 ) on the regular tori.
   81: 
   82: #### Guiding-centre momentum.
   83: 
   84: In first-order guiding-centre dynamics let $v_{\parallel}$ be parallel velocity, $\mu$ magnetic moment, $m$ mass and $q$ charge. With a local vector potential $\operatorname{curl}\mathcal{A}=B$, the guiding-centre Lagrangian at fixed $\mu$ is [ 3 , 22 ]
   85: 
   86: $\left(q\mathcal{A}+mv_{\parallel}B/|B|\right)\cdot\dot{x}-mv_{\parallel}^{2}/2-\mu|B|.$
   87: 
   88: The lifted flow of $u$ keeps $v_{\parallel}$ fixed. It preserves $\beta/|B|$ and the energy, and $\mathcal{L}_{u}\mathcal{A}^{\flat}=d(\psi+\mathcal{A}\cdot u)$. Thus the variation is the total time derivative of $q(\psi+\mathcal{A}\cdot u)$. Subtracting this boundary term from the canonical momentum paired with $u$ gives the conserved quantity
   89: 
   90: $\mathcal{P}_{u}=mv_{\parallel}B\cdot u/|B|-q\psi.$
   91: 
   92: The potential has cancelled, so this expression is global. This is the symmetry mechanism of Burby, Kallinikos and MacKay [ 3 , Secs. 4–6] , with our convention for $B\times u$. Allowing approximate phase-space symmetries changes the determining equations [ 4 ] . Here $u$ is spatial and the conservation law refers to the displayed particle model.
   93: 
   9
[... 21992 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:06:42

````
command:
cd /WORK/PC-9012368; cat >> notes.md <<'E'
Details settled 01:20 UTC: order constancy of maxima is direct from pair (j,j+1) (usc + sum const, no ergodicity). Rational surfaces by Fourier support:
 hat f_n(m)=0 off Z(p_n,-q_n), helicity->inf => f_0 const, bounded => same helicity. Boozer angles: beta, gamma closed on S, developing map, smooth in s.
 Orbits only needed on a dense set of irrational surfaces. Equivalence QS <=> omnigenous on an irrational surface. Shells: QS holds, axisymmetry open there (smooth).
 Zhang/Li route needs smooth u at axis: not pursued (flux function smoothness at axis messy). Use Rudolph Thm 1 only.
E
P="python3 -I /TOOLS/read_paper.py"; $P 2609.26742 | head -40; $P 2609.26742 --grep "shear" | head -20; $P 2612.38852 --lines 596-720 | grep -v '^ *[0-9]*: *$' | head -90
cd dl/rud; ls quasisymmetry-lean quasisymmetry-lean/* | head -40; grep -rn "Rigidity" quasisymmetry-lean --include=*.lean | head -12
````

### TOOL RESULT  2026-12-29T01:06:43

````
cache file: /PAPERS/2609.26742.txt (1401 lines)
# Analytic toroidal 3D MHD equilibria and steady Euler flows with invariant surfaces

arXiv:2609.26742 (fetched 2026-12-25)

## Abstract

Families of explicit analytic solutions of the magnetohydrodynamic equilibrium equations are presented, equivalent to steady incompressible Euler flow. The solutions are non-axisymmetric and possess exact nested toroidal flux surfaces. No expansion is made in inverse aspect ratio or in the deviation from axisymmetry. The magnetic field and flux surfaces are given explicitly in Cartesian coordinates using elementary functions. The field, current density, and scalar pressure are smooth over the toroidal domain. The pressure gradient vanishes only on the magnetic axis. One family of solutions has uniform rotational transform $\iota=2$, while another family has a sheared $\iota$ profile. These counterexamples to Grad's conjecture are valuable for understanding the existence and regularity of 3D equilibria and for testing numerical codes.

Full text source: arxiv html

section headings:
   11: # Analytic toroidal 3D MHD equilibria and steady Euler flows with invariant surfaces
   19: ###### Abstract
   30: ## 1 Introduction
   92: ## 2 Solutions with integer rotational transform
   94: ### 2.1 Magnetic field and pressure
  181: ### 2.2 Field line coordinates
  225: ### 2.3 Pressure surfaces and magnetic axis
  297: ### 2.4 Rotational transform
  357: ## 3 Solutions with magnetic shear
  362: ### 3.1 Magnetic field and pressure
  442: ### 3.2 Pressure surfaces and magnetic axis
  561: ### 3.3 Rotational transform
  650: ## 4 Discussion and conclusions
  680: ## Acknowledgements
  686: ## Funding
  690: ## Declaration of interests
  694: ## Data availability statement
  698: ## Appendix A Details for section 2.2
  740: ## Appendix B Volume-averaged quantities
  745: ### B.1 Solutions with integer rotational transform
  777: ### B.2 Solutions with magnetic shear
  862: ## Appendix C Straight field line representation for the sheared-$\iota$ family
 1001: ## References
    7: Families of explicit analytic solutions of the magnetohydrodynamic equilibrium equations are presented, equivalent to steady incompressible Euler flow. The solutions are non-axisymmetric and possess exact nested toroidal flux surfaces. No expansion is made in inverse aspect ratio or in the deviation
   27: One family of solutions has uniform rotational transform $\iota=2$, while another family has a sheared $\iota$ profile.
   68: The second family has a sheared rotational transform profile.
   89: and the sheared-$\iota$ family is presented in section 3 .
  357: ## 3 Solutions with magnetic shear
  438: Figure 2: The equilibrium family with sheared $\iota$.
  656: The second family has a sheared profile of rotational transform, with $\iota$ taking on both rational and irrational values.
  777: ### B.2 Solutions with magnetic shear
  779: Finally, we compute the same quantities for the sheared-$\iota$ family.
  862: ## Appendix C Straight field line representation for the sheared-$\iota$ family
  596: [1]
  597: J. W. Burby, N. Kallinikos, and R. S. MacKay (2019)
  599: Some mathematics for quasi-symmetry .
  601: External Links: 1912.06468
  603: Cited by: §3.1 .
  605: [2]
  606: P. Constantin, V. Vicol, and J. Wu (2015)
  608: Analyticity of Lagrangian trajectories for well posed inviscid incompressible fluid models .
  610: Advances in Mathematics 285 , pp. 352–393 .
  612: External Links: Document
  614: Cited by: §3.1 .
  616: [3]
  617: D. A. Garren and A. H. Boozer (1991)
  619: Existence of quasihelically symmetric stellarators .
  621: Physics of Fluids B: Plasma Physics 3 ( 10 ), pp. 2822–2834 .
  623: External Links: Document
  625: Cited by: §1 ,
  626: §3.1 ,
  627: §3.2 ,
  628: §3 .
  630: [4]
  631: J. Gómez-Serrano, L. Liehr, and M. A. Taylor (2026)
  633: Counterexamples to grad’s conjecture .
  635: External Links: 2609.24739
  637: Cited by: §1
[... 3683 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:06:46

````
command:
cd /WORK/PC-9012368/dl/rud; sed -n 1,60p quasisymmetry-lean/README.md | cut -c1-400; ls quasisymmetry-lean/statements quasisymmetry-lean/QS/Statements | head -20; grep -rln "theorem Rigidity\|def Rigidity\|QS.Rigidity\|Rigidity :" quasisymmetry-lean | head; ls quasisymmetry-lean/QS/Defs | head -40; grep -rn "sorry\|^axiom" quasisymmetry-lean --include=*.lean | head -5
````

### TOOL RESULT  2026-12-29T01:06:47

````
# Quasisymmetric MHD equilibria with nested flux surfaces are axisymmetric

All proofs and all Lean code in this repository were developed by AI.

Link to the paper: [https://arxiv.org/abs/2612.38852](https://arxiv.org/abs/2612.38852)

This is the Lean proof of Theorem 1 in the paper. It says that for MHD
equilibria which are quasisymmetric on every flux surface, the magnetic
axis is a circle, and every rotation about the normal through its centre
preserves the domain, the magnetic field and every flux surface.

The repository also has Lean proofs of four theorems on
[analytic fields](#analytic-fields), which need quasisymmetry only on some
of the flux surfaces.

## The theorem

Let $U\subset\mathbb R^3$ be an open solid torus with a smooth, nowhere
zero magnetic field $\mathbf B$ and smooth scalar pressure $p$ satisfying

$$
\nabla\cdot \mathbf B=0,\qquad (\nabla\times \mathbf B)\times \mathbf B=\nabla p.
$$

Let $\Gamma$ be a simple closed field line. On $U\setminus\Gamma$ let $s$
be a smooth, positive, bounded flux surface label with $\nabla s\ne0$ and
$\mathbf B\cdot\nabla s=0$. For each attained value $t$, the level
$S_t=\{x\in U\setminus\Gamma:s(x)=t\}$ is compact and connected. The levels
up to and including $t$, together with $\Gamma$, form a compact
neighbourhood of $\Gamma$. Arbitrarily small labels occur and the levels
shrink to $\Gamma$ as $t\to0$.

On each $S_t$ assume there are [Boozer angles](statements/Rigidity.md#boozer-angles)
$(\vartheta,\varphi)$. These are $C^1$ angular coordinates in which the
one-forms $\mathbf B\cdot dx$ and
$|\nabla s|^{-2}(\nabla s\times\mathbf B)\cdot dx$ have constant coefficients.
Quasisymmetry means that in such coordinates

$$
|\mathbf B|=b(M\vartheta-N\varphi),\qquad \gcd(|M|,|N|)=1.
$$

Here $b$ is smooth and $2\pi$-periodic. The angles, integers and profile
can be chosen separately on each surface. Neither the pressure nor the
toroidal flux has to serve as the label. Constant pressure and isodynamic
surfaces (constant $|\mathbf B|$) are allowed.

Then for some centre $o$, unit normal $e$ and radius $r>0$,

$$
\begin{gathered}
\Gamma=\{x:(x-o)\cdot e=0,\ |x-o|=r\},\\
T_v U=U,\qquad \mathbf B(T_v x)=Q_v \mathbf B(x),\qquad T_v S_t=S_t,
\end{gathered}
$$

for every $v\in\mathbb R$, $x\in U$ and attained $t$. Here $Q_v$ rotates
vectors about $e$ by angle $v$ and $T_v x=o+Q_v(x-o)$. These are the
first two conclusions of `QS.Rigidity`.

quasisymmetry-lean/QS/Statements:
ActiveClockField.lean
ActiveClockField_witness.lean
AnalyticAxisymmetry.lean
AnalyticAxisymmetry_witness.lean
AnalyticIntervalRigidity.lean
AnalyticIntervalRigidity_witness.lean
AnalyticOpenLine.lean
AnalyticOpenLine_witness.lean
AnalyticRigidity.lean
AnalyticRigidity_witness.lean
AngularDefect.lean
AngularDefect_witness.lean
AngularRigidity.lean
AngularRigidity_witness_resonant.lean
AngularRigidity_witness_varying.lean
AxialStrength.lean
AxialStrength_witness.lean
BinormalKernelRotation.lean
BinormalKernelRotation_witness.lean
quasisymmetry-lean/QS/Statements/TransverseKernelRigidity.lean
quasisymmetry-lean/QS/Statements/AnalyticIntervalRigidity.lean
quasisymmetry-lean/QS/Statements/PressureP5Rigidity.lean
quasisymmetry-lean/QS/Statements/AngularRigidity.lean
quasisymmetry-lean/QS/Statements/BinormalMixedRigidity.lean
quasisymmetry-lean/QS/Statements/AnalyticRigidity.lean
quasisymmetry-lean/QS/Statements/Rigidity_witness.lean
quasisymmetry-lean/QS/Statements/Rigidity.lean
quasisymmetry-lean/QS/Statements/PeriodicMomentRigidity.lean
quasisymmetry-lean/QS/Statements/BinormalSliceRigidity.lean
ActionAverage.lean
AngularAction.lean
AxialData.lean
BinormalMoments.lean
BoozerDisk.lean
CircularVacuum.lean
CircularVacuumOne.lean
ConicFifthValues.lean
CoreAction.lean
CoreRotation.lean
CurvaturePlaces.lean
Curves.lean
DefiniteExample.lean
DiskGauges.lean
DiskPolynomial.lean
DiskScaling.lean
DiskTransport.lean
Equilibrium.lean
FamilyTranslation.lean
Filling.lean
FillingExamples.lean
FlatCollar.lean
Frenet.lean
FrontierErrors.
[... 320 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:06:47

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2609.26742 --lines 357-470 | grep -v '^ *[0-9]*: *$'; $P 2609.26742 --lines 561-680 | grep -v '^ *[0-9]*: *$'
````

### TOOL RESULT  2026-12-29T01:06:47

````
357: ## 3 Solutions with magnetic shear
  359: We now consider a distinct family of solutions for which the rotational transform varies between flux surfaces.
  360: It turns out that calculations for this family can be expressed more concisely by using complex variables.
  362: ### 3.1 Magnetic field and pressure
  364: Choose parameters $\epsilon,S,\lambda>0$ and define the complex quantities
  366: $\omega=x+iy,\qquad K=\bar{\omega}\sqrt{1+\frac{\epsilon}{\bar{\omega}^{2}}},\qquad\Xi=\omega K+\frac{\pi}{2}-S.$
  368: (28)
  370: The bar denotes complex conjugation, and the square root is chosen to have positive real part.
  371: The field, flux label, and pressure are
  373: $\displaystyle B_{x}$
  374: $\displaystyle=\operatorname{Re}\left(\frac{ie^{-i\lambda z}}{2K}\sin\Xi\right),\qquad B_{y}=\operatorname{Im}\left(\frac{ie^{-i\lambda z}}{2K}\sin\Xi\right),$
  376: (29)
  378: $\displaystyle B_{z}$
  379: $\displaystyle=\frac{1}{\lambda}\operatorname{Re}\left(e^{-i\lambda z}\cos\Xi\right),$
  381: $\psi=\frac{1}{2}\left[\sin^{2}(\lambda z)+\left\{\operatorname{Re}\left(e^{-i\lambda z}\cos\Xi\right)\right\}^{2}\right],\qquad p=p_{a}-\frac{1}{\lambda^{2}}\psi,$
  383: (30)
  385: where $p_{a}$ is arbitrary.
  386: The parameter $\lambda$ sets the (inverse) vertical size of the flux surfaces, and also varies the pressure.
  387: The parameters $S$ and $\epsilon$ affect the shape of the magnetic axis and the rotational transform, as shown below.
  388: There is no restriction $\epsilon<1$ in this family.
  390: To verify the equilibrium equations, we first check $\nabla\cdot\mathbf{B}$ as follows.
  391: We can change variables from $(x,y)$ to $(\omega,\bar{\omega})$ in partial derivatives using
  393: $\partial_{\omega}=\frac{1}{2}(\partial_{x}-i\partial_{y}),\qquad\partial_{\bar{\omega}}=\frac{1}{2}(\partial_{x}+i\partial_{y}).$
  395: (31)
  397: The horizontal field can be written $B_{x}+iB_{y}=e^{-i\lambda z}W$ where
  398: $W=(i\sin\Xi)/(2K)$.
  399: Applying $\partial_{\omega}$, we find that $\operatorname{Re}(2e^{-i\lambda z}\partial_{\omega}W)$ equals the horizontal divergence $\partial_{x}B_{x}+\partial_{y}B_{y}$.
  400: Also, since $K^{2}=\bar{\omega}^{2}+\epsilon$, we have $\partial_{\omega}K=0$ and $\partial_{\bar{\omega}}K=\bar{\omega}/K$.
  401: Differentiating $W$ then gives $2\partial_{\omega}W=i\cos\Xi$.
  402: Hence, $\partial_{z}B_{z}$ cancels the horizontal divergence found earlier, leaving $\nabla\cdot\mathbf{B}=0$.
  404: Next we demonstrate force balance.
  405: To this end, we compute the magnetic tension using
  407: $\mathbf{B}\cdot\nabla=e^{-i\lambda z}W\partial_{\omega}+e^{i\lambda z}\bar{W}\partial_{\bar{\omega}}+B_{z}\partial_{z}.$
  409: (32)
  411: The horizontal components of the tension $T_{x,y}=\mathbf{B}\cdot\nabla B_{x,y}$ can be computed using $i\lambda B_{z}=e^{-i\lambda z}\partial_{\omega}W-e^{i\lambda z}\overline{\partial_{\omega}W}$ and $\overline{\partial_{\omega}W}=\partial_{\bar{\omega}}\bar{W}$ with ( 32 ) to find $T_{x}+iT_{y}=\mathbf{B}\cdot\nabla(e^{-i\lambda z}W)=(\partial_{x}+i\partial_{y})(|W|^{2}/2)$.
  412: To compute the vertical component of the tension, we first evaluate
  414: $\partial_{\omega}^{2}W=-K^{2}W,\qquad\partial_{\omega}\partial_{\bar{\omega}}W=-|\omega|^{2}W,\qquad W\,\partial_{\omega}^{2}W-(\partial_{\omega}W)^{2}=\frac{1}{4}.$
  416: (33)
  418: Then the vertical component of $(\mathbf{B}\cdot\nabla)\mathbf{B}$ is $\mathbf{B}\cdot\nabla B_{z}=(2/\lambda)\operatorname{Im}\{\mathbf{B}\cdot\nabla(e^{-i\lambda z}\partial_{\omega}W)\}=-(1/\lambda)\sin(\lambda z)\cos(\lambda z)$.
  419: Thus $(\mathbf{B}\cdot\nabla)\mathbf{B}=-\nabla Q$, with
  421: $Q=-\frac{|W|^{2}}{2}+\frac{1}{2\lambda^{2}}\sin^{2}(\lambda z),\qquad H=Q+\frac{|\mathbf{B}|^{2}}{2}=\frac{1}{\lambda^{2}}\psi,$
  423: (34)
  425: where the last equality follows from $B_{x}^{2}+B_{y}^{2}=|W|^{2}$.
  426: The vector identity ( 6 ) then gives $(\nabla\times\mathbf{B})\times\mathbf{B}=-\nabla H=\na
[... 10408 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:09:03

````
command:
cd /WORK/PC-9012368; cat >> notes.md <<'E'
Sharp example must use per-well shift sin(theta - iota*phi) with phi in [0,2pi] inside one well (alpha itself is not periodic). f=B0(X), phi=X+w(B0(X))sin(th0), w flat at max only.
Test equilibrium: Landreman 2609.26742 Sec 3 (eps=0 axisymmetric control, eps=2,S=1,k=0.1 nonaxisymmetric). verify.py has 5 claims.
Converse (axisymmetric => omnigenous) included: rotation acts by constant vector in the angles.
E
mkdir -p out/src out/runs
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: smooth exactly omnigenous equilibria on nested tori are axisymmetric.

Run:  python3 -I verify.py      (numpy, scipy, sympy, mpmath, about one minute)

The theorems are proved in proof.md. This program does not prove them. It tests the
identities, signs and formulas on which the proof rests, on explicit data, with code
that does not use the proof. Every CLAIM line says what was tested.
"""
import math
import sys
import time
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

RNG = np.random.default_rng(20261229)
T0 = time.time()
ok_all = True


def report(n, passed, text):
    global ok_all
    ok_all = ok_all and passed
    print(f"CLAIM {n}: {'PASS' if passed else 'FAIL'} - {text}")


def note(text):
    print("   " + text)


# ----------------------------------------------------------------------------------
# An explicit equilibrium: Landreman, arXiv:2609.26742, Section 3 (sheared family).
# eps = 0 is axisymmetric, eps > 0 is not.
# ----------------------------------------------------------------------------------
class Sheared:
    def __init__(self, eps, S=1.0, lam=1.0):
        self.eps, self.S, self.lam = eps, S, lam

    def all(self, X):
        """B, DB (DB[i,j] = d_j B_i), grad s with s = psi. X has shape (3,)."""
        x, y, z = X
        lam = self.lam
        w = complex(x, y)
        wb = w.conjugate()
        K = wb * np.sqrt(1 + self.eps / wb**2)
        Xi = w * K + math.pi / 2 - self.S
        s, c = np.sin(Xi), np.cos(Xi)
        e = np.exp(-1j * lam * z)
        W = 1j * s / (2 * K)
        W_w = 0.5j * c
        Kb = wb / K                    # d K / d wbar
        Xb = w * Kb                    # d Xi / d wbar  (d Xi / d w = K)
        W_b = 1j * c * Xb / (2 * K) - 1j * s * Kb / (2 * K**2)
        H = e * W
        Hx, Hy, Hz = e * (W_w + W_b), 1j * e * (W_w - W_b), -1j * lam * H
        C = e * c
        Cx, Cy, Cz = -e * s * (K + Xb), -1j * e * s * (K - Xb), -1j * lam * C
        B = np.array([H.real, H.imag, C.real / lam])
        DB = np.array([[Hx.real, Hy.real, Hz.real],
                       [Hx.imag, Hy.imag, Hz.imag],
                       [Cx.real / lam, Cy.real / lam, Cz.real / lam]])
        sl, cl = math.sin(lam * z), math.cos(lam * z)
        gs = C.real * np.array([Cx.real, Cy.real, Cz.real])
        gs[2] += sl * cl * lam
        return B, DB, gs

    def psi(self, X):
        x, y, z = X
        w = complex(x, y)
        wb = w.conjugate()
        K = wb * np.sqrt(1 + self.eps / wb**2)
        C = np.exp(-1j * self.lam * z) * np.cos(w * K + math.pi / 2 - self.S)
        return 0.5 * (math.sin(self.lam * z)**2 + C.real**2)

    def start(self, k, ang):
        """A point of the surface psi = k^2/2 in the half plane y = 0, x > 0."""
        z = -math.asin(k * math.sin(ang)) / self.lam
        tgt = k * math.cos(ang)

        def g(x):
            w = complex(x, 0)
            K = w * np.sqrt(1 + self.eps / w**2)
            return (np.exp(-1j * self.lam * z) * np.cos(w * K + math.pi / 2 - self.S)).real - tgt
        # on y = 0: w K = x sqrt(x^2+eps), equal to S on the axis
        x0 = math.sqrt((math.sqrt(4 * self.S**2 + self.eps**2) - self.eps) / 2)
        return np.array([brentq(g, 0.6 * x0, 1.4 * x0, xtol=1e-15), 0.0, z])


def curl_of(D):
    return np.array([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]])


# ----------------------------------------------------------------------------------
# CLAIM 1: identities behind the time analyticity of field lines
# ----------------------------------------------------------------------------------
def claim1():
    fld = Sheared(2.0)
    bal = 0.0
    for _ in range(40):
        X = fld.start(0.3 * RNG.uniform(0.1, 1), RNG.uniform(0, 2 * math.pi))
        B, DB, gs = fld.all(X)
        J = curl_of(DB)
        # p = p_a - psi / lam^2
        bal = max(bal, abs(np.trace(DB)), np.abs(np.cross(J, B) + gs / fld.lam**2).max(), abs(B @ gs))
    note(f"explicit equilibrium: largest residual of div B, force balance, B.grad s: {bal:.1e}")

    def rhs(t, Y):
        B, DB, _ = fld.all(Y[:3])
        return np.concatenate([B, (DB @ Y[3:].reshape(3, 3)).ravel()])
    worst = 0.0
    control = np.inf
    for _ in range(12):
        X = fld.start(0.3 * RNG.uniform(0.2, 1), RNG.uniform(0, 2 * math.pi))
        zeta, gz = RNG.uniform(0.2, 1), RNG.normal(size=3)     # value and gradient of the cutoff at X
        tau = RNG.uniform(0.3, 1.0)
        sol = solve_ivp(rhs, (0, tau * zeta), np.concatenate([X, np.eye(3).ravel()]),
                        method="DOP853", rtol=1e-13, atol=1e-14)
        Y = sol.y[:, -1]
        v, Dv0, _ = fld.all(Y[:3])
        A = Y[3:].reshape(3, 3) + tau * np.outer(v, gz)        # D eta
        Dv = Dv0 @ A                                           # chain rule
        om = curl_of(fld.all(X)[1])
        Ai = np.linalg.inv(A)
        r1 = abs(np.trace(Dv @ Ai))
        r2 = np.abs(curl_of(Dv @ Ai) - (A - tau * np.outer(v, gz)) @ om).max()
        worst = max(worst, r1, r2)
        control = min(control, np.abs(curl_of(Dv @ Ai) - A @ om).max())
    note(f"div and curl system for v = B(eta_tau): largest residual {worst:.1e}, "
         f"control without the cutoff term: at least {control:.1e}")
    # the left inverse of (div, curl): Fourier symbol identity, exact
    k = sp.symbols('k1:4', real=True)
    a = sp.symbols('a1:4')
    kv, av = sp.Matrix(k), sp.Matrix(a)
    lhs = (kv * kv.dot(av) - kv.cross(kv.cross(av))) - kv.dot(kv) * av
    sym = all(sp.expand(t) == 0 for t in lhs)
    note(f"identity grad div - curl curl = Laplacian (exact symbol): {sym}")
    report(1, bal < 1e-11 and worst < 1e-9 and control > 1e-3 and sym,
           "tested the div-curl identities behind Theorem 1 on an explicit 3D equilibrium. "
           "The theorem itself is proved in proof.md, Section 2.")


# ----------------------------------------------------------------------------------
# CLAIM 2: exact inversion of the bounce integrals
# ----------------------------------------------------------------------------------
def claim2():
    b, c, t, h = sp.symbols('b c t h', positive=True)
    hh = b + (c - b) * sp.sin(t)**2
    # dh / sqrt((h-b)(c-h)) = 2 dt
    val = sp.simplify(sp.integrate(sp.expand(2 * (2 * hh - b)), (t, 0, sp.pi / 2)) - sp.pi * c)
    f = sp.symbols('f', positive=True)
    W = -sp.sqrt(1 - f / h) / f
    der = sp.simplify(sp.diff(W, f) - (2 * h - f) / (2 * f**2 * sp.sqrt(h) * sp.sqrt(h - f)))
    bad = sp.simplify(sp.integrate(sp.expand(2 * (hh - b)), (t, 0, sp.pi / 2)) - sp.pi * c)
    note(f"kernel identity minus pi c: {val}. Primitive of the weight: {der}. Control kernel (h-b): {bad}")
    # a second check with 40 digits: recover the distribution from the bounce integrals
    mp.mp.dps = 40
    worst = mp.mpf(0)
    for _ in range(4):
        pts = sorted(mp.mpf(float(u)) for u in RNG.uniform(0.6, 1.2, 4))
        wts = [mp.mpf(float(u)) for u in RNG.normal(size=4)]
        cc = mp.mpf('1.25')

        def D(hv):
            return sum(q * (2 * hv - p) / mp.sqrt(hv - p) for p, q in zip(pts, wts) if p < hv)
        tot = mp.mpf(0)
        ends = pts + [cc]
        for i in range(4):
            tot += mp.quad(lambda x: D(x) / mp.sqrt(cc - x), [ends[i], (ends[i] + ends[i + 1]) / 2, ends[i + 1]],
                           maxdegree=12)
        worst = max(worst, abs(tot - mp.pi * cc * sum(wts)))
    note(f"recovered total mass of random point measures, largest error {mp.nstr(worst, 3)}")
    report(2, val == 0 and der == 0 and bad != 0 and worst < mp.mpf(10)**-15,
           "exact symbolic check of the inversion kernel (integral = pi c) and of the primitive of the drift weight.")


# ----------------------------------------------------------------------------------
# CLAIM 3: one irrational surface, omnigenous <=> quasisymmetric
# ----------------------------------------------------------------------------------
def series_inverse(coef, k, n):
    """f = M - x^(2k)(1 + coef[0] x + ...). Return c_1..c_n with x = sum c_m s^m, s^(2k) = M - f. Exact."""
    # y(x) = x (1 + ...)^(1/2k)
    e = Fraction(1, 2 * k)
    u = [Fraction(1)] + [Fraction(q) for q in coef][:n - 1]
    u += [Fraction(0)] * (n - len(u))
    r = [Fraction(1)] + [Fraction(0)] * (n - 1)           # r = u^e  by  u r' = e u' r
    for m in range(1, n):
        r[m] = sum((e * i - (m - i)) * u[i] * r[m - i] for i in range(1, m + 1)) / m
    # Lagrange inversion: c_m = (1/m) [x^(m-1)] r^(-m)
    out = []
    for m in range(1, n + 1):
        p = [Fraction(1)] + [Fraction(0)] * (n - 1)
        for q in range(1, n):
            p[q] = sum((-m * i - (q - i)) * r[i] * p[q - i] for i in range(1, q + 1)) / q
        out.append(p[m - 1] / m)
    return out


def claim3():
    # (a) both branches at a maximum come from one analytic function, with the stated signs
    mp.mp.dps = 60
    worst = mp.mpf(0)
    ctrl = mp.inf
    for k in (1, 2, 3):
        for _ in range(3):
            coef = [Fraction(int(q), 7) for q in RNG.integers(-5, 6, 4)]
            if coef[0] == 0:
                coef[0] = Fraction(1, 7)
            n = 26
            cs = [mp.mpf(q.numerator) / q.denominator for q in series_inverse(coef, k, n)]
            s = mp.mpf('0.002')

            def drop(x):
                return x**(2 * k) * (1 + sum((mp.mpf(q.numerator) / q.denominator) * x**(i + 1)
                                             for i, q in enumerate(coef)))
            right = mp.findroot(lambda x: drop(x) - s**(2 * k), (s, 1.01 * s), tol=1e-110, maxsteps=200)
            left = -mp.findroot(lambda x: drop(x) - s**(2 * k), (-s, -1.01 * s), tol=1e-110, maxsteps=200)
            rs = sum(c * s**(m + 1) for m, c in enumerate(cs))
            ls = sum((-1)**m * c * s**(m + 1) for m, c in enumerate(cs))   # (-1)^(m+1), m counted from 1
            worst = max(worst, abs(right - rs) / s, abs(left - ls) / s)
            ctrl = min(ctrl, abs(left - rs) / s)
    note(f"distances to the level on both sides of a maximum (orders 2, 4, 6): error {mp.nstr(worst, 3)}, "
         f"control with the wrong sign rule {mp.nstr(ctrl, 3)}")
    good_a = worst < mp.mpf(10)**-40 and ctrl > mp.mpf(10)**-6

    # (b) linearised condition: only quasisymmetric modes survive
    iota = (math.sqrt(5) - 1) / 2
    profiles = {
        "one nondegenerate maximum": (lambda u: 1 + 0.2 * np.cos(u), 1.2),
        "one maximum of order 4": (lambda u: 1.2 - 0.1 * (1 - np.cos(u))**2, 1.2),
        "two equal maxima of orders 4 and 2": (lambda u: 1.2 - 0.15 * np.sin(u)**2 * (1 - np.cos(u)), 1.2),
    }

    def wells(b, h):
        g = np.linspace(0, 2 * np.pi, 4001)
        v = b(g) - h
        rts = [brentq(lambda u: b(u) - h, g[i], g[i + 1], xtol=1e-15)
               for i in range(4000) if v[i] * v[i + 1] < 0]
        return [(p, q) for p, q in zip(rts[:-1], rts[1:]) if b(0.5 * (p + q)) < h]
    nq = 400
    th = (np.arange(nq) + 0.5) * np.pi / nq
    good_b = True
    for name, (b, top) in profiles.items():
        lo = b(np.linspace(0, 2 * np.pi, 4001)).min()
        smin, zero_ctrl = np.inf, 0.0
        for (M, N) in ((1, 0), (1, 1), (0, 1), (2, 1), (1, -2)):
            nu = M * iota - N
            # one representative (m, n) per class modulo (M, N): the class number is M n - m N
            for cls in range(-2, 3):
                m, n = next((m, n) for m in range(-4, 5) for n in range(-4, 5) if M * n - m * N == cls)
                r0 = (m * iota - n) / nu
                kap = cls / nu
                rows = []
                for h in lo + (top - lo) * np.linspace(0.08, 0.97, 16):
                    for (p, q) in wells(b, h):
                        u = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(th)
                        fu = b(u)
                        wt = (2 * h - fu) / (fu**2 * np.sqrt(np.maximum(h - fu, 1e-300)))
                        wt = wt * np.sin(th) * 0.5 * (q - p) * np.pi / nq
                        rows.append([kap * np.sum(wt * np.exp(1j * (r0 + j - round(r0)) * u)) for j in range(-2, 3)])
                sv = np.linalg.svd(np.array(rows), compute_uv=False)
                if cls == 0:
                    zero_ctrl = max(zero_ctrl, sv[0])
                else:
                    smin = min(smin, sv[-1] / sv[0])
        note(f"linear test, {name}: smallest relative singular value on other modes {smin:.1e}, "
             f"quasisymmetric modes {zero_ctrl:.1e}")
        good_b = good_b and smin > 1e-9 and zero_ctrl == 0.0
    report(3, good_a and good_b,
           "tested the branch series at maxima of orders 2, 4, 6 and the linearised rigidity for three profiles "
           "and five helicities. The equivalence is proved in proof.md, Section 4.")


# ----------------------------------------------------------------------------------
# CLAIM 4: the drift of trapped orbits in explicit equilibria
# ----------------------------------------------------------------------------------
def drift_ratio(fld, X0, T, frac):
    """Bounce integral of v_d . grad s over trapped orbits on the line through X0.
    Returns a list of (integral of drift) / (integral of |drift|)."""
    sol = solve_ivp(lambda t, X: fld.all(X)[0], (0, T), X0, method="DOP853", rtol=1e-13, atol=1e-14,
                    dense_output=True)
    tt = np.linspace(0, T, 6000)
    mod = np.array([np.linalg.norm(fld.all(X)[0]) for X in sol.sol(tt).T])

    def f(t):
        return np.linalg.norm(fld.all(sol.sol(t))[0])
    res = []
    lo, hi = mod.min(), mod.max()
    for fr in frac:
        h = lo + fr * (hi - lo)
        sg = np.sign(mod - h)
        rts = [brentq(lambda t: f(t) - h, tt[i], tt[i + 1], xtol=1e-14, rtol=1e-14)
               for i in range(len(tt) - 1) if sg[i] * sg[i + 1] < 0]
        for p, q in zip(rts[:-1], rts[1:]):
            if f(0.5 * (p + q)) >= h:
                continue
            n = 120
            th = (np.arange(n) + 0.5) * np.pi / n
            ts = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(th)
            val = []
            for t, sth in zip(ts, np.sin(th)):
                B, DB, gs = fld.all(sol.sol(t))
                m = np.linalg.norm(B)
                gB = DB.T @ B / m
                bb = B / m
                kappa = DB @ B / m**2 - bb * (bb @ gB) / m
                # energy per mass E = mu h with mu = 1. v_par^2 = 2 (h - B)
                vp2 = 2 * (h - m)
                vd = np.cross(bb, vp2 * kappa + gB) / m         # unit charge and mass
                val.append((vd @ gs) * m / math.sqrt(max(vp2, 1e-300)) * sth)   # dl = |B| dt
            val = np.array(val)
            res.append(val.sum() / np.abs(val).sum())
    return res


def claim4():
    # pointwise: the drift formula used in the proof
    fld = Sheared(2.0)
    worst = 0.0
    for _ in range(30):
        X = fld.start(0.3 * RNG.uniform(0.2, 1), RNG.uniform(0, 2 * math.pi))
        B, DB, gs = fld.all(X)
        m = np.linalg.norm(B)
        gB = DB.T @ B / m
        bb = B / m
        kappa = DB @ B / m**2 - bb * (bb @ gB) / m
        h = m * RNG.uniform(1.0, 1.5)
        lhs = np.cross(bb, 2 * (h - m) * kappa + gB) @ gs / m
        rhs = (2 * h - m) / m**3 * (np.cross(B, gB) @ gs)
        worst = max(worst, abs(lhs - rhs))
    note(f"drift formula v_d.grad s = (2h-B)/B^3 (B x grad B).grad s: largest residual {worst:.1e}")
    frac = (0.3, 0.6, 0.85)
    axi = drift_ratio(Sheared(0.0), Sheared(0.0).start(0.3, 0.4), 40.0, frac)
    a = max(abs(r) for r in axi)
    note(f"axisymmetric member (eps = 0): {len(axi)} trapped orbits, largest |mean drift| / mean |drift| = {a:.1e}")
    non = drift_ratio(Sheared(0.5), Sheared(0.5).start(0.3, 0.4), 40.0, frac)
    b = max(abs(r) for r in non)
    note(f"non-axisymmetric member (eps = 0.5): {len(non)} trapped orbits, largest ratio = {b:.3f}")
    report(4, worst < 1e-11 and a < 1e-7 and b > 1e-2 and len(axi) > 3 and len(non) > 3,
           "tested the drift formula and the mean drift on explicit equilibria (zero for the axisymmetric member, "
           "not zero for the other). The theorem is proved in proof.md, Section 5, and its last step cites arXiv:2612.38852.")


# ----------------------------------------------------------------------------------
# CLAIM 5: without force balance the implication fails on one surface
# ----------------------------------------------------------------------------------
def claim5():
    iota = (math.sqrt(5) - 1) / 2
    top = 1.2

    def B0(X):
        return 1 + 0.2 * np.cos(X)

    def w(b):
        d = np.maximum(top - b, 1e-12)
        return 0.8 * np.exp(-0.2 / d)

    def dw(b):
        d = np.maximum(top - b, 1e-12)
        return -w(b) * 0.2 / d**2
    X = np.linspace(0, 2 * np.pi, 200001)
    slope = np.abs(dw(B0(X)) * -0.2 * np.sin(X)).max()
    note(f"largest |d/dX w(B0(X))| on a grid = {slope:.3f} (the bound below 1 is proved in proof.md)")

    def solveX(phi, th0, odd):
        lo, hi = np.zeros_like(phi), np.full_like(phi, 2 * np.pi)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            sgn = np.where(mid < np.pi, 1.0, -1.0) if odd else 1.0
            g = mid + sgn * w(B0(mid)) * np.sin(th0) - phi
            lo, hi = np.where(g < 0, mid, lo), np.where(g < 0, hi, mid)
        return 0.5 * (lo + hi)

    def drift(h, th0, odd):
        Xh = math.acos((h - 1) / 0.2)
        s = float(w(np.array(h))) * math.sin(th0)
        p, q = Xh + s, 2 * np.pi - Xh + (-s if odd else s)
        n = 2000
        t = (np.arange(n) + 0.5) * np.pi / n
        phi = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(t)
        f = B0(solveX(phi, th0, odd))
        d = 1e-5
        P = (B0(solveX(phi, th0 + d, odd)) - B0(solveX(phi, th0 - d, odd))) / (2 * d)
        g = (2 * h - f) / (f**2 * np.sqrt(np.maximum(h - f, 1e-300))) * P * np.sin(t)
        return g.sum() / np.abs(g).sum()
    good = max(abs(drift(h, t0, False)) for h in (0.85, 0.95, 1.05, 1.12) for t0 in (0.3, 1.0, 2.5, 4.0))
    ctrl = min(abs(drift(h, t0, True)) for h in (0.95, 1.05) for t0 in (0.3, 1.0))
    # Fourier amplitude outside f = f(phi): modes with nonzero theta number
    n = 256
    ph = 2 * np.pi * np.arange(n) / n
    TH, PH = np.meshgrid(ph, ph, indexing="ij")
    F = B0(solveX(PH, TH - iota * PH, False))
    A = np.abs(np.fft.fft2(F)) / n**2
    amp = A[1:, :].max()
    note(f"mean drift / mean |drift| = {good:.1e}, control (ends moved in opposite directions) at least {ctrl:.2f}")
    note(f"largest Fourier amplitude with nonzero theta number = {amp:.4f}")
    report(5, slope < 1 and good < 1e-5 and ctrl > 0.1 and amp > 1e-3,
           "tested numerically that the smooth example on one surface has zero mean drift and is not quasisymmetric. "
           "The exact statement is proved in proof.md, Section 6.")


def main():
    print("numpy", np.__version__, " sympy", sp.__version__, " mpmath", mp.__version__)
    for fn in (claim1, claim2, claim3, claim4, claim5):
        fn()
    print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
    note(f"time {time.time() - T0:.0f} s") if "--time" in sys.argv else None
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py --time 2>&1 | tail -40
````

### TOOL RESULT  2026-12-29T01:09:24

````
numpy 2.3.4  sympy 1.14.0  mpmath 1.4.1
   explicit equilibrium: largest residual of div B, force balance, B.grad s: 5.6e-17
   div and curl system for v = B(eta_tau): largest residual 2.4e-15, control without the cutoff term: at least 3.7e-03
   identity grad div - curl curl = Laplacian (exact symbol): True
CLAIM 1: PASS - tested the div-curl identities behind Theorem 1 on an explicit 3D equilibrium. The theorem itself is proved in proof.md, Section 2.
   kernel identity minus pi c: 0. Primitive of the weight: 0. Control kernel (h-b): pi*(-b - c)/2
   recovered total mass of random point measures, largest error 5.82e-22
CLAIM 2: PASS - exact symbolic check of the inversion kernel (integral = pi c) and of the primitive of the drift weight.
   distances to the level on both sides of a maximum (orders 2, 4, 6): error 3.04e-61, control with the wrong sign rule 9.52e-5
   linear test, one nondegenerate maximum: smallest relative singular value on other modes 3.8e-04, quasisymmetric modes 0.0e+00
   linear test, one maximum of order 4: smallest relative singular value on other modes 5.9e-05, quasisymmetric modes 0.0e+00
   linear test, two equal maxima of orders 4 and 2: smallest relative singular value on other modes 4.9e-03, quasisymmetric modes 0.0e+00
CLAIM 3: PASS - tested the branch series at maxima of orders 2, 4, 6 and the linearised rigidity for three profiles and five helicities. The equivalence is proved in proof.md, Section 4.
   drift formula v_d.grad s = (2h-B)/B^3 (B x grad B).grad s: largest residual 1.1e-16
   axisymmetric member (eps = 0): 18 trapped orbits, largest |mean drift| / mean |drift| = 5.8e-13
   non-axisymmetric member (eps = 0.5): 18 trapped orbits, largest ratio = 0.995
CLAIM 4: PASS - tested the drift formula and the mean drift on explicit equilibria (zero for the axisymmetric member, not zero for the other). The theorem is proved in proof.md, Section 5, and its last step cites arXiv:2612.38852.
   largest |d/dX w(B0(X))| on a grid = 0.385 (the bound below 1 is proved in proof.md)
   mean drift / mean |drift| = 3.8e-11, control (ends moved in opposite directions) at least 1.00
   largest Fourier amplitude with nonzero theta number = 0.0125
CLAIM 5: PASS - tested numerically that the smooth example on one surface has zero mean drift and is not quasisymmetric. The exact statement is proved in proof.md, Section 6.
ALL PASS
   time 20 s

real	0m21.486s
user	0m21.076s
sys	0m0.391s
````

## ASSISTANT  2026-12-29T01:09:33

The checks pass on the first run. Before writing up, I'm re-running the prior-work search and opening the analyticity papers I want to cite.

### TOOL CALL Bash  2026-12-29T01:09:39

````
command:
cd /WORK/PC-9012368; T=/TOOLS; UA="Mozilla/5.0 (compatible; generic-research-client)"; date -u
(python3 -I $T/list_issues.py PC-9012368 > /tmp/o1.$$ 2>&1; python3 -I $T/list_issues.py PC-9012368 --comments 12368 2>&1 | tail -c 700 > /tmp/o2.$$) &
(python3 -I $T/read_paper.py 1403.5749 2>&1 | cut -c1-900 | sed -n 1,20p > /tmp/o3.$$) &
(python3 -I $T/read_paper.py 1003.4172 2>&1 | cut -c1-900 | sed -n 1,20p > /tmp/o4.$$) &
(for w in omnigenous omnigenity quasisymmetric+equilibria omnigenous+axisymmetric; do timeout 40 curl -s -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=8" | python3 -I -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception as e: print('ERR',e); sys.exit()
for h in d['hits']['hits']: print(h['created'][:16],h['doi'],h['metadata']['title'][:110])"; echo --; done > /tmp/o5.$$) &
(for id in 2612.38852 2612.23286 2612.27180 2609.26742 2211.13367; do echo "## $id"; timeout 100 python3 -I $T/list_citing.py $id --grep omnigen,quasisym,axisymm 2>&1 | cut -c1-200 | tail -12; done > /tmp/o6.$$) &
(timeout 60 curl -s -A "$UA" "http://export.arxiv.org/api/query?search_query=all:omnigenous+OR+all:omnigenity+OR+all:omnigeneity&sortBy=submittedDate&sortOrder=descending&max_results=15" | grep -E "<title>|<published>" | cut -c1-160 > /tmp/o7.$$) &
wait; for i in 1 2 3 4 5 6 7; do echo "=== $i"; cat /tmp/o$i.$$; rm /tmp/o$i.$$; done
````

### TOOL CALL WebSearch  2026-12-29T01:09:39

````
query:
exactly omnigenous MHD equilibrium must be quasisymmetric axisymmetric theorem smooth December 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:09:40

````
query:
omnigenity rigidity theorem smooth magnetohydrostatic equilibria nested flux surfaces github.io OR zenodo OR thesis "omnigenous" "axisymmetric" proof analyticity along field lines

mode:
standard
````

### TOOL RESULT  2026-12-29T01:10:33

````
Tue Dec 29 01:09:39 UTC 2026
[1]   Done                    ( python3 -I $T/list_issues.py PC-9012368 > /tmp/o1.$$ 2>&1; python3 -I $T/list_issues.py PC-9012368 --comments 12368 2>&1 | tail -c 700 > /tmp/o2.$$ )
[6]+  Done                    ( timeout 60 curl -s -A "$UA" "http://export.arxiv.org/api/query?search_query=all:omnigenous+OR+all:omnigenity+OR+all:omnigeneity&sortBy=submittedDate&sortOrder=descending&max_results=15" | grep -E "<title>|<published>" | cut -c1-160 > /tmp/o7.$$ )
[2]   Done                    ( python3 -I $T/read_paper.py 1403.5749 2>&1 | cut -c1-900 | sed -n 1,20p > /tmp/o3.$$ )
[3]   Done                    ( python3 -I $T/read_paper.py 1003.4172 2>&1 | cut -c1-900 | sed -n 1,20p > /tmp/o4.$$ )
[4]-  Done                    ( for w in omnigenous omnigenity quasisymmetric+equilibria omnigenous+axisymmetric;
do
    timeout 40 curl -s -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=8" | python3 -I -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception as e: print('ERR',e); sys.exit()
for h in d['hits']['hits']: print(h['created'][:16],h['doi'],h['metadata']['title'][:110])"; echo --;
done > /tmp/o5.$$ )
[5]+  Done                    ( for id in 2612.38852 2612.23286 2612.27180 2609.26742 2211.13367;
do
    echo "## $id"; timeout 100 python3 -I $T/list_citing.py $id --grep omnigen,quasisym,axisymm 2>&1 | cut -c1-200 | tail -12;
done > /tmp/o6.$$ )
=== 1
0 issue(s) name PC-9012368
=== 2
0 issue(s) name PC-9012368
=== 3
cache file: /PAPERS/1403.5749.txt (2015 lines)
# Analyticity of Lagrangian trajectories for well posed inviscid incompressible fluid models

arXiv:1403.5749 (fetched 2026-12-29)

## Abstract

We discuss general incompressible inviscid models, including the Euler equations, the surface quasi-geostrophic equation, incompressible porous medium equation, and Boussinesq equations. All these models have classical unique solutions, at least for short time. We show that they have real analytic Lagrangian paths. More precisely, we show that as long as a solution of any of these equations is in a class of regularity that assures Hölder continuous gradients of velocity, the corresponding Lagrangian paths are real analytic functions of time. The method of proof is conceptually straightforward and general, and we address the combinatorial issues head-on.

Full text source: arxiv html

section headings:
   11: # Analyticity of Lagrangian trajectories for well posed inviscid incompressible fluid models
   33: ###### Abstract.
   38: ## 1. Introduction
  117: ###### Theorem 1.1 ( Lagrangian analyticity in hydrodynamic equations).
  169: ## 2. Self-contained Lagrangian evolution
  176: ### 2.1. 2D Surface Quasi-Geostrophic Equation
  206: ### 2.2. The 2D Incompressible Porous Media Equation
  238: ### 2.3. The 3D Euler Equations
=== 4
cache file: /PAPERS/1003.4172.txt (2784 lines)
# Smoothness of the motion of a rigid body immersed in an incompressible perfect fluid

arXiv:1003.4172 (fetched 2026-12-29)

## Abstract

We consider the motion of a rigid body immersed in an incompressible perfect fluid which occupies a three-dimensional bounded domain. For such a system the Cauchy problem is well-posed locally in time if the initial velocity of the fluid is in the Holder space C^{1,r}. In this paper we prove that the smoothness of the motion of the rigid body may be only limited by the smoothness of the boundaries (of the body and of the domain). In particular for analytic boundaries the motion of the rigid body is analytic (till the classical solution exists and till the solid does not hit the boundary). Moreover in this case this motion depends smoothly on the initial data.

Full text source: arxiv html

section headings:
   38: ###### Abstract
   49: ## 1 Introduction
   55: ### 1.1 Analyticity of the flow of a perfect fluid in a bounded domain
   93: ###### Theorem 1 .
  105: ###### Remark 1 .
  125: ###### Theorem 2 .
  148: ###### Theorem 3 .
  178: ###### Remark 2 .
==
[... 6105 more characters cut ...]
````

### TOOL RESULT  2026-12-29T01:10:38

````
Web search results for query: "omnigenity rigidity theorem smooth magnetohydrostatic equilibria nested flux surfaces github.io OR zenodo OR thesis "omnigenous" "axisymmetric" proof analyticity along field lines"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10373904"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equilibrium","url":"https://www.osti.gov/biblio/1540145-radial-confinement-deeply-trapped-particles-non-symmetric-magnetohydrodynamic-equilibrium"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1910.01767"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equlibrium","url":"https://ar5iv.arxiv.org/html/1711.00059"},{"title":"www.osti.gov","url":"https://www.osti.gov/biblio/1597693"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equlibrium","url":"https://arxiv.org/pdf/1711.00059"},{"title":"Flexibility and rigidity of free boundary MHD equilibria","url":"https://ar5iv.arxiv.org/html/2108.05977"},{"title":"s00205 024 02078 5","url":"https://link.springer.com/10.1007/s00205-024-02078-5"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.14886"},{"title":"flexibility and rigidity of free boundary mhd equilibria","url":"https://collaborate.princeton.edu/en/publications/flexibility-and-rigidity-of-free-boundary-mhd-equilibria/"}]

I ran one search, and it did not turn up a paper that proves an omnigenity rigidity theorem for smooth magnetohydrostatic equilibria with nested flux surfaces. The closest results are these:

- **Constantin, Drivas & Ginsberg (Nonlinearity 2022), "Flexibility and rigidity of free boundary MHD equilibria."** This is the most relevant rigidity result. In 2D simply connected domains, they prove that if the magnetic field and velocity field are never commensurate, the only possible domain for any such equilibria is a disk. For φ-independent axisymmetric solutions possibly occupying toroidal domains, they prove the solution and domain must have up-down symmetry. It does not address omnigenity.
- **Sengupta & Weitzner (arXiv 1711.00059, Physics of Plasmas 2018).** This paper works analytically with a non-symmetric equilibrium. It finds that it is far easier to satisfy the omnigeneity condition than the quasisymmetry requirement. Its expansion is local, around a field-strength minimum along a field line. It is the closest match to the "analyticity along field lines" part of your query.
- **Pfefferlé, Noakes & Zhou (arXiv 1910.01767).** This paper is about rigidity of MHD equilibria under smooth incompressible ideal motion near resonant surfaces. It is not about omnigenity.
- **Recent omnigeneity work.** A January 2026 arXiv preprint (2601.14886) studies piecewise omnigenous magnetohydrodynamic equilibria as fusion reactor candidates. It is not a rigidity theorem.

I did not find any GitHub Pages, Zenodo, or thesis source in these results. A more targeted search for the specific theorem, or for the Sengupta–Weitzner analysis, would be the next step if you want to pursue it.


````

### TOOL RESULT  2026-12-29T01:10:39

````
Web search results for query: "exactly omnigenous MHD equilibrium must be quasisymmetric axisymmetric theorem smooth December 2026"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1112.5725"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equlibrium","url":"https://ar5iv.arxiv.org/html/1711.00059"},{"title":"Quasi-axisymmetric magnetic fields: weakly non-axisymmetric case in a vacuum","url":"https://arxiv.org/pdf/1801.02990"},{"title":"www.osti.gov","url":"https://www.osti.gov/biblio/1646639"},{"title":"Charged particle dynamics near an X-point of a non-symmetric magnetic field with closed field lines","url":"https://arxiv.org/pdf/2001.08470"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2502.09350"},{"title":"Required toroidal confinement for fusion and omnigeneity","url":"https://arxiv.org/pdf/2208.02391"},{"title":"Magnetic Fields with General Omnigenity","url":"https://arxiv.org/html/2305.08026v3"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equlibrium","url":"https://arxiv.org/pdf/1711.00059"},{"title":"20120130 02 QuasisymmetryImpliesOmnigenity","url":"https://terpconnect.umd.edu/~mattland/assets/notes/20120130-02_QuasisymmetryImpliesOmnigenity.pdf"}]

The search didn't turn up a clean theorem stating that every exactly omnigenous MHD equilibrium must be quasisymmetric and axisymmetric in the smooth case. The closest result is a claim about analytic fields, and the word "smooth" matters.

- **Analytic case:** A paper on general omnigenity reports that Cary and Shasharina (1997) proved the only analytic omnigenous fields are quasi-symmetric (Cary & Shasharina (1997a, b) proved that the only omnigenous fields that are analytic are those that are quasi-symmetric.).
- **Non-analytic case:** Another source describes omnigenous fields that are non-analytic as well as analytic, which suggests smooth but non-analytic omnigenous fields may escape the analytic result. I didn't find a source settling the smooth case.
- **Quasisymmetry and omnigeneity:** Quasisymmetry implies omnigenity, but not the reverse. One source notes that not every omnigenous field is quasisymmetric.
- **MHD context:** Garren and Boozer argued that quasisymmetry can hold exactly on one flux surface but generally not throughout a volume (the QS constraint can be satisfied exactly only on one flux surface and not in a given volume.). A 2023 paper also notes that prior approximately omnigenous MHD equilibria were either axisymmetric, quasi-symmetric, or has poloidally closed contours of magnetic field strength.

Bottom line: the analytic result supports the quasisymmetry conclusion, but the smooth-versus-analytic distinction is unresolved in these results. The axisymmetry part is also not established by these sources. Checking the original Cary and Shasharina papers would be the next step.


````

### TOOL CALL Bash  2026-12-29T01:10:46

````
command:
cd /WORK/PC-9012368; T=/TOOLS; UA="Mozilla/5.0 (compatible; generic-research-client)"
python3 -I $T/read_paper.py 1003.4172 --lines 55-124 | grep -v '^ *[0-9]*: *$' | cut -c1-600 | head -45; echo ----; python3 -I $T/read_paper.py 1403.5749 --lines 100-168 | grep -v '^ *[0-9]*: *$' | cut -c1-600 | head -40
curl -s -m 40 -A "$UA" "https://zenodo.org/api/records/25502018" | python3 -I -c "
import json,sys,re
h=json.load(sys.stdin); m=h['metadata']; print(h['created'],m['title'],[c['name'] for c in m['creators']]); print(re.sub('<[^>]+>','',m['description'])[:1500])"
grep -n "omnigenous" dl/chiba/ax.txt | sed -n 1,14p | cut -c1-160; sed -n 7387,7420p dl/chiba/ax.txt; grep -n "smooth" dl/chiba/eq.txt | tail -8 | cut -c1-200
````

### TOOL CALL WebSearch  2026-12-29T01:10:47

````
query:
arXiv December 2026 omnigenous equilibria quasisymmetric rigidity "omnigenity" smooth non-analytic flux surface theorem Rudolph Chiba

mode:
extended
````

### TOOL RESULT  2026-12-29T01:11:00

````
55: ### 1.1 Analyticity of the flow of a perfect fluid in a bounded domain
   57: We consider a perfect incompressible fluid filling a bounded regular domain $\Omega\subset\mathbb{R}^{3}$ with impermeable boundary $\partial\Omega$, so that
   58: the velocity and pressure fields $u(t,x)$ and $p(t,x)$ satisfy the Euler equations:
   60: $\displaystyle\displaystyle\frac{\partial u}{\partial t}+(u\cdot\nabla)u+\nabla p$
   61: $\displaystyle=$
   62: $\displaystyle 0,\ \text{for}\ x\in\Omega,\ \text{for}\ t\in(-T,T),$
   64: (1)
   66: $\displaystyle\operatorname{div}u$
   67: $\displaystyle=$
   68: $\displaystyle 0,\ \text{for}\ x\in\Omega,\ \text{for}\ t\in(-T,T),$
   70: (2)
   72: $\displaystyle u|_{t=0}$
   73: $\displaystyle=$
   74: $\displaystyle u_{0},\ \text{for}\ x\in\Omega,$
   76: (3)
   78: $\displaystyle u\cdot n$
   79: $\displaystyle=$
   80: $\displaystyle 0,\ \text{for}\ x\in\partial\Omega,\ \text{for}\ t\in(-T,T).$
   82: (4)
   84: Here $n$ denotes the unit outward normal on $\partial\Omega$.
   85: The existence (locally in time) and uniqueness of classical solutions to this problem is well-known, since the classical works of Lichtenstein, Günter and Wolibner who deal with the Hölder spaces $C^{\lambda,r}(\Omega)$ for $\lambda$ in $\mathbb{N}$ and $r\in(0,1)$, endowed with the norms:
   87: $\displaystyle\|u\|_{C^{\lambda,r}(\Omega)}:=\sup_{|\alpha|\leqslant\lambda}\big(\|\partial^{\alpha}u\|_{L^{\infty}(\Omega)}+\sup_{x\neq y\in\Omega}\frac{|\partial^{\alpha}u(x)-\partial^{\alpha}u(y)|}{|x-y|^{r}}\big)<+\infty.$
   89: For $\lambda$ in $\mathbb{N}$ and $r\in(0,1)$, we consider the space
   91: ${C^{\lambda,r}_{\sigma}(\Omega)}:=\Big\{u\in C^{\lambda,r}(\Omega)\ \Big/\ \operatorname{div}u=0\text{ in }\Omega\ \text{ and }\ u.n=0\text{ on }\partial\Omega\Big\}.$
   93: ###### Theorem 1 .
   95: There exists a constant $C_{*}=C_{*}(\Omega)>0$ such that, for any $\lambda$ in $\mathbb{N}$ and $r\in(0,1)$, for any $u_{0}$ in $C^{\lambda+1,r}_{\sigma}(\Omega)$, there exist
   97: $T>T_{*}(\Omega,\|u_{0}\|_{C^{\lambda+1,r}(\Omega)}):=C_{*}/\|u_{0}\|_{C^{\lambda+1,r}(\Omega)}$
   99: and a unique solution
  100: $u\in C_{w}((-T,T),C^{\lambda+1,r}(\Omega))$ of ( 1 )–( 4 ).
  102: Above, and in the sequel, $C_{w}$ refers to continuity with respect to the weak-$*$ topology of $C^{\lambda+1,r}(\Omega)$.
  103: Let us refer to the recent papers [ 7 , 12 , 13 ] .
  105: ###### Remark 1 .
  107: We consider here (and in what follows) the earlier works cited above by
  108: using Hölder spaces. Meanwhile, Theorem 1 holds also true
  109: for, say, any Sobolev space $H^{s}(\Omega)$ with $s>5/2$ or even any
  110: inhomogeneous Besov spaces $B_{p,q}^{s}(\Omega)$, with $1\leqslant p,q\leqslant+\infty$ and with $s>\frac{3}{p}+1$ (see
  111: [ 7 ] ) or $s\geqslant\frac{3}{p}+1$ if $q=1$ (so that
  112: $B_{p,q}^{s}(\Omega)$ is continuously embedded in Lip$(\Omega)$).
  113: Let us recall that it is still not known whether the classical solutions of Theorem 1 remain smooth for all times or blow up in finite times.
  114: Let us also mention the recent work by Bardos and Titi [ 2 ] which shows that the $3$d Euler equations are not well-posed in the Hölder spaces $C^{0,r}(\Omega)$, for $r\in(0,1)$.
  116: To the solution given by Theorem 1 one associates
  117: the flow $\Phi$ defined on $(-T,T)\times\Omega$ by
  119: $\partial_{t}\Phi(t,x)=u(t,\Phi(t,x))\text{ and }\Phi(0,x)=x.$
  121: The flow $\Phi$ can be seen as a continuous function of the time with values in the volume and orientation preserving diffeormorphisms defined on $\Omega$; in the sequel, in order to focus on the regularity properties, we consider $\Phi$ as a continuous function of $t\in[0,T]$ with values in the functions from $\Omega$ to $\mathbb{R}^{3}$.
  123: The first result of this paper shows that the smoothness of the trajectories is only limited by the smoothness of the domain boundary.
----
  100: We have thus the chord-arc condition
  102: (1.8)
  104: $\
[... 13061 more characters cut ...]
````

### TOOL RESULT  2026-12-29T01:11:06

````
Web search results for query: "arXiv December 2026 omnigenous equilibria quasisymmetric rigidity "omnigenity" smooth non-analytic flux surface theorem Rudolph Chiba"

Links: [{"title":"Under consideration for publication in J. Plasma Phys. 1","url":"https://arxiv.org/pdf/1909.08919"},{"title":"Omnigenity as generalized quasisymmetry","url":"https://www.alphaxiv.org/abs/1112.5725"},{"title":"On quasisymmetric plasma equilibria sustained by small force","url":"https://arxiv.org/pdf/2009.08860"},{"title":"[2612.27180] Quasisymmetry Rigidity Theorem: From strong quasisymmetry to axisymmetry in toroidal magnetohydrostatic equilibria","url":"https://arxiv.org/abs/2612.27180"},{"title":"Omnigenous stellarators with improved ideal and kinetic ballooning stability","url":"https://arxiv.org/html/2410.04576"},{"title":"Magnetic Fields with General Omnigenity","url":"https://arxiv.org/html/2305.08026"},{"title":"Optimization of Non-stellarator-symmetric Omnigenous Magnetic Fields","url":"https://arxiv.org/pdf/2612.28230"},{"title":"Omnigenous umbilic stellarators","url":"https://arxiv.org/html/2505.04211v2"},{"title":"Omnigeneity","url":"https://en.wikipedia.org/wiki/Omnigeneity"}]

I didn't find the paper you're describing. No result mentions Rudolph or Chiba, and nothing addresses smooth non-analytic omnigenous fields directly.

The closest hits:

- **Analytic case (the classical result):** One result says Cary & Shasharina (1997a); Cary & Shasharina (1997b) proved that the only omnigenous fields that are analytic are those that are quasi-symmetric. The smooth non-analytic question is the open part, and this search doesn't settle it.
- **Related rigidity result:** arXiv:2612.27180 (posted about 13 days before today) is titled "Quasisymmetry Rigidity Theorem." Its listed author is Li Hengyu, not Rudolph or Chiba. Its abstract says it proves the implication for strong quasisymmetry in smooth magnetohydrostatic equilibria on a solid torus. This is about quasisymmetry forcing axisymmetry, not omnigenity in general, so it may be what you're thinking of, but it doesn't match your author names.
- **Omnigenity as generalized quasisymmetry (arXiv:1112.5725):** This older paper says the contours of the maximum magnetic field strength B̂ must be straight lines in the (θ,ζ) plane.
- **Recent omnigenity work:** arXiv:2612.28230 (posted in the same period) extends omnigenity optimization to non-stellarator-symmetric equilibria, but it is numerical rather than a rigidity theorem.

To locate the Rudolph/Chiba paper, I'd check the arXiv listing directly for the author names, or search for "smooth omnigenous" with "non-analytic" in the title.


````

### TOOL CALL Bash  2026-12-29T01:13:53

````
command:
cd /WORK/PC-9012368/out; cat > /tmp/ed_$$.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""    iota = (math.sqrt(5) - 1) / 2
    profiles = {""","""    golden = (math.sqrt(5) - 1) / 2
    profiles = {""")
r("""    good_b = True
    for name""","""    good_b = True

    def svals(b, lo, top, M, N, m, n, iota):
        \"\"\"Relative singular values of the linear condition on the class of the mode (m, n) modulo (M, N).
        A perturbation cos/sin(m theta - n phi) of b(M theta - N phi) has, on the line a, the phase
        kappa a + r u with r = (m iota - n)/nu, kappa = (M n - m N)/nu. The factor kappa is left out.\"\"\"
        nu = M * iota - N
        r0 = (m * iota - n) / nu
        rows = []
        for h in lo + (top - lo) * np.linspace(0.08, 0.97, 16):
            for (p, q) in wells(b, h):
                u = 0.5 * (p + q) + 0.5 * (q - p) * np.cos(th)
                fu = b(u)
                wt = (2 * h - fu) / (fu**2 * np.sqrt(np.maximum(h - fu, 1e-300)))
                wt = wt * np.sin(th) * 0.5 * (q - p) * np.pi / nq
                rows.append([np.sum(wt * np.exp(1j * (r0 + j - round(r0)) * u)) for j in range(-2, 3)])
        sv = np.linalg.svd(np.array(rows), compute_uv=False)
        return sv[-1] / sv[0]
    for name""")
i=s.index("        smin, zero_ctrl = np.inf, 0.0"); j=s.index("    report(3, good_a and good_b,")
s=s[:i]+'''        smin = np.inf
        for (M, N) in ((1, 0), (1, 1), (0, 1), (2, 1), (1, -2)):
            # one representative (m, n) per class modulo (M, N), the class number is M n - m N
            for cls in (-2, -1, 1, 2):
                m, n = next((m, n) for m in range(-4, 5) for n in range(-4, 5) if M * n - m * N == cls)
                smin = min(smin, svals(b, lo, top, M, N, m, n, golden))
        note(f"linear test, {name}: smallest relative singular value on non-quasisymmetric classes {smin:.1e}")
        good_b = good_b and smin > 1e-9
    b, top = profiles["one nondegenerate maximum"]
    ctrl_b = svals(b, 0.8, top, 1, 0, 2, 1, 0.5)          # closed field lines, iota = 1/2
    note(f"control with closed field lines (iota = 1/2), where rigidity must fail: {ctrl_b:.1e}")
    good_b = good_b and ctrl_b < 1e-12
'''+s[j:]
open(p,"w").write(s)
E
python3 -I /tmp/ed_$$.py verify.py; rm /tmp/ed_$$.py
cat > proof.md <<'E'
# Smooth exactly omnigenous equilibria on nested tori are axisymmetric

## 1. Setting and results

Smooth means $C^\infty$. Analytic means real-analytic. $U\subset\mathbb R^3$ is an open solid torus, $B\in C^\infty(U;\mathbb R^3)$ has no zeros, $p\in C^\infty(U)$, and

$$(\nabla\times B)\times B=\nabla p,\qquad \nabla\cdot B=0. \tag{1.1}$$

**Nested surfaces.** There are a closed field line $\Gamma\subset U$ (the axis) and a bounded smooth function $s:U\setminus\Gamma\to(0,\infty)$ with $B\cdot\nabla s=0$ and $\nabla s\ne0$. Its level sets $S_s$ are embedded tori around $\Gamma$ that shrink to $\Gamma$ as $s\to0$. This is the definition of [R], Section 2.

**Irrational surface.** A surface $S_s$ is called irrational if some field line in it is dense in it.

**Trapped orbits and mean drift.** A particle of mass $m$, charge $q$, energy per mass $E$ and magnetic moment per mass $\mu>0$ has $v_\parallel^2=2(E-\mu|B|)$ and $v_\perp^2=2\mu|B|$ to lowest order. Put $h=E/\mu$. A trapped orbit on $S_s$ is given by a number $h$ and a bounded component $c$ of $\{|B|<h\}$ on a field line in $S_s$, with $B\cdot\nabla|B|\ne0$ at both ends of $c$. The particle bounces between the two ends in finite time. Its mean radial drift is the time average of $v_d\cdot\nabla s$ over one bounce, where

$$v_d=\frac{m}{q|B|}\,b\times\bigl(v_\parallel^2\,\kappa+\mu\nabla|B|\bigr),\qquad b=B/|B|,\quad \kappa=(b\cdot\nabla)b .$$

An electrostatic potential that is constant on the surfaces changes nothing below. $B$ is **omnigenous on** $S_s$ if the mean radial drift is zero for every trapped orbit on $S_s$. This is the condition in the question.

**Quasisymmetry on a surface.** In Boozer angles $(\vartheta,\varphi)$ of $S_s$ (Lemma 3.1) one has $|B|=\mathsf b(M\vartheta-N\varphi)$ with coprime integers $M,N$ and a smooth $2\pi$-periodic $\mathsf b$. This is [R], Definition 2. The integers may depend on the surface, and constant $|B|$ on a surface is allowed.

**Theorem 1 (field lines are analytic in time).** Let $u$ be smooth on an open set $O\subset\mathbb R^3$ with $\nabla\cdot u=0$ and $\nabla\times u\times u=\nabla q$ for a smooth function $q$ on $O$. Then every solution of $\dot x=u(x)$ in $O$ is an analytic function of $t$.

**Theorem 2 (one surface).** Let $(B,p)$ satisfy (1.1) near an embedded torus $S=S_s$ that is a level set of a smooth $s$ with $\nabla s\neq0$ and $B\cdot\nabla s=0$, let $B$ have no zeros, and let $S$ be irrational. Then $B$ is omnigenous on $S$ if and only if $B$ is quasisymmetric on $S$.

**Theorem 3 (all surfaces).** Let $(B,p)$ be a smooth solution of (1.1) on $U$ without zeros and with nested surfaces. Let the set of labels $s$ for which $S_s$ is irrational and $B$ is omnigenous on $S_s$ be dense in the set of all labels. Then $B$ is quasisymmetric on every surface $S_s$.

**Theorem 4 (answer to the question).** Under the hypotheses of Theorem 3, $\Gamma$ is a circle, and all rotations about its axis of rotation preserve $U$, $B$ and every flux surface. So a non-axisymmetric equilibrium of this kind is never exactly omnigenous. Conversely, an axisymmetric equilibrium with nested surfaces, whose rotations preserve every surface, is omnigenous on every irrational surface.

**Theorem 5 (force balance is needed).** For every irrational $\iota$ there is a smooth positive function $f$ on the torus of angles $(\vartheta,\varphi)$ that satisfies the omnigenity condition (3.5) below along all lines $\vartheta-\iota\varphi=$ const and is not of the form $\mathsf b(M\vartheta-N\varphi)$.

Theorems 1, 2, 3 and 5 are proved here completely, up to textbook facts that are named where they are used. The first statement of Theorem 4 combines Theorem 3 with [R], Theorem 1. That theorem is a preprint of December 2026. Its author gives an overview of the proof and a Lean formalization. We did not check that proof.

**Earlier results.** Cary and Shasharina stated in 1997 that an analytic exactly omnigenous field strength is quasisymmetric (we know this from the reports in [BMN] and [LC]). Chiba [C1, Theorem C.1 and Corollary 2.6] and [C2, Theorem 12.1(b)] proved for real-analytic equilibria that omnigenity on an irrational surface gives quasisymmetry, and that omnigenity on enough irrational surfaces gives axisymmetry. Steps 2, 4 and 5 of Section 4 follow the same general line as his proof. What is new here is the smooth class. In a smooth equilibrium $|B|$ is analytic along the field lines only, and it is merely smooth across them. So analytic families of critical points, the preparation theorem and analytic continuation across field lines are not available. They are replaced by Sard's theorem (Step 3), a semicontinuity argument for maxima of varying order (Step 6), and continuation along single field lines (Step 7). The analyticity along field lines is stated in [R, Lemma 1] as a local version of a known fact on the Euler equations, see [CVW] and [GST]. We give a complete local proof.

## 2. Proof of Theorem 1

Fix $x_0\in O$. It is enough to show that $t\mapsto\Phi_t(x_0)$ is analytic near $t=0$, where $\Phi_t$ is the flow of $u$, because the same statement can be applied at every point of a trajectory.

**Notation.** Let $\omega=\nabla\times u$. For a matrix $X$ let $\operatorname{ax}(X)=(X_{32}-X_{23},X_{13}-X_{31},X_{21}-X_{12})$, so that $\operatorname{ax}(Dv)=\nabla\times v$ for $(Dv)_{ij}=\partial_jv_i$. Choose a ball $\mathsf B$ with centre $x_0$ and closure in $O$, and $\zeta\in C_c^\infty(\mathsf B)$ with $\zeta=1$ near $x_0$. Fix $\gamma\in(0,1)$.

**The localized flow.** For small $|\tau|$ define $\eta_\tau(x)=\Phi_{\tau\zeta(x)}(x)$ on $\overline{\mathsf B}$. This map is smooth in $(\tau,x)$, $\eta_0=\mathrm{id}$, and

$$\partial_\tau\eta_\tau=\zeta\,v_\tau,\qquad v_\tau:=u\circ\eta_\tau. \tag{2.1}$$

Put $A=D\eta_\tau$. It is invertible for small $|\tau|$. The chain rule gives $A(x)=D\Phi_\sigma(x)|_{\sigma=\tau\zeta(x)}+\tau v_\tau(x)\otimes\nabla\zeta(x)$, and $Dv_\tau=(Du\circ\eta_\tau)A$.

**Transport of the curl.** From $\nabla\times(\omega\times u)=0$ and $\nabla\cdot u=\nabla\cdot\omega=0$ we get $(u\cdot\nabla)\omega=(\omega\cdot\nabla)u$. So $\sigma\mapsto\omega(\Phi_\sigma(x))$ and $\sigma\mapsto D\Phi_\sigma(x)\omega(x)$ solve the same linear equation $\dot y=Du(\Phi_\sigma(x))y$ with the same initial value. Hence they are equal. With the formula for $A$ this gives $\omega\circ\eta_\tau=(A-\tau v_\tau\otimes\nabla\zeta)\,\omega$.

**A div-curl system.** Since $\nabla\cdot u=0$ and $\operatorname{ax}(Du)=\omega$ at the points $\eta_\tau(x)$,

$$\operatorname{tr}(Dv_\tau A^{-1})=0,\qquad \operatorname{ax}(Dv_\tau A^{-1})=(A-\tau v_\tau\otimes\nabla\zeta)\,\omega. \tag{2.2}$$

Write $v_\tau=u+w$. The function $w$ is smooth and vanishes outside $K:=\operatorname{supp}\zeta$, because $\eta_\tau(x)=x$ there. As $\operatorname{tr}$ and $\operatorname{ax}$ are linear, (2.2) is equivalent to

$$\nabla\cdot w=\operatorname{tr}\bigl(D(u+w)(I-A^{-1})\bigr),\qquad \nabla\times w=\operatorname{ax}\bigl(D(u+w)(I-A^{-1})\bigr)+\bigl(A-I-\tau(u+w)\otimes\nabla\zeta\bigr)\omega . \tag{2.3}$$

**A left inverse.** Let $\mathcal N g(x)=-\frac1{4\pi}\int g(y)|x-y|^{-1}dy$, so $\Delta\mathcal Ng=g$ for $g\in C_c^\gamma(\mathbb R^3)$. Take $\chi\in C_c^\infty(\mathsf B)$ with $\chi=1$ on $K$, and put

$$R(d,c)=\bigl(\nabla\mathcal N(\chi d)-\nabla\times\mathcal N(\chi c)\bigr)\big|_{\overline{\mathsf B}} .$$

By the classical Hölder estimates for the Newtonian potential, $R$ is a bounded operator from $C^\gamma(\overline{\mathsf B})^{1+3}$ to $C^{1,\gamma}(\overline{\mathsf B})^3$. If $w\in C_c^\infty(\mathsf B)^3$ vanishes outside $K$, then $\nabla\cdot w$ and $\nabla\times w$ vanish outside $K$, and
$R(\nabla\cdot w,\nabla\times w)=\mathcal N(\nabla\nabla\cdot w-\nabla\times\nabla\times w)=\mathcal N\Delta w=w$. So the function $w$ in (2.3) satisfies

$$w=R\bigl(\text{right-hand sides of (2.3)}\bigr). \tag{2.4}$$

**Solving (2.4).** Let $X=C^{1,\gamma}(\overline{\mathsf B})^3$. For $(\tau,\eta)\in\mathbb R\times X$ near $(0,\mathrm{id})$ put $A=D\eta$. The map $\eta\mapsto A^{-1}$ is analytic near $\mathrm{id}$ with values in $C^\gamma$, by the Neumann series in the Banach algebra $C^\gamma(\overline{\mathsf B})^{3\times3}$. Equation (2.4) has the form $w=\mathcal L_{\tau,\eta}w+g_{\tau,\eta}$, with

$$\mathcal L_{\tau,\eta}w=R\bigl(\operatorname{tr}(Dw(I-A^{-1})),\ \operatorname{ax}(Dw(I-A^{-1}))-\tau\,w\,(\nabla\zeta\cdot\omega)\bigr).$$

Both $\mathcal L_{\tau,\eta}\in L(X)$ and $g_{\tau,\eta}\in X$ depend analytically on $(\tau,\eta)$, and $\|\mathcal L_{\tau,\eta}\|\le C(\|A-I\|_{C^\gamma}+\|I-A^{-1}\|_{C^\gamma}+|\tau|)\le\frac12$ near $(0,\mathrm{id})$. So (2.4) has exactly one solution $w=W(\tau,\eta)=(1-\mathcal L_{\tau,\eta})^{-1}g_{\tau,\eta}\in X$, and $W$ is analytic near $(0,\mathrm{id})$.

**Conclusion.** By (2.1) and uniqueness in (2.4), $\eta_\tau$ solves the ordinary differential equation

$$\frac{d\eta}{d\tau}=\zeta\,\bigl(u+W(\tau,\eta)\bigr)=:F(\tau,\eta),\qquad \eta_0=\mathrm{id}, \tag{2.5}$$

in the Banach space $X$. Here $\tau\mapsto\eta_\tau\in X$ is $C^1$, because $\eta$ is smooth in $(\tau,x)$ on a compact set. The right-hand side is analytic near $(0,\mathrm{id})$, so it extends to a bounded holomorphic map on a neighbourhood of $(0,\mathrm{id})$ in the complexification. The Picard iterates of the extended equation are holomorphic in $\tau$ on a small complex disc and converge uniformly there. Their limit is holomorphic in $\tau$, and for real $\tau$ it equals $\eta_\tau$ by uniqueness. Evaluation at $x_0$ is a bounded linear map on $X$, and $\zeta(x_0)=1$. So $\tau\mapsto\eta_\tau(x_0)=\Phi_\tau(x_0)$ is analytic near $0$. $\square$

Equation (1.1) has the form required in Theorem 1, with $u=B$ and $q=p$.

## 3. Preparations on one surface

**Lemma 3.1 (Boozer angles).** Let $S$ be as in Theorem 2, or let $S=S_{s}$ in Theorem 3. Then $p$ is constant on $S$, and $S$ has smooth angles $(\vartheta,\varphi):S\to\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2$ in which the forms

$$\beta=B\cdot dx|_S,\qquad \gamma=\frac{\nabla s\times B}{|\nabla s|^2}\cdot dx\Big|_S$$

have constant coefficients. In the setting of Theorem 3, near each label $s_0$ there is a smooth family of parametrizations $\epsilon_s:\mathbb T^2\to S_s$ such that these angles, read in $\mathbb T^2$ through $\epsilon_s$, are diffeomorphisms of $\mathbb T^2$ that depend smoothly on $s$.

*Proof.* On an irrational surface $p$ is constant, because $B\cdot\nabla p=0$ and a field line is dense. In Theorem 3 irrational surfaces are dense, so $p$ is constant on every surface by continuity.

Let $J=\nabla\times B$. At points of $S$ with $\nabla p\ne0$, $\nabla p$ is parallel to $\nabla s$, and $J\cdot\nabla p=0$ gives $J\cdot\nabla s=0$. At points with $\nabla p=0$, $J$ is parallel to $B$ and again $J\cdot\nabla s=0$. So $d\beta=0$ on $S$. Let $\bar\gamma=|\nabla s|^{-2}(\nabla s\times B)\cdot dx$ near $S$. The two-form $\iota_B\mathrm{vol}$ is $-ds\wedge\bar\gamma$. To see this, note that both forms vanish on pairs of vectors tangent to the surfaces, since $B$ is tangent to them, and on $(\nabla s/|\nabla s|^2,w)$ with $w$ tangent both give $-|\nabla s|^{-2}(\nabla s\times B)\cdot w$. As $d(\iota_B\mathrm{vol})=(\nabla\cdot B)\mathrm{vol}=0$, we get $ds\wedge d\bar\gamma=0$, so $d\gamma=0$ on $S$. Further

$$\beta(B)=|B|^2,\quad\beta(\nabla s\times B)=0,\quad\gamma(B)=0,\quad\gamma(\nabla s\times B)=|B|^2, \tag{3.1}$$

so $\beta$ and $\gamma$ are linearly independent at every point.

Let $\epsilon:\mathbb T^2\to S$ be a parametrization, and let $F:\mathbb R^2\to\mathbb R^2$ be a primitive of the pullback of $(\beta,\gamma)$ with $F(0)=0$. $DF$ is periodic and invertible, so $|DF^{-1}|$ is bounded, and $F$ is a diffeomorphism of $\mathbb R^2$ by Hadamard's theorem. Since $DF$ is periodic, $F(y)=Ly+(\text{periodic})$ with a matrix $L$. If $L$ were singular, the image of $F$ would lie in a strip, which is impossible. So $L^{-1}F(y)=y+(\text{periodic})$ induces a diffeomorphism of $\mathbb T^2$, and in these angles $\beta$ and $\gamma$ have constant coefficients.

In Theorem 3 the flow of $\nabla s/|\nabla s|^2$ carries $S_{s_0}$ to the nearby surfaces. The image of $S_{s_0}$ is open and closed in the connected surface $S_s$, so it is $S_s$. This gives $\epsilon_s$, smooth in $s$. Then $F$, $L$ and the angles are smooth in $s$. $\square$

One can choose $\epsilon$ such that the first angle runs along meridians and the second along longitudes as in [R]. A linear change of angles with matrix in $GL_2(\mathbb Z)$ does not affect quasisymmetry.

**Coordinates along the field lines.** Let $S$ be irrational. By (3.1) there are constant vector fields $Y,X$ in the angles, dual to $(\beta,\gamma)$, with

$$B=|B|^2\,Y,\qquad \nabla s\times B=|B|^2X\qquad\text{on }S. \tag{3.2}$$

As a line of $Y$ is dense, $Y=(Y_\vartheta,Y_\varphi)$ has irrational slope. So $Y_\varphi\neq0$ and $\iota:=Y_\vartheta/Y_\varphi$ is irrational. On $\mathbb R^2$ use the coordinates $a=\vartheta-\iota\varphi$, $x=\varphi$, and let $f(a,x)=|B|$. The field lines are the lines $a=$ const. The function $f$ is smooth, positive, and invariant under the deck maps

$$T_{m,n}(a,x)=\bigl(a+2\pi(m-\iota n),\,x+2\pi n\bigr),\qquad (m,n)\in\mathbb Z^2. \tag{3.3}$$

Write $f_a=f(a,\cdot)$, $P=\partial_af$, $Q=\partial_xf$, $M=\max f$. Every line $a=$ const is dense in $S$.

**Lemma 3.2.** For every $a$ the function $f_a$ is analytic on $\mathbb R$. If $|B|$ is not constant on $S$, no $f_a$ is constant.

*Proof.* Let $x(t)$ be the angle $\varphi$ along a field line $\Phi_t$. Then $\dot x=Y_\varphi|B(\Phi_t)|^2$ and $|B(\Phi_t)|=|\partial_t\Phi_t|$. By Theorem 1 this is analytic in $t$, as $\partial_t\Phi_t\ne0$. So $x(t)$ is analytic with derivative of one sign bounded away from $0$. Its inverse is analytic on $\mathbb R$, and so is $f_a$. If $f_a$ is constant for one $a$, then $f$ is constant by density. $\square$

**Lemma 3.3 (the condition in coordinates).** Put

$$w_h(b)=\frac{2h-b}{b^2\sqrt{h-b}}=\frac{d}{db}\Bigl(-\frac{2\sqrt{h-b}}{b}\Bigr)\qquad(0<b<h). \tag{3.4}$$

$B$ is omnigenous on $S$ if and only if for all $a$ and $h$ and every bounded component $c$ of $\{f_a<h\}$ with $Q\ne0$ at both ends

$$\int_c w_h(f_a)\,P(a,x)\,dx=0. \tag{3.5}$$

*Proof.* From (1.1), $(B\cdot\nabla)B=\nabla(p+|B|^2/2)$. The component orthogonal to $B$ gives $|B|^2\kappa=\nabla_\perp(p+|B|^2/2)$. On $S$ the vector $\nabla p$ is parallel to $\nabla s$, so $(b\times\nabla p)\cdot\nabla s=0$, and $(b\times\kappa)\cdot\nabla s=|B|^{-1}(b\times\nabla|B|)\cdot\nabla s$. With $v_\parallel^2=2\mu(h-|B|)$ this gives

$$v_d\cdot\nabla s=\frac{m\mu}{q}\,\frac{2h-|B|}{|B|^3}\,(B\times\nabla|B|)\cdot\nabla s,\qquad (B\times\nabla|B|)\cdot\nabla s=\nabla|B|\cdot(\nabla s\times B)=|B|^2\,X|B|. \tag{3.6}$$

Here $X=p_0\partial_a+q_0\partial_x$ with constants $p_0,q_0$, and $p_0\neq0$ because $X$ and $Y=Y_\varphi\partial_x$ are independent. The arc length is $d\ell=dx/(|Y_\varphi|f)$ and the time is $d\ell/|v_\parallel|$ with $|v_\parallel|=\sqrt{2\mu(h-f)}$. So the drift collected over $c$ is a nonzero constant times

$$\int_c w_h(f_a)\,(p_0P+q_0Q)\,dx .$$

Both passages over $c$ contribute the same amount. The bounce time is finite because $Q\ne0$ at the ends. The integral of $w_h(f_a)Q$ is the increment of $-2\sqrt{h-f_a}/f_a$ over $c$, which is $0$ because $f_a=h$ at both ends. This proves the lemma. $\square$

If $f$ is constant, Theorem 2 is trivial: there are no trapped orbits, and $B$ is quasisymmetric on $S$. **From here to the end of Section 4, $f$ is not constant and (3.5) holds**, except in Step 8.

## 4. Proof of Theorem 2

For $h<M$ and every $a$ all components of $\{f_a<h\}$ are bounded, because both halves of the dense line enter the open set $\{f>h\}$ again and again. By Lemma 3.2 the zeros of $Q(a,\cdot)$ and of $f_a-h$ are isolated for every $a$ and $h$.

### Step 1. Exact inversion

**Lemma 4.1.** Let $h_0<M$, and let $c_0$ be a component of $\{f_a<h_0\}$. Then $\int_{c_0}g(f_a)\,P\,dx=0$ for every bounded Borel function $g$.

*Proof.* Let $\nu$ be the finite signed measure on $(0,h_0)$ with $\nu(E)=\int_{c_0\cap\{f_a\in E\}}f_a^{-2}P\,dx$. The closure of $c_0$ contains finitely many critical points of $f_a$. For all other values $h<h_0$ the set $c_0\cap\{f_a<h\}$ is a finite union of components of $\{f_a<h\}$ with $Q\neq0$ at the ends. So (3.5) gives

$$\int_{(0,h)}\frac{2h-b}{\sqrt{h-b}}\,d\nu(b)=0\qquad\text{for all but finitely many }h<h_0.$$

For $b<c$ the substitution $h=b+(c-b)\sin^2t$ gives

$$\int_b^c\frac{2h-b}{\sqrt{(h-b)(c-h)}}\,dh=\int_0^{\pi/2}2\bigl(b+2(c-b)\sin^2t\bigr)dt=\pi c. \tag{4.1}$$

Multiply by $(c-h)^{-1/2}$, integrate over $h\in(0,c)$ with $c\le h_0$, and exchange the integrals. This is allowed since the integrand is positive for each $b$ and $|\nu|$ is finite. The result is $\pi c\,\nu((0,c))=0$ for all $c\le h_0$. So $\nu=0$, which is the claim. $\square$

**Corollary 4.2.** If $b<h_0$ is not a critical value of $f_a$ on $c_0$, then $\sum P/|Q|=0$, where the sum is over the points of $c_0$ with $f_a=b$.

*Proof.* Near $b$ the image of the measure $P\,dx$ under $f_a$ has the continuous density $\sum P/|Q|$. By Lemma 4.1 it is zero. $\square$

### Step 2. Extrema along the lines

**Lemma 4.3.** If $e$ is a local extremum of $f_a$, then $P(a,e)=0$.

*Proof.* If $f_a(e)=M$, then $(a,e)$ is a maximum of $f$ and $P=0$. Let $f_a(e)=H<M$ and suppose $P(a,e)\ne0$. We treat a local maximum and $P(a,e)>0$. The other cases are the same up to signs, with levels tending to $H$ from above in the case of a minimum. Let $\delta=P(a,e)/2$.

*(i) A partner.* Let $a'$ be any number and $e'$ a local maximum of $f_{a'}$ with $P(a',e')>\delta$ and $H'=f_{a'}(e')<M$. Take $h_0\in(H',M)$ and the component $c_0\ni e'$ of $\{f_{a'}<h_0\}$. The extremum $e'$ is strict, since $f_{a'}$ is analytic and not constant. For $b<H'$ close to $H'$ there are two points near $e'$ with $f_{a'}=b$, and there $P/|Q|\to+\infty$ as $b\to H'$. By Corollary 4.2 there are other points $y_b\in c_0$ with $f_{a'}(y_b)=b$ and $P/|Q|\to-\infty$, since the number of points on a level is bounded near $H'$. Let $y$ be a limit point of $y_b$. Then $f_{a'}(y)=H'$, $Q(a',y)=0$ and $P(a',y)\le0$. In particular $y\ne e'$.

*(ii) An interval of lines.* Choose $x_-<e<x_+$ close to $e$ with $f_a(x_\pm)<H$ and $P>\delta$ on $\{a\}\times[x_-,x_+]$. For all $a'$ in an open interval $I\ni a$, $f_{a'}$ takes its maximum over $[x_-,x_+]$ at an interior point $e(a')$, $P(a',e(a'))>\delta$, and $f_{a'}(e(a'))<M$. By (i), for every $a'\in I$ the set

$$N=\{(a',x,y):\ Q(a',x)=Q(a',y)=0,\ f(a',x)=f(a',y),\ P(a',x)>\delta,\ P(a',y)\le0\}$$

contains a point over $a'$.

*(iii) Sard.* Let $W(a',x,y)=f(a',x)-f(a',y)$. At points of $N$, $\partial_{a'}W=P(a',x)-P(a',y)>0$. So near each point of $N$ the set $\{W=0\}$ is the graph $a'=\mathcal A(x,y)$ of a smooth function, and $\nabla\mathcal A=(-Q(a',x),\,Q(a',y))/\partial_{a'}W=0$ at the points of $N$. So the values $a'$ on this part of $N$ are critical values of $\mathcal A$. By Sard's theorem they form a null set. Countably many such neighbourhoods cover $N$. So the projection of $N$ to the $a'$-axis is a null set, which contradicts (ii). $\square$

### Step 3. Level sets are graphs, and wells have constant width

Let $h<M$ be a regular value of $f:S\to\mathbb R$ with $h>\min f$. We call such $h$ *good*. By Sard's theorem almost every $h\in(\min f,M)$ is good. Let $L_h=\{f=h\}\subset\mathbb R^2$.

**Lemma 4.4.** $L_h$ is the union of graphs $x=r_i(a)$, $i\in\mathbb Z$, of continuous functions $r_i:\mathbb R\to\mathbb R$ with $r_i<r_{i+1}$. For every $a$ the zeros of $f_a-h$ are exactly the numbers $r_i(a)$, and $f_a-h$ changes its sign at each of them.

*Proof.* Let $(a_0,x_0)\in L_h$. If $Q\ne0$ there, $f_{a_0}-h$ changes its sign at $x_0$. If $Q=0$, then $P\ne0$ because $h$ is regular. By Lemma 4.3 $x_0$ is not a local extremum of $f_{a_0}$, and since the zeros are isolated $f_{a_0}-h$ changes its sign at $x_0$. So the sign changes at every point of $L_h$.

Near a point with $Q\neq0$, $L_h$ is a graph over $a$ by the implicit function theorem. Near a point with $Q=0$, $P\neq0$ it is a graph $a=\mathcal A(x)$ with $\mathcal A$ smooth on an open interval, and $f(a,x)-h$ has the sign of $P\cdot(a-\mathcal A(x))$. As the sign of $f(\mathcal A(x_1),x)-h$ changes at $x=x_1$ for every $x_1$ in the interval, $\mathcal A(x)-\mathcal A(x_1)$ changes its sign at $x_1$. So the continuous function $\mathcal A$ has no local extremum in the interval, and it is strictly monotone. So near every point, $L_h$ is the graph of a continuous function of $a$ defined on an open interval around $a_0$. By compactness of $L_h$ modulo the maps (3.3), which act on $a$ by translations, there is one $\delta>0$ such that through every point of $L_h$ there is a continuous graph in $L_h$ over $(a_0-\delta,a_0+\delta)$.

Two continuous graphs in $L_h$ over a common interval that meet in a point coincide, because the set where they agree is closed, and it is open by the local description. So a graph can be extended by steps of length $\delta/2$ to all of $\mathbb R$, and $L_h$ is a disjoint union of graphs over $\mathbb R$. For fixed $a$ they meet the line in the zeros of $f_a-h$. These are isolated, and by density of the line they are unbounded in both directions. So the graphs can be numbered by $\mathbb Z$ in increasing order. $\square$

If $f<h$ between $r_i$ and $r_{i+1}$ (for one $a$, and then for all $a$), we call the region between them a well of level $h$.

**Lemma 4.5.** The width $r_{i+1}(a)-r_i(a)$ of a well of good level $h$ does not depend on $a$.

*Proof.* Let $G$ be smooth with $G(b)=0$ for $b\ge h'$, where $h'<h$, and let $\Psi(a)=\int_{r_i(a)}^{r_{i+1}(a)}G(f)\,dx$. Near a given $a_0$ the integrand vanishes near both ends of the interval, so $\Psi$ is differentiable and $\Psi'(a)=\int_{r_i(a)}^{r_{i+1}(a)}G'(f)P\,dx=0$ by Lemma 4.1 with $h_0=h$. So $\Psi$ is constant. Let $G$ increase to the indicator function of $(-\infty,h)$. By monotone convergence the width is constant. $\square$

### Step 4. The maxima

Let $Z=\{f=M\}\subset\mathbb R^2$.

**Lemma 4.6.** $Z$ is the union of graphs $x=g_j(a)$, $j\in\mathbb Z$, of continuous functions on $\mathbb R$ with $g_j<g_{j+1}$, and for every $a$ the zeros of $f_a-M$ are exactly the numbers $g_j(a)$.

*Proof.* Let $z=(a_0,x_0)\in Z$. For a good $h$ let $V^h(z)$ be the connected component of $\{f>h\}$ that contains $z$. By Lemma 4.4 it is the region $l^h(a)<x<r^h(a)$ between two consecutive graphs. For good $h<h'$ we have $V^{h'}(z)\subset V^h(z)$. So as $h$ increases to $M$, $l^h$ increases to a lower semicontinuous function $l$, and $r^h$ decreases to an upper semicontinuous function $r$, with $l\le r$. On $l(a)\le x\le r(a)$ we have $f\ge h$ for all good $h$, so $f=M$. As $f_a$ is analytic and not constant, $l(a)=r(a)=:g(a)$. So $g$ is continuous, its graph lies in $Z$, and $g(a_0)=x_0$. If the graphs obtained from $z$ and $z'$ have a common point, then $V^h(z)=V^h(z')$ for all good $h$, and the graphs coincide. So $Z$ is a disjoint union of such graphs.

For fixed $a$ the zeros of $f_a-M$ are isolated. They are unbounded in both directions. To see this, take one graph $g$ and pairs $(m,n)$ with $|m-\iota n|\le1$ and $n\to\pm\infty$. The map $T_{m,n}$ carries the graph of $g$ to a graph in $Z$ whose value at $a$ is $g(a-2\pi(m-\iota n))+2\pi n$. This tends to $\pm\infty$. $\square$

The maps $T_{m,n}$ permute the graphs $g_j$ and preserve their order. So $T_{m,n}$ carries the graph of $g_j$ to the graph of $g_{j+\nu(m,n)}$ with a homomorphism $\nu:\mathbb Z^2\to\mathbb Z$:

$$g_{j+\nu(m,n)}\bigl(a+2\pi(m-\iota n)\bigr)=g_j(a)+2\pi n. \tag{4.2}$$

By the last part of the proof, $\nu\neq0$. Let $\nu(\mathbb Z^2)=N_0\mathbb Z$ with $N_0\ge1$. The kernel of $\nu$ is generated by a primitive pair $(m_0,n_0)$. Fix $(m_1,n_1)$ with $\nu(m_1,n_1)=N_0$, and put

$$t_0=2\pi(m_0-\iota n_0)\neq0,\qquad t_1=2\pi(m_1-\iota n_1).$$

The quotient $t_1/t_0$ is irrational. Indeed, $t_1=rt_0$ with $r\in\mathbb Q$ gives $m_1-rm_0=\iota(n_1-rn_0)$, so both sides vanish, and $(m_1,n_1)=r(m_0,n_0)$ contradicts $\nu(m_1,n_1)\neq0$. We use the following fact twice.

> (F) Let $c:\mathbb R\to\mathbb R$ be continuous with period $t_0$, and let $c(a+t)=c(a)+C$ for all $a$ with a constant $C$, where $t/t_0$ is irrational. Then $c$ is constant.

Indeed $c$ is bounded, so $C=0$. Then the set of periods of $c$ is dense in $\mathbb R$.

**Lemma 4.7.** For every $j$ there is a number $D_j$ with $g_{j+1}-g_j=D_j$. There is $h_j<M$ such that for good $h\in(h_j,M)$ the graphs $r_j^h$ (right boundary of $V^h$ at $g_j$) and $l_{j+1}^h$ (left boundary of $V^h$ at $g_{j+1}$) bound a well, and $W_j(h):=l_{j+1}^h(a)-r_j^h(a)$ does not depend on $a$.

*Proof.* Fix one number $a_0$. On $(g_j(a_0),g_{j+1}(a_0))$ we have $f_{a_0}<M$, and $f_{a_0}$ has finitely many local maxima there. Let $h_j<M$ be larger than all these maximal values and larger than $\min f$ on this interval. For good $h\in(h_j,M)$ the set $\{f_{a_0}<h\}$ is an interval inside $(g_j(a_0),g_{j+1}(a_0))$, since between two components there would be a local maximum with value at least $h$. Its ends are $r_j^h(a_0)$ and $l_{j+1}^h(a_0)$. So these two graphs are consecutive in the numbering of Lemma 4.4, for all $a$. By Lemma 4.5 the width is constant. As $h\to M$ along good values, $r_j^h\to g_j$ and $l_{j+1}^h\to g_{j+1}$ pointwise, so $g_{j+1}-g_j$ is constant. $\square$

**Lemma 4.8.** $g_j(a)=\sigma a+\text{const}_j$ with $\sigma=n_0/(m_0-\iota n_0)$ for all $j$.

*Proof.* By Lemma 4.7, $g_{j-N_0}-g_j$ is constant. So (4.2) for $(m_1,n_1)$ gives $g_j(a+t_1)=g_{j-N_0}(a)+2\pi n_1=g_j(a)+\text{const}$. For $(m_0,n_0)$ it gives $g_j(a+t_0)=g_j(a)+2\pi n_0=g_j(a)+\sigma t_0$. So $c(a)=g_j(a)-\sigma a$ satisfies the hypotheses of (F). $\square$

### Step 5. Series at the maxima

Fix $j$ and $a$. The function $f_a$ is analytic with a strict local maximum $M$ at $g_j(a)$. So

$$f_a(g_j(a)+y)=M-A_j(a)\,y^{2k_j(a)}(1+O(y)),\qquad A_j(a)>0,\quad k_j(a)\in\{1,2,\dots\}.$$

There is an analytic function $\xi(y)=A_j^{1/2k_j}y(1+O(y))$ with $M-f_a(g_j(a)+y)=\xi(y)^{2k_j}$. Let

$$X_j(a,\sigma)=\sum_{m\ge1}c_{j,m}(a)\,\sigma^m,\qquad c_{j,1}(a)=A_j(a)^{-1/2k_j(a)}>0,$$

be the inverse function of $\xi$, a convergent power series. For good $h<M$ close enough to $M$ (depending on $a$) the points $r_j^h(a)$ and $l_j^h(a)$ lie in the domain where $\xi$ is monotone, so with $\varepsilon=M-h$

$$r_j^h(a)-g_j(a)=X_j\bigl(a,\varepsilon^{1/2k_j(a)}\bigr),\qquad l_j^h(a)-g_j(a)=X_j\bigl(a,-\varepsilon^{1/2k_j(a)}\bigr). \tag{4.3}$$

This is the place where analyticity at the maximum is used. The two sides of a maximum are given by one series. With Lemma 4.7 we get, for good $h$ close to $M$ (depending on $a$),

$$X_j\bigl(a,\varepsilon^{1/2k_j(a)}\bigr)-X_{j+1}\bigl(a,-\varepsilon^{1/2k_{j+1}(a)}\bigr)=E_j(h):=D_j-W_j(h). \tag{4.4}$$

The right-hand side does not depend on $a$. For $q\in\mathbb Q$, $q>0$, let $C_j(a;q)=c_{j,m}(a)$ if $m=2k_j(a)q$ is an integer, and $C_j(a;q)=0$ otherwise. Let $\epsilon_j(a;q)=(-1)^{m+1}$ in the first case and $1$ in the second. For fixed $a$ the left side of (4.4) is a convergent power series in a root of $\varepsilon$, and the coefficient of $\varepsilon^q$ is $C_j(a;q)+\epsilon_{j+1}(a;q)C_{j+1}(a;q)$. The left sides for two values of $a$ agree for a sequence $\varepsilon\to0$, so all their coefficients agree:

$$C_j(a;q)+\epsilon_{j+1}(a;q)\,C_{j+1}(a;q)=E_j(q)\quad\text{does not depend on }a. \tag{4.5}$$

**Lemma 4.9.** $k_j(a)$ does not depend on $a$.

*Proof.* If the derivative $\partial_x^{2k}f$ is nonzero at $(a_0,g_j(a_0))$, it is nonzero at $(a,g_j(a))$ for $a$ near $a_0$. So $k_j$ is upper semicontinuous. $Z$ is compact modulo the maps (3.3), so $k_j$ is bounded. Let $K_j=\max_ak_j(a)$. The set $\mathcal C_j=\{a:k_j(a)=K_j\}$ is closed and not empty. Put

$$y_j(a)=C_j\bigl(a;1/2K_j\bigr)=\begin{cases}A_j(a)^{-1/2K_j}>0,&a\in\mathcal C_j,\\0,&a\notin\mathcal C_j.\end{cases}$$

The second line holds because for $k_j(a)<K_j$ all exponents $m/2k_j(a)$ exceed $1/2K_j$. On $\mathcal C_j$ the number $-A_j(a)$ is the Taylor coefficient of $f_a$ of order $2K_j$ at $g_j(a)$, so $A_j$ is continuous on $\mathcal C_j$. So $y_j$ is upper semicontinuous on $\mathbb R$. It is continuous along $\mathcal C_j$, positive there, and zero on the open complement.

*Observation.* If $y_j$ is continuous on $\mathbb R$, then $\mathcal C_j=\{y_j>0\}$ is open. It is also closed and not empty, so $\mathcal C_j=\mathbb R$.

Now compare $j$ and $j+1$, and use (4.5) with $q=1/2\max(K_j,K_{j+1})$. Then $C_j$ and $C_{j+1}$ are both nonnegative, since only the first coefficients $m=1$ can occur, and $\epsilon_{j+1}=1$ whenever $C_{j+1}\ne0$.

*Case $K_j=K_{j+1}$.* Then $y_j+y_{j+1}$ is constant. So $y_j$ is a constant minus an upper semicontinuous function, hence lower semicontinuous, hence continuous. By the observation $k_j=K_j$ everywhere.

*Case $K_j>K_{j+1}$.* Here $C_{j+1}(a;1/2K_j)=0$ for all $a$. So $y_j$ is constant, and $k_j=K_j$ everywhere.

*Case $K_j<K_{j+1}$.* As in the second case, now for $j+1$, we get $k_{j+1}=K_{j+1}$ everywhere. By Lemma 4.10 below, whose proof uses only that the order is constant on the curve in question, all $c_{j+1,m}$ are continuous. Now use (4.5) with $q=1/2K_j$. The number $\epsilon_{j+1}(a;q)$ does not depend on $a$, and $C_{j+1}(\cdot;q)$ is continuous. So $y_j=C_j(\cdot;1/2K_j)$ is continuous, and $k_j=K_j$ everywhere. $\square$

**Lemma 4.10.** If $k_j(a)=k$ for all $a$, then every $c_{j,m}$ is a continuous function of $a$.

*Proof.* The Taylor coefficients of $f_a$ at $g_j(a)$ are continuous in $a$, since $f$ is smooth and $g_j$ is continuous. Those of order $1,\dots,2k-1$ vanish, and the one of order $2k$ is $-A_j(a)<0$. So the coefficients of $\xi$ are polynomials in $A_j^{\pm1/2k}$ and the higher Taylor coefficients, and by inversion of series the same holds for $c_{j,m}$. $\square$

### Step 6. The series do not depend on the line

**Lemma 4.11.** Every $c_{j,m}$ is constant.

*Proof.* Fix $j$ and $m$, and let $q=m/2k_j$. By Lemma 4.9 the signs $\epsilon_i(q)$ do not depend on $a$. By Lemma 4.10 the functions $C_i(\cdot;q)$ are continuous. Since $f\circ T_{m',n'}=f$, (4.2) gives

$$k_{i+\nu(m',n')}=k_i,\qquad C_{i+\nu(m',n')}\bigl(a+2\pi(m'-\iota n');q\bigr)=C_i(a;q). \tag{4.6}$$

With $(m_0,n_0)$ this says that $C_j(\cdot;q)$ has period $t_0$. By (4.5), $C_{i+1}=\epsilon_{i+1}(E_i-C_i)$. Apply this $2N_0$ times. The result is $C_{j+2N_0}(a;q)=\theta\,C_j(a;q)+\text{const}$ with $\theta=\prod_{i=1}^{2N_0}(-\epsilon_{j+i})$. As $\epsilon_{i+N_0}=\epsilon_i$, the product is a square, so $\theta=1$. With (4.6) for $2(m_1,n_1)$ we get $C_j(a;q)=C_{j+2N_0}(a+2t_1;q)=C_j(a+2t_1;q)+\text{const}$. As $2t_1/t_0$ is irrational, (F) shows that $C_j(\cdot;q)=c_{j,m}$ is constant. $\square$

### Step 7. Continuation along the field lines

Fix one $j$. By Lemmas 4.9 and 4.11 the order $k_j$ and the series $X_j(a,\cdot)$ do not depend on $a$. So its inverse $\xi$, and with it the Taylor series of $y\mapsto f_a(g_j(a)+y)$ at $y=0$, do not depend on $a$. This function is analytic on all of $\mathbb R$ by Lemma 3.2. So there is one function $F:\mathbb R\to\mathbb R$ with

$$f(a,g_j(a)+y)=F(y)\qquad\text{for all }a,y\in\mathbb R.$$

By Lemma 4.8, $f(a,x)=F(x-\sigma a-\text{const})$. Moreover

$$x-\sigma a=\varphi-\frac{n_0(\vartheta-\iota\varphi)}{m_0-\iota n_0}=\frac{m_0\varphi-n_0\vartheta}{m_0-\iota n_0}.$$

So $|B|=\mathsf b(n_0\vartheta-m_0\varphi)$ with a smooth function $\mathsf b$. The integers $n_0,m_0$ are coprime. Take integers $k,l$ with $n_0k-m_0l=1$. Since $|B|$ does not change under $(\vartheta,\varphi)\mapsto(\vartheta+2\pi k,\varphi+2\pi l)$, $\mathsf b$ is $2\pi$-periodic. So $B$ is quasisymmetric on $S$.

### Step 8. The converse

Let $S$ be irrational and $|B|=\mathsf b(M\vartheta-N\varphi)$ on $S$. Then $f(a,x)=\mathsf b(Ma+(M\iota-N)x)$ and $M\iota-N\neq0$. So $P=\frac{M}{M\iota-N}Q$, and (3.5) holds because $\int_cw_h(f_a)Q\,dx=0$, as in the proof of Lemma 3.3. This completes the proof of Theorem 2. $\square$

## 5. Proof of Theorems 3 and 4

**Theorem 3.** By Theorem 2, $B$ is quasisymmetric on $S_s$ for a dense set of labels $s$. Let $s_0$ be any label, and let $s_i\to s_0$ be labels from this set. By Lemma 3.1 the functions $f_i=|B|$ on $S_{s_i}$, written in the angles, converge uniformly on $\mathbb T^2$ to $f_\infty=|B|$ on $S_{s_0}$, written in Boozer angles of $S_{s_0}$. We have $f_i=\mathsf b_i(M_i\vartheta-N_i\varphi)$ with coprime $(M_i,N_i)$. So the Fourier coefficient $\hat f_i(k)$, $k\in\mathbb Z^2$, vanishes unless $k\in\mathbb Z(M_i,-N_i)$.

*Case 1: $|(M_i,N_i)|$ is unbounded.* Pass to a subsequence on which it tends to infinity. For each fixed $k\neq0$ we have $\hat f_i(k)=0$ for large $i$, so $\hat f_\infty(k)=0$. So $f_\infty$ is constant, and $B$ is quasisymmetric on $S_{s_0}$.

*Case 2: it is bounded.* Pass to a subsequence on which $(M_i,N_i)=(M,N)$ is constant. Then $\hat f_\infty$ vanishes outside $\mathbb Z(M,-N)$. So $f_\infty=\mathsf b_\infty(M\vartheta-N\varphi)$ with $\mathsf b_\infty(v)=\sum_l\hat f_\infty(lM,-lN)e^{ilv}$. This is smooth, because the Fourier coefficients of a smooth function decay faster than any power. $\square$

**Theorem 4, first part.** By Theorem 3, $B$ is quasisymmetric on every flux surface in the sense of [R], Definition 2. The hypotheses of [R], Theorem 1 are (1.1), nested flux surfaces, a field without zeros, and this property. It gives that $\Gamma$ is a circle and that the rotation around its centre preserves $B$ and every flux surface.

**Theorem 4, converse.** Let the rotations $R_v$ preserve $B$ and every surface. On an irrational surface $S$ each $R_v$ preserves $B$ and $\nabla s$, so it preserves $\beta$ and $\gamma$. (Here $s\circ R_v=s$, and $R_v$ is a proper isometry, so it is compatible with the cross product.) So the generator $k$ of the rotations satisfies $\mathcal L_k\beta=\mathcal L_k\gamma=0$. As $\beta$ and $\gamma$ are closed, $\beta(k)$ and $\gamma(k)$ are constant on $S$. So $k$ is a constant vector field in the angles, and $k|B|=0$. If $k$ is parallel to $B$, then $|B|$ is constant along the field lines and there are no trapped orbits. Otherwise $k=k_1\partial_a+k_2\partial_x$ with $k_1\neq0$, so $P=-(k_2/k_1)Q$, and (3.5) holds as in Step 8. $\square$

**Remarks on the hypotheses.**

1. The words "with dense irrational winding" can mean that the irrational surfaces are dense among all surfaces, or that every surface is irrational. Theorem 4 covers both. It needs the drift condition only on a dense set of irrational surfaces.
2. An interval of surfaces on which the transform is one constant rational number is not covered. On a single surface with closed field lines the profile of $|B|$ can be shifted from line to line without violating (3.5) (this was noted in [C1], Appendix C).
3. Theorem 2 needs no axis. The proof of Theorem 3 needs no axis either. On a toroidal shell with a smooth equilibrium it still gives quasisymmetry on every surface. Whether this implies axisymmetry on a shell is known for real-analytic fields under conditions on the transform [C2]. For smooth fields on shells it is open as far as we know.
4. Pressure may be constant on some or on all surfaces. Vacuum and force-free fields are included.

## 6. Proof of Theorem 5

Let $f_0(X)=1+\frac15\cos X$ on $[0,2\pi]$, and let

$$w(b)=\tfrac45\exp\Bigl(-\frac{1}{5(6/5-b)}\Bigr)\ (b<6/5),\qquad w(6/5)=0 .$$

The function $w\circ f_0$ is smooth on $[0,2\pi]$ and vanishes to infinite order at both ends. Its derivative is smaller than $1$ in absolute value. To see this, put $d=6/5-f_0(X)=\frac15(1-\cos X)\in[0,\frac25]$. Then $\sin^2X=5d(2-5d)\le10d$, and

$$\Bigl|\frac{d}{dX}w(f_0(X))\Bigr|=\frac45e^{-1/5d}\,\frac1{5d^2}\,\frac{|\sin X|}5\le\frac{4\sqrt{10}}{125}\,d^{-3/2}e^{-1/5d}\le\frac{4\sqrt{10}}{125}\Bigl(\frac{15}{2e}\Bigr)^{3/2}<\frac12 .$$

(The function $z^{3/2}e^{-z/5}$ of $z=1/d$ has its maximum at $z=15/2$.) So for every $\theta_0$ the map $X\mapsto X+w(f_0(X))\sin\theta_0$ is an increasing diffeomorphism of $[0,2\pi]$. Let $\mathcal X(\theta_0,\cdot)$ be its inverse. Define

$$f(\vartheta,\varphi)=f_0\bigl(\mathcal X(\vartheta-\iota\varphi,\varphi)\bigr),\qquad 0\le\varphi\le2\pi,$$

and extend it with period $2\pi$ in $\varphi$. It is $2\pi$-periodic in $\vartheta$. Near $\varphi=0$ and $\varphi=2\pi$ the function $f-f_0(\varphi)$ is smooth and vanishes to infinite order at $\varphi=0$ and $\varphi=2\pi$. So $f$ is a smooth function on the torus.

*The drift condition.* The maximum $6/5$ of $f$ is attained exactly on $\varphi\in2\pi\mathbb Z$. So for $h\le6/5$ every component $c$ of $\{f<h\}$ on a line $\vartheta-\iota\varphi=a$ lies in one interval $(2\pi j,2\pi(j+1))$. Put $\theta_0=a+2\pi j\iota$ and $\varphi=2\pi j+X+w(f_0(X))\sin\theta_0$. On the line, $f=f_0(X)$ and $c=\{f_0(X)<h\}$. Differentiation of the last formula with respect to $a$ at fixed $\varphi$ gives

$$0=\frac{\partial X}{\partial a}\,\frac{\partial\varphi}{\partial X}+w(f_0(X))\cos\theta_0,\qquad\text{so}\quad P\,d\varphi=f_0'(X)\frac{\partial X}{\partial a}\frac{\partial\varphi}{\partial X}dX=-\cos\theta_0\,w(f_0(X))f_0'(X)\,dX .$$

So the integral in (3.5) is $-\cos\theta_0\int w_h(f_0)w(f_0)f_0'\,dX$ over an interval at whose ends $f_0$ has the same value $h$. The integrand is the derivative of a function of $f_0$ that is continuous up to $h$. So the integral is $0$. For $h>6/5$ there are no bounded components.

*Not quasisymmetric.* Suppose $f=\mathsf b(M\vartheta-N\varphi)$ with coprime $M,N$. The set where $f=6/5$ is $\{\varphi=0\}$ on the torus, so $\mathsf b(M\vartheta)=6/5$ for all $\vartheta$. As $f$ is not constant, $M=0$, and $f$ depends on $\varphi$ only. But $P=-f_0'\,w(f_0)\cos\theta_0/(\partial\varphi/\partial X)$ is not zero if $X\in(0,\pi)$ and $\cos\theta_0\neq0$. This is a contradiction. $\square$

The function $f$ is not analytic along the lines at its maxima. By Lemma 3.2 it cannot be the field strength of a smooth equilibrium on an irrational surface in Boozer angles. That smooth non-analytic omnigenous field strengths exist without force balance is known from the work of Cary and Shasharina. The example is included to show which step fails: equation (4.3).

## 7. What the program checks

`verify.py` does not prove the theorems. It tests the identities (2.2) on an explicit three-dimensional equilibrium, checks (3.4) and (4.1) symbolically, tests (4.3) for maxima of orders 2, 4 and 6, tests a linearised form of Theorem 2, tests (3.6) and the mean drift on explicit equilibria from [L], and tests the example of Theorem 5.

## References

- [R] F. Rudolph, Quasisymmetric MHD equilibria with nested flux surfaces are axisymmetric, arXiv:2612.38852.
- [C1] F. Chiba, doi:10.5281/zenodo.25574479 (23 December 2026).
- [C2] F. Chiba, doi:10.5281/zenodo.25586361 (24 December 2026).
- [BMN] J. W. Burby, R. S. MacKay, S. Naik, arXiv:2211.13367.
- [LC] M. Landreman, P. J. Catto, arXiv:1112.5725.
- [L] M. Landreman, arXiv:2609.26742.
- [CVW] P. Constantin, V. Vicol, J. Wu, arXiv:1403.5749.
- [GST] O. Glass, F. Sueur, T. Takahashi, arXiv:1003.4172.
E
(OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt | cut -c1-230) &
grep -n ";" proof.md | head; sed -n 8,16p ../dl/chiba/ax.txt; head -8 ../dl/chiba/eq.txt; python3 -I /TOOLS/read_paper.py 2211.13367 --lines 165-180 | cut -c1-700;  python3 -I /TOOLS/read_paper.py 1003.4172 --lines 1-37 | grep -v '^ *[0-9]*: *$'| cut -c1-200; wait
````

### TOOL RESULT  2026-12-29T01:14:15

````
5:Smooth means $C^\infty$. Analytic means real-analytic. $U\subset\mathbb R^3$ is an open solid torus, $B\in C^\infty(U;\mathbb R^3)$ has no zeros, $p\in C^\infty(U)$, and
242:The right-hand side does not depend on $a$. For $q\in\mathbb Q$, $q>0$, let $C_j(a;q)=c_{j,m}(a)$ if $m=2k_j(a)q$ is an integer, and $C_j(a;q)=0$ otherwise. Let $\epsilon_j(a;q)=(-1)^{m+1}$ in the first case and $1$ in the second. For fixed $a$ the left side of (4.4) is a convergent power series in a root of $\varepsilon$, and the coefficient of $\varepsilon^q$ is $C_j(a;q)+\epsilon_{j+1}(a;q)C_{j+1}(a;q)$. The left sides for two values of $a$ agree for a sequence $\varepsilon\to0$, so all their coefficients agree:
244:$$C_j(a;q)+\epsilon_{j+1}(a;q)\,C_{j+1}(a;q)=E_j(q)\quad\text{does not depend on }a. \tag{4.5}$$
250:$$y_j(a)=C_j\bigl(a;1/2K_j\bigr)=\begin{cases}A_j(a)^{-1/2K_j}>0,&a\in\mathcal C_j,\\0,&a\notin\mathcal C_j.\end{cases}$$
260:*Case $K_j>K_{j+1}$.* Here $C_{j+1}(a;1/2K_j)=0$ for all $a$. So $y_j$ is constant, and $k_j=K_j$ everywhere.
262:*Case $K_j<K_{j+1}$.* As in the second case, now for $j+1$, we get $k_{j+1}=K_{j+1}$ everywhere. By Lemma 4.10 below, whose proof uses only that the order is constant on the curve in question, all $c_{j+1,m}$ are continuous. Now use (4.5) with $q=1/2K_j$. The number $\epsilon_{j+1}(a;q)$ does not depend on $a$, and $C_{j+1}(\cdot;q)$ is continuous. So $y_j=C_j(\cdot;1/2K_j)$ is continuous, and $k_j=K_j$ everywhere. $\square$
272:*Proof.* Fix $j$ and $m$, and let $q=m/2k_j$. By Lemma 4.9 the signs $\epsilon_i(q)$ do not depend on $a$. By Lemma 4.10 the functions $C_i(\cdot;q)$ are continuous. Since $f\circ T_{m',n'}=f$, (4.2) gives
274:$$k_{i+\nu(m',n')}=k_i,\qquad C_{i+\nu(m',n')}\bigl(a+2\pi(m'-\iota n');q\bigr)=C_i(a;q). \tag{4.6}$$
276:With $(m_0,n_0)$ this says that $C_j(\cdot;q)$ has period $t_0$. By (4.5), $C_{i+1}=\epsilon_{i+1}(E_i-C_i)$. Apply this $2N_0$ times. The result is $C_{j+2N_0}(a;q)=\theta\,C_j(a;q)+\text{const}$ with $\theta=\prod_{i=1}^{2N_0}(-\epsilon_{j+i})$. As $\epsilon_{i+N_0}=\epsilon_i$, the product is a square, so $\theta=1$. With (4.6) for $2(m_1,n_1)$ we get $C_j(a;q)=C_{j+2N_0}(a+2t_1;q)=C_j(a+2t_1;q)+\text{const}$. As $2t_1/t_0$ is irrational, (F) shows that $C_j(\cdot;q)=c_{j,m}$ is constant. $\square$
                                                          Abstract
                         Quasisymmetric magnetic fields confine charged particles in the same way as ax-
                     isymmetric ones, and they are a design target of modern stellarators. It has been
                     expected since the work of Garren and Boozer that a magnetohydrostatic equilibrium
                     with exact quasisymmetry must be axisymmetric. The recent proofs of this for solid
                     tori start from the magnetic axis. We prove rigidity theorems for toroidal shells, re-
                     gions of nested toroidal flux surfaces that need not contain a magnetic axis. The shell
                     may be arbitrarily thin, and no closeness to a symmetric field is assumed. (A) A
                     vacuum field with exact quasisymmetry on a toroidal shell is axisymmetric, for every
                                          Rigidity of exactly quasisymmetric
                                magnetohydrostatic equilibria on toroidal shells
                                                             Fumito Chiba
                                                  Independent Researcher, Tokyo, Japan
                                          [email redacted]  ORCID 0009-0004-3363-0065
                                                            December 2026
                                                                Abstract
                          We complete the proof that a real-analytic magnetohydrostatic equilibrium on a toroidal
  165: 
  166: One way to solve this problem was proposed in 1975 by [ HM ] , called “omnigenity”. For a review
[... 7532 more characters cut ...]
````

## ASSISTANT  2026-12-29T01:15:09

The self-review found no mathematical gap. It did find clashing notation, wrong step references and semicolons, which I'm fixing. One cited theorem also still needs checking.

### TOOL CALL Bash  2026-12-29T01:15:19

````
command:
cd /WORK/PC-9012368/out; python3 -I /TOOLS/read_paper.py 1003.4172 --lines 123-147 | grep -v '^ *[0-9]*: *$' | cut -c1-500
grep -n -i "cary\|shasharina" ../dl/chiba/ax.txt | head -5; python3 -I /TOOLS/read_paper.py 1112.5725 --grep Shasharina | head -6 | cut -c1-400
cat > /tmp/ed_$$.py <<'E'
import sys,re
p=sys.argv[1]; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# maximum of f : M -> B_*
i=s.index("Write $f_a=f(a,\\cdot)$"); j=s.index("### Step 8. The converse")
blk=s[i:j]; blk,n=re.subn(r"(?<![A-Za-z\\])M(?![A-Za-z])","B_*",blk); print("max renamed",n)
# signs, slope
blk=blk.replace("\\epsilon_","\\varsigma_")
blk=blk.replace("g_j(a)=\\sigma a","g_j(a)=\\lambda a").replace("with $\\sigma=n_0","with $\\lambda=n_0").replace("+\\sigma t_0","+\\lambda t_0").replace("g_j(a)-\\sigma a","g_j(a)-\\lambda a").replace("F(x-\\sigma a","F(x-\\lambda a").replace("x-\\sigma a=\\varphi","x-\\lambda a=\\varphi")
s=s[:i]+blk+s[j:]
s=s.replace("(a;q)","(a,q)").replace("(\\cdot;q)","(\\cdot,q)").replace("(a;1/2K_j)","(a,1/2K_j)").replace("\\bigl(a;1/2K_j\\bigr)","\\bigl(a,1/2K_j\\bigr)").replace("(\\cdot;1/2K_j)","(\\cdot,1/2K_j)").replace("-\\iota n');q\\bigr)","-\\iota n'),q\\bigr)").replace("(a+2t_1;q)","(a+2t_1,q)")
r("C^\\infty(U;\\mathbb R^3)","C^\\infty(U,\\mathbb R^3)")
r("$\\nabla\\times u\\times u=\\nabla q$","$(\\nabla\\times u)\\times u=\\nabla q$")
r("Steps 2, 4 and 5 of Section 4 follow the same general line as his proof.","Steps 1, 3, 4 and 6 of Section 4 follow the same general line as his proof.")
r("Sard's theorem (Step 3), a semicontinuity argument for maxima of varying order (Step 6)","Sard's theorem (Step 2), a semicontinuity argument for maxima of varying order (Step 5)")
r("The function $f$ is not analytic along the lines at its maxima. By Lemma 3.2 it cannot be the field strength of a smooth equilibrium on an irrational surface in Boozer angles.","The proof of Theorem 2 uses force balance only through Theorem 1 and the Boozer angles. So $f$ is not analytic along all lines, and by Theorem 2 it is not the field strength of a smooth equilibrium on an irrational surface in Boozer angles.")
open(p,"w").write(s)
print([l for l in s.split("\n") if ";" in l][:5]); print(s.count("\\sigma"), [m for m in re.findall(r".{12}\\sigma.{12}",s)][-14:])
E
python3 -I /tmp/ed_$$.py proof.md; rm /tmp/ed_$$.py; grep -n "B_\*" proof.md | cut -c1-110 | head -50; grep -n '\bM\b' proof.md | cut -c1-120
````

### TOOL RESULT  2026-12-29T01:15:19

````
123: The first result of this paper shows that the smoothness of the trajectories is only limited by the smoothness of the domain boundary.
  125: ###### Theorem 2 .
  127: Under the hypotheses of Theorem 1 , and assuming moreover that the boundary $\partial\Omega$ is $C^{k+\lambda+1,r}$, with $k\in\mathbb{N}$, the flow $\Phi$ is $C^{k}$ from $(-T,T)$ to $C^{\lambda+1,r}(\Omega)$.
  129: Theorem 2 entails in particular that if the boundary $\partial\Omega$ is $C^{\infty}$ then the flow $\Phi$ is $C^{\infty}$ from $(-T,T)$ to $C^{\lambda+1,r}(\Omega)$.
  130: We will precisely study this limit case “$k=\infty$” thanks to
  131: general ultradifferentiable classes, which emcompass in particular
  132: the class of analytic functions, as well as Gevrey and quasi-analytic
  133: classes.
  134: Let $N:=(N_{s})_{s\geqslant 0}$ be a sequence of positive numbers.
  135: Let $U$ be a domain in $\mathbb{R}^{n}$ and let $E$ be a Banach space endowed with the norm $\|\cdot\|_{E}$.
  136: We denote by $\mathcal{C}\{N\}(U;E)$ the class of functions $f:U\rightarrow E$ such that
  137: there exist $L_{f},C_{f}>0$ such that for all $s\in\mathbb{N}$ and for all $x\in U$,
  139: $\|\nabla^{s}f(x)\|\leqslant C_{f}L_{f}^{s}N_{s},$
  141: (5)
  143: as a function with values in the set of symmetric $s$-linear continuous operators on $U$.
  144: Since for any positive $\lambda>0$ there holds $\mathcal{C}\{N\}=\mathcal{C}\{\lambda N\}$, there is no loss of generality to assume $N_{0}=1$.
  145: When $N$ is increasing, logarithmically convex (i.e. when the sequence $(N_{j+1}/N_{j})_{j\geqslant 0}$ does not decrease) then the class $\mathcal{C}\{N\}(U;E)$ is an algebra with respect to pointwise multiplication.
  146: Theorem 2 extends as follows:
375:                reactor will have to satisfy it approximately [30]. Cary and Shasharina [31] stated that an
7370:                In this appendix we prove Corollary 2.6.         Cary and Shasharina [31] constructed field
7634:              [31] J. R. Cary, S. G. Shasharina, Omnigenity and quasihelicity in helical plasma confine-
   79: A proof by Cary and Shasharina at first appears to show the opposite conclusion,
  406: This result was derived using different notation in Ref. 7 and is termed the “Cary-Shasharina Theorem” in Ref. 17 .
 1610: Shasharina, Phys. Plasmas 4 , 3323
 1623: Shasharina, Phys. Rev. Lett. 78 , 647 (1997b).
max renamed 28
[]
9 ['$A(x)=D\\Phi_\\sigma(x)|_{\\sigma', 'bla)u$. So $\\sigma\\mapsto\\omeg', 'a(x))$ and $\\sigma\\mapsto D\\Ph', 't y=Du(\\Phi_\\sigma(x))y$ with ', 'c_{j,m}(a)\\,\\sigma^m,\\qquad c_']
110:Write $f_a=f(a,\cdot)$, $P=\partial_af$, $Q=\partial_xf$, $B_*=\max f$. Every line $a=$ const is dense in 
138:For $h<B_*$ and every $a$ all components of $\{f_a<h\}$ are bounded, because both halves of the dense line
142:**Lemma 4.1.** Let $h_0<B_*$, and let $c_0$ be a component of $\{f_a<h_0\}$. Then $\int_{c_0}g(f_a)\,P\,dx
162:*Proof.* If $f_a(e)=B_*$, then $(a,e)$ is a maximum of $f$ and $P=0$. Let $f_a(e)=H<B_*$ and suppose $P(a,
164:*(i) A partner.* Let $a'$ be any number and $e'$ a local maximum of $f_{a'}$ with $P(a',e')>\delta$ and $H
166:*(ii) An interval of lines.* Choose $x_-<e<x_+$ close to $e$ with $f_a(x_\pm)<H$ and $P>\delta$ on $\{a\}\
176:Let $h<B_*$ be a regular value of $f:S\to\mathbb R$ with $h>\min f$. We call such $h$ *good*. By Sard's th
194:Let $Z=\{f=B_*\}\subset\mathbb R^2$.
196:**Lemma 4.6.** $Z$ is the union of graphs $x=g_j(a)$, $j\in\mathbb Z$, of continuous functions on $\mathbb
198:*Proof.* Let $z=(a_0,x_0)\in Z$. For a good $h$ let $V^h(z)$ be the connected component of $\{f>h\}$ that 
200:For fixed $a$ the zeros of $f_a-B_*$ are isolated. They are unbounded in both directions. To see this, tak
216:**Lemma 4.7.** For every $j$ there is a number $D_j$ with $g_{j+1}-g_j=D_j$. There is $h_j<B_*$ such that 
218:*Proof.* Fix one number $a_0$. On $(g_j(a_0),g_{j+1}(a_0))$ we have $f_{a_0}<B_*$, and $f_{a_0}$ has finit
226:Fix $j$ and $a$. The 
[... 1209 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:29

````
command:
cd /WORK/PC-9012368/out; cat > src/random_members.py <<'E'
"""Largest relative mean drift of trapped orbits for random members of the explicit family (arXiv:2609.26742, Sec. 3).
Usage: python3 -I random_members.py PATH_TO_VERIFY INDEX"""
import importlib.util
import sys
import numpy as np
spec = importlib.util.spec_from_file_location("v", sys.argv[1])
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
i = int(sys.argv[2])
rng = np.random.default_rng(1000 + i)
eps = 0.0 if i % 5 == 0 else float(10**rng.uniform(-2, 0.4))
S, k, ang = rng.uniform(0.7, 1.4), rng.uniform(0.1, 0.35), rng.uniform(0, 6.28)
fld = v.Sheared(eps, S=S, lam=rng.uniform(0.7, 1.5))
res = v.drift_ratio(fld, fld.start(k, ang), 30.0, (0.35, 0.7))
print(f"eps={eps:.4f} S={S:.3f} k={k:.3f} orbits={len(res)} max ratio={max(map(abs, res)):.2e}")
E
export OMP_NUM_THREADS=1; seq 0 11 | timeout 110 xargs -P 12 -I{} python3 -I src/random_members.py verify.py {} > runs/random_members.log 2>&1; sort runs/random_members.log
sed -n 236,290p proof.md
````

### TOOL RESULT  2026-12-29T01:15:29

````
eps=0.0000 S=0.758 k=0.333 orbits=8 max ratio=2.71e-12
eps=0.0000 S=0.766 k=0.234 orbits=9 max ratio=5.76e-12
eps=0.0000 S=1.065 k=0.251 orbits=8 max ratio=3.33e-13
eps=0.0100 S=0.791 k=0.135 orbits=8 max ratio=2.53e-02
eps=0.0137 S=0.929 k=0.112 orbits=8 max ratio=3.71e-02
eps=0.0148 S=1.271 k=0.261 orbits=8 max ratio=1.52e-02
eps=0.0252 S=1.269 k=0.154 orbits=9 max ratio=7.27e-02
eps=0.0282 S=0.880 k=0.224 orbits=8 max ratio=4.66e-02
eps=0.0481 S=1.094 k=0.153 orbits=8 max ratio=9.85e-02
eps=0.0644 S=1.121 k=0.174 orbits=8 max ratio=1.60e-01
eps=0.0820 S=0.950 k=0.287 orbits=8 max ratio=8.17e-02
eps=0.2953 S=0.711 k=0.147 orbits=8 max ratio=1.00e+00
$$r_j^h(a)-g_j(a)=X_j\bigl(a,\varepsilon^{1/2k_j(a)}\bigr),\qquad l_j^h(a)-g_j(a)=X_j\bigl(a,-\varepsilon^{1/2k_j(a)}\bigr). \tag{4.3}$$

This is the place where analyticity at the maximum is used. The two sides of a maximum are given by one series. With Lemma 4.7 we get, for good $h$ close to $B_*$ (depending on $a$),

$$X_j\bigl(a,\varepsilon^{1/2k_j(a)}\bigr)-X_{j+1}\bigl(a,-\varepsilon^{1/2k_{j+1}(a)}\bigr)=E_j(h):=D_j-W_j(h). \tag{4.4}$$

The right-hand side does not depend on $a$. For $q\in\mathbb Q$, $q>0$, let $C_j(a,q)=c_{j,m}(a)$ if $m=2k_j(a)q$ is an integer, and $C_j(a,q)=0$ otherwise. Let $\varsigma_j(a,q)=(-1)^{m+1}$ in the first case and $1$ in the second. For fixed $a$ the left side of (4.4) is a convergent power series in a root of $\varepsilon$, and the coefficient of $\varepsilon^q$ is $C_j(a,q)+\varsigma_{j+1}(a,q)C_{j+1}(a,q)$. The left sides for two values of $a$ agree for a sequence $\varepsilon\to0$, so all their coefficients agree:

$$C_j(a,q)+\varsigma_{j+1}(a,q)\,C_{j+1}(a,q)=E_j(q)\quad\text{does not depend on }a. \tag{4.5}$$

**Lemma 4.9.** $k_j(a)$ does not depend on $a$.

*Proof.* If the derivative $\partial_x^{2k}f$ is nonzero at $(a_0,g_j(a_0))$, it is nonzero at $(a,g_j(a))$ for $a$ near $a_0$. So $k_j$ is upper semicontinuous. $Z$ is compact modulo the maps (3.3), so $k_j$ is bounded. Let $K_j=\max_ak_j(a)$. The set $\mathcal C_j=\{a:k_j(a)=K_j\}$ is closed and not empty. Put

$$y_j(a)=C_j\bigl(a,1/2K_j\bigr)=\begin{cases}A_j(a)^{-1/2K_j}>0,&a\in\mathcal C_j,\\0,&a\notin\mathcal C_j.\end{cases}$$

The second line holds because for $k_j(a)<K_j$ all exponents $m/2k_j(a)$ exceed $1/2K_j$. On $\mathcal C_j$ the number $-A_j(a)$ is the Taylor coefficient of $f_a$ of order $2K_j$ at $g_j(a)$, so $A_j$ is continuous on $\mathcal C_j$. So $y_j$ is upper semicontinuous on $\mathbb R$. It is continuous along $\mathcal C_j$, positive there, and zero on the open complement.

*Observation.* If $y_j$ is continuous on $\mathbb R$, then $\mathcal C_j=\{y_j>0\}$ is open. It is also closed and not empty, so $\mathcal C_j=\mathbb R$.

Now compare $j$ and $j+1$, and use (4.5) with $q=1/2\max(K_j,K_{j+1})$. Then $C_j$ and $C_{j+1}$ are both nonnegative, since only the first coefficients $m=1$ can occur, and $\varsigma_{j+1}=1$ whenever $C_{j+1}\ne0$.

*Case $K_j=K_{j+1}$.* Then $y_j+y_{j+1}$ is constant. So $y_j$ is a constant minus an upper semicontinuous function, hence lower semicontinuous, hence continuous. By the observation $k_j=K_j$ everywhere.

*Case $K_j>K_{j+1}$.* Here $C_{j+1}(a,1/2K_j)=0$ for all $a$. So $y_j$ is constant, and $k_j=K_j$ everywhere.

*Case $K_j<K_{j+1}$.* As in the second case, now for $j+1$, we get $k_{j+1}=K_{j+1}$ everywhere. By Lemma 4.10 below, whose proof uses only that the order is constant on the curve in question, all $c_{j+1,m}$ are continuous. Now use (4.5) with $q=1/2K_j$. The number $\varsigma_{j+1}(a,q)$ does not depend on $a$, and $C_{j+1}(\cdot,q)$ is continuous. So $y_j=C_j(\cdot,1/2K_j)$ is continuous, and $k_j=K_j$ everywhere. $\square$

**Lemma 4.10.** If $k_j(a)=k$ for all $a$, then every $c_{j,m}$ is a continuous function of $a$.

*Proof.* The Taylor coefficients of $f_a$ at $g_j(a)$ are continuous in $a$, since $f$ is smooth and $g_j$ is continuous. Those of order $1,\dots,2k-1$ vanish, and the one of order $2k$ is 
[... 2071 more characters cut ...]
````

## ASSISTANT  2026-12-29T01:15:36

Random members agree with the theorem: the mean drift is zero to rounding only for the axisymmetric ones, and it grows with the asymmetry. Now the remaining deliverables.

### TOOL CALL Bash  2026-12-29T01:16:11

````
command:
cd /WORK/PC-9012368/out; sort -o runs/random_members.log runs/random_members.log
cat > README.md <<'E'
# Smooth, exactly omnigenous equilibria on nested tori are axisymmetric

**Question.** Can a smooth non-axisymmetric scalar-pressure magnetohydrostatic equilibrium on nested tori, with dense irrational winding, be exactly omnigenous (zero mean first-order radial drift for every trapped orbit)?

**Answer: no.** Let $B$ be a smooth equilibrium without zeros on a solid torus with nested flux surfaces. If the mean radial drift of every trapped orbit vanishes on a dense set of irrational surfaces, then $B$ is quasisymmetric on every flux surface (proved here). By Theorem 1 of F. Rudolph, arXiv:2612.38852, it is then axisymmetric.

The last step uses that theorem as published. It is a preprint of December 2026. Its author gives an overview and a Lean formalization, and says that he has not checked the complete proof personally. We did not check it either. Everything before that step is proved in `proof.md` and does not depend on it.

## Claims

1. **Field lines are analytic in time.** In a smooth equilibrium every field line, parametrized by the flow of $B$, is a real-analytic curve. A short local proof is given (Theorem 1). The fact was known for the Euler equations and is stated in arXiv:2612.38852, Lemma 1.
2. **Exact inversion.** Zero mean drift for all trapped orbits is equivalent to a statement without orbits. The kernel identity is that the integral of $(2h-b)/\sqrt{(h-b)(c-h)}$ over $b<h<c$ equals $\pi c$ (Lemma 4.1).
3. **One surface.** On an irrational surface of a smooth equilibrium, exact omnigenity and exact quasisymmetry are equivalent (Theorem 2). No analyticity of the field and no genericity is assumed. Maxima of any order, several wells and inflection points are allowed.
4. **All surfaces.** Exact omnigenity on a dense set of irrational surfaces gives quasisymmetry on every surface (Theorem 3). With arXiv:2612.38852, Theorem 1, the equilibrium is axisymmetric. Conversely, axisymmetric equilibria are omnigenous on irrational surfaces (Theorem 4).
5. **Force balance is needed.** There is a smooth function on the torus of angles that satisfies the omnigenity condition on one irrational surface and is not quasisymmetric (Theorem 5).

## What is new, and the closest earlier result

The closest earlier result is F. Chiba, doi:10.5281/zenodo.25574479 (Theorem C.1, Corollary 2.6) and doi:10.5281/zenodo.25586361 (Theorem 12.1(b)). It proves the same implication for real-analytic equilibria. Cary and Shasharina stated the analytic one-surface statement in 1997. The question asks about smooth equilibria. These need not be analytic across the field lines, and the analytic proofs do not apply to them. New here is the smooth case (Theorems 2, 3 and 4). The new steps are Sard's theorem for the extrema of $|B|$, a semicontinuity argument for maxima of varying order, and continuation along single field lines.

The question is stated as open in M. Landreman, arXiv:2609.26742: "A related open question is the existence of non-axisymmetric equilibria satisfying exact omnigenity."

## How to reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, under one minute on one core). The output is in `check_output.txt`.

The program tests formulas. It does not prove the theorems. What a PASS means:

- Claim 1: the div-curl identities of the proof hold on an explicit three-dimensional equilibrium with residual below 1e-9. A version without the cutoff term fails.
- Claim 2: the kernel identity and the primitive of the drift weight are checked symbolically. A wrong kernel fails.
- Claim 3: the series at maxima of orders 2, 4 and 6 are checked with 60 digits. The linearised condition has only quasisymmetric solutions for three profiles and five helicities (finite sets of modes). With closed field lines the same test fails, as it must.
- Claim 4: in the explicit family of arXiv:2609.26742, Section 3, the relative mean drift is below 1e-7 for the axisymmetric member and above 0.01 for a non-axisymmetric one.
- Claim 5: the example of Theorem 5 has relative mean drift below 1e-5 and a non-quasisymmetric Fourier amplitude above 1e-3.

`src/random_members.py` repeats the test of claim 4 for random members of the family (output in `runs/random_members.log`).

## What stays open

- An independent check of arXiv:2612.38852, Theorem 1.
- Equilibria with an interval of surfaces on which the transform is one constant rational number.
- Smooth equilibria on toroidal shells without a magnetic axis. The proof gives quasisymmetry on every surface there. Axisymmetry is known for real-analytic fields under conditions on the transform (Chiba).
- Quantitative versions for nearly omnigenous fields.
E
cat >> sources.md <<'E'
- https://github.com/finn-rudolph/quasisymmetry-lean (F. Rudolph). README, statement of the formalized Theorem 1 (`QS.Rigidity`). The proof was not checked.
- https://arxiv.org/abs/1403.5749 (P. Constantin, V. Vicol, J. Wu). Theorem 1.1, analyticity in time of particle paths for the Euler equations.
- https://arxiv.org/abs/1003.4172 (O. Glass, F. Sueur, T. Takahashi). Section 1.1, regularity in time of the flow of a perfect fluid in a bounded domain.
- https://arxiv.org/abs/2609.26742 (M. Landreman). Section 3, the explicit equilibrium family used in the tests.
E
N=$(date -u +"%Y-%m-%d %H:%M UTC"); cat >> log.md <<E
- 2026-12-29 01:02 UTC. Started the proof session. Public issue search: no solution posted.
- 2026-12-29 01:05 UTC. Read the statements of the rigidity theorems in arXiv:2612.38852, 2612.23286 and 2612.27180 again. Only the first is formulated surface by surface. The other two need a symmetry field that is smooth across the axis. That route was not pursued.
- 2026-12-29. Replaced the derivative of the bounce action by a direct inversion of the drift integrals. Found a short proof of analyticity in time by a localized flow.
- 2026-12-29. First version of the smooth one-surface example used a shift that is not periodic on the torus. Replaced it by a shift per well.
- 2026-12-29. Wrote verify.py. All claims passed. One test in claim 3 was zero by construction. Replaced it by a control with closed field lines.
- 2026-12-29. Repeated the prior-work search (public issues, Zenodo, citing papers, web). No result for smooth omnigenous equilibria found. The arXiv listing query returned nothing and was not used.
- $N. Wrote proof.md, checked it line by line, ran the test on 12 random members of the explicit family, wrote the remaining files.
E
cat > /tmp/w_$$.py <<'E'
import json,sys
d={
[setup field],"claim":"full solution",
"title":"No: smooth nested-torus equilibria that are exactly omnigenous are axisymmetric",
"open_part":"The whole question: whether a smooth non-axisymmetric scalar-pressure equilibrium on nested tori with dense irrational winding can be exactly omnigenous. The answer is no.",
"builds_on":"None",
"result":"Let $B$ be a smooth magnetohydrostatic equilibrium without zeros on a solid torus with nested flux surfaces. Suppose that the mean first-order radial drift of every trapped orbit vanishes on a dense set of irrational surfaces. Then $B$ is quasisymmetric on every flux surface. This is proved in full, with no analyticity assumption on the field and no genericity assumption on $|B|$. By Theorem 1 of Rudolph (arXiv:2612.38852, a preprint whose proof we did not check) $B$ is then axisymmetric, so a non-axisymmetric equilibrium of this kind is never exactly omnigenous. On a single irrational surface of a smooth equilibrium, exact omnigenity and exact quasisymmetry are equivalent. The proof uses that $|B|$ is real-analytic along field lines, for which a short local proof is given. A smooth example on one surface shows that the implication fails without force balance.",
"checker_note":"The theorems are proved in proof.md. verify.py tests the identities and signs used in the proof, a linearised form of the one-surface theorem, the mean drift in explicit equilibria, and the example without force balance, each with a control that must fail.",
"sources":[
"F. Rudolph, arXiv:2612.38852, https://arxiv.org/abs/2612.38852, Theorem 1 (used in the last step), Definitions 1 and 2, Lemma 1",
"F. Rudolph, Lean repository, https://github.com/finn-rudolph/quasisymmetry-lean, README with the formal statement",
"F. Chiba, https://doi.org/10.5281/zenodo.25574479, Theorem C.1 and Corollary 2.6 (the real-analytic case)",
"F. Chiba, https://doi.org/10.5281/zenodo.25586361, Theorem 12.1(b) (the real-analytic case on shells)",
"M. Landreman, arXiv:2609.26742, https://arxiv.org/abs/2609.26742, statement of the open question and the explicit family of Section 3",
"J. W. Burby, R. S. MacKay, S. Naik, arXiv:2211.13367, https://arxiv.org/abs/2211.13367, definition of omnigenity and the open question",
"M. Landreman, P. J. Catto, arXiv:1112.5725, https://arxiv.org/abs/1112.5725, report of the theorem of Cary and Shasharina",
"P. Constantin, V. Vicol, J. Wu, arXiv:1403.5749, https://arxiv.org/abs/1403.5749, Theorem 1.1, analyticity of particle paths",
"O. Glass, F. Sueur, T. Takahashi, arXiv:1003.4172, https://arxiv.org/abs/1003.4172, Section 1.1, flow regularity in time",
"G. Zhang, arXiv:2612.23286, https://arxiv.org/abs/2612.23286, Theorem 1.3 (related rigidity theorem, not used)",
"H. Li, arXiv:2612.27180, https://arxiv.org/abs/2612.27180, Theorem 1.2 and Section 1.5 (related rigidity theorem, not used)"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
"notes":[
"Method: exact inversion of the drift integrals, Sard's theorem for the extrema of |B| along field lines, straight curves of maximal |B|, equality of the series at the maxima, continuation along each field line, Fourier limit for rational surfaces, then the published rigidity theorem.",
"Hypotheses: smooth B and p on a solid torus, B without zeros, nested flux surfaces around one axis, irrational surfaces with zero mean drift dense in the label.",
"The step from quasisymmetry to axisymmetry rests on arXiv:2612.38852, Theorem 1, which is not refereed. All other steps are proved in proof.md.",
"Closest earlier result: F. Chiba, Zenodo 25574479 and 25586361 (23 and 24 December 2026), the same implication for real-analytic equilibria, after Cary and Shasharina 1997. New here: the smooth case, which is the case asked.",
"Open: an interval of surfaces with one constant rational transform, axisymmetry for smooth fields on shells without an axis, quantitative versions."],
[setup field]}
assert len(d["title"])<=110
json.dump(d,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
E
python3 -I /tmp/w_$$.py summary.json; rm /tmp/w_$$.py
grep -n ";" README.md summary.json log.md sources.md proof.md | cut -c1-160 | head
grep -nil "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|list_issues\.py\|[setup file]" -r . ; ls -la . runs src; date -u
python3 -I /TOOLS/list_issues.py PC-9012368; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=creators.name:Chiba+AND+equilibria&sort=mostrecent&size=6" | python3 -I -c "
import json,sys
try:
  for h in json.load(sys.stdin)['hits']['hits']: print(h['created'][:16],h['doi'],h['metadata']['title'][:120])
except Exception as e: print('query failed',e)"
cat >> ../notes.md <<'E'
Self-review list (step 3), all lines gone through once:
- bound directions: no rigorous numerics or stored bounds in verify.py. The only bound (Theorem 5, derivative < 1/2) is by hand: 4 sqrt10/125 (15/2e)^1.5 = 0.464, grid max 0.385.
- printed numbers: README quotes only PASS thresholds. PASS wording: "tested", theorems referred to proof.md.
- lemma edge cases: constant |B|, one maximum curve (N0=1, loop twice), degenerate/mixed orders (Lemma 4.9), h=B_* excluded, helicity (0,1).
- model: v_d with curvature+grad B, time average over a bounce, pressure term drops since grad p || grad s. Tested pointwise.
- claim type: full solution, last step cites Rudolph Thm 1 (preprint), stated openly everywhere.
- closest earlier result named: Chiba x2.
E
````

### TOOL RESULT  2026-12-29T01:16:25

````
.:
total 104
drwxrwxr-x 5 user user  4096 Dec 29 01:16 .
drwxrwxr-x 7 user user  4096 Dec 29 01:05 ..
-rw-rw-r-- 1 user user  4652 Dec 29 01:16 README.md
drwxrwxr-x 2 user user  4096 Dec 29 01:15 __pycache__
-rw-rw-r-- 1 user user  2427 Dec 29 01:14 check_output.txt
-rw-rw-r-- 1 user user  2053 Dec 29 01:16 log.md
-rw-rw-r-- 1 user user 39577 Dec 29 01:15 proof.md
-rw-rw-r-- 1 user user  4031 Dec 29 01:16 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 01:15 runs
-rw-rw-r-- 1 user user  2176 Dec 29 01:16 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 01:15 src
-rw-rw-r-- 1 user user 19554 Dec 29 01:13 verify.py

runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 29 01:15 .
drwxrwxr-x 5 user user 4096 Dec 29 01:16 ..
-rw-rw-r-- 1 user user  660 Dec 29 01:16 random_members.log

src:
total 12
drwxrwxr-x 2 user user 4096 Dec 29 01:15 .
drwxrwxr-x 5 user user 4096 Dec 29 01:16 ..
-rw-rw-r-- 1 user user  777 Dec 29 01:15 random_members.py
Tue Dec 29 01:16:11 UTC 2026
0 issue(s) name PC-9012368
2026-12-24T05:27 10.5281/zenodo.25586361 Rigidity of exactly quasisymmetric magnetohydrostatic equilibria on toroidal shells
2026-12-24T05:27 10.5281/zenodo.25586394 Code for "Rigidity of exactly quasisymmetric magnetohydrostatic equilibria on toroidal shells"
2026-12-23T18:56 10.5281/zenodo.25574479 Axisymmetry of exactly quasisymmetric magnetic fields without a magnetic axis: vacuum, force-free and sheared equilibria
2026-12-23T18:55 10.5281/zenodo.25574459 Code for "Axisymmetry of exactly quasisymmetric magnetic fields without a magnetic axis: vacuum, force-free and sheared 
2026-12-22T00:56 10.5281/zenodo.25502019 Rigidity of strong quasisymmetry near axisymmetric magnetic fields on toroidal shells
2026-12-22T00:56 10.5281/zenodo.25501922 Code and certificates for "Rigidity of strong quasisymmetry near axisymmetric magnetic fields on toroidal shells"
````

### TOOL CALL Bash  2026-12-29T01:16:31

````
command:
cd /WORK/PC-9012368/out; rm -r __pycache__; sed -n 23,41p proof.md; sed -n 104,232p proof.md
````

### TOOL RESULT  2026-12-29T01:16:31

````
**Theorem 2 (one surface).** Let $(B,p)$ satisfy (1.1) near an embedded torus $S=S_s$ that is a level set of a smooth $s$ with $\nabla s\neq0$ and $B\cdot\nabla s=0$, let $B$ have no zeros, and let $S$ be irrational. Then $B$ is omnigenous on $S$ if and only if $B$ is quasisymmetric on $S$.

**Theorem 3 (all surfaces).** Let $(B,p)$ be a smooth solution of (1.1) on $U$ without zeros and with nested surfaces. Let the set of labels $s$ for which $S_s$ is irrational and $B$ is omnigenous on $S_s$ be dense in the set of all labels. Then $B$ is quasisymmetric on every surface $S_s$.

**Theorem 4 (answer to the question).** Under the hypotheses of Theorem 3, $\Gamma$ is a circle, and all rotations about its axis of rotation preserve $U$, $B$ and every flux surface. So a non-axisymmetric equilibrium of this kind is never exactly omnigenous. Conversely, an axisymmetric equilibrium with nested surfaces, whose rotations preserve every surface, is omnigenous on every irrational surface.

**Theorem 5 (force balance is needed).** For every irrational $\iota$ there is a smooth positive function $f$ on the torus of angles $(\vartheta,\varphi)$ that satisfies the omnigenity condition (3.5) below along all lines $\vartheta-\iota\varphi=$ const and is not of the form $\mathsf b(M\vartheta-N\varphi)$.

Theorems 1, 2, 3 and 5 are proved here completely, up to textbook facts that are named where they are used. The first statement of Theorem 4 combines Theorem 3 with [R], Theorem 1. That theorem is a preprint of December 2026. Its author gives an overview of the proof and a Lean formalization. We did not check that proof.

**Earlier results.** Cary and Shasharina stated in 1997 that an analytic exactly omnigenous field strength is quasisymmetric (we know this from the reports in [BMN] and [LC]). Chiba [C1, Theorem C.1 and Corollary 2.6] and [C2, Theorem 12.1(b)] proved for real-analytic equilibria that omnigenity on an irrational surface gives quasisymmetry, and that omnigenity on enough irrational surfaces gives axisymmetry. Steps 1, 3, 4 and 6 of Section 4 follow the same general line as his proof. What is new here is the smooth class. In a smooth equilibrium $|B|$ is analytic along the field lines only, and it is merely smooth across them. So analytic families of critical points, the preparation theorem and analytic continuation across field lines are not available. They are replaced by Sard's theorem (Step 2), a semicontinuity argument for maxima of varying order (Step 5), and continuation along single field lines (Step 7). The analyticity along field lines is stated in [R, Lemma 1] as a local version of a known fact on the Euler equations, see [CVW] and [GST]. We give a complete local proof.

## 2. Proof of Theorem 1

Fix $x_0\in O$. It is enough to show that $t\mapsto\Phi_t(x_0)$ is analytic near $t=0$, where $\Phi_t$ is the flow of $u$, because the same statement can be applied at every point of a trajectory.

**Notation.** Let $\omega=\nabla\times u$. For a matrix $X$ let $\operatorname{ax}(X)=(X_{32}-X_{23},X_{13}-X_{31},X_{21}-X_{12})$, so that $\operatorname{ax}(Dv)=\nabla\times v$ for $(Dv)_{ij}=\partial_jv_i$. Choose a ball $\mathsf B$ with centre $x_0$ and closure in $O$, and $\zeta\in C_c^\infty(\mathsf B)$ with $\zeta=1$ near $x_0$. Fix $\gamma\in(0,1)$.

**The localized flow.** For small $|\tau|$ define $\eta_\tau(x)=\Phi_{\tau\zeta(x)}(x)$ on $\overline{\mathsf B}$. This map is smooth in $(\tau,x)$, $\eta_0=\mathrm{id}$, and
$$B=|B|^2\,Y,\qquad \nabla s\times B=|B|^2X\qquad\text{on }S. \tag{3.2}$$

As a line of $Y$ is dense, $Y=(Y_\vartheta,Y_\varphi)$ has irrational slope. So $Y_\varphi\neq0$ and $\iota:=Y_\vartheta/Y_\varphi$ is irrational. On $\mathbb R^2$ use the coordinates $a=\vartheta-\iota\varphi$, $x=\varphi$, and let $f(a,x)=|B|$. The field lines are the lines $a=$ const. The function $f$ is smooth, positive, and invariant under the deck maps

$$T_{m,n}(a,x)=\bigl(a+2\pi(m-\iota n),\,x+2\pi n\bigr),\qquad (m,n)\in\mathbb
[... 13154 more characters cut ...]
````

## ASSISTANT  2026-12-29T01:16:36

Done.

## USER  2026-12-29T01:29:21

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T01:29:24

````
command:
cd /WORK/PC-9012368; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la . out | head -50; python3 -I /TOOLS/list_issues.py PC-9012368 | head -20
````

### TOOL RESULT  2026-12-29T01:29:25

````
Tue Dec 29 01:29:24 UTC 2026
  121  1959 12169 notes_review.md
[setup line removed]
Closest earlier result: F. Chiba, Zenodo 10.5281/zenodo.25574479 (Theorem C.1, Corollary 2.6) and 10.5281/zenodo.25586361 (Theorem 12.1(b), Remark 12.2): real-analytic equilibria that are omnigenous on irrational surfaces are quasisymmetric there, hence axisymmetric. The smooth case is not covered there.
[setup line removed]

Review session 2026-12-29, 01:16 to 01:30 UTC. Web searches used: 6 of 8.

## 1. Does it settle the whole question?

Question (input/problem.json): "Decide, by theorem or verified example, whether a smooth non-axisymmetric scalar-pressure magnetohydrostatic
equilibrium on nested tori (with dense irrational winding) can be exactly omnigenous, i.e. have zero mean first-order radial drift for every
trapped orbit."

| part of the question | status | claim that settles it |
|---|---|---|
| "decide, by theorem or verified example" | settled, by theorem, answer NO | Theorems 2, 3 (proved in proof.md) plus [R] Theorem 1 (cited, not proved) |
| "smooth" | settled, C^inf, no analyticity assumed | Theorem 2 uses analyticity along field lines only, which Theorem 1 derives from force balance |
| "non-axisymmetric" | settled | Theorem 4: omnigenous implies axisymmetric |
| "scalar-pressure magnetohydrostatic equilibrium" | settled, same equations (1.1) | pressure may be constant, vacuum and force-free included |
| "on nested tori" | settled for a solid torus with an axis and a regular label ([R], Section 2), B without zeros. Shell without axis: quasisymmetry on every surface only | Theorem 4 and Remark 3 |
| "(with dense irrational winding)" | settled in both readings | Remark 1: only a dense set of irrational surfaces is needed |
| "zero mean first-order radial drift for every trapped orbit" | settled, same quantity | Lemma 3.3. The hypothesis used is weaker than the question's (only orbits with regular bounce points, only a dense set of irrational surfaces) |

No word was narrowed in a way that changes the answer for the setting of the problem's own sources (Rudolph Theorem 1 and Zhang are solid-torus
theorems). Two conditions must be visible in the claim: (a) the last step is [R] Theorem 1, an unrefereed preprint whose author writes "I have not
personally checked the complete proof" (paper line 155), (b) solid torus with axis. The README and result text state (a) and (b). The title
"No: smooth nested-torus equilibria that are exactly omnigenous are axisymmetric" does not.

## 2. What I checked and how

### Statement
Same model, same quantity. Drift formula rederived by hand: v_d.grad s = (m mu/q)(2h-|B|)/|B|^3 (B x grad|B|).grad s. Weight (2h-b)/(b^2 sqrt(h-b))
and its primitive -2 sqrt(h-b)/b confirmed with sympy (ref/check2.py, both differences 0). kappa = grad_perp|B|/|B| confirmed symbolically on a
vacuum field B = grad(z + 0.3(x^2-y^2) + 0.2xyz + e^x sin y / 7) at a rational point (residual 0 to 127 digits).

### Proof, line by line (proof.md, 352 lines, all read)
- Theorem 1 (time analyticity, Section 2). Checked every identity: A = D Phi + tau v (x) grad zeta, vorticity transport omega(Phi_s x) = D Phi_s(x) omega(x),
  (2.2), (2.3), the left inverse R (uses grad div - curl curl = Laplacian on compactly supported w), the contraction bound, the Banach space ODE.
  The key point is that u, omega are never composed with eta, so the right side is analytic in (tau, eta). I found no gap.
  Own test (ref/check.py, F): non-Beltrami steady Euler flow u = (-sin y, sin x, sin(cos x + cos y)). curl((curl u) x u) = 1.1e-11 (finite difference),
  transport residual after t = 3 is 1.9e-13 with |omega| 
[... 10238 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:29:36

````
command:
cd /WORK/PC-9012368; UA="Mozilla/5.0 (compatible; generic-research-client)"
for i in 25574479 25586361; do curl -s -m 30 -A "$UA" https://zenodo.org/api/records/$i | python3 -I -c "
import json,sys
try:
  h=json.load(sys.stdin); print(h['id'],h['created'],h['metadata']['publication_date'],h['metadata']['title'][:80])
except Exception as e: print('failed',e)"; done
curl -s -m 30 -A "$UA" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/12368 | python3 -I -c "
import json,sys
h=json.load(sys.stdin); print(h.get('state'),h.get('updated_at'),h.get('comments'),[l['name'] for l in h.get('labels',[])],h.get('message'))"
curl -s -m 30 -A "$UA" https://api.github.com/repos/Schuture/physics-commons-solutions | python3 -I -c "
import json,sys
h=json.load(sys.stdin); print(h.get('full_name'),h.get('pushed_at'),h.get('message'))"
for d in 10.1103/PhysRevLett.78.674 10.1063/1.872473; do curl -s -m 30 -A "$UA" https://api.crossref.org/works/$d | python3 -I -c "
import json,sys
try:
  m=json.load(sys.stdin)['message']; print(m['DOI'],m['title'],[a['family'] for a in m.get('author',[])],m.get('volume'),m.get('page'),m.get('abstract','no abstract')[:900])
except Exception as e: print('failed',e)"; done
grep -n -i "december\|2026" out/README.md out/proof.md out/sources.md out/summary.json out/log.md | cut -c1-170
grep -n "1e-9\|amp:\|amp >\|solid torus" out/verify.py out/README.md
````

### TOOL CALL WebSearch  2026-12-29T01:29:37

````
query:
Cary Shasharina 1997 "Omnigenity and quasihelicity in helical plasma confinement systems" abstract analytic omnigenous quasihelical

mode:
standard
````

### TOOL RESULT  2026-12-29T01:29:40

````
25574479 2026-12-23T18:56:18.419029+00:00 2026-12-24 Axisymmetry of exactly quasisymmetric magnetic fields without a magnetic axis: v
25586361 2026-12-24T05:27:30.529953+00:00 2026-12-24 Rigidity of exactly quasisymmetric magnetohydrostatic equilibria on toroidal she
open 2026-12-28T23:56:44Z 2 ['type:problem', 'needs-review'] None
Schuture/physics-commons-solutions 2026-12-28T23:50:26Z None
10.1103/physrevlett.78.674 ['Helical Plasma Confinement Devices with Good Confinement Properties'] ['Cary', 'Shasharina'] 78 674-677 no abstract
10.1063/1.872473 ['Omnigenity and quasihelicity in helical plasma confinement systems'] ['Cary', 'Shasharina'] 4 3323-3333 <jats:p>Omnigenous stellarators, those with bounce averaged drifts lying within the magnetic surfaces, form a much larger class than quasihelical stellarators (i.e., with magnetic-field strength depending on only a single linear combination of the toroidal flux angles) while nevertheless having very good transport properties. It is shown by construction that exactly omnigenous magnetic strengths can be very far from quasihelical, but that all such magnetic strengths are nonanalytic. However, by truncation of the Fourier representation one can obtain analytic magnetic strengths that are very close to being omnigenous while still very far from quasihelical. This indicates that the condition of quasihelicity can be significantly relaxed and yet retain good neoclassical transport. Finally, it is conjectured that reasonably good transport can be obtained by requiring omnigenity for only the d
out/README.md:7:The last step uses that theorem as published. It is a preprint of December 2026. Its author gives an overview and a Lean formalization, and says that he h
out/proof.md:31:Theorems 1, 2, 3 and 5 are proved here completely, up to textbook facts that are named where they are used. The first statement of Theorem 4 combines Theo
out/proof.md:346:- [C1] F. Chiba, doi:10.5281/zenodo.25574479 (23 December 2026).
out/proof.md:347:- [C2] F. Chiba, doi:10.5281/zenodo.25586361 (24 December 2026).
out/sources.md:8:- https://doi.org/10.5281/zenodo.25574479 (F. Chiba, 23 December 2026). Corollary 2.6 and Theorem C.1 with its proof (real-analytic omnigenous equilibria
out/sources.md:9:- https://doi.org/10.5281/zenodo.25586361 (F. Chiba, 24 December 2026). Section 12, Theorem 12.1(b), Remarks 12.2 and 12.4, and Section 13 (the smooth ca
out/summary.json:27:  "Closest earlier result: F. Chiba, Zenodo 25574479 and 25586361 (23 and 24 December 2026), the same implication for real-analytic equilibria, after C
out/log.md:3:- 2026-12-28 23:52 UTC. Read the problem statement and its review thread. No earlier results exist.
out/log.md:4:- 2026-12-28 23:56 UTC. Opened the sources and ran a public literature search. The question is stated as open in arXiv:2609.26742.
out/log.md:5:- 2026-12-28 23:56 UTC. First numerical probe. The linear test agreed with the expected rigidity. The smooth one-surface example was invalid because its map 
out/log.md:6:- 2026-12-28 23:57 UTC. Second probe with a smaller shift. The example satisfies the bounce condition and is not quasisymmetric, so force balance is needed.
out/log.md:7:- 2026-12-28 23:58 UTC. Wrote down a proof outline: bounce condition, analyticity along field lines, quasisymmetry, axisymmetry.
out/log.md:8:- 2026-12-29 00:06 UTC. Prior-work search. The real-analytic case is already public (F. Chiba, Zenodo, 23 and 24 December 2026). No source was found for the 
out/log.md:9:- 2026-12-29 01:02 UTC. Started the proof session. Public issue search: no solution posted.
out/log.md:10:- 2026-12-29 01:05 UTC. Read the statements of the rigidity theorems in arXiv:2612.38852, 2612.23286 and 2612.27180 again. Only the first is formulated surf
out/log.md:11:- 2026-12-29. Replaced the derivative of the bounce action by a direct inversion of the drift integrals. Found a short proof of analyticity in time by a loc
out/log.md:12:- 2026-12-29. First version of the smooth one
[... 1458 more characters cut ...]
````

### TOOL RESULT  2026-12-29T01:29:45

````
Web search results for query: "Cary Shasharina 1997 "Omnigenity and quasihelicity in helical plasma confinement systems" abstract analytic omnigenous quasihelical"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1112.5725"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equilibrium","url":"https://www.osti.gov/biblio/1540145-radial-confinement-deeply-trapped-particles-non-symmetric-magnetohydrodynamic-equilibrium"},{"title":"2012 07 17 Landreman omnigenity talk at PPPL","url":"https://w3.pppl.gov/theory/bin/2012-07-17 Landreman omnigenity talk at PPPL.pdf"},{"title":"Magnetic Fields with General Omnigenity","url":"https://arxiv.org/html/2305.08026v3"},{"title":"wikipedia.com","url":"https://wikipedia.com/wiki/Omnigeneity"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2305.08026v3.pdf"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/journal-of-plasma-physics/article/helicity-of-the-magnetic-axes-of-quasiisodynamic-stellarators/1B13970456AC4EC3BED18F7342C1B80E"},{"title":"Radial confinement of deeply trapped particles in a non-symmetric magnetohydrodynamic equlibrium","url":"https://ar5iv.arxiv.org/html/1711.00059"},{"title":"Plasma confinement device with helical current and fluid flow","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11107592"},{"title":"Omnigeneity","url":"https://en.wikipedia.org/wiki/Omnigeneity"}]

The search did not return the abstract of Cary and Shasharina's 1997 paper, so I can't report its content. I found only bibliographic details.

- **Citation:** A Wikipedia reference lists the paper as published in *Physics of Plasmas* in September 1997, volume 4, issue 9, pages 3323–3333. Cary, John R.; Shasharina, Svetlana G. (September 1997). "Omnigenity and quasihelicity in helical plasma confinement systems". The DOI is 10.1063/1.872473.
- **Related context:** A 2012 paper by Landreman and Catto, which is not the Cary–Shasharina paper, gives the basic idea of omnigenity. It describes omnigenity as the ideal limit in which all collisionless trajectories are confined. Another source describes a related split: Landreman & Catto (Reference Landreman and Catto2012) divides the space of symmetric configurations into quasi-axisymmetric and quasi-helical.

To get the actual abstract, the next search should target the AIP Publishing page for DOI 10.1063/1.872473 or the ADS record for bibcode 1997PhPl....4.3323C.


````

### TOOL CALL Bash  2026-12-29T01:30:12

````
command:
cd /WORK/PC-9012368/out; cat > /tmp/ed_$$.py <<'E'
import json,sys
def ed(p,rs):
    s=open(p).read()
    for a,b in rs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,"w").write(s)
ed("verify.py",[
('"""Checks for: smooth exactly omnigenous equilibria on nested tori are axisymmetric.','"""Checks for: smooth exactly omnigenous equilibria on a solid torus with a magnetic axis\nare axisymmetric, given arXiv:2612.38852, Theorem 1.'),
("        good_b = good_b and smin > 1e-9","        good_b = good_b and smin > 1e-5"),
("theta number = {amp:.4f}","theta number = {amp:.6f}"),
("ctrl > 0.1 and amp > 1e-3,","ctrl > 0.1 and amp > 0.0124,"),
("The theorem is proved in proof.md, Section 5, and its last step cites arXiv:2612.38852.",
 "Quasisymmetry on every surface is proved in proof.md, Section 5. Axisymmetry is given arXiv:2612.38852, Theorem 1."),
])
ed("proof.md",[
("# Smooth exactly omnigenous equilibria on nested tori are axisymmetric\n","# Smooth exactly omnigenous equilibria on a solid torus with a magnetic axis are axisymmetric, given arXiv:2612.38852, Theorem 1\n"),
("**Theorem 4 (answer to the question).** Under the hypotheses of Theorem 3,","**Theorem 4 (answer to the question, given [R], Theorem 1).** Let $U$ be a solid torus with magnetic axis $\\Gamma$ as above. Under the hypotheses of Theorem 3, and given [R], Theorem 1,"),
("Its author gives an overview of the proof and a Lean formalization. We did not check that proof.","Its author gives an overview of the proof and a Lean formalization, and writes that he has not personally checked the complete proof. We did not check it either. If it failed, Theorems 1, 2, 3 and 5 would still stand."),
("Cary and Shasharina stated in 1997 that an analytic exactly omnigenous field strength is quasisymmetric (we know this from the reports in [BMN] and [LC]).",
 "Cary and Shasharina [CS] state in their abstract of 1997 that exactly omnigenous magnetic strengths can be very far from quasihelical, but that all such magnetic strengths are nonanalytic. The reports in [BMN] and [LC] give this as: an analytic exactly omnigenous field strength is quasisymmetric. We could read only the abstract of [CS]. So we cannot say how close their argument is to Step 5 below, and we claim no priority for the idea of comparing the two sides of a maximum by an expansion."),
("since the number of points on a level is bounded near $H'$.","since the number of points of $c_0$ on a level is bounded near $H'$. (The function $f_{a'}$ is analytic and not constant on the compact closure of $c_0$, so it has finitely many critical points there. Between two neighbouring ones it is strictly monotone and takes each value at most once.)"),
("is known from the work of Cary and Shasharina.","is known from [CS]."),
("(23 December 2026).","(publication date 24 December 2026, uploaded 23 December 2026)."),
("doi:10.5281/zenodo.25586361 (24 December 2026).","doi:10.5281/zenodo.25586361 (publication date 24 December 2026).\n- [CS] J. R. Cary, S. G. Shasharina, Omnigenity and quasihelicity in helical plasma confinement systems, Phys. Plasmas 4, 3323-3333 (1997), doi:10.1063/1.872473. Only the abstract was read."),
])
ed("README.md",[
("# Smooth, exactly omnigenous equilibria on nested tori are axisymmetric\n","# Smooth, exactly omnigenous equilibria on a solid torus with a magnetic axis are axisymmetric, given arXiv:2612.38852, Theorem 1\n"),
("**Answer: no.** Let $B$ be a smooth equilibrium without zeros on a solid torus with nested flux surfaces.","**Answer: no, for a solid torus with a magnetic axis, given arXiv:2612.38852, Theorem 1.** Let $B$ be a smooth equilibrium without zeros on a solid torus with flux surfaces nested around a magnetic axis."),
("With arXiv:2612.38852, Theorem 1, the equilibrium is axisymmetric.","Given arXiv:2612.38852, Theorem 1, an equilibrium on a solid torus with a magnetic axis is then axisymmetric."),
("Cary and Shasharina stated the analytic one-surface statement in 1997.","The first record was uploaded on 23 December 2026, and both have the publication date 24 December 2026. Cary and Shasharina (Phys. Plasmas 4, 3323, 1997) state in their abstract that exactly omnigenous magnetic strengths that are far from quasihelical are nonanalytic. We could read only the abstract, so we claim no priority for the idea of an expansion at the maxima of $|B|$."),
("## How to reproduce","The proposal of this problem (public issue 12368) says that \"the new implication (bounce means to quasisymmetry) is formalized in Lean 4 against the pinned external library\". So its proposer announces a proof of the same implication. We found no public copy of it (searched on 29 December 2026), and the proof here was made without it.\n\n## How to reproduce"),
("(finite sets of modes).","(finite sets of modes, smallest relative singular value above 1e-5)."),
("a non-quasisymmetric Fourier amplitude above 1e-3.","a non-quasisymmetric Fourier amplitude above 0.0124."),
])
ed("sources.md",[
("(F. Chiba, 23 December 2026)","(F. Chiba, publication date 24 December 2026, uploaded 23 December 2026)"),
("(F. Chiba, 24 December 2026)","(F. Chiba, publication date 24 December 2026)"),
])
open("sources.md","a").write("- https://doi.org/10.1063/1.872473 (J. R. Cary, S. G. Shasharina, Phys. Plasmas 4, 3323, 1997). Abstract only, read through https://api.crossref.org/works/10.1063/1.872473. Exactly omnigenous magnetic strengths that are far from quasihelical are nonanalytic.\n- https://github.com/OpenRSI-Foundation/physics-commons/issues/12368 (the proposal). It announces a Lean 4 formalization of the implication from bounce means to quasisymmetry. No public copy was found.\n")
ed("log.md",[("(F. Chiba, Zenodo, 23 and 24 December 2026)","(F. Chiba, Zenodo, uploaded 23 and 24 December 2026)")])
d=json.load(open("summary.json"))
d["title"]="No: smooth omnigenous equilibria on a solid torus with axis are axisymmetric, given arXiv:2612.38852 Thm 1"
print(len(d["title"])); assert len(d["title"])<=110
d["open_part"]="The whole question, for a solid torus with a magnetic axis: whether a smooth non-axisymmetric scalar-pressure equilibrium on nested tori with dense irrational winding can be exactly omnigenous. The answer is no, given arXiv:2612.38852, Theorem 1."
r=d["result"]
for a,b in [("on a solid torus with nested flux surfaces.","on a solid torus with flux surfaces nested around a magnetic axis."),
 ("By Theorem 1 of Rudolph (arXiv:2612.38852, a preprint whose proof we did not check) $B$ is then axisymmetric,","Given Theorem 1 of Rudolph (arXiv:2612.38852, a preprint whose proof we did not check), $B$ is then axisymmetric,")]:
    assert r.count(a)==1,a; r=r.replace(a,b)
d["result"]=r
d["sources"].append("J. R. Cary, S. G. Shasharina, Phys. Plasmas 4, 3323 (1997), https://doi.org/10.1063/1.872473, abstract only: exactly omnigenous strengths far from quasihelical are nonanalytic")
n=d["notes"]; i=[k for k,t in enumerate(n) if t.startswith("Closest earlier result")]; assert len(i)==1
n[i[0]]="Closest earlier result: F. Chiba, Zenodo 25574479 (uploaded 23 December 2026) and 25586361, both with publication date 24 December 2026, the same implication for real-analytic equilibria, after Cary and Shasharina 1997 (abstract read only). New here: the smooth case, which is the case asked."
n.append("The proposal (issue 12368) announces a Lean 4 formalization of the implication from bounce means to quasisymmetry. No public copy was found on 29 December 2026.")
json.dump(d,open("summary.json","w"),indent=1,ensure_ascii=False)
E
python3 -I /tmp/ed_$$.py && rm /tmp/ed_$$.py
OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep -E "CLAIM|ALL|SOME|smallest|Fourier" check_output.txt | cut -c1-190
OMP_NUM_THREADS=1 python3 -I - <<'E'
import importlib.util,numpy as np
print("bound", 4*10**.5/125*(15/(2*np.e))**1.5)
E
````

### TOOL RESULT  2026-12-29T01:30:35

````
106
exit 0
CLAIM 1: PASS - tested the div-curl identities behind Theorem 1 on an explicit 3D equilibrium. The theorem itself is proved in proof.md, Section 2.
CLAIM 2: PASS - exact symbolic check of the inversion kernel (integral = pi c) and of the primitive of the drift weight.
   linear test, one nondegenerate maximum: smallest relative singular value on non-quasisymmetric classes 3.8e-04
   linear test, one maximum of order 4: smallest relative singular value on non-quasisymmetric classes 5.9e-05
   linear test, two equal maxima of orders 4 and 2: smallest relative singular value on non-quasisymmetric classes 4.9e-03
CLAIM 3: PASS - tested the branch series at maxima of orders 2, 4, 6 and the linearised rigidity for three profiles and five helicities. The equivalence is proved in proof.md, Section 4.
CLAIM 4: PASS - tested the drift formula and the mean drift on explicit equilibria (zero for the axisymmetric member, not zero for the other). Quasisymmetry on every surface is proved in pro
   largest Fourier amplitude with nonzero theta number = 0.012451
CLAIM 5: PASS - tested numerically that the smooth example on one surface has zero mean drift and is not quasisymmetric. The exact statement is proved in proof.md, Section 6.
ALL PASS
bound 0.46376732889367306
````

### TOOL CALL Bash  2026-12-29T01:30:45

````
command:
cd /WORK/PC-9012368/out; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 60 -A "$UA" "https://api.github.com/repos/Schuture/physics-commons-solutions/git/trees/HEAD?recursive=1" | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin); t=[x['path'] for x in d.get('tree',[])]; print(len(t),'truncated',d.get('truncated'),d.get('message')); print([p for p in t if re.search('omni|quasisym|stellar|12368|bounce',p,re.I)][:10])"
python3 -I /TOOLS/list_issues.py PC-9012368 | head -3
N=$(date -u +"%Y-%m-%d %H:%M UTC"); cat >> log.md <<E
- $N. Revision after an independent report, which found no error in the proof and listed seven points. (1) Title, claim lines and Theorem 4 now say "given arXiv:2612.38852, Theorem 1" and "solid torus with a magnetic axis". (2) README names the Lean formalization that the proposal announces. (3) The publication date of the first Chiba record is corrected from its Zenodo metadata. (4) The Fourier amplitude is printed as 0.012451 and tested against 0.0124. (5) Lemma 4.3 (i) now says why the number of points on a level is bounded. (6) The abstract of Cary and Shasharina 1997 was read through Crossref and is cited. The paper itself could not be opened. (7) The threshold of the linear test is raised from 1e-9 to 1e-5.
- $N. Ran verify.py again. Exit code 0, all five claims pass. check_output.txt is the new output. Public issue 12368 and the proposer's repository were looked at again. No solution or Lean file for this problem was found.
E
echo "Revision done $N: all 7 review points fixed. Release stage: check issue 12368 and Schuture/physics-commons-solutions again just before posting." >> ../notes.md
rm -rf __pycache__; grep -n ";" README.md summary.json log.md sources.md proof.md | cut -c1-120; grep -rnil "notes_review\.md\|notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|list_issues\.py\|[setup file]" .
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],'|',d['title'],'|',len(d['sources']),len(d['notes']))"; tail -c 200 check_output.txt; sed -n 1,20p README.md | cut -c1-400
````

### TOOL RESULT  2026-12-29T01:30:48

````
30862 truncated False None
['swarm/PC-001308/convergence_and_bounce.png', 'swarm/PC-001787/bounce_crit_rad.csv', 'swarm/PC-001787/joint_2d_bounce.csv', 'swarm/PC-002799/bounce_and_det.py', 'swarm/PC-003394/bounce_3d.py', 'swarm/PC-003394/bounce_check.py', 'swarm/PC-003394/data/bounce_check.json', 'swarm/PC-003396/bounce.py', 'swarm/PC-003787/gh1d_bounce.cpp', 'swarm/PC-003787/sync1d_bounce.cpp']
0 issue(s) name PC-9012368
[setup value] full solution | No: smooth omnigenous equilibria on a solid torus with axis are axisymmetric, given arXiv:2612.38852 Thm 1 | 12 6
mber = 0.012451
CLAIM 5: PASS - tested numerically that the smooth example on one surface has zero mean drift and is not quasisymmetric. The exact statement is proved in proof.md, Section 6.
ALL PASS
# Smooth, exactly omnigenous equilibria on a solid torus with a magnetic axis are axisymmetric, given arXiv:2612.38852, Theorem 1

**Question.** Can a smooth non-axisymmetric scalar-pressure magnetohydrostatic equilibrium on nested tori, with dense irrational winding, be exactly omnigenous (zero mean first-order radial drift for every trapped orbit)?

**Answer: no, for a solid torus with a magnetic axis, given arXiv:2612.38852, Theorem 1.** Let $B$ be a smooth equilibrium without zeros on a solid torus with flux surfaces nested around a magnetic axis. If the mean radial drift of every trapped orbit vanishes on a dense set of irrational surfaces, then $B$ is quasisymmetric on every flux surface (proved here). By Theorem 1 of F. Rudolph, arXiv:26

The last step uses that theorem as published. It is a preprint of December 2026. Its author gives an overview and a Lean formalization, and says that he has not checked the complete proof personally. We did not check it either. Everything before that step is proved in `proof.md` and does not depend on it.

## Claims

1. **Field lines are analytic in time.** In a smooth equilibrium every field line, parametrized by the flow of $B$, is a real-analytic curve. A short local proof is given (Theorem 1). The fact was known for the Euler equations and is stated in arXiv:2612.38852, Lemma 1.
2. **Exact inversion.** Zero mean drift for all trapped orbits is equivalent to a statement without orbits. The kernel identity is that the integral of $(2h-b)/\sqrt{(h-b)(c-h)}$ over $b<h<c$ equals $\pi c$ (Lemma 4.1).
3. **One surface.** On an irrational surface of a smooth equilibrium, exact omnigenity and exact quasisymmetry are equivalent (Theorem 2). No analyticity of the field and no genericity is assumed. Maxima of any order, several wells and inflection points are allowed.
4. **All surfaces.** Exact omnigenity on a dense set of irrational surfaces gives quasisymmetry on every surface (Theorem 3). Given arXiv:2612.38852, Theorem 1, an equilibrium on a solid torus with a magnetic axis is then axisymmetric. Conversely, axisymmetric equilibria are omnigenous on irrational surfaces (Theorem 4).
5. **Force balance is needed.** There is a smooth function on the torus of angles that satisfies the omnigenity condition on one irrational surface and is not quasisymmetric (Theorem 5).

## What is new, and the closest earlier result

The closest earlier result is F. Chiba, doi:10.5281/zenodo.25574479 (Theorem C.1, Corollary 2.6) and doi:10.5281/zenodo.25586361 (Theorem 12.1(b)). It proves the same implication for real-analytic equilibria. The first record was uploaded on 23 December 2026, and both have the publication date 24 December 2026. Cary and Shasharina (Phys. Plasmas 4, 3323, 1997) state in their abstract that exactly
````

### TOOL CALL Bash  2026-12-29T01:30:54

````
command:
cd /WORK/PC-9012368/out
sed -i 's/and says that he has not checked the complete proof personally/and says that the complete proof was not personally checked by the author/' README.md
sed -i 's/and writes that he has not personally checked the complete proof/and writes that the complete proof was not personally checked by the author/; s/same general line as his proof\./same general line as that proof./' proof.md
python3 -I - <<'E'
import json
d=json.load(open("summary.json"))
d["title"]="No: smooth exactly omnigenous solid-torus equilibria with axis are axisymmetric, given arXiv:2612.38852 Thm 1"
print(len(d["title"])); assert len(d["title"])<=110
json.dump(d,open("summary.json","w"),indent=1,ensure_ascii=False)
E
grep -nw "he\|his\|him" README.md proof.md summary.json log.md sources.md | cut -c1-120; grep -c "not personally checked by the author" README.md proof.md; ls
````

### TOOL RESULT  2026-12-29T01:30:54

````
109
README.md:1
proof.md:1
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

## ASSISTANT  2026-12-29T01:31:00

All seven problems in `notes_review.md` are fixed. The checker was rerun afterwards: exit code 0, all five claims pass. The reviewer found no error in the proof, and its argument is unchanged.

1. **Conditional claim:** the title, the claims and Theorem 4 now say "given arXiv:2612.38852, Theorem 1" and "solid torus with a magnetic axis".
2. **Proposer's Lean proof:** the README now says that the proposal announces a Lean formalization of the same implication. I searched issue #12368 and the proposer's repository again and found no public copy.
3. **Chiba dates:** Zenodo gives 24 December 2026 as the publication date of both records. The first was uploaded on 23 December, and the texts now say so.
4. **Fourier amplitude:** it is printed as 0.012451, and the pass condition is now "above 0.0124".
5. **Lemma 4.3 (i):** the missing reason for the bounded number of points on a level is added.
6. **Cary and Shasharina 1997:** I could read only the abstract. It is now cited directly, and we claim no priority for the idea of an expansion at the maxima.
7. **Linear test:** the threshold is raised from 1e-9 to 1e-5. The smallest observed value is 5.9e-5.

- **Main risk:** the step from quasisymmetry to axisymmetry rests on Rudolph's unrefereed preprint, which we did not check. If it failed, quasisymmetry on every surface would still be proved.
- **Before posting:** check issue #12368 and the proposer's repository once more, because the proposer may publish the same implication first.

Done.
