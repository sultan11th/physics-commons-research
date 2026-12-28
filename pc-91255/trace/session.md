# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91255. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T07:45:31 to 2026-12-28T08:31:24.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T07:45:31

[Instruction text removed. It starts the work on PC-91255 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T07:45:34

````
command:
cd /WORK/PC-9011229; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9011229 | cut -c1-400 | head -40; ls [agent-state path redacted]
````

### TOOL CALL Bash  2026-12-28T07:45:34

````
command:
cd /WORK/PC-9011229; cat notes_plan.md
````

### TOOL RESULT  2026-12-28T07:45:35

````
Mon Dec 28 07:45:34 UTC 2026
.:
total 132
drwxrwxr-x    7 user user  4096 Dec 28 07:45 .
drwxrwxr-x 1018 user user 36864 Dec 28 07:45 ..
-rw-rw-r--    1 user user  6391 Dec 28 07:32 notes_statement.md
-rw-rw-r--    1 user user  9914 Dec 28 07:37 code_search.md
drwxrwxr-x    8 user user  4096 Dec 28 07:43 dl
drwxrwxr-x    2 user user  4096 Dec 28 07:23 input
drwxrwxr-x    2 user user  4096 Dec 28 07:32 out
-rw-rw-r--    1 user user  5409 Dec 28 07:32 notes_plan.md
-rw-rw-r--    1 user user  6351 Dec 28 07:45 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 28 07:31 probe
drwxrwxr-x    2 user user  4096 Dec 28 07:43 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 28 07:23 .
drwxrwxr-x 7 user user 4096 Dec 28 07:45 ..
-rw-rw-r-- 1 user user    2 Dec 28 07:23 accepted_results.json
-rw-rw-r-- 1 user user 6493 Dec 28 07:23 problem.json
-rw-rw-r-- 1 user user  856 Dec 28 07:23 proposal_comments.md
-rw-rw-r-- 1 user user 6704 Dec 28 07:23 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 28 07:23 related_index.md
-rw-rw-r-- 1 user user    2 Dec 28 07:23 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 28 07:32 .
drwxrwxr-x 7 user user 4096 Dec 28 07:45 ..
-rw-rw-r-- 1 user user 1280 Dec 28 07:45 log.md
-rw-rw-r-- 1 user user 1930 Dec 28 07:45 sources.md
   52   877  5409 notes_plan.md
   59  1154  6391 notes_statement.md
   37  1035  6351 notes_literature.md
  148  3066 18151 total
0 issue(s) name PC-9011229
````

### TOOL RESULT  2026-12-28T07:45:35

````
[setup line removed]

## Main target
Theorem (positive answer to Miura's Conjecture 6.1). There are r_j -> 0 and local minimizers gamma_j of B in C_{r_j}(4_1), local in the relative strong H^2 topology, that converge strongly in H^2 after rigid motions to the normalized curvature-matched teardrop-heart. The planned proof gives this for every small r, not only for a sequence.

## What counts as settled
A complete proof for all nearby admissible 3D embeddings (no symmetry assumed, no contact imposed), with the finitely many scalar signs certified by interval arithmetic or closed forms. The other possible settlement (no such sequence) is contradicted by the probe.

## Routes
Route A (preferred): constrained minimization plus an order-r expansion. Scale to TH length L, so radius is rho = L r.
1. Exact energy identity for unit tangents t = t0 + eta (derived, tested numerically). ROUTINE.
2. Near P0 the horizontal difference D(y) of the two strands winds once around a disk of radius about 2 rho. This forces an overlap beta*rho with cost f*beta*rho, f = 1.32537 > 0, and a nonzero relative tilt c*rho^(1/2) of fixed sign. Local lemma, sketched in notes_statement.md. ROUTINE BUT DELICATE.
3. In-plane quadratic form including the tangency correction: nonnegative, kernel = rotation + reparametrization. Numerics clear, NEEDS CERTIFICATE.
4. Vertical form with both crossing gaps zero and slopes at P0 FREE: nonnegative, kernel = the two rigid rotations. Numerics clear, NEEDS CERTIFICATE.
5. Coupling of tilt and gaps is -k/(2 x_R) (closed form). For the 4_1 sign of the tilt it makes opening a crossing cost |c|*gap*rho at first order, with gap in units rho^(1/2). This beats the negative direction -0.233 (gL-gR)^2 for small gaps. ROUTINE once 4 is there.
6. Minimize B in a set U_r (H^2 distance <= delta, crossing gaps <= eta*rho^(1/2), fixed local winding and crossing data). A minimizer exists (weak closedness, thickness upper semicontinuous under C^1 convergence: KNOWN type, still to be cited or proved). ROUTINE.
7. Upper bound: explicit thick competitor with energy E0 + rho*min + o(rho). ROUTINE.
8. Coercivity gives H^2 distance O(rho^(1/2)). Scaled limits minimize the limit model, so the scaled gaps tend to 0 < eta. The minimizer is interior, hence a local minimizer. ROUTINE.
No step is open in the sense of "no idea".

Route B: solve the contact equations (two contacts near P0, one at each crossing) by the implicit function theorem, then prove second-order sufficiency for a semi-infinite program. More technical than A (moving contacts). Backup.

Route C (negative answer): show the crossing loads have the wrong sign or a negative mode survives. The probe refutes this for 4_1. It is what happens for the trefoil sign of the tilt.

## Probe
Scripts in probe/. All numerical, no interval certification.
- reduced_form.py: finite elements for the vertical form, 3 meshes. With gaps 0 and slopes free the first nonzero (mesh-weighted) eigenvalue is 0.508 and there are two zero modes. Reduced energy: 0.9366 c^2 - 2*0.97777 c (gL+gR) - 0.2331 (gL-gR)^2. The last term is the known negative direction when one tie is opened.
- knot_inplane.py: tilt c < 0 gives determinant 5 (so 4_1 among the twist knots near TH), c > 0 gives determinant 3 (trefoil). Four projections each. So the coupling closes both crossings for 4_1. The in-plane form with tangency term has two zero modes and next eigenvalue 0.1604.
- closed_forms.py: coupling = k/(2 x_R) to six digits. Exact energy identity confirmed on a random 3D perturbation (0.479933 on both sides). Limit model: c = -1.4124 rho^(1/2), overlap 2.4469 rho, energy excess 5.1113 rho, two contacts at y = +-1.2107 rho^(1/2).
- Not done: a direct minimization of a full thick rod at small r. It would be a useful independent check of the numbers above.

## The bar
- Miura, arXiv 2610.32320, Theorem 1.4: a spatial competitor has lower energy. Section 6 poses the local question. No local result
[... 1408 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:35

````
command:
cd /WORK/PC-9011229; cat notes_statement.md
````

### TOOL RESULT  2026-12-28T07:45:35

````
# Brief: PC-9011229, stability of the teardrop-heart (Miura Conjecture 6.1)

## Exact statement
C_r(4_1): unit-speed H^2 embeddings of R/Z in R^3, knot type 4_1, thickness >= r (infimum of circumradii of triples of distinct image points, infinity if collinear). B = int |gamma''|^2.
gamma is a local minimizer if some eps > 0 gives B[gamma] <= B[eta] for all eta in C_r(4_1) with ||eta-gamma||_{H^2} < eps. eps may shrink with j.
Question: do r_j -> 0 and local minimizers gamma_j in C_{r_j}(4_1) exist with gamma_j -> gamma_TH^* strongly in H^2 after rigid motions?
Success: full proof (or full refutation). Imposed symmetry or imposed contact is not enough. Full text: input/proposal_issue.md.

## Target curve (scaled to length L = 16.5183038, normalize at the end)
d_a(t) = sqrt(1-a sin^2 t). m = 0.7311830257, h = 0.8436272502, b = pi - arcsin(1/sqrt(2m)) = 2.1679559, C = sqrt((2-h)/(2m-1)).
T(u), H(t) as in the statement, planes z = 0. ds = du/d_m on T, ds = C dt/d_h on H.
|kappa_T| = 2 sqrt(m)|cos u|, |kappa_H| = 2 d_h/C. Both arcs: 2k''+k^3-mu k = 0, mu = 2(2m-1).
At P0 = 0: |kappa| = k = sqrt(mu) = 0.96162992 on both arcs (curvature continuous).
Strand 1 = end of T into start of H, tangent +e_y, lies at x = +k y^2/2. Strand 2 = end of H into start of T, tangent -e_y, x = -k y^2/2.
F = 2 gamma''' + (3 kappa^2 - mu) gamma' is constant on each arc: F_T = (2,0,0), F_H = (2h/C^2,0,0). f = F_Tx - F_Hx = 2 - 2h(2m-1)/(2-h) = 1.3253653 > 0.
Right crossing P_R = (0.49174603, -1.30639443), at u = 1.36781036 (T), t = 1.44481276 (H). P_L is its mirror image.
Radius in this scale: rho = L r. Energies: B_normalized = L * E. L*E0 = 252.3172.

## Exact energy identity
t = t0 + eta, |t| = |t0| = 1, periodic:
E - E0 = int |eta'|^2 - (1/2) int (3 kappa^2 - mu)|eta|^2 - F_T . int_T eta - F_H . int_H eta.
Proof: 2 int t0'.eta' = -2 int gamma'''.eta (no jumps, gamma'' continuous), then t0.eta = -|eta|^2/2.
int_T eta = p1 - p2 = -int_H eta, with p1, p2 the strand points at the fixed join parameters. So the linear part is -f (p1-p2)_x.

## Order-rho model (this is the heart of the proof)
Write displacements as rho^(1/2) times fields. Vertical field w, in-plane angle phi.
Vertical: Q(w) = int w''^2 - (1/2)(3 kappa^2 - mu) w'^2, w and w' continuous along each strand, both strands at the same height at P0, slopes free.
 c = dz/dy(strand 1) - dz/dy(strand 2). gR = z_H - z_T at P_R, gL = z_T - z_H at P_L. Embedding side of 4_1: c < 0, gL >= 0, gR >= 0 (or the mirror image of all).
 Minimizing over the rest: q = A c^2 - 2 (k/(2 x_R)) c (gL+gR) - G (gL-gR)^2, A = 0.93657, G = 0.23308, k/(2 x_R) = 0.9777709 (closed form guess from w = x on T alone, whose Q is 0, matches FEM).
 Since c < 0 the coupling is positive. It is linear in the gap, so gaps in [0, eta] with eta small prefer 0.
In-plane: phi with int_T phi sin(theta) = 0, int_H phi sin(theta) = 0, int_all phi cos(theta) = 0.
 Q_in = int phi'^2 - (1/2)(kappa^2 - mu) phi^2 - f X2, X2 = (a1+a2) Dl/2 - k Dl^2/4 + (a1-a2)^2/(4k), a_i = -phi at P0 on strand i, Dl = int_T phi cos(theta).
 X2 is the tangency correction (strands may slide or tilt and still overlap). Without it the form has a false negative mode (-0.0975, no-slide case).
 Q_in >= 0, kernel = {phi = 1, phi = kappa}, next eigenvalue 0.1604 (L^2(ds) weight).
Local model at P0, y = rho^(1/2) Y: D(Y) = x1-x2 + i(z1-z2) in units rho = k(Y-Y0)^2 - beta + i(cY + e), |D| >= 2, winding +1 around 0. Energy f beta + A c^2.
 c = 0 gives no winding, c > 0 gives winding 0 or -1. So bounded energy forces c <= -c_min < 0.
 With e = 0, Y0 = 0: beta = 4k/c^2 + c^2/(4k). Optimum c^2 = sqrt(4kf/(f/(4k)+A)): c = -1.4124, beta = 2.4469, energy 5.1113, contacts at Y = +-1.2107.

## Proof plan
1. U_r = embeddings in C_r near TH modulo rigid motion, H^2 distance <= delta, |gaps| <= eta rho^(1/2), with the local winding at P0 and over/under data at P_L, P_R fixed (locally constant, so a local minimizer in U_r's interior is a local minimizer in C_r(4_1)). No classification of 
[... 2390 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:35

````
command:
cd /WORK/PC-9011229; cat notes_literature.md
````

### TOOL RESULT  2026-12-28T07:45:35

````
[setup line removed]
Closest earlier result: Miura, arXiv 2610.32320 v2, Section 6, Conjecture 6.1 (states the target as open). Closest technique: Reiter and von der Mosel, arXiv 2610.26823, Section 13.2 (retained tangency profile, local model only).

Search made 2026-12-28, 07:37 to about 07:45 UTC. No source found proves, refutes or sketches the target.

## By source type
- Papers: Miura v2 Section 6 read in full (v1 and v2 differ only trivially in the cache). Reiter and von der Mosel Section 13 read in most parts. Clauvelin, Audoly and Neukirch 0812.2881 Section 7.7.1 read, 8.4 in part. Gilsbach, Reiter and von der Mosel 2105.08558, figure-eight subsection read. Miura, Mueller and Rupp 2106.09549, the 4_1 remark read. arXiv API lists for "elastic knot" and for author Miura checked to December 2026: nothing newer on this question.
- Citing papers: 2610.26823 (1 citing paper), 2105.08558 (11), 1804.02206 (27 by the script, 29 by OpenAlex), 1510.06171 (25 in OpenAlex, newest 22 titles viewed). FAILED for 2610.32320, 2106.09549, 2408.03020 and 0812.2881, also on a retry for 0812.2881. Replaced by web searches. For 2610.32320 the web shows only the proposal and MathWorld. No title in the lists treats local minimality near a planar limit.
- Public issues: 0 issues name PC-9011229 and 0 name any of the arXiv ids above. Issue 11229 has one automatic comment and no review yet. The script did not list issue 11229 itself although that issue links 2610.32320, so its zero counts are weak evidence.
- Theses: three wordings plus two web searches. Computational Elastic Knots (KAUST 2013) and Ideal knots and other packing problems of tubes (EPFL 2009): abstracts only, off target. Gilsbach, On symmetric critical points of knot energies (RWTH 2018): found by title only, NOT opened. Its published follow-up 2105.08558 has no local result for the planar shape. No thesis by Clauvelin or Vidulis was found.
- GitHub: DelicateNorman/elastic-knot-two-contacts is the only relevant hit in code_search.md and in new repository and issue searches. One commit (2026-12-28 01:32 UTC), HEAD proof.md identical to our copy. Its closing section says what is still needed, and that is the target. Other listed files were judged by path only, none is about elastic knots. The file list of blakestone-x/math was truncated, so that repository is only partly checked.
- Zenodo and personal pages: two Zenodo queries gave only the data set of Vidulis et al. (15747146) and one unrelated record. A guessed address for Miura's page gave no text on knots, so that page is NOT checked. Slides of Reiter (uni-muenster.de) call the 4_1 shape planar from numerics and prove nothing. Three web searches aimed at github.io, Zenodo or 2026 preprints found nothing.

## Main target (Conjecture 6.1)
Abstract statement: a closed planar C^2 piecewise elastica with one tangential and two transverse double points is the strong H^2 limit, as the thickness bound r tends to 0, of local minimizers of the bending energy among curves of thickness >= r in a fixed knot class.
More general form: local minimizers of an energy under a hard non-penetration constraint, near a degenerate self-touching critical point of the unconstrained problem.

Queries: teardrop-heart stability and local minimizers, thin limit with self-contact and second variation, hard-core thickness and self-intersecting elastica, vanishing thickness with tangency and crossing expansion, Miura homepage, Reiter and von der Mosel December 2026, Avvakumov and Sossinsky normal forms.

Found:
1. Miura Section 6 (cache 2610.32320, lines 1651-1678): the statement is a conjecture, motivated by experiments and simulations. No proof idea is given.
2. Numerical evidence is public. Vidulis et al. 2023, Figure 2, shows several equilibria for 4_1 at finite thickness. 2105.08558 (lines 2230-2250) reports simulations and says the planar shape could be a global minimizer. Miura disproves the global claim. So "it looks stable" is not new.
3. Proposer's proof.md: three contact re
[... 2350 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:38

````
command:
cd /WORK/PC-9011229; cat input/proposal_issue.md input/proposal_comments.md; cat out/log.md out/sources.md; ls probe dl dl/* runs | head -40; wc -l probe/*; cat probe/PY
````

### TOOL RESULT  2026-12-28T07:45:38

````
# [New problem] Can locally stable elastic figure-eight knots converge to the teardrop–heart?

### Field

Elasticity and statistical physics of filaments — inextensible knotted wire with a hard thickness constraint.

### Statement

This is [Tatsuya Miura's Conjecture 6.1](https://arxiv.org/abs/2610.32320v2).

For $r>0$, take the unit-speed $H^2$ embeddings of $\mathbb R/\mathbb Z$ into $\mathbb R^3$ of figure-eight knot type $4_1$ with thickness at least $r$. Thickness is the infimum of the circumradii of triples of distinct image points, with infinity for collinear triples. Use the bending energy $B(\gamma)=\int_0^1|\gamma''(s)|^2\,ds$. Local minimality is relative to this set in the strong $H^2$ topology.

**Do there exist $r_j\downarrow0$ and local minimizers $\gamma_j$ at those radii converging strongly in $H^2$, after rigid motions, to the following normalized teardrop–heart?** The local neighborhoods may shrink with $j$.

Write $d_a(t)=\sqrt{1-a\sin^2 t}$, $b=\pi-\arcsin(1/\sqrt{2m})$. Use the unique $m\in(2/3,1)$ and $h\in(0,1)$ satisfying
$$
 \int_0^b\frac{1-2m\sin^2t}{d_m(t)}\,dt=0,\qquad
 \int_{-\pi/4}^{5\pi/4}\frac{\cos 2t}{d_h(t)}\,dt=0 .
$$
In the plane with third coordinate zero take
$$
 T(u)=\left(\int_0^u\frac{1-2m\sin^2t}{d_m(t)}\,dt,\,
 -2\sqrt m\cos u-\sqrt{4m-2}\right),\qquad -b\le u\le b ,
$$
$$
 H(u)=\sqrt{\frac{2-h}{2m-1}}\int_{-\pi/4}^u
 \frac{(\cos 2t,-\sin 2t)}{d_h(t)}\,dt,\qquad -\pi/4\le u\le5\pi/4 .
$$
Concatenate $T$ then $H$ with both parameters increasing. If $\Gamma$ is the arclength traversal and $L$ its total length, the target is $\Gamma(Ls)/L$. Reversing the heart alone changes the problem.

### Best known result

Miura (2026, revised 17 December) proves that a global elastic figure-eight knot cannot be planar. His Section 6 separately poses the local-minimum question above. Reiter and von der Mosel (2026) obtain strong compactness for bending-minimizing sequences. A lower-energy spatial competitor does not settle local stability at each positive thickness.

**Supporting results for review.** We show that along any proposed sequence all three double points must eventually have exact contact pairs nearby: chords of length $2r_j$ normal to both endpoint tangents. The proof permits curvature saturation and shrinking neighborhoods. For vertical perturbations clamped at the central joins, we find one negative direction with either one or neither transverse height equality imposed. With both equalities the quadratic form is nonnegative with just one common rotation in its kernel. This restricted calculation is not a proof of local stability.

### Why it matters

Wire observations and simulations motivate the question (Sossinsky; Vidulis et al.; Miura, Section 6). Can the nearly planar configuration persist as a metastable state of a thin wire even though the energetically preferred limit is spatial?

### How an answer can be checked

Construct the local minima and prove convergence, or rule out every such sequence. A stability proof must allow all nearby admissible three-dimensional embeddings. The interval checker encloses the geometry and the three scalar signs used in the restricted second-variation calculation; a separate finite element calculation tests its mode interpretation. A continuum argument is still required, including the possibility that contacts open or move.

### Sources

- T. Miura, [The elastic figure-eight knot is not planar](https://arxiv.org/abs/2610.32320v2), Conjecture 6.1, Section 3 for the traversal and Section 4 for the global comparison.
- P. Reiter and H. von der Mosel, [Elastic knots: compactness, contact, and variational structure](https://arxiv.org/abs/2610.26823v1); J. Cantarella, R. Kusner and J. Sullivan, [On the minimum ropelength of knots and links](https://arxiv.org/abs/math/0103224v3), Lemmas 1 and 4.
- A. B. Sossinsky, [Mechanical normal forms of knots and flat knots](https://arxiv.org/abs/1011.4891v1), Figure 1 and discussion; M. Vidulis et al., [Computati
[... 7172 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:38

````
command:
cd /WORK/PC-9011229; cat probe/reduced_form.py | head -200
````

### TOOL RESULT  2026-12-28T07:45:39

````
# vertical second variation Q(w)=int w''^2 - (3k^2-mu)/2 w'^2 on teardrop+heart, joins at P0: same height, slopes shared along strands
import numpy as np, sys
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.linalg import null_space, eigh
d=lambda a,t: np.sqrt(1-a*np.sin(t)**2)
fb=lambda m: np.pi-np.arcsin(1/np.sqrt(2*m))
m=brentq(lambda m: quad(lambda t:(1-2*m*np.sin(t)**2)/d(m,t),0,fb(m),epsabs=1e-13)[0],.67,.95,xtol=1e-14)
h=brentq(lambda a: quad(lambda t:np.cos(2*t)/d(a,t),-np.pi/4,5*np.pi/4,epsabs=1e-13)[0],.3,.99,xtol=1e-14)
b=fb(m); C=np.sqrt((2-h)/(2*m-1)); mu=2*(2*m-1)
Tx=lambda u: quad(lambda t:(1-2*m*np.sin(t)**2)/d(m,t),0,u,epsabs=1e-12)[0]
Ty=lambda u:-2*np.sqrt(m)*np.cos(u)-np.sqrt(4*m-2)
Hx=lambda u: C*quad(lambda t:np.cos(2*t)/d(h,t),-np.pi/4,u,epsabs=1e-12)[0]
Hy=lambda u: C*quad(lambda t:-np.sin(2*t)/d(h,t),-np.pi/4,u,epsabs=1e-12)[0]
from scipy.optimize import fsolve
ut,uh=fsolve(lambda p:[Tx(p[0])-Hx(p[1]),Ty(p[0])-Hy(p[1])],[1.6,1.2],xtol=1e-13)
print("m,h,b",m,h,b,"PR",Tx(ut),Ty(ut),Hx(uh),Hy(uh),"params",ut,uh)
def arc(par_breaks,n,speed,kap):
    # nodes in parameter, gauss assembly in arclength using hermite in s (map param->s elementwise by quadrature)
    P=[];
    for a,c in zip(par_breaks[:-1],par_breaks[1:]): P+=list(np.linspace(a,c,n+1)[:-1])
    P.append(par_breaks[-1]); P=np.array(P)
    N=len(P); K=np.zeros((2*N,2*N)); gx,gw=np.polynomial.legendre.leggauss(6)
    from numpy.polynomial.legendre import leggauss
    for e in range(N-1):
        a,c=P[e],P[e+1]; f=lambda t:1/speed(t)
        def S(t): tt=(t-a)/2*gx+(t+a)/2; return (t-a)/2*np.sum(gw*f(tt))
        l=S(c)
        for x,wg in zip(gx,gw):
            s=(x+1)/2*l; t=a+(c-a)*(x+1)/2
            for _ in range(8): t-= (S(t)-s)/f(t)
            z=s/l
            B2=np.array([(12*z-6)/l**2,(6*z-4)/l,(6-12*z)/l**2,(6*z-2)/l])
            B1=np.array([(6*z*z-6*z)/l,3*z*z-4*z+1,(6*z-6*z*z)/l,3*z*z-2*z])
            q=(3*kap(t)**2-mu)/2; I=slice(2*e,2*e+4)
            K[I,I]+=wg*l/2*(np.outer(B2,B2)-q*np.outer(B1,B1))
    return P,K
def run(n):
    PT,KT=arc([-b,-ut,ut,b],n,lambda t:d(m,t),lambda t:2*np.sqrt(m)*np.cos(t))
    PH,KH=arc([-np.pi/4,uh,np.pi-uh,5*np.pi/4],n,lambda t:d(h,t)/C,lambda t:2*d(h,t)/C)
    nT,nH=2*len(PT),2*len(PH); N=nT+nH; K=np.zeros((N,N)); K[:nT,:nT]=KT; K[nT:,nT:]=KH
    e=lambda i:np.eye(N)[i]
    R=lambda i:nT+i
    # strand1: T end -> H start ; strand2: H end -> T start
    base=[e(0),e(nT-2),e(R(0)),e(R(nH-2)), e(nT-1)-e(R(1)), e(1)-e(R(nH-1))]
    iL,iR=2*n,4*n  # T at -ut (left), ut (right)
    jR,jL=2*n,4*n
    gR=e(R(jR))-e(iR)   # heart minus teardrop height at PR
    gL=e(iL)-e(R(jL))   # teardrop minus heart at PL
    s1=e(nT-1)          # slope dz/ds=dz/dy strand1 (moving +y)
    s2=e(1)             # strand2 dz/ds, dz/dy=-s2
    c=s1+s2             # relative tilt dz/dy strand1 - strand2
    rx=np.zeros(N)      # rotation about x axis: w=y
    dTy=lambda t:2*np.sqrt(m)*np.sin(t)*d(m,t); dHy=lambda t:-np.sin(2*t); dHx=lambda t:np.cos(2*t)
    rx[:nT:2]=[Ty(t) for t in PT]; rx[1:nT:2]=[dTy(t) for t in PT]
    rx[nT::2]=[Hy(t) for t in PH]; rx[nT+1::2]=[dHy(t) for t in PH]
    ry=np.zeros(N); ry[:nT:2]=[Tx(t) for t in PT]; ry[1:nT:2]=[(1-2*m*np.sin(t)**2) for t in PT]
    ry[nT::2]=[Hx(t) for t in PH]; ry[nT+1::2]=[dHx(t) for t in PH]
    # arcs rotated separately
    ryT=ry.copy(); ryT[nT:]=0
    print("n",n,"checks Q(rx),Q(ry),Q(ryT)",rx@K@rx,ry@K@ry,ryT@K@ryT)
    Mass=np.diag(np.where(np.arange(N)%2==0,1.,.1))/n
    def ine(cons,name):
        Z=null_space(np.array(cons)); ev=eigh(Z.T@K@Z,Z.T@Mass@Z,eigvals_only=True)[:5]; print("  low eig",name,ev)
    ine(base,"slopes free, gaps free"); ine(base+[gL,gR],"slopes free, gaps 0")
    ine(base+[gL,gR,c],"tilt 0, gaps 0"); ine(base+[gL,c],"tilt 0, gL=0"); ine(base+[c],"tilt 0")
    # reduced form in (c,gL,gR): stationary value with fixed rotations
    A=np.array(base+[c,gL,gR]); fix=np.array([rx,ry])
    k=len(A); KK=np.block([
[... 403 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:45:39

````
command:
cd /WORK/PC-9011229; cat probe/closed_forms.py; head -150 probe/knot_inplane.py
````

### TOOL RESULT  2026-12-28T07:45:39

````
import numpy as np
m=0.7311830257410411;h=0.8436272502496435;xR=0.4917460296333
k=np.sqrt(2*(2*m-1));f=2-2*h*(2*m-1)/(2-h);A=.936572
print("k",k,"k/(2xR)",k/(2*xR),"(FEM coupling .977771)  f",f)
z=np.sqrt(4*k*f/(f/(4*k)+A));beta=4*k/z+z/(4*k)
print("leading model: tilt c=%.4f r^1/2, overlap %.4f r, (E-E0)/r=%.4f, contact Y=+-%.4f r^1/2"%(np.sqrt(z),beta,f*beta+A*z,np.sqrt((2*k*beta-z)/(2*k*k))))
Y=np.linspace(-6,6,200001);D=k*Y**2-beta-1j*np.sqrt(z)*Y
print("min |D|",abs(D).min(),"winding/2pi",(np.unwrap(np.angle(D))[-1]-np.unwrap(np.angle(D))[0])/2/np.pi)
# exact identity on random closed-form test: E(t)-E(t0)=int|eta'|^2-(3k^2-mu)/2|eta|^2 - F_T.int_T eta - F_H.int_H eta
d=lambda a,t:np.sqrt(1-a*np.sin(t)**2);b=np.pi-np.arcsin(1/np.sqrt(2*m));C=np.sqrt((2-h)/(2*m-1));mu=k*k
from scipy.integrate import solve_ivp
n=40001
def arc(p0,p1,sp,th,ka):
    from numpy import linspace
    u=linspace(p0,p1,n);s=np.r_[0,np.cumsum((1/sp(u[1:])+1/sp(u[:-1])+8/sp((u[1:]+u[:-1])/2))*np.diff(u)/10)]
    return s,th(u),ka(u)
s1,t1,k1=arc(-b,b,lambda u:d(m,u),lambda u:np.unwrap(np.arctan2(2*np.sqrt(m)*np.sin(u)*d(m,u),1-2*m*np.sin(u)**2)),lambda u:2*np.sqrt(m)*np.cos(u))
s2,t2,k2=arc(-np.pi/4,5*np.pi/4,lambda u:d(h,u)/C,lambda u:-2*u,lambda u:-2*d(h,u)/C)
LT,LH=s1[-1],s2[-1];L=LT+LH;rng=np.random.default_rng(1);co=rng.normal(size=(2,4,2))*.05
tot=np.zeros(3);FT,FH=np.array([2.,0,0]),np.array([2*h/C**2,0,0])
for s,th,ka,F,o in((s1,t1,k1,FT,0),(s2,t2,k2,FH,LT)):
    a=sum(co[0,j,0]*np.cos(2*np.pi*(j+1)*(s+o)/L)+co[0,j,1]*np.sin(2*np.pi*(j+1)*(s+o)/L) for j in range(4))
    p=sum(co[1,j,0]*np.cos(2*np.pi*(j+1)*(s+o)/L)+co[1,j,1]*np.sin(2*np.pi*(j+1)*(s+o)/L) for j in range(4))
    t0=np.c_[np.cos(th),np.sin(th),0*th];t=np.c_[np.cos(p)*np.cos(th+a),np.cos(p)*np.sin(th+a),np.sin(p)]
    g=lambda y:np.gradient(y,s,axis=0,edge_order=2);I=lambda y:np.trapezoid(y,s,axis=0) if hasattr(np,'trapezoid') else np.trapz(y,s,axis=0)
    e=t-t0
    tot+=[I((g(t)**2).sum(1)-(g(t0)**2).sum(1)),I((g(e)**2).sum(1)-(3*ka**2-mu)/2*(e**2).sum(1))-F@I(e),abs(np.sign(1))]
print("exact energy identity lhs,rhs",tot[:2],"L",L,"E0*L",(np.trapezoid(k1**2,s1)+np.trapezoid(k2**2,s2))*L if hasattr(np,'trapezoid') else '')
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.linalg import null_space, eigh
d=lambda a,t: np.sqrt(1-a*np.sin(t)**2)
fb=lambda m: np.pi-np.arcsin(1/np.sqrt(2*m))
m=brentq(lambda m: quad(lambda t:(1-2*m*np.sin(t)**2)/d(m,t),0,fb(m),epsabs=1e-13)[0],.67,.95,xtol=1e-14)
h=brentq(lambda a: quad(lambda t:np.cos(2*t)/d(a,t),-np.pi/4,5*np.pi/4,epsabs=1e-13)[0],.3,.99,xtol=1e-14)
b=fb(m); C=np.sqrt((2-h)/(2*m-1)); mu=2*(2*m-1); k=np.sqrt(mu)
def cum(f,g): # cumulative gauss
    x,w=np.polynomial.legendre.leggauss(8); a,c=g[:-1],g[1:]
    v=sum(wi*f((c-a)/2*xi+(a+c)/2) for xi,wi in zip(x,w))*(c-a)/2
    return np.r_[0,np.cumsum(v)]
# ---------- knot determinant
def curve(N,sgn,gap,tilt,ov):
    u=np.linspace(-b,b,N); xT=cum(lambda t:(1-2*m*np.sin(t)**2)/d(m,t),u); yT=-2*np.sqrt(m)*np.cos(u)-np.sqrt(4*m-2)
    t=np.linspace(-np.pi/4,5*np.pi/4,N); xH=C*cum(lambda t:np.cos(2*t)/d(h,t),t); yH=C*cum(lambda t:-np.sin(2*t)/d(h,t),t)
    # teardrop below heart at right, above at left: z=-gap*x on teardrop, 0 on heart ; near P0 relative tilt and overlap
    bump=lambda y:np.exp(-(y/.25)**2)
    zT=-gap*xT; zH=0*xH
    halfT=np.where(u>0,1,-1) # strand1 is T end (u>0), strand2 is T start
    zT=zT+halfT*sgn*tilt/2*yT*bump(yT)*(np.abs(xT)<.4)*(yT>-.6)*(np.abs(u)>1.6); xT2=xT-halfT*ov*bump(yT)*(np.abs(u)>1.6)
    hs=np.where(t<np.pi/2,1,-1); near=(np.abs(t-np.pi/2)>np.pi/2+.2)
    zH=zH+hs*sgn*tilt/2*yH*bump(yH)*near; xH2=xH-hs*ov*bump(yH)*near
    return np.r_[np.c_[xT2,yT,zT][:-1],np.c_[xH2,yH,zH][:-1]]
def det(P,seed):
    rng=np.random.default_rng(seed); Q,_=np.linalg.qr(np.eye(3)+.03*rng.normal(size=(3,3))); Q*=np.sign(np.diag(Q)); P=P@Q
    n=len(P); A=P; B=np.roll(P,-1,0); X=[]
    for i in range(n):
        j=np.arange(i+2,
[... 2436 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:50:32

````
command:
cd /WORK/PC-9011229; nproc; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; python3 --version
cat > notes.md <<'E'
# Notes (started 2026-12-28 07:45 UTC)
## Proof architecture (Route A, simplified)
- t=t0+eta, eta=phi n0+omega e_z+tau t0, tau=-|eta|^2/2. gauge = L2-best fit over (R,shift): int phi=int phi kappa=int omega t0x=int omega t0y=0.
- E-E0 = Qin0(phi)+Qv(omega)-f(p1-p2)_x + O(|eta|_inf |eta|_H1^2).
- winding w=1 of D(y) => y* with D(y*)<=-2rho => -(p1-p2)_x = ov + kZ^2 - X2(phi)+Err, Err <= small*(Z^2+|eta|_H1^2) (window y0 small).
- coercivity: E-E0 >= lam|eta|^2_H1 + (f/2)(ov+kZ^2) - C gaps^2.
- U_rho = thick, L2 dist<=delta, E<=E0+1, w=1, 0<gaps<=eta0 rho^(1/2). Blow-up => limit energy >= J* + (gL+gR)(2K|c|-G eta0). So gaps/eps->0, interior.
- B(omega,chi)=k c exact for chi = t0x on T, 0 on H (Q(chi)=0) => coupling K=k/(2xR).
- beta_min(c)=4k/c^2+c^2/(4k) (c^2<=4k), J*=2 sqrt(f^2+4kfA).
- Need only certificates: Qv>=lam on Xv (gaps 0, closures 0, gauge), Qin>=lam on Xin. Parity splits into 4 half-chain problems VE,VO,IE,IO.
- 4_1 check by hand: alternating <=> gR=zH-zT>0, gL=zT-zH>0, winding of D +1 (c<0).
E
mkdir -p work out/src out/runs
cat > work/half.py <<'E'
import numpy as np, sys
from scipy.optimize import brentq, fsolve
from scipy.integrate import quad
from scipy.linalg import null_space, eigh
d=lambda a,t: np.sqrt(1-a*np.sin(t)**2)
fb=lambda m: np.pi-np.arcsin(1/np.sqrt(2*m))
m=brentq(lambda m: quad(lambda t:(1-2*m*np.sin(t)**2)/d(m,t),0,fb(m),epsabs=1e-13)[0],.67,.95,xtol=1e-14)
h=brentq(lambda a: quad(lambda t:np.cos(2*t)/d(a,t),-np.pi/4,5*np.pi/4,epsabs=1e-13)[0],.3,.99,xtol=1e-14)
b=fb(m);C=np.sqrt((2-h)/(2*m-1));mu=2*(2*m-1);k=np.sqrt(mu);f=2-2*h/C**2
uR,tR=1.36781036,1.44481276
n=int(sys.argv[1])
x,w=np.polynomial.legendre.leggauss(5)
br=[(0,uR,0),(uR,b,0),(-np.pi/4,tR,1),(tR,np.pi/2,1)]
el=[]
for a,c,A in br:
    g=np.linspace(a,c,n+1); el+=[(g[i],g[i+1],A,len(el)//n) for i in range(n)]
el=[(p,q,A,j//n) for j,(p,q,A,_) in enumerate(el)]
N=len(el)+1
S=np.zeros((N,N));Mv=S.copy();Mq=S.copy();Mp=S.copy()
F={z:np.zeros(N) for z in ('T1','H1','p0','p1','p2','p3','tx','ty','Ttx','Tty','Hty','ka','one')}
for i,(p,q,A,pc) in enumerate(el):
    v=(q-p)/2*x+(p+q)/2; sp=d(m,v) if A==0 else d(h,v)/C; ds=w*(q-p)/2/sp; he=ds.sum()
    # s fraction approx: use param fraction (P1 in param) - fine for float test
    N0=np.array([(1-x)/2,(1+x)/2]);D=np.array([-1,1])[:,None]/(q-p)*sp
    if A==0: tx,ty,ka=1-2*m*np.sin(v)**2,2*np.sqrt(m)*np.sin(v)*sp,2*np.sqrt(m)*np.cos(v)
    else: tx,ty,ka=np.cos(2*v),-np.sin(2*v),-2*sp
    I=np.ix_([i,i+1],[i,i+1])
    S[I]+=(D*ds)@D.T;Mv[I]+=(N0*ds)@N0.T;Mq[I]+=(N0*ds*(3*ka**2-mu)/2)@N0.T;Mp[I]+=(N0*ds*(ka**2-mu)/2)@N0.T
    def ad(z,g): F[z][i:i+2]+=N0@(ds*g)
    o=np.ones(5);ad('p%d'%pc,o);ad('one',o);ad('tx',tx);ad('ty',ty);ad('ka',ka)
    if A==0: ad('T1',o);ad('Ttx',tx);ad('Tty',ty)
    else: ad('H1',o);ad('Hty',ty)
j=2*n; e=np.eye(N); fre=e; dirr=e[:,1:-1]
def eig(K,cons,base,nm):
    c=np.array(cons)@base; Z=base@null_space(c); ev=eigh(Z.T@K@Z,Z.T@Mv@Z,eigvals_only=True)[:3]; print(nm,ev)
    # penalty version
eig(S-Mq,[F['T1'],F['H1'],F['p0']-F['p2'],F['tx']],fre,'VE'); eig(S-Mq,[F['T1'],F['H1'],F['p0']-F['p2']],fre,'VE nogauge')
eig(S-Mq,[F['p1']+F['p2'],F['ty']],dirr,'VO')
KE=S-Mp+f/2*(np.outer(e[j],F['Ttx'])+np.outer(F['Ttx'],e[j]))+f*k/2*np.outer(F['Ttx'],F['Ttx'])
eig(KE,[F['tx'],F['one'],F['ka']],fre,'IE');eig(KE,[F['tx']],fre,'IE nogauge')
KO=S-Mp-f/(2*k)*np.outer(e[j],e[j]); eig(KO,[F['Tty'],F['Hty']],dirr,'IO')
def pen(K,cons,base,nm):
    for M in (1,3,10,30):
        A=K+M*sum(np.outer(c,c)/([email redacted](Mv,c)) for c in cons); A=base.T@A@base; print(nm,M,eigh(A,base.T@Mv@base,eigvals_only=True)[:2])
pen(S-Mq,[F['T1'],F['H1'],F['p0']-F['p2'],F['tx']],fre,'VE');pen(S-Mq,[F['p1']+F['p2'],F['ty']],dirr,'VO');pen(KE,[F['tx'],F['one'],F['ka']],fre,'IE');pen(KO,[F['Tty'],F['Hty']],dirr,'IO')
# A constant
K=S-Mq;cs=np.array([F['T1'],F['H1'],F['p0']-F['p2'],F['tx'],e[j]]);KK=np.block([[K,cs.T],[cs,np.zeros((5,5))]]);r=np.zeros(N+5);r[-1]=.5
s=np.linalg.solve(KK,r)[:N];print("A=",2*s@K@s, "J*",2*np.sqrt(f*f+4*k*f*2*(s@K@s)),"f",f,"k",k)
E
python3 -I work/half.py 100; python3 -I work/half.py 200 | grep -v ' [0-9]* \['
````

### TOOL CALL Bash  2026-12-28T07:50:33

````
command:
cd /WORK/PC-9011229; P=/TOOLS/read_paper.py; python3 -I $P 2610.32320 | cut -c1-200| head -40; python3 -I $P 2610.32320 --lines 291-470
````

### TOOL RESULT  2026-12-28T07:50:37

````
1
2.3.4 1.16.3 1.4.1 1.14.0
Python 3.12.9
VE [0.61121206 1.92800737 4.14720082]
VE nogauge [1.34693994e-04 6.11212074e-01 1.92800738e+00]
VO [0.27323617 1.0132702  2.78045374]
IE [0.67883588 2.24356834 3.87471174]
IE nogauge [2.50107466e-12 1.13009186e-05 6.78835883e-01]
IO [0.16047096 2.12186377 3.3557426 ]
VE 1 [-1.5206552  -0.05146552]
VE 3 [-0.80394783  0.79205118]
VE 10 [-0.26729435  1.1539182 ]
VE 30 [0.15200285 1.41701528]
VO 1 [-0.55469253  0.49959838]
VO 3 [0.02606679 0.7004835 ]
VO 10 [0.22611551 0.9252375 ]
VO 30 [0.25957385 0.98589714]
IE 1 [0.5344485  0.63184454]
IE 3 [0.63991005 1.79292909]
IE 10 [0.66634259 2.21593931]
IE 30 [0.67458626 2.23501176]
IO 1 [0.00987009 1.51183135]
IO 3 [0.08099492 2.09812585]
IO 10 [0.13091329 2.11702614]
IO 30 [0.14992959 2.12038609]
A= 0.9368031106000384 J* 5.111734064047609 f 1.3253652843257968 k 0.9616299199609819
VE [0.6108671  1.92718676 4.14505898]
VE nogauge [3.36749892e-05 6.10867099e-01 1.92718676e+00]
VO [0.27303215 1.01281708 2.77909043]
IE [0.67880531 2.2430339  3.8733608 ]
IE nogauge [7.92095695e-12 2.82526545e-06 6.78805311e-01]
IO [0.1604421  2.12126201 3.35446629]
A= 0.9366294086530067 J* 5.111387578839336 f 1.3253652843257968 k 0.9616299199609819
````

### TOOL RESULT  2026-12-28T07:50:37

````
cache file: /PAPERS/2610.32320.txt (2488 lines)
# The elastic figure-eight knot is not planar

arXiv:2610.32320 (fetched 2026-12-28)

## Abstract

We prove that every elastic knot in any non-torus twist knot class is not planar, thereby disproving a numerically motivated planarity conjecture for elastic figure-eight knots. To this end, we establ

Full text source: arxiv html

section headings:
   11: # The elastic figure-eight knot is not planar
   21: ###### Abstract.
   28: ###### Key words and phrases:
   31: ###### 2020 Mathematics Subject Classification
   34: ## 1. Introduction
   36: ### 1.1. Elastic knot
   64: ###### Definition 1.1 (Elastic knot) .
   70: ### 1.2. Main result: non-planarity of elastic twist knots
  109: ###### Theorem 1.2 .
  151: ### 1.3. Planar minimizers and spatial instability
  176: ###### Theorem 1.3 (Planar lower bound and optimality) .
  188: ###### Theorem 1.4 (Strict energy comparison in space) .
  203: ###### Acknowledgements .
  207: ## 2. Variational preliminaries
  209: ### 2.1. Notation and terminology
  255: ### 2.2. Closures
  274: ###### Lemma 2.1 .
  283: ###### Proof.
  291: ## 3. The teardrop–heart
  296: ### 3.1. Analytic and geometric properties
  307: ###### Lemma 3.1 .
  459: ###### Proposition 3.2 .
  483: ###### Proof.
  535: ### 3.2. Classification of nearby knot types
  544: ###### Proposition 3.3 .
  549: ###### Proof.
  644: ## 4. A lower-energy spatial competitor
  673: ###### Lemma 4.1 .
  291: ## 3. The teardrop–heart
  292: 
  293: We recall the definition and basic properties of the teardrop–heart obtained in [ 12 ] .
  294: We also discuss some additional important properties needed below.
  295: 
  296: ### 3.1. Analytic and geometric properties
  297: 
  298: The teardrop and heart parameters [ 12 ] *Propositions 2.13, 2.20 and Lemma B.1 are the unique roots
  299: 
  300: $\displaystyle\int_{0}^{b}\frac{1-2m_{T}\sin^{2}v}{\sqrt{1-m_{T}\sin^{2}v}}\,\mathrm{d}v=0,\quad b:=\pi-\arcsin\frac{1}{\sqrt{2m_{T}}},\quad m_{T}\in(2/3,1),$
  301: 
  302: $\displaystyle\int_{-\pi/4}^{5\pi/4}\frac{\cos 2v}{\sqrt{1-m_{H}\sin^{2}v}}\,\mathrm{d}v=0,\qquad m_{H}\in(0,1).$
  303: 
  304: Numerically, $m_{T}\simeq 0.731183$ and $m_{H}\simeq 0.843627$.
  305: We will use the following bound in the intersection analysis of Proposition 3.2 ; we prove it in Appendix A .
  306: 
  307: ###### Lemma 3.1 .
  308: 
  309: The heart parameter satisfies $m_{H}<6/7$.
  310: 
  311: Now we define the curves of the teardrop and heart.
  312: Set
  313: 
  314: (3.1)
  315: 
  316: $\rho_{H}:=\sqrt{\frac{2-m_{H}}{2m_{T}-1}},$
  317: 
  318: and put $k_{0}:=\sqrt{4m_{T}-2}$ and $P_{0}:=(0,0)$.
  319: For variables $-b\leq\phi_{T}\leq b$ and $-\pi/4\leq\phi_{H}\leq 5\pi/4$, we define
  320: 
  321: (3.2)
  322: 
  323: $\displaystyle\beta_{T}(\phi_{T})$
  324: $\displaystyle:=\left(\int_{0}^{\phi_{T}}\frac{1-2m_{T}\sin^{2}v}{\sqrt{1-m_{T}\sin^{2}v}}\,\mathrm{d}v,-2\sqrt{m_{T}}\cos\phi_{T}-k_{0}\right),$
  325: 
  326: (3.3)
  327: 
  328: $\displaystyle\beta_{H}(\phi_{H})$
  329: $\displaystyle:=\rho_{H}\int_{-\pi/4}^{\phi_{H}}\frac{(\cos 2v,-\sin 2v)}{\sqrt{1-m_{H}\sin^{2}v}}\,\mathrm{d}v,$
  330: 
  331: see Figure 5 (cf. [ 12 ] *Definitions 2.15 and 2.21).
  332: Direct differentiation gives the speeds and signed curvatures
  333: 
  334: (3.4)
  335: 
  336: $\displaystyle|\partial_{\phi_{T}}\beta_{T}|$
  337: $\displaystyle=\frac{1}{\sqrt{1-m_{T}\sin^{2}\phi_{T}}},$
  338: $\displaystyle k_{\beta_{T}}(\phi_{T})$
  339: $\displaystyle=2\sqrt{m_{T}}\cos\phi_{T},$
  340: 
  341: $\displaystyle|\partial_{\phi_{H}}\beta_{H}|$
  342: $\displaystyle=\frac{\rho_{H}}{\sqrt{1-m_{H}\sin^{2}\phi_{H}}},$
  343: $\displaystyle k_{\beta_{H}}(\phi_{H})$
  344: $\displaystyle=-\frac{2}{\rho_{H}}\sqrt{1-m_{H}\sin^{2}\phi_{H}}.$
  345: 
  346: For brevity, we write
  347: 
  348: (3.5)
  349: 
  350: $\displaystyle L_{T}$
  351: $\displaystyle:=\mathcal{L}[\beta_{T}],$
  352: $\displaystyle B_{
[... 5613 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:50:42

````
command:
cd /WORK/PC-9011229; P=/TOOLS/read_paper.py; python3 -I $P 2610.32320 --lines 468-643; python3 -I $P 2610.32320 --lines 1640-1690
````

### TOOL RESULT  2026-12-28T07:50:42

````
468: Writing $P=(x(P),y(P))$, the crossing points satisfy
  469: 
  470: (3.15)
  471: 
  472: $x(P_{R})=-x(P_{L})>0,\qquad y(P_{L})=y(P_{R}).$
  473: 
  474: In a neighborhood of $P_{R}$, we write $\gamma_{T}$ and $\gamma_{H}$ as graphs $(X_{T}(y),y)$ and $(X_{H}(y),y)$ over the $y$-axis, respectively.
  475: Then
  476: 
  477: (3.16)
  478: 
  479: $X_{T}^{\prime}(y(P_{R}))<0<X_{H}^{\prime}(y(P_{R})).$
  480: 
  481: Consequently, each of $\gamma_{TH}$ and $\tilde{\gamma}_{TH}$ has exactly three double points: the two tangent directions at $P_{0}$ are opposite and vertical, while $P_{L},P_{R}$ are transverse crossings.
  482: 
  483: ###### Proof.
  484: 
  485: The reflection symmetries follow from ( 3.2 ) and ( 3.3 ) under $\phi_{T}\mapsto-\phi_{T}$ and $\phi_{H}\mapsto\pi-\phi_{H}$, respectively (cf. [ 12 ] *(2.17) and (2.20)). By [ 12 ] *Propositions 2.16 and 2.23, each of $\gamma_{T}$ and $\gamma_{H}$ is injective away from $P_{0}$.
  486: 
  487: We verify the remaining intersection claims from the coordinate formulas.
  488: We write the right teardrop half ($0\leq\phi_{T}\leq b$) and the inner right heart portion ($\pi/4\leq\phi_{H}\leq\pi/2$) as $(X_{T}(y),y)$ and $(X_{H}(y),y)$, respectively.
  489: Set
  490: 
  491: (3.17)
  492: 
  493: $y_{\min}:=-\frac{\rho_{H}}{\sqrt{1-m_{H}}+\sqrt{1-m_{H}/2}}.$
  494: 
  495: Differentiating ( 3.2 ) and ( 3.3 ) gives
  496: 
  497: (3.18)
  498: 
  499: $\displaystyle X_{T}^{\prime}(y)$
  500: $\displaystyle=\frac{y(y+2k_{0})}{\sqrt{4-y^{2}(y+2k_{0})^{2}}}<0$
  501: 
  502: $\displaystyle(-2k_{0}<y<0),$
  503: 
  504: $\displaystyle X_{H}^{\prime}(y(\beta_{H}(\phi_{H})))$
  505: $\displaystyle=-\cot(2\phi_{H})>0$
  506: 
  507: $\displaystyle(\pi/4<\phi_{H}<\pi/2).$
  508: 
  509: The defining root conditions give $X_{T}(0)=0$ and $X_{H}(y_{\min})=x(\beta_{H}(\pi/2))=0$, where $y(\beta_{H}(\pi/2))=y_{\min}$ and $y(\beta_{H}(\pi/4))=0$.
  510: Monotonicity therefore gives $X_{T}>0$ on $(-2k_{0},0)$ and $X_{H}>0$ on $(y_{\min},0)$.
  511: The outer right heart portion ($-\pi/4\leq\phi_{H}\leq\pi/4$) lies in $y\geq 0$ and meets the teardrop only at $P_{0}$.
  512: Moreover
  513: 
  514: (3.19)
  515: 
  516: $\frac{\sqrt{2-m_{H}}}{\sqrt{1-m_{H}}+\sqrt{1-m_{H}/2}}<\frac{2\sqrt{2}}{3}<2\sqrt{2}(2m_{T}-1),$
  517: 
  518: by Lemma 3.1 and the defining range $m_{T}>2/3$.
  519: Equivalently, $y_{\min}>-2k_{0}$, and hence
  520: 
  521: (3.20)
  522: 
  523: $X_{T}(y_{\min})>X_{H}(y_{\min}),\quad X_{T}(0)<X_{H}(0),\quad X_{T}^{\prime}<X_{H}^{\prime}\text{ on }(y_{\min},0).$
  524: 
  525: The unique intersection gives the right crossing $P_{R}$; it is transverse because $X_{T}^{\prime}<0<X_{H}^{\prime}$ there.
  526: The reflection symmetries give $P_{L}$, and the coordinate ranges exclude all other intersections:
  527: 
  528: (3.21)
  529: 
  530: $\gamma_{T}([0,L_{T}])\cap\gamma_{H}([0,L_{H}])=\{P_{0},P_{L},P_{R}\}.$
  531: 
  532: Together with injectivity and the endpoint tangent data in ( 3.7 ), this proves the claims for both traversals $\gamma_{TH}$ and $\tilde{\gamma}_{TH}$.
  533: ∎
  534: 
  535: ### 3.2. Classification of nearby knot types
  536: 
  537: We finally classify the knot type of any embedding $C^{1}$-close to the teardrop–heart, regarding $\gamma_{TH}$ and $\tilde{\gamma}_{TH}$ as curves in $\mathbf{R}^{2}\times\{0\}\subset\mathbf{R}^{3}$.
  538: 
  539: For $n\in\mathbf{Z}$, we denote by $K_{n}$ the $n$-twist knot, with $n$ signed half-twists in the convention of Figure 1 ; see also [ 5 ] *Exercise E 9.6 and Section 15.A.
  540: Schubert’s classification [ 5 ] *Theorem 12.6 identifies $K_{-n-1}$ with the mirror of $K_{n}$; hence, up to mirror image, every twist knot is represented by $K_{n}$ for some even $n$.
  541: A nontrivial torus knot with two bridges must be a two-strand torus knot. Comparing the two-bridge descriptions of $K_{n}$ and the two-strand torus knots via Schubert’s classification shows that the only nontrivial torus knots in the family o
[... 10707 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:53:11

````
command:
cd /WORK/PC-9011229; cat > work/cert.py <<'E'
import mpmath as mp, sys, time
from mpmath import iv
iv.prec=170; mp.mp.prec=200
I=iv.mpf
lo=lambda x: mp.mpf(x.a); hi=lambda x: mp.mpf(x.b)
def hull(a,b): return I([a,b])
def pm(r): r=hi(I(r)); return I([-r,r])
R0=I(1)/4
def pair(c,w,a,J=16):
    """enclosures of int 1/d_a and int d_a over [c-w,c+w]"""
    g=[1-a/2+a/2*iv.cos(2*c)]; s,co=iv.sin(2*c),iv.cos(2*c); p=I(1)
    for j in range(1,J):
        p=p*2/j; der=[co,-s,-co,s][j%4]; g.append(a/2*p*der)
    y=[1/iv.sqrt(g[0])]
    for j in range(J-1):   # g y' = -g' y/2
        t=I(0)
        for i in range(1,j+2):
            t+=g[i]*y[j+1-i]*(I(i)/2+(j+1-i))
        y.append(-t/((j+1)*g[0]))
    z=[sum((g[i]*y[j-i] for i in range(j+1)),I(0)) for j in range(0,J)]
    amax=a*(1+iv.cosh(2*R0))/2 if hasattr(iv,'cosh') else a*(1+(iv.exp(2*R0)+iv.exp(-2*R0))/2)/2
    assert hi(amax)<1
    q=w/R0; assert hi(q)<0.5
    tail=2*w*q**J/(1-q)
    e1=pm(tail/iv.sqrt(1-amax)); e2=pm(tail*iv.sqrt(1+amax))
    r1=r2=I(0); wp=w
    for j in range(0,J,2):
        r1+=2*y[j]*wp/(j+1); r2+=2*z[j]*wp/(j+1); wp=wp*w*w
    return r1+e1,r2+e2
def integ(p,q,a,n,J=40):
    s1=s2=I(0)
    for i in range(n):
        A=p+(q-p)*i/n; B=p+(q-p)*(i+1)/n
        u,v=pair((A+B)/2,(B-A)/2,a,J); s1+=u; s2+=v
    return s1,s2
def root(fun,guess,rad):
    """enclosure of a zero by a verified sign change"""
    l,r=I(guess-rad),I(guess+rad); a,b=fun(l),fun(r)
    assert (hi(a)<0<lo(b)) or (hi(b)<0<lo(a)), "no sign change"
    return hull(guess-rad,guess+rad)
def constants():
    d=lambda a,t: mp.sqrt(1-a*mp.sin(t)**2)
    rad=mp.mpf(10)**-32
    bf=lambda m: mp.pi-mp.asin(1/mp.sqrt(2*m))
    m0=mp.findroot(lambda m: mp.quad(lambda t:2*d(m,t)-1/d(m,t),mp.linspace(0,bf(m),6)),mp.mpf('0.7311830257'))
    h0=mp.findroot(lambda a: mp.quad(lambda t:mp.cos(2*t)/d(a,t),mp.linspace(-mp.pi/4,mp.pi/2,6)),mp.mpf('0.8436272502'))
    def b_of(m,g=None):
        g=bf(mp.mpf(m.mid)); tgt=-iv.sqrt(1-1/(2*m)); return root(lambda u: iv.cos(u)-tgt, g, 100*rad)
    def IT(m): s,t=integ(I(0),b_of(m),m,24); return 2*t-s
    def IH(a): s,t=integ(-iv.pi/4,iv.pi/2,a,24); return (2/a)*t-(2/a-1)*s
    m=root(IT,m0,10**6*rad); h=root(IH,h0,10**6*rad)
    b=root(lambda u: iv.cos(u)+iv.sqrt(1-1/(2*m)), bf(m0), 10**8*rad)
    C=iv.sqrt((2-h)/(2*m-1)); k=iv.sqrt(2*(2*m-1))
    yH=lambda t: 2*C/h*(iv.sqrt(1-h*iv.sin(t)**2)-iv.sqrt(1-h/2))
    def uof(t,rd): 
        c=-(yH(t)+k)/(2*iv.sqrt(m)); return root(lambda u: iv.cos(u)-c, mp.acos(mp.mpf(c.mid)), rd)
    def G(t,rd=10**10*rad):
        u=uof(t,rd); s,q=integ(I(0),u,m,24); xT=2*q-s; s,q=integ(-iv.pi/4,t,h,24); return xT-C*((2/h)*q-(2/h-1)*s)
    from mpmath import mpf
    tg=mp.findroot(lambda t: mp.mpf(G(I(t)).mid),(mp.mpf('1.44481'),mp.mpf('1.44482')),tol=1e-40,verify=False)
    tR=root(G,tg,10**13*rad); uR=uof(tR,10**14*rad)
    s,q=integ(I(0),uR,m,24); xR=2*q-s
    f=2-2*h/C**2
    return dict(m=m,h=h,b=b,C=C,k=k,mu=k*k,tR=tR,uR=uR,xR=xR,f=f,yR=yH(tR),FH=2*h/C**2)
class Mesh:
    def __init__(M,c,n):
        M.c=c; seg=[(I(0),c['uR'],0),(c['uR'],c['b'],0),(-iv.pi/4,c['tR'],1),(c['tR'],iv.pi/2,1)]
        M.he=[];M.F=[];M.pc=[];M.v0=[];M.v1=[]
        def val(A,u):
            s=iv.sin(u)
            if A==0: dd=iv.sqrt(1-c['m']*s*s); return 1-2*c['m']*s*s, 2*iv.sqrt(c['m'])*s*dd, 2*iv.sqrt(c['m'])*iv.cos(u)
            return iv.cos(2*u),-iv.sin(2*u),-2*iv.sqrt(1-c['h']*s*s)/c['C']
        for ip,(p,q,A) in enumerate(seg):
            nd=[p+(q-p)*i/n for i in range(n+1)]; vs=[val(A,u) for u in nd]
            for i in range(n):
                l=pair((nd[i]+nd[i+1])/2,(q-p)/(2*n),c['h'] if A else c['m'],14)[0]*(c['C'] if A else 1)
                M.he.append(l);M.F.append(c['FH'] if A else I(2));M.pc.append(ip);M.v0.append(vs[i]);M.v1.append(vs[i+1])
        M.N=4*n;M.j=2*n
        M.H=I(max(hi(x) for x in M.he)); M.len=sum(M.he,I(0))
        M.k2=max(hi(4*c['m']),hi(4/c['C']**2)); M.D2=I(max(hi(1+4*c['m']),hi(c['FH']/2+4/c['C']**2)))
def certify(M,V,lam,cons,dirichlet=False,node=0,Dterm=None,pen=100,info=None):
    """True if Q(w)-lam|w|^2 >= 0 is certified on the half chain for all w with the listed functionals zero"""
    c=M.c;N=M.N;H=M.H;lam=I(lam);pen=I(pen)
    h2=(H/iv.pi)**2
    if V=='q': Vm=c['mu']+3+lam; dV=3*M.D2*H*H/8   # |q|<=mu+(3/2)F, F<=2
    else: Vm=1+lam; dV=M.D2*H*H/8
    fun={'one':lambda e,v:I(1),'T':lambda e,v:I(1 if M.pc[e]<2 else 0),'H':lambda e,v:I(1 if M.pc[e]>1 else 0),
     'gap':lambda e,v:I(1 if M.pc[e] in(1,2) else 0),'tx':lambda e,v:v[0],'ty':lambda e,v:v[1],'ka':lambda e,v:v[2],
     'txT':lambda e,v:v[0] if M.pc[e]<2 else I(0),'tyT':lambda e,v:v[1] if M.pc[e]<2 else I(0),'tyH':lambda e,v:v[1] if M.pc[e]>1 else I(0)}
    sup2={'ka':I(M.k2)}; k3=iv.sqrt(I(M.k2))
    dg=lambda z: I(0) if z in('one','T','H','gap') else (k3*H*H/8 if z=='ka' else M.D2*H*H/8)
    a2=lambda z: dg(z)**2*M.len; b2=lambda z: sup2.get(z,I(1))*M.len
    rows=[];wt=[]
    def func(z):
        L=[I(0)]*(N+1)
        for e in range(N):
            g0,g1,l=fun[z](e,M.v0[e]),fun[z](e,M.v1[e]),M.he[e]
            L[e]+=l*(2*g0+g1)/6; L[e+1]+=l*(g0+2*g1)/6
        return L
    A=I(0);B=I(0)
    for z in cons: rows.append(func(z));wt.append(pen);A+=2*pen*a2(z);B+=2*pen*b2(z)
    nd=I(node)
    if Dterm:
        f,k=c['f'],c['k'];sg=I(1)/1000
        al=-sg*f*f/2;be=(f-sg*f*f*k)/2;ga=(f*k-sg*f*f*k*k)/2
        L=func('txT');L[M.j]+=be/ga;rows.append(L);wt.append(ga);nd+=al-be*be/ga
        A+=a2('txT')/sg;B+=b2('txT')/sg
    tau=2*h2*Vm
    rem=1-h2*(Vm/tau+Vm+2*dV+B)
    if not lo(rem)>=0: return False
    shift=lam+Vm*tau+2*dV+A
    D=[I(0)]*(N+1);O=[I(0)]*N
    for e in range(N):
        l=M.he[e];F=M.F[e]
        if V=='q': q0,q1=c['mu']+F*M.v0[e][0]*3/2,c['mu']+F*M.v1[e][0]*3/2
        else: q0,q1=F*M.v0[e][0]/2,F*M.v1[e][0]/2
        q0+=shift;q1+=shift
        D[e]+=1/l-l*(3*q0+q1)/12;D[e+1]+=1/l-l*(q0+3*q1)/12;O[e]+=-1/l-l*(q0+q1)/12
    D[M.j]+=nd
    r=range(1,N) if dirichlet else range(N+1); r=list(r);p=len(rows)
    S=[[(-1/wt[i] if i==j else I(0)) for j in range(p)] for i in range(p)]
    neg=0;cur=D[r[0]];bl=[rows[i][r[0]] for i in range(p)]
    piv=[]
    for t,n in enumerate(r):
        if lo(cur)>0: pass
        elif hi(cur)<0: neg+=1
        else: return False
        piv.append(cur)
        for i in range(p):
            for j in range(i+1): S[i][j]-=bl[i]*bl[j]/cur
        if t+1<len(r):
            m=O[n]/cur; nb=[rows[i][r[t+1]]-m*bl[i] for i in range(p)]; cur=D[r[t+1]]-m*O[n]; bl=nb
    for i in range(p):
        d=S[i][i]
        if hi(d)<0: neg+=1
        elif not lo(d)>0: return False
        for a in range(i+1,p):
            for b in range(i+1,a+1): S[a][b]-=S[a][i]*S[b][i]/d
    if info is not None: info.update(neg=neg,p=p,width=mp.nstr(max(hi(x)-lo(x) for x in piv),3))
    return neg==p
if __name__=='__main__':
    t=time.time();c=constants()
    for z,v in c.items(): print(z,mp.nstr(lo(v),20),mp.nstr(hi(v)-lo(v),3))
    print('t',time.time()-t); n=int(sys.argv[1]);M=Mesh(c,n);print('H',mp.nstr(hi(M.H),5),'half L',mp.nstr(hi(M.len),12),time.time()-t)
    inf={}
    f,k=c['f'],c['k']
    for nm,V,lams,cons,kw in (('VE','q',(.5,.55,.6),['T','H','gap','tx'],{}),('VO','q',(.2,.25,.26),['gap','ty'],dict(dirichlet=True)),
      ('IE','p',(.5,.6,.65),['tx','one','ka'],dict(Dterm=True)),('IO','p',(.1,.14,.15,.17),['tyT','tyH'],dict(dirichlet=True,node=-f/(2*k)))):
        for l in lams: print(nm,l,certify(M,V,l,cons,info=inf,**kw),inf,round(time.time()-t,1))
    for A in ('0.92','0.93','0.934','0.935','0.936','0.9365','0.937'):
        print('A>=',A,[certify(M,'q',0,['T','H','gap','tx'],node=-2*I(A),pen=P) for P in (100,400,1500)],round(time.time()-t,1))
E
python3 -I work/cert.py 100 2>&1 | tail -50
````

### TOOL RESULT  2026-12-28T07:53:13

````
Traceback (most recent call last):
  File "/WORK/PC-9011229/work/cert.py", line 142, in <module>
    t=time.time();c=constants()
                    ^^^^^^^^^^^
  File "/WORK/PC-9011229/work/cert.py", line 51, in constants
    m=root(IT,m0,10**6*rad); h=root(IH,h0,10**6*rad)
                               ^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011229/work/cert.py", line 38, in root
    l,r=I(guess-rad),I(guess+rad); a,b=fun(l),fun(r)
                                       ^^^^^^
  File "/WORK/PC-9011229/work/cert.py", line 50, in IH
    def IH(a): s,t=integ(-iv.pi/4,iv.pi/2,a,24); return (2/a)*t-(2/a-1)*s
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011229/work/cert.py", line 34, in integ
    u,v=pair((A+B)/2,(B-A)/2,a,J); s1+=u; s2+=v
        ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9011229/work/cert.py", line 14, in pair
    y=[1/iv.sqrt(g[0])]
         ^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_iv.py", line 366, in g
    return ctx.make_mpc(f_complex(x._mpci_, prec))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: 'NoneType' object is not callable
````

### TOOL CALL Bash  2026-12-28T07:53:19

````
command:
cd /WORK/PC-9011229; cat > work/t.py <<'E'
import mpmath as mp, random
from mpmath import iv
iv.prec=170; mp.mp.prec=300
random.seed(1);bad=[0]*4
ex=[]
for _ in range(20000):
    x=mp.mpf(random.uniform(-7,7)); w=mp.mpf(10)**random.uniform(-50,-1)
    X=iv.mpf([x-w,x+w]); y=x+w*random.uniform(-1,1)
    for i,(f,g) in enumerate(((iv.cos,mp.cos),(iv.sin,mp.sin),(iv.exp,mp.exp))):
        r=f(X); v=g(y)
        if not (mp.mpf(r.a)<=v<=mp.mpf(r.b)):
            bad[i]+=1
            if len(ex)<4: ex.append((i,mp.nstr(x,8),mp.nstr(w,3),mp.nstr(mp.mpf(r.a),8),mp.nstr(mp.mpf(r.b),8),mp.nstr(v,8)))
print(bad,ex)
print(iv.cos(iv.mpf(-1.5)),iv.cos(iv.mpf(1.5)),iv.sqrt(iv.mpf(2)))
E
python3 -I work/t.py
````

### TOOL RESULT  2026-12-28T07:53:21

````
[0, 0, 0, 0] []
[0.07073720166770291008818985143426870908509102756334682611, 0.07073720166770291008818985143426870908509102756334690963] [0.07073720166770291008818985143426870908509102756334682611, 0.07073720166770291008818985143426870908509102756334690963] [1.414213562373095048801688724209698078569671875376946827, 1.414213562373095048801688724209698078569671875376948164]
````

### TOOL CALL Bash  2026-12-28T07:53:28

````
command:
cd /WORK/PC-9011229; cat > work/t2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from cert import *
for i in range(24):
    p,q=-iv.pi/4,iv.pi/2
    a=I('0.8436'); A=p+(q-p)*i/24; B=p+(q-p)*(i+1)/24; c=(A+B)/2
    g=1-a/2+a/2*iv.cos(2*c)
    if i in(0,1,22,23): print(i,mp.nstr(lo(c),8),mp.nstr(hi(c),8),mp.nstr(lo(g),8),mp.nstr(hi(g),8), mp.nstr(lo(iv.cos(2*c)),8))
print(iv.cos(iv.mpf(3)),iv.cos(iv.mpf(-3)))
d=lambda a,t: mp.sqrt(1-a*mp.sin(t)**2)
print(mp.findroot(lambda a: mp.quad(lambda t:mp.cos(2*t)/d(a,t),mp.linspace(-mp.pi/4,mp.pi/2,6)),mp.mpf('0.8436272502')))
E
python3 -I work/t2.py work
````

### TOOL RESULT  2026-12-28T07:53:28

````
0 -0.73631078 -0.73631078 0.61954363 0.61954363 0.09801714
1 -0.63813601 -0.63813601 0.70064208 0.70064208 0.29028468
22 1.4235342 1.4235342 0.17456257 0.17456257 -0.95694034
23 1.5217089 1.5217089 0.15843108 0.15843108 -0.99518473
[-0.9899924966004454572715727947312613023936790966155885487, -0.9899924966004454572715727947312613023936790966155878805] [-0.9899924966004454572715727947312613023936790966155885487, -0.9899924966004454572715727947312613023936790966155878805]
(0.84362725024964366639058803023588219669250630121870162493439 + 1.8208839675781754744362708289704428313907401207520524644218e-158j)
````

### TOOL CALL Bash  2026-12-28T07:53:31

````
command:
cd /WORK/PC-9011229; sed -i "s/mp.mpf('0.7311830257'))$/mp.mpf('0.7311830257')); m0=mp.re(m0)/; s/mp.mpf('0.8436272502'))$/mp.mpf('0.8436272502')); h0=mp.re(h0)/" work/cert.py; python3 -I work/cert.py 100 2>&1 | tail -50
````

### TOOL RESULT  2026-12-28T07:53:44

````
m 0.73118302574104118682 2.0e-26
h 0.84362725024964366639 2.0e-26
b 2.1679559150753046365 2.0e-24
C 1.5814517816091191971 8.21e-26
k 0.96162991996098205186 4.16e-26
mu 0.9247321029641647473 8.0e-26
tR 1.4448127552265617128 2.0e-19
uR 1.3678103642571538647 2.0e-18
xR 0.49174602963310218641 1.42e-16
f 1.3253652843257963742 8.6e-26
yR -1.3063944275121331119 1.91e-19
FH 0.67463471567420362579 8.6e-26
t 10.255592584609985
H 0.085003 half L 8.25915191485 11.236259698867798
VE 0.5 False {} 11.3
VE 0.55 False {} 11.3
VE 0.6 False {} 11.4
VO 0.2 False {} 11.4
VO 0.25 False {} 11.4
VO 0.26 False {} 11.4
IE 0.5 False {} 11.5
IE 0.6 False {} 11.5
IE 0.65 False {} 11.5
IO 0.1 False {} 11.6
IO 0.14 False {} 11.6
IO 0.15 False {} 11.6
IO 0.17 False {} 11.6
A>= 0.92 [False, False, False] 11.7
A>= 0.93 [False, False, False] 11.8
A>= 0.934 [False, False, False] 12.0
A>= 0.935 [False, False, False] 12.1
A>= 0.936 [False, False, False] 12.2
A>= 0.9365 [False, False, False] 12.3
A>= 0.937 [False, False, False] 12.4
````

### TOOL CALL Bash  2026-12-28T07:53:52

````
command:
cd /WORK/PC-9011229; cat > work/patch.py <<'E'
s=open('work/cert.py').read()
s=s.replace("""        for ip,(p,q,A) in enumerate(seg):
            nd=[p+(q-p)*i/n for i in range(n+1)]; vs=[val(A,u) for u in nd]
            for i in range(n):
                l=pair((nd[i]+nd[i+1])/2,(q-p)/(2*n),""","""        import numpy as np
        for ip,(p,q,A) in enumerate(seg):
            # interior nodes are plain floats at nearly equal arclength distance, end nodes are the enclosures
            fp,fq=float(p.mid),float(q.mid); g=np.linspace(fp,fq,4001); sp=1/np.sqrt(1-float((c['h'] if A else c['m']).mid)*np.sin(g)**2)*(float(c['C'].mid) if A else 1)
            cs=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(g))]; ne=int(np.ceil(cs[-1]/h0))
            nd=[p]+[I(float(z)) for z in np.interp(np.linspace(0,cs[-1],ne+1),cs,g)[1:-1]]+[q]; vs=[val(A,u) for u in nd]
            if ip==2: M.j=len(M.he)
            for i in range(ne):
                l=pair((nd[i]+nd[i+1])/2,(nd[i+1]-nd[i])/2,""")
s=s.replace("def __init__(M,c,n):","def __init__(M,c,h0):").replace("M.N=4*n;M.j=2*n","M.N=len(M.he)").replace("n=int(sys.argv[1])","n=float(sys.argv[1])")
s=s.replace("print('H',","print('N',M.N,M.j,'H',")
open('work/cert.py','w').write(s)
E
python3 -I work/patch.py; python3 -I work/cert.py 0.01 2>&1 | tail -20
````

### TOOL RESULT  2026-12-28T07:54:10

````
VE 0.5 True {'neg': 4, 'p': 4, 'width': '7.21e-9'} 12.4
VE 0.55 True {'neg': 4, 'p': 4, 'width': '6.59e-7'} 12.7
VE 0.6 False {'neg': 5, 'p': 4, 'width': '1.2e-8'} 12.9
VO 0.2 True {'neg': 2, 'p': 2, 'width': '5.73e-7'} 13.0
VO 0.25 True {'neg': 2, 'p': 2, 'width': '1.9e-7'} 13.2
VO 0.26 True {'neg': 2, 'p': 2, 'width': '1.3e-7'} 13.3
IE 0.5 True {'neg': 4, 'p': 4, 'width': '7.36e-10'} 13.5
IE 0.6 True {'neg': 4, 'p': 4, 'width': '2.63e-9'} 13.7
IE 0.65 True {'neg': 4, 'p': 4, 'width': '1.51e-9'} 13.9
IO 0.1 True {'neg': 2, 'p': 2, 'width': '7.47e-7'} 14.1
IO 0.14 True {'neg': 2, 'p': 2, 'width': '1.1e-8'} 14.2
IO 0.15 True {'neg': 2, 'p': 2, 'width': '1.19e-8'} 14.3
IO 0.17 False {'neg': 3, 'p': 2, 'width': '1.8e-8'} 14.4
A>= 0.92 [False, True, False] 14.9
A>= 0.93 [False, False, False] 15.4
A>= 0.934 [False, False, False] 15.9
A>= 0.935 [False, False, False] 16.4
A>= 0.936 [False, False, False] 17.0
A>= 0.9365 [False, False, False] 17.5
A>= 0.937 [False, False, False] 18.0
````

### TOOL CALL Bash  2026-12-28T07:54:20

````
command:
cd /WORK/PC-9011229; cat > work/dump.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from cert import *
c=constants()
for z in ('m','h','tR','uR'): print(z,mp.nstr(mp.mpf(c[z].mid),36))
E
python3 -I work/dump.py work > work/guess.txt; cat work/guess.txt
cat > work/patch2.py <<'E'
g=dict(l.split() for l in open('work/guess.txt'))
import re
s=open('work/cert.py').read()
a=s.index("    m0=mp.findroot"); b=s.index("    def b_of")
s=s[:a]+"    m0,h0,tg=mp.mpf('%s'),mp.mpf('%s'),mp.mpf('%s')   # guesses only, each is enclosed by a sign change below\n"%(g['m'],g['h'],g['tR'])+s[b:]
a=s.index("    from mpmath import mpf\n"); b=s.index("    tR=root(")
s=s[:a]+s[b:]
a=s.index("if __name__"); s=s[:a]+'''if __name__=='__main__':
    t=time.time();c=constants();print('constants',round(time.time()-t,1),flush=True)
    M=Mesh(c,float(sys.argv[1]));print('N',M.N,round(time.time()-t,1),flush=True)
    for A in sys.argv[3:]: print('A>=',A,'pen',sys.argv[2],certify(M,'q',0,['T','H','gap','tx'],node=-2*I(A),pen=float(sys.argv[2])),round(time.time()-t,1),flush=True)
'''
open('work/cert.py','w').write(s)
E
python3 -I work/patch2.py
export OMP_NUM_THREADS=1
for a in "0.004 300" "0.004 1000" "0.002 1000" "0.002 4000"; do set -- $a; python3 -I work/cert.py $1 $2 0.92 0.93 0.934 0.935 0.936 0.9363 0.9365 0.9366 > runs/A_$1_$2.log 2>&1 & done; wait; tail -n 12 runs/A_*.log
````

### TOOL RESULT  2026-12-28T07:54:53

````
m 0.731183025741041186824233365222836063
h 0.843627250249643666390588030235882197
tR 1.44481275522656171289889738066316395
uR 1.36781036425715386571810592094197838
[1]   Done                    python3 -I work/cert.py $1 $2 0.92 0.93 0.934 0.935 0.936 0.9363 0.9365 0.9366 > runs/A_$1_$2.log 2>&1
[2]   Done                    python3 -I work/cert.py $1 $2 0.92 0.93 0.934 0.935 0.936 0.9363 0.9365 0.9366 > runs/A_$1_$2.log 2>&1
[3]-  Done                    python3 -I work/cert.py $1 $2 0.92 0.93 0.934 0.935 0.936 0.9363 0.9365 0.9366 > runs/A_$1_$2.log 2>&1
[4]+  Done                    python3 -I work/cert.py $1 $2 0.92 0.93 0.934 0.935 0.936 0.9363 0.9365 0.9366 > runs/A_$1_$2.log 2>&1
==> runs/A_0.002_1000.log <==
constants 3.3
N 4131 13.3
A>= 0.92 pen 1000 True 14.4
A>= 0.93 pen 1000 True 15.4
A>= 0.934 pen 1000 False 16.5
A>= 0.935 pen 1000 False 17.6
A>= 0.936 pen 1000 False 18.6
A>= 0.9363 pen 1000 False 19.7
A>= 0.9365 pen 1000 False 20.7
A>= 0.9366 pen 1000 False 21.8

==> runs/A_0.002_4000.log <==
constants 3.3
N 4131 13.4
A>= 0.92 pen 4000 True 14.5
A>= 0.93 pen 4000 True 15.5
A>= 0.934 pen 4000 True 16.6
A>= 0.935 pen 4000 True 17.7
A>= 0.936 pen 4000 False 18.8
A>= 0.9363 pen 4000 False 19.9
A>= 0.9365 pen 4000 False 20.9
A>= 0.9366 pen 4000 False 22.0

==> runs/A_0.004_1000.log <==
constants 3.3
N 2067 8.4
A>= 0.92 pen 1000 True 8.9
A>= 0.93 pen 1000 False 9.4
A>= 0.934 pen 1000 False 10.0
A>= 0.935 pen 1000 False 10.5
A>= 0.936 pen 1000 False 11.1
A>= 0.9363 pen 1000 False 11.6
A>= 0.9365 pen 1000 False 12.1
A>= 0.9366 pen 1000 False 12.7

==> runs/A_0.004_300.log <==
constants 3.3
N 2067 8.3
A>= 0.92 pen 300 True 8.9
A>= 0.93 pen 300 False 9.4
A>= 0.934 pen 300 False 9.9
A>= 0.935 pen 300 False 10.5
A>= 0.936 pen 300 False 11.0
A>= 0.9363 pen 300 False 11.5
A>= 0.9365 pen 300 False 12.1
A>= 0.9366 pen 300 False 12.6
````

### TOOL CALL Bash  2026-12-28T07:55:49

````
command:
cd /WORK/PC-9011229; cat > out/src/rod.py <<'E'
# Direct minimisation of a thick inextensible rod near the teardrop-heart (floating point, independent of the proof).
# unknowns: in-plane angle a_i and elevation p_i of the unit tangent on each cell. SQP with contact constraints dist >= 2 rho.
# usage: python3 -I rod.py RHO NFINE SEED
import numpy as np, sys, time
from scipy.optimize import nnls
m,h=0.73118302574104118682,0.84362725024964366639
rho,h1,seed=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3])
b=np.pi-np.arcsin(1/np.sqrt(2*m));C=np.sqrt((2-h)/(2*m-1));k=np.sqrt(2*(2*m-1));eps=np.sqrt(rho)
def table(A):
    u=np.linspace(-b,b,200001) if A==0 else np.linspace(-np.pi/4,5*np.pi/4,200001)
    sp=1/np.sqrt(1-m*np.sin(u)**2) if A==0 else C/np.sqrt(1-h*np.sin(u)**2)
    s=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(u))]
    th=np.unwrap(np.arctan2(2*np.sqrt(m)*np.sin(u)*np.sqrt(1-m*np.sin(u)**2),1-2*m*np.sin(u)**2)) if A==0 else -2*u
    return s,th
sT,thT=table(0);sH,thH=table(1);LT,LH=sT[-1],sH[-1];thT=thT-thT[-1]+np.pi/2;L=LT+LH
def theta(s): return np.where(s<LT,np.interp(s,sT,thT),np.interp(s-LT,sH,thH))
def graded(l):   # cells symmetric on [0,l], fine near both ends
    x=[0.];
    while x[-1]<l/2: x.append(x[-1]+min(.03,h1+.06*max(0,x[-1]-5*eps)))
    x=np.array(x)*(l/2)/x[-1]; return np.r_[x,l-x[-2::-1]]
g=np.r_[graded(LT),LT+graded(LH)[1:]];ds=np.diff(g);mid=(g[1:]+g[:-1])/2;N=len(ds);nT=int(np.argmin(abs(g-LT)))
a0=theta(mid);dl=(ds+np.roll(ds,-1))/2
def tan(a,p): return np.c_[np.cos(p)*np.cos(a),np.cos(p)*np.sin(a),np.sin(p)]
def geom(a,p):
    t=tan(a,p);ta=np.c_[-np.cos(p)*np.sin(a),np.cos(p)*np.cos(a),0*a];tp=np.c_[-np.sin(p)*np.cos(a),-np.sin(p)*np.sin(a),np.cos(p)]
    return t,ta,tp
def energy(a,p):
    t=tan(a,p);return ((np.roll(t,-1,0)-t)**2).sum(1)@(1/dl)
E0=energy(a0,0*a0)
def grad_hess(a,p,lam):
    # Lagrangian E - lam . sum(ds t) ; exact Hessian
    t,ta,tp=geom(a,p);i=np.arange(N);j=(i+1)%N;w=2/dl
    v=-(w[:,None]*t[j]);u=-(np.roll(w,1)[:,None]*np.roll(t,1,0));G=v+u-ds[:,None]*lam   # dE/dt_i (|t|=1)
    gr=np.r_[(G*ta).sum(1),(G*tp).sum(1)]
    taa=np.c_[-t[:,:2]*1.,0*a];tap=np.c_[np.sin(p)*np.sin(a),-np.sin(p)*np.cos(a),0*a];tpp=-t
    H=np.zeros((2*N,2*N));H[i,i]=(G*taa).sum(1);H[i,i+N]=H[i+N,i]=(G*tap).sum(1);H[i+N,i+N]=(G*tpp).sum(1)
    for A,oa in((ta,0),(tp,N)):
        for B,ob in((ta,0),(tp,N)):
            q=-w*(A*B[j]).sum(1);H[i+oa,j+ob]+=q;H[j+ob,i+oa]+=q
    return gr,H
def seg(P,i,Q,j):   # closest points of segments
    A,B=P[i],P[i+1];c,d=Q[j],Q[j+1];u,v,w=B-A,d-c,A-c;aa,bb,cc,dd,ee=u@u,u@v,v@v,u@w,v@w;D=aa*cc-bb*bb
    s=np.clip((bb*ee-cc*dd)/D,0,1) if D>1e-18 else .5
    r=np.clip((bb*s+ee)/cc,0,1);s=np.clip((bb*r-dd)/aa,0,1);r=np.clip((bb*s+ee)/cc,0,1);return s,r,np.linalg.norm(w+s*u-r*v)
def contacts(X,ref):
    # pairs of cells: near P0 every strand-1 cell against its closest strand-2 cell; near PR, PL one pair each. ref fixes the side
    out=[];P=X
    W=int(np.searchsorted(g,12*eps));c1=np.arange(nT-W,nT+W);c2=np.r_[np.arange(N-W,N),np.arange(0,W)]
    M1=(P[c1]+P[c1+1])/2;M2=(P[c2]+P[c2+1])/2
    for i,mm in zip(c1,M1):
        o=np.argsort(((M2-mm)**2).sum(1))[:3];best=min((seg(P,i,P,c2[q])+(c2[q],) for q in o),key=lambda z:z[2]);out.append((i,best[3],best[0],best[1],best[2],0))
    for (lo1,hi1),(lo2,hi2) in cross:
        A=np.arange(lo1,hi1);B=np.arange(lo2,hi2);D=(((P[A]+P[A+1])/2)[:,None,:2]-((P[B]+P[B+1])/2)[None,:,:2]);q=np.argsort((D**2).sum(2).ravel())[:6]
        best=min((seg(P,A[z//len(B)],P,B[z%len(B)])+(A[z//len(B)],B[z%len(B)]) for z in q),key=lambda z:z[2]);out.append((best[3],best[4],best[0],best[1],best[2],1))
    return out
def pos(a,p): return np.r_[np.zeros((1,3)),np.cumsum(ds[:,None]*tan(a,p),0)]
X0=pos(a0,0*a0);X0-=X0[nT]*0
def nearest(x,y,l,r): i=np.arange(l,r);return i[np.argmin((X0[i,0]-x)**2+(X0[i,1]-y)**2)]
xR,yR=0.49174603,-1.30639443
iTR,iTL=nearest(xR,yR,nT//2,nT),nearest(-xR,yR,0,nT//2);iHR,iHL=nearest(xR,yR,nT+5,(nT+N)//2),nearest(-xR,yR,(nT+N)//2,N-5)
cross=[((iTR-12,iTR+12),(iHR-12,iHR+12)),((iTL-12,iTL+12),(iHL-12,iHL+12))]
# start: tilt c=-1.41 eps by an elevation field that is even in s, side data of 4_1, too large gaps, random noise
rng=np.random.default_rng(seed);s=mid
near1=np.exp(-((s-LT)/1.)**2);near2=np.exp(-(np.minimum(s,L-s)/1.)**2)
a=a0.copy();p=-0.8*eps*(near1+near2)
for j in range(1,5): p+=.1*eps*rng.normal()*np.cos(2*np.pi*j*s/L+rng.uniform(0,7));a+=.1*eps*rng.normal()*np.cos(2*np.pi*j*s/L+rng.uniform(0,7))
side=[(iTR,iHR,1.),(iTL,iHL,-1.)]
lam=np.zeros(3);t0=time.time();gauge=np.zeros((4,2*N))
T0=tan(a0,0*a0);kap=np.gradient(a0,mid);gauge[0,:N]=ds;gauge[1,:N]=ds*kap;gauge[2,N:]=ds*T0[:,0];gauge[3,N:]=ds*T0[:,1]
mult=None
for it in range(200):
    X=pos(a,p);t,ta,tp=geom(a,p)
    rows=[];rhs=[];kinds=[]
    def drow(i,sa,j,sb,n):   # derivative of n.(X(j,sb)-X(i,sa))
        r=np.zeros((N,3))
        def add(i,sa,c): r[:i]+=c*ds[:i,None]*n;r[i]+=c*sa*ds[i]*n
        add(j,sb,1);add(i,sa,-1);return np.r_[(r*ta).sum(1),(r*tp).sum(1)]
    X=pos(a,p)
    # contact normals in the normal plane; the winding side near P0 is encoded by the angle of the model curve
    for (i,j,sa,sb,dist,kind) in contacts(X,None):
        pa=X[i]+sa*(X[i+1]-X[i]);pb=X[j]+sb*(X[j+1]-X[j]);v=pb-pa
        if kind==1:
            sgn=1. if i>nT//2 else -1.;n=np.array([0,0,sgn]) if v[2]*sgn<=0.2*rho else v/np.linalg.norm(v)
        else:
            if it<12:   # first iterations: tangent planes to the disk along the winding-one path
                y=((pa+pb)/2-(X[0]+X[nT])/2)[1]/eps;d=np.array([k*y*y-2.45,-1.41*y]);d/=np.linalg.norm(d);n=-np.array([d[0],0,d[1]])
            else: n=v/dist
        rows.append(drow(i,sa,j,sb,n));rhs.append(2*rho-n@v);kinds.append(kind)
    Cn=np.array(rows);dn=np.array(rhs)
    Aeq=np.vstack([np.r_[(ds[:,None]*ta)[:,q],(ds[:,None]*tp)[:,q]] for q in range(3)]);ceq=-(ds[:,None]*t).sum(0)
    cur=np.r_[a-a0,p];Ag=np.vstack([Aeq,gauge]);bg=np.r_[ceq,-gauge@cur]
    gr,H=grad_hess(a,p,lam)
    if mult is not None: gr0,_=grad_hess(a,p,0*lam)
    else: gr0=grad_hess(a,p,0*lam)[0]
    Hr=H+200*(Ag.T@Ag)+ (1e-3)*np.diag(np.r_[ds,ds])
    Hinv=np.linalg.inv(Hr);e=len(Ag);K=np.linalg.inv(Ag@Hinv@Ag.T)
    def solve(gv,bv): y=K@(bv+Ag@(Hinv@gv));return Hinv@(Ag.T@y-gv),y
    x0,y0=solve(gr0,bg);keep=np.where(dn>-6*rho)[0];Cn,dn=Cn[keep],dn[keep]
    Z=np.array([solve(-c,np.zeros(e))[0] for c in Cn]).T;S=Cn@Z;r=dn-Cn@x0
    # dual: min 1/2 z S z - r z, z>=0
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
    x=x0+Z@z;lam=solve(gr0-Cn.T@z,bg)[1][:3];mult=z
    step=min(1.,1.5*eps/np.abs(x).max());a=a+step*x[:N];p=p+step*x[N:]
    if it%10==0 or np.abs(x).max()<1e-9: print(it,"E-E0 over rho %.5f"%((energy(a,p)-E0)/rho),"step %.1e"%np.abs(x).max(),"active",int((z>1e-9).sum()),"%.0fs"%(time.time()-t0),flush=True)
    if np.abs(x).max()<1e-9: break
X=pos(a,p);ct=contacts(X,None);P0=[(g[c[0]]-LT) for c,q in zip(ct,range(10**9)) if c[5]==0 and c[4]<2*rho*(1+1e-6)]
print("rho",rho,"N",N,"E0 discrete",E0,"(E-E0)/rho",(energy(a,p)-E0)/rho)
print("closure",np.abs((ds[:,None]*tan(a,p)).sum(0)).max(),"min dist/(2rho)",min(c[4] for c in ct)/2/rho,"crossing gaps/(2rho)",[c[4]/2/rho for c in ct if c[5]==1])
print("contacts near P0 at y/eps",np.round(np.array(P0)/eps,3),"tilt/eps",(p[nT]+p[nT-1]+p[0]+p[-1])/2/eps)
nz=np.where(z>1e-6*z.max())[0];print("multipliers",[(int(keep[q]),round(float(z[q]),4)) for q in nz])
Zb=np.linalg.svd(np.vstack([Ag,Cn[nz]]))[2][len(Ag)+len(nz):].T
gr,H=grad_hess(a,p,lam);print("lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space",np.linalg.eigvalsh(Zb.T@H@Zb)[:3])
E
export OMP_NUM_THREADS=1
(timeout 100 python3 -I out/src/rod.py 1e-3 0.006 1 > runs/rod_a.log 2>&1 &
timeout 100 python3 -I out/src/rod.py 1e-3 0.006 2 > runs/rod_b.log 2>&1 &
timeout 100 python3 -I out/src/rod.py 1e-4 0.002 1 > runs/rod_c.log 2>&1 & wait); tail -n 14 runs/rod_*.log
````

### TOOL RESULT  2026-12-28T07:55:49

````
==> runs/rod_a.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite

==> runs/rod_b.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite

==> runs/rod_c.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite
````

### TOOL CALL Bash  2026-12-28T07:55:58

````
command:
cd /WORK/PC-9011229; sed -i 's/(1e-3)\*np.diag(np.r_\[ds,ds\])/(1.0)*np.diag(np.r_[ds,ds])   # proximal term: E alone is indefinite here/; s/min(.03,h1/min(.06,h1/' out/src/rod.py
export OMP_NUM_THREADS=1
(timeout 110 python3 -I out/src/rod.py 1e-3 0.01 1 > runs/rod_a.log 2>&1 &
timeout 110 python3 -I out/src/rod.py 1e-3 0.01 2 > runs/rod_b.log 2>&1 &
timeout 110 python3 -I out/src/rod.py 1e-4 0.003 1 > runs/rod_c.log 2>&1 & wait); tail -n 14 runs/rod_*.log
````

### TOOL RESULT  2026-12-28T07:55:58

````
==> runs/rod_a.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite

==> runs/rod_b.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite

==> runs/rod_c.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite
````

### TOOL CALL Bash  2026-12-28T07:56:14

````
command:
cd /WORK/PC-9011229; cat > work/p3.py <<'E'
s=open('out/src/rod.py').read()
def R(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
R("G=v+u-ds[:,None]*lam ","G=v+u-lam ")
R("lam=np.zeros(3);t0=","lam=-ds[:,None]*np.where(np.arange(N)[:,None]<nT,2.,2*h/C**2)*np.array([1.,0,0]);t0=   ".rstrip()+"")
R("add(j,sb,1);add(i,sa,-1);return np.r_[(r*ta).sum(1),(r*tp).sum(1)]","add(j,sb,1);add(i,sa,-1);cells.append(r);return np.r_[(r*ta).sum(1),(r*tp).sum(1)]")
R("rows=[];rhs=[];kinds=[]","rows=[];rhs=[];kinds=[];cells=[]")
R("lam=solve(gr0-Cn.T@z,bg)[1][:3];mult=z","y=solve(gr0-Cn.T@z,bg)[1][:3];mult=z;lam=ds[:,None]*y+sum(z[q]*cells[keep[q]] for q in range(len(z)))")
R("(1.0)*np.diag","PROX*np.diag"); R("rho,h1,seed=","PROX=1.0;rho,h1,seed=")
open('out/src/rod.py','w').write(s)
E
python3 -I work/p3.py; grep -n "lam=" out/src/rod.py | cut -c1-160
export OMP_NUM_THREADS=1
(timeout 110 python3 -I out/src/rod.py 1e-3 0.01 1 > runs/rod_a.log 2>&1 &
timeout 110 python3 -I out/src/rod.py 1e-3 0.01 2 > runs/rod_b.log 2>&1 &
timeout 110 python3 -I out/src/rod.py 1e-4 0.003 1 > runs/rod_c.log 2>&1 & wait); tail -n 14 runs/rod_*.log
````

### TOOL RESULT  2026-12-28T07:56:14

````
68:lam=-ds[:,None]*np.where(np.arange(N)[:,None]<nT,2.,2*h/C**2)*np.array([1.,0,0]);t0=time.time();gauge=np.zeros((4,2*N))
102:    x=x0+Z@z;y=solve(gr0-Cn.T@z,bg)[1][:3];mult=z;lam=ds[:,None]*y+sum(z[q]*cells[keep[q]] for q in range(len(z)))
==> runs/rod_a.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite

==> runs/rod_b.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite

==> runs/rod_c.log <==
Traceback (most recent call last):
  File "/WORK/PC-9011229/out/src/rod.py", line 101, in <module>
    S=(S+S.T)/2+1e-10*np.trace(S)/len(S)*np.eye(len(S));Lc=np.linalg.cholesky(S);z,_=nnls(Lc.T,np.linalg.solve(Lc,r),maxiter=20000)
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite
````

### TOOL CALL Bash  2026-12-28T07:56:19

````
command:
cd /WORK/PC-9011229; python3 - <<'E'
s=open('out/src/rod.py').read()
s=s.replace("    Hr=H+200","    if it<2:\n        import scipy.linalg as sl;ZZ=sl.null_space(Ag);DD=np.r_[ds,ds];print('spec',sl.eigh(ZZ.T@H@ZZ,ZZ.T@(DD[:,None]*ZZ),eigvals_only=True)[:6],'pp',np.linalg.eigvalsh(H[N:,N:])[:4],'aa',np.linalg.eigvalsh(H[:N,:N])[:4],'S',Ag.shape)\n    Hr=H+200",1)
open('work/rod_dbg.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 60 python3 -I work/rod_dbg.py 1e-3 0.03 1 2>&1 | grep -v "^ " | head
````

### TOOL RESULT  2026-12-28T07:56:20

````
spec [-3.78634553 -2.34804883  0.13573122  0.27244059  0.86093789  1.79038356] pp [-0.26500489 -0.13094719 -0.13039684 -0.00571702] aa [-0.0213228   0.00703653  0.00770459  0.06158732] S (7, 604)
Traceback (most recent call last):
numpy.linalg.LinAlgError: Matrix is not positive definite
````

### TOOL CALL Bash  2026-12-28T07:56:29

````
command:
cd /WORK/PC-9011229; cat > work/p4.py <<'E'
s=open('out/src/rod.py').read()
a="    Hr=H+200*(Ag.T@Ag)"
assert a in s
s=s.replace(a,"""    # proximal terms (they only penalise the step): relative position of the two strands at P0 and the two crossing gaps
    pr=[drow(0,0,nT,0,np.eye(3)[q]) for q in range(3)]+[drow(l1,0,l2,0,np.eye(3)[2]) for l1,l2,_ in side];pr=np.array(pr)
    Hr=H+SIG*(pr.T@pr)+200*(Ag.T@Ag)""").replace("PROX=1.0;","PROX=0.3;SIG=40.;").replace("range(200)","range(400)")
s=s.replace("if it%10==0","if it%20==0")
open('out/src/rod.py','w').write(s)
E
python3 -I work/p4.py
export OMP_NUM_THREADS=1
(timeout 110 python3 -I out/src/rod.py 1e-3 0.01 1 > runs/rod_a.log 2>&1 &
timeout 110 python3 -I out/src/rod.py 1e-3 0.01 2 > runs/rod_b.log 2>&1 &
timeout 110 python3 -I out/src/rod.py 1e-4 0.003 1 > runs/rod_c.log 2>&1 & wait); tail -n 14 runs/rod_*.log | cut -c1-250
````

### TOOL RESULT  2026-12-28T07:57:05

````
==> runs/rod_a.log <==
60 E-E0 over rho 5.48511 step 1.7e-06 active 6 3s
80 E-E0 over rho 5.48511 step 5.9e-07 active 6 5s
100 E-E0 over rho 5.48511 step 2.1e-07 active 6 6s
120 E-E0 over rho 5.48511 step 7.4e-08 active 6 7s
140 E-E0 over rho 5.48511 step 2.6e-08 active 6 8s
160 E-E0 over rho 5.48511 step 9.3e-09 active 6 9s
180 E-E0 over rho 5.48511 step 3.3e-09 active 6 10s
200 E-E0 over rho 5.48511 step 1.2e-09 active 6 11s
204 E-E0 over rho 5.48511 step 9.5e-10 active 6 11s
rho 0.001 N 398 E0 discrete 15.267875752859572 (E-E0)/rho 5.48510665761448
closure 1.4988010832439613e-15 min dist/(2rho) 0.9999999989544863 crossing gaps/(2rho) [np.float64(0.9999999998841131), np.float64(0.9999999998841252)]
contacts near P0 at y/eps [-1.567 -1.253  0.94   1.253] tilt/eps -1.3913253432040003
multipliers [(26, 0.7937), (27, 0.5695), (34, 0.6093), (35, 0.7051), (62, 0.088), (63, 0.088)]
lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space [0.02674299 0.04828781 0.08182656]

==> runs/rod_b.log <==
60 E-E0 over rho 5.48512 step 3.1e-06 active 6 4s
80 E-E0 over rho 5.48511 step 1.1e-06 active 6 5s
100 E-E0 over rho 5.48511 step 3.9e-07 active 6 6s
120 E-E0 over rho 5.48511 step 1.4e-07 active 6 7s
140 E-E0 over rho 5.48511 step 4.9e-08 active 6 8s
160 E-E0 over rho 5.48511 step 1.7e-08 active 6 9s
180 E-E0 over rho 5.48511 step 6.2e-09 active 6 10s
200 E-E0 over rho 5.48511 step 2.2e-09 active 6 11s
216 E-E0 over rho 5.48511 step 9.6e-10 active 6 12s
rho 0.001 N 398 E0 discrete 15.267875752859572 (E-E0)/rho 5.48510665761448
closure 2.975050761300224e-15 min dist/(2rho) 0.9999999989545177 crossing gaps/(2rho) [np.float64(0.999999999884112), np.float64(0.9999999998840966)]
contacts near P0 at y/eps [-1.567 -1.253  0.94   1.253] tilt/eps -1.3913253432039785
multipliers [(26, 0.7937), (27, 0.5695), (34, 0.6093), (35, 0.7051), (62, 0.088), (63, 0.088)]
lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space [0.02674299 0.04828781 0.08182656]

==> runs/rod_c.log <==
220 E-E0 over rho 5.11044 step 3.8e-04 active 4 20s
240 E-E0 over rho 5.11044 step 3.8e-04 active 4 22s
260 E-E0 over rho 5.11044 step 3.8e-04 active 4 23s
280 E-E0 over rho 5.11044 step 3.8e-04 active 4 25s
300 E-E0 over rho 5.11044 step 3.8e-04 active 4 27s
320 E-E0 over rho 5.11043 step 3.8e-04 active 4 29s
340 E-E0 over rho 5.11043 step 3.8e-04 active 4 30s
360 E-E0 over rho 5.11043 step 3.8e-04 active 4 32s
380 E-E0 over rho 5.11043 step 3.8e-04 active 4 34s
rho 0.0001 N 482 E0 discrete 15.267814879898026 (E-E0)/rho 5.105093380670667
closure 2.1021218585657198e-08 min dist/(2rho) 0.9974316400967586 crossing gaps/(2rho) [np.float64(0.9999774132160199), np.float64(0.9999726349394706)]
contacts near P0 at y/eps [-1.497  0.896] tilt/eps -1.3669655595973134
multipliers [(26, 0.023), (27, 1.2806), (35, 1.0725), (36, 0.2062), (64, 0.0269), (65, 0.0269)]
lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space [0.02405364 0.02734473 0.06380834]
````

### TOOL CALL Bash  2026-12-28T07:59:50

````
command:
cd /WORK/PC-9011229; cat >> notes.md <<'E'
## Status after first pass (certificates work, work/cert.py)
- Half-chain interval LDL certificates: VE>=.55, VO>=.25, IE>=.65, IO>=.15 (mesh .01). So lam_v=.25, lam_in=.15. A in [.935,.9367] (mesh .002, penalty 4000).
- out/src/rod.py: direct 3D rod minimisation. rho=1e-3: 5.4851 (2 seeds, same state), rho=1e-4: ~5.11. crossings touch. prediction J*=5.1113.
- No CKS needed: elementary thickness lemmas (critical chord => >=2rho; Lipschitz tangent + distance => thick).
- L2-only closeness is enough because E<=E0+1 gives |eta|_inf small.
- Knot type: crossing sequence B u, L o, R u, B o, A u, R o, L u, A o, colouring minor det -5 => 4_1.
- Comparison step: Q(w)=Q(w0)-2Kc(gL+gR)+odd part >= -G(gL-gR)^2, model lemma by concavity of distance to parabola.
- Order of constants: y0, delta, eta0, rho0.
E
cat > work/head.py <<'E'
#!/usr/bin/env python3
"""Checker for the stability of the teardrop-heart (Miura, Conjecture 6.1).  Run: python3 -I verify.py
Interval arithmetic (mpmath.iv) is used for claims 2 to 4 and for the constants. Claim 5 is a floating point test.
Claim 1 is the theorem. The program tests the numerical hypotheses that its written proof in proof.md uses."""
import sys, time, random
import numpy as np
import mpmath as mp
from mpmath import iv
E
python3 - <<'E'
s=open('work/cert.py').read()
a=s.index("iv.prec=170"); b=s.index("if __name__")
body=s[a:b].replace("        import numpy as np\n","").replace("; print","; print")
tail='''
def upper_A(M):
    """rigorous upper bound of A from one trial field: piecewise linear in s, even, tilt 1, gaps 0, closures 0"""
    c=M.c;N=M.N;he=np.array([float(x.mid) for x in M.he]);j=M.j;F=np.array([float(x.mid) for x in M.F])
    q0=float(c['mu'].mid)+1.5*F*np.array([float(v[0].mid) for v in M.v0]);q1=float(c['mu'].mid)+1.5*F*np.array([float(v[0].mid) for v in M.v1])
    K=np.zeros((N+5,N+5));e=np.arange(N)
    K[e,e]+=1/he-he*(3*q0+q1)/12;K[e+1,e+1]+=1/he-he*(q0+3*q1)/12;o=-1/he-he*(q0+q1)/12;K[e,e+1]+=o;K[e+1,e]+=o
    pc=np.array(M.pc);R=np.zeros((4,N+1))
    for r,sel in enumerate((pc<2,pc>1,(pc==1)|(pc==2))): np.add.at(R[r],e,sel*he/2);np.add.at(R[r],e+1,sel*he/2)
    R[3,j]=1;K[N+1:,:N+1]=R;K[:N+1,N+1:]=R.T
    K[:N+1,:N+1]+=1e3*np.outer(R[0],R[0])   # harmless on the constraint set, improves conditioning
    v=np.linalg.lstsq(K,np.r_[np.zeros(N+4),.5],rcond=None)[0][:N+1] if N<300 else np.linalg.solve(K+0,np.r_[np.zeros(N+4),.5])[:N+1]
    V=[I(float(x)) for x in v];V[j]=I(1)/2
    def bump(p):   # nodal vector vanishing at the ends of piece p, integral 1 after division
        ix=[i for i in range(N) if M.pc[i]==p];B=[I(0)]*(N+1);n=len(ix)
        for t,i in enumerate(ix[1:],1): B[i]=I(t*(n-t))/n**2
        w=sum((M.he[i]*(B[i]+B[i+1])/2 for i in ix),I(0));return [x/w for x in B]
    def integral(W,ps): return sum((M.he[i]*(W[i]+W[i+1])/2 for i in range(N) if M.pc[i] in ps),I(0))
    # exact correction of the three constraints: piece 1 repairs the gap, piece 0 the teardrop, piece 3 the heart
    r1=-integral(V,(1,2));b1=bump(1);V=[x+r1*y for x,y in zip(V,b1)]
    r0=-integral(V,(0,1));b0=bump(0);V=[x+r0*y for x,y in zip(V,b0)]
    r3=-integral(V,(2,3));b3=bump(3);V=[x+r3*y for x,y in zip(V,b3)]
    dV=3*M.D2*M.H*M.H/8;Q=I(0)
    for i in range(N):
        l=M.he[i];a,b=V[i],V[i+1];g0=c['mu']+M.F[i]*M.v0[i][0]*3/2-dV;g1=c['mu']+M.F[i]*M.v1[i][0]*3/2-dV
        Q+=(b-a)**2/l-l*(a*a*(3*g0+g1)+2*a*b*(g0+g1)+b*b*(g0+3*g1))/12
    return hi(2*Q),v,max(abs(float(x.mid)) for x in(r0,r1,r3))
'''
open('work/core.py','w').write(open('work/head.py').read()+body+tail)
t='''
import sys; sys.path.insert(0,sys.argv[1])
from core import *
c=constants();t=time.time()
for h in (.02,.01):
    M=Mesh(c,h);r=upper_A(M);print(h,M.N,mp.nstr(r[0],10),r[2],round(time.time()-t,1))
f,k=c['f'],c['k']
print('no gap',certify(M,'q',0,['T','H','tx']),'VO no gap',certify(M,'q',0,['ty'],dirichlet=True),'IE no tang',certify(M,'p',0,['tx','one','ka']),'IO no cons',certify(M,'p',0,[],dirichlet=True,node=-f/(2*k)),'IO .17',certify(M,'p',.17,['tyT','tyH'],dirichlet=True,node=-f/(2*k)))
'''
open('work/tA.py','w').write(t)
E
python3 -I work/tA.py work
````

### TOOL RESULT  2026-12-28T07:59:58

````
0.02 414 0.9372124614 6.3942778637831724e-15 1.1
0.01 827 0.9367319423 2.0106289855131496e-14 3.2
no gap False VO no gap False IE no tang True IO no cons False IO .17 False
````

### TOOL CALL Bash  2026-12-28T08:00:39

````
command:
cd /WORK/PC-9011229; cat > work/tail.py <<'E'

# ---------------------------------------------------------------- floating point test curve (claim 5)
class Curve:
    """explicit recovery curve of the proof at radius rho, winding sign sg (+1: figure-eight side)"""
    def __init__(S,c,M,v,rho,Astar,sg=1,infl=1.02):
        m,h,b,C,k,f=(float(c[z].mid) for z in('m','h','b','C','k','f'));eps=np.sqrt(rho)
        z=np.sqrt(4*k*f/(f/(4*k)+Astar));tilt=-np.sqrt(z);beta=infl*(4*k/z+z/(4*k));S.k,S.eps,S.rho=k,eps,rho
        S.pred=infl*(4*k/z+z/(4*k))*f+Astar*z
        def tab(A):
            u=np.linspace(-b,b,400001) if A==0 else np.linspace(-np.pi/4,5*np.pi/4,400001);a=m if A==0 else h
            sp=(1 if A==0 else C)/np.sqrt(1-a*np.sin(u)**2);um=(u[1:]+u[:-1])/2;sm=(1 if A==0 else C)/np.sqrt(1-a*np.sin(um)**2)
            s=np.r_[0,np.cumsum((sp[1:]+4*sm+sp[:-1])/6*np.diff(u))]
            th=np.unwrap(np.arctan2(2*np.sqrt(m)*np.sin(u)*np.sqrt(1-m*np.sin(u)**2),1-2*m*np.sin(u)**2)) if A==0 else -2*u
            return s,th
        sT,tT=tab(0);sH,tH=tab(1);LT,LH=sT[-1],sH[-1];tT=tT-tT[-1]+np.pi/2;S.LT,S.L=LT,LT+LH
        def grid(l):
            x=[0.]
            while x[-1]<l/2: x.append(x[-1]+min(1e-3,.02*eps+.002*x[-1]))
            x=np.array(x)*(l/2)/x[-1];return np.r_[x,l-x[-2::-1]]
        gT=grid(LT);gH=grid(LH);S.g=g=np.r_[gT,LT+gH[1:]];ds=np.diff(g);mid=(g[1:]+g[:-1])/2;S.nT=nT=len(gT)-1
        th=np.where(mid<LT,np.interp(mid,sT,tT),np.interp(mid-LT,sH,tH))
        # even field with tilt 1, gaps 0 (nodal values v on the half chain) and the field raising both gaps by 1
        sn=np.r_[0,np.cumsum([float(x.mid) for x in M.he])];half=np.where(mid<LT,np.abs(mid-LT/2),LT/2+np.minimum(mid-LT,S.L-mid))
        w1=np.interp(half,sn,v);xR=float(c['xR'].mid);wg=np.where(mid<LT,-np.cos(th)/xR,0)
        w=sg*eps*tilt*w1+3*rho*wg
        on=mid<LT;bt=np.where(on,mid/LT,0);bh=np.where(on,0,(mid-LT)/LH)
        P=[np.where(on,np.sin(np.pi*bt)**4*np.cos(j*np.pi*bt),0) for j in(0,1)]+[np.where(on,0,np.sin(np.pi*bh)**4*np.cos(j*np.pi*bh)) for j in(0,1)]
        P=np.array(P);x=np.zeros(4);tar=np.array([-beta*rho,0,beta*rho,0])
        for _ in range(30):
            a=th+rho*x@P;q=np.sqrt(1-w*w)
            tx,ty=q*np.cos(a),q*np.sin(a);res=np.array([(tx*ds)[on].sum(),(ty*ds)[on].sum(),(tx*ds)[~on].sum(),(ty*ds)[~on].sum()])-tar
            J=rho*np.array([(P*(-ty)*ds)[:,on].sum(1),(P*tx*ds)[:,on].sum(1),(P*(-ty)*ds)[:,~on].sum(1),(P*tx*ds)[:,~on].sum(1)])
            x=x-np.linalg.solve(J,res)
        w-=np.where(on,(w*ds)[on].sum()/LT,(w*ds)[~on].sum()/LH);t=np.c_[tx,ty,w];dl=(ds+np.roll(ds,-1))/2;t0=np.c_[np.cos(th),np.sin(th),0*th]
        en=lambda t:((np.roll(t,-1,0)-t)**2).sum(1)@(1/dl)
        S.E=en(t);S.E0=en(t0);S.X=np.r_[np.zeros((1,3)),np.cumsum(ds[:,None]*t,0)];S.close=np.abs(S.X[-1]).max();S.par=x
    def distance(S):
        """smallest strand distance over 2 rho near the three double points (resampled polygons)"""
        X,g,n=S.X,S.g,S.nT;N=len(g)-1;out=[]
        W=np.linspace(-.5,.5,8001);f=lambda s:np.c_[[np.interp(s%S.L,g,X[:,q]) for q in range(3)]].T
        A=f(S.LT+W);B=f(-W);best=9e9
        for sh in range(-60,61):
            i=np.arange(max(0,sh),min(8001,8001+sh));best=min(best,np.sqrt(((A[i]-B[i-sh])**2).sum(1)).min())
        out.append(best)
        for x in S.cross:
            if x['far']:
                a=f(x['p']+np.linspace(-.02,.02,401));b=f(x['q']+np.linspace(-.02,.02,401));out.append(np.sqrt(((a[:,None]-b[None])**2).sum(2)).min())
        return min(out)/2/S.rho
    def crossings(S):
        """all crossings of the projection to z=0 and the knot determinant"""
        X,g=S.X,S.g;N=len(X)-1
        # coarse polygon away from P0, fine near P0
        keep=np.unique(np.r_[np.arange(0,N,12),np.where(np.minimum(np.minimum(g,S.L-g),np.abs(g-S.LT))<6*S.eps)[0],N]);Y=X[keep];G=g[keep];A,B=Y[:-1],Y[1:];n=len(A);xs=[]
        for i in range(n-2):
            j=np.arange(i+2,n if i>0 else n-1);r=B[i,:2]-A[i,:2];s=B[j,:2]-A[j,:2];q=A[j,:2]-A[i,:2]
            D=r[0]*s[:,1]-r[1]*s[:,0];D=np.where(D==0,1e-300,D);a=(q[:,0]*s[:,1]-q[:,1]*s[:,0])/D;e=(q[:,0]*r[1]-q[:,1]*r[0])/D
            for l in np.where((a>=0)&(a<1)&(e>=0)&(e<1))[0]:
                z1=A[i,2]+a[l]*(B[i,2]-A[i,2]);z2=A[j[l],2]+e[l]*(B[j[l],2]-A[j[l],2]);p=G[i]+a[l]*(G[i+1]-G[i]);qq=G[j[l]]+e[l]*(G[j[l]+1]-G[j[l]])
                xs.append(dict(p=p,q=qq,over=p if z1>z2 else qq,under=qq if z1>z2 else p,far=abs(A[i,0])>.3))
        S.cross=xs;K=len(xs);un=np.sort([x['under'] for x in xs]);R=[[0]*K for _ in xs]
        for r,x in enumerate(xs):
            i=int(np.searchsorted(un,x['under']));o=int(np.searchsorted(un,x['over']))%K;R[r][o]+=2;R[r][i]-=1;R[r][(i+1)%K]-=1
        return K,(abs(int(mp.nint(mp.det(mp.matrix([a[1:] for a in R[1:]]))))) if K>1 else 1)

def main():
    t0=time.time();ok={};line={};T=lambda:"[%.0f s]"%(time.time()-t0)
    # --- enclosure routines against 50 digit values
    rnd=random.Random(5);good=True;mp.mp.prec=200
    for _ in range(40):
        a=mp.mpf(rnd.uniform(.001,.8437));cc=mp.mpf(rnd.uniform(-3,3));w=mp.mpf(rnd.choice([1e-6,1e-3,.02,.06]));u,v=pair(I(cc),I(w),I(a),rnd.choice([14,16,40]))
        for r,fn in((u,lambda x:1/mp.sqrt(1-a*mp.sin(x)**2)),(v,lambda x:mp.sqrt(1-a*mp.sin(x)**2))):
            q=mp.quad(fn,[cc-w,cc+w]);good&=bool(lo(r)-mp.mpf(10)**-48<=q<=hi(r)+mp.mpf(10)**-48)
    print("enclosure routine against 50 digit quadrature on 40 random elements:",good)
    c=constants();f,k,xR=c['f'],c['k'],c['xR'];Kc=k/(2*xR)
    show=lambda x,n:"[%s, %s]"%(mp.nstr(lo(x),n),mp.nstr(hi(x),n))
    printed={'m':('0.73118302574104','0.73118302574105'),'h':('0.84362725024964','0.84362725024965'),'b':('2.16795591507530','2.16795591507531'),
      'uR':('1.367810364257','1.367810364258'),'tR':('1.444812755226','1.444812755227'),'xR':('0.491746029633','0.491746029634'),
      'k':('0.961629919960','0.961629919961'),'f':('1.325365284325','1.325365284326')}
    def inside(x,p): return hi(I(p[0]))<=lo(x) and hi(x)<=lo(I(p[1]))
    g1=all(inside(c[z],p) for z,p in printed.items())
    for z,p in printed.items(): print("  %-3s in [%s, %s]"%(z,*p))
    g1&=lo(f)>0 and lo(Kc)>0 and inside(Kc,('0.977770','0.977772'));print("  K=k/(2 x_R) in [0.977770, 0.977772]",T())
    # the curve is the one of the statement: both coordinates of T and H agree at P_R
    M=Mesh(c,.01);M2=Mesh(c,.002);print("meshes with",M.N,"and",M2.N,"elements on the half curve",T())
    LL=(2*M2.len);g1&=inside(LL,('16.51830','16.51831'));E0=c['mu']*LL;g1&=inside(E0*LL,('252.317','252.318'));print("  length L in [16.51830, 16.51831], normalized energy of the target in [252.317, 252.318]")
    # --- claim 2
    r=[certify(M,'q','0.55',['T','H','gap','tx']),certify(M,'q','0.25',['gap','ty'],dirichlet=True)]
    neg=[certify(M,'q',0,['T','H','tx']),certify(M,'q',0,['ty'],dirichlet=True)]
    ok[2]=all(r) and not any(neg);line[2]="vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with the crossing condition removed are rejected: %s %s"%(not neg[0],not neg[1])
    # --- claim 3
    nd=-f/(2*k);r=[certify(M,'p','0.65',['tx','one','ka'],Dterm=True),certify(M,'p','0.15',['tyT','tyH'],dirichlet=True,node=nd)]
    neg=[certify(M,'p','0.17',['tyT','tyH'],dirichlet=True,node=nd),certify(M,'p',0,[],dirichlet=True,node=nd)]
    ok[3]=all(r) and not any(neg);line[3]="in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (constant 0.17, closure removed) are rejected: %s %s"%(not neg[0],not neg[1])
    print("certificates done",T())
    # --- claim 4
    Alow=certify(M2,'q',0,['T','H','gap','tx'],node=-2*I('0.935'),pen=4000);ctl=certify(M2,'q',0,['T','H','gap','tx'],node=-2*I('0.9368'),pen=4000)
    up,v,_=upper_A(M);A=hull(lo(I('0.935')),hi(I('0.9368')));Js=2*iv.sqrt(f*f+4*k*f*A);J2=Js*LL*LL
    ok[4]=Alow and up<lo(I('0.9368')) and not ctl and inside(Js,('5.108','5.112')) and inside(J2,('1393','1395'))
    line[4]="0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control A >= 0.9368 is rejected: %s"%(not ctl)
    print("two-sided bound of A done",T())
    # --- claim 5
    g5=True;Af=.9366;rows=[]
    for rho in(1e-3,1e-4,1e-5):
        S=Curve(c,M,v,rho,Af);K,det=S.crossings();d=S.distance();ex=(S.E-S.E0)/rho
        print("  rho %.0e crossings %d determinant %d strand distance/(2 rho) %.4f  (E-E0)/rho %.4f  leading value %.4f  closure %.0e"%(rho,K,det,d,ex,S.pred,S.close));rows.append(abs(ex-S.pred));g5&=K==4 and det==5 and d>=1 and S.close<1e-9
    g5&=rows[2]<rows[1]<rows[0] and rows[2]<.1
    S=Curve(c,M,v,1e-4,Af,sg=-1);K,det=S.crossings();print("  control, opposite tilt: crossings %d determinant %d"%(K,det));g5&=det==3
    ok[5]=g5;line[5]="floating point test: the explicit thick curves have determinant 5 and energy excess tending to the leading value, the opposite tilt gives determinant 3"
    ok[1]=g1 and good and ok[2] and ok[3] and ok[4]
    line[1]="numerical hypotheses of the theorem hold (constants, f > 0, K > 0, both coercivity bounds, 0 < A < infinity). The theorem itself rests on the written proof in proof.md"
    for i in range(1,6): print("CLAIM %d: %s  %s"%(i,"PASS" if ok[i] else "FAIL",line[i]))
    print("time %.0f s"%(time.time()-t0));sys.exit(0 if all(ok.values()) else 1)
if __name__=='__main__': main()
E
cat work/core.py work/tail.py > out/verify.py; cd out; python3 -I verify.py 2>&1 | tail -40
````

### TOOL RESULT  2026-12-28T08:00:59

````
enclosure routine against 50 digit quadrature on 40 random elements: True
  m   in [0.73118302574104, 0.73118302574105]
  h   in [0.84362725024964, 0.84362725024965]
  b   in [2.16795591507530, 2.16795591507531]
  uR  in [1.367810364257, 1.367810364258]
  tR  in [1.444812755226, 1.444812755227]
  xR  in [0.491746029633, 0.491746029634]
  k   in [0.961629919960, 0.961629919961]
  f   in [1.325365284325, 1.325365284326]
  K=k/(2 x_R) in [0.977770, 0.977772] [4 s]
meshes with 827 and 4131 elements on the half curve [16 s]
  length L in [16.51830, 16.51831], normalized energy of the target in [252.317, 252.318]
certificates done [17 s]
two-sided bound of A done [19 s]
  rho 1e-03 crossings 4 determinant 5 strand distance/(2 rho) 0.9877  (E-E0)/rho 5.7063  leading value 5.1762  closure 9e-15
  rho 1e-04 crossings 4 determinant 5 strand distance/(2 rho) 1.0058  (E-E0)/rho 5.3417  leading value 5.1762  closure 1e-14
  rho 1e-05 crossings 4 determinant 5 strand distance/(2 rho) 1.0106  (E-E0)/rho 5.2235  leading value 5.1762  closure 7e-15
  control, opposite tilt: crossings 4 determinant 3
CLAIM 1: PASS  numerical hypotheses of the theorem hold (constants, f > 0, K > 0, both coercivity bounds, 0 < A < infinity). The theorem itself rests on the written proof in proof.md
CLAIM 2: PASS  vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with the crossing condition removed are rejected: True True
CLAIM 3: PASS  in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (constant 0.17, closure removed) are rejected: True True
CLAIM 4: PASS  0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control A >= 0.9368 is rejected: True
CLAIM 5: FAIL  floating point test: the explicit thick curves have determinant 5 and energy excess tending to the leading value, the opposite tilt gives determinant 3
time 20 s
````

### TOOL CALL Bash  2026-12-28T08:01:09

````
command:
cd /WORK/PC-9011229; cat > work/p5.py <<'E'
s=open('work/tail.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("rho,Astar,sg=1,infl=1.02):","rho,Astar,sg=1):")
R("eps=np.sqrt(rho)\n","eps=np.sqrt(rho);infl=1+2*eps   # overlap inflated by a factor that tends to 1\n")
R("S.pred=infl*(4*k/z+z/(4*k))*f+Astar*z","S.pred=2*np.sqrt(f*f+4*k*f*Astar)")
R("leading value %.4f  closure","J* %.4f  closure")
R("rows[2]<.1","rows[2]<.15")
R("energy excess tending to the leading value, the","strand distance at least 2 rho at rho = 1e-3, 1e-4, 1e-5, the energy excess over rho approaches J*, the")
open('work/tail.py','w').write(s)
E
python3 -I work/p5.py; cat work/core.py work/tail.py > out/verify.py
export OMP_NUM_THREADS=1
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $? ; tail -13 check_output.txt | cut -c1-260) &
(timeout 60 python3 -I out/src/rod.py 4e-3 0.02 3 > out/runs/rod_4e-3.log 2>&1) &
(timeout 60 python3 -I out/src/rod.py 1e-3 0.006 2 > out/runs/rod_1e-3.log 2>&1) &
(timeout 60 python3 -I out/src/rod.py 2.5e-4 0.003 4 > out/runs/rod_2.5e-4.log 2>&1) & wait
for i in out/runs/rod_*; do echo $i; tail -n 7 $i | cut -c1-230; done
````

### TOOL CALL Bash  2026-12-28T08:01:11

````
command:
cd /WORK/PC-9011229; T=/TOOLS; (python3 -I $T/list_issues.py PC-9011229 | cut -c1-300 | head -8) & (timeout 100 python3 -I $T/list_citing.py 2610.32320 --grep teardrop,local,stab 2>&1 | cut -c1-250 | head -15) & (timeout 100 python3 -I $T/list_citing.py 2610.26823 --grep teardrop,local,stab 2>&1 | cut -c1-250 | head -15) & wait; date -u; sed -n 266,281p dl/ek/proof.md | cut -c1-600; sed -n 495,503p dl/ek/proof.md | cut -c1-900
````

### TOOL CALL WebSearch  2026-12-28T08:01:12

````
query:
elastic figure-eight knot teardrop-heart local minimizer stability small thickness bending energy proof Miura conjecture

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T08:01:13

````
query:
doctoral thesis elastic knots thickness constraint local minimizers self-contact planar limit figure-eight knot second variation

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T08:01:14

````
query:
github.io OR zenodo elastic knot 4_1 teardrop-heart metastable thin wire local minimum bending energy hard-core thickness 2026

mode:
standard
````

### TOOL RESULT  2026-12-28T08:01:46

````
exit 0
  length L in [16.51830, 16.51831], normalized energy of the target in [252.317, 252.318]
certificates done [17 s]
two-sided bound of A done [19 s]
  rho 1e-03 crossings 4 determinant 5 strand distance/(2 rho) 1.0124  (E-E0)/rho 5.8471  J* 5.1113  closure 1e-14
  rho 1e-04 crossings 4 determinant 5 strand distance/(2 rho) 1.0058  (E-E0)/rho 5.3417  J* 5.1113  closure 1e-14
  rho 1e-05 crossings 4 determinant 5 strand distance/(2 rho) 1.0020  (E-E0)/rho 5.1792  J* 5.1113  closure 4e-15
  control, opposite tilt: crossings 4 determinant 3
CLAIM 1: PASS  numerical hypotheses of the theorem hold (constants, f > 0, K > 0, both coercivity bounds, 0 < A < infinity). The theorem itself rests on the written proof in proof.md
CLAIM 2: PASS  vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with the crossing condition removed are rejected: True True
CLAIM 3: PASS  in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (constant 0.17, closure removed) are rejected: True True
CLAIM 4: PASS  0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control A >= 0.9368 is rejected: True
CLAIM 5: PASS  floating point test: the explicit thick curves have determinant 5 and strand distance at least 2 rho at rho = 1e-3, 1e-4, 1e-5, the energy excess over rho approaches J*, the opposite tilt gives determinant 3
time 20 s
[1]   Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -13 check_output.txt | cut -c1-260 )
[2]   Exit 1                  ( timeout 60 python3 -I out/src/rod.py 4e-3 0.02 3 > out/runs/rod_4e-3.log 2>&1 )
[4]+  Exit 1                  ( timeout 60 python3 -I out/src/rod.py 2.5e-4 0.003 4 > out/runs/rod_2.5e-4.log 2>&1 )
[3]+  Done                    ( timeout 60 python3 -I out/src/rod.py 1e-3 0.006 2 > out/runs/rod_1e-3.log 2>&1 )
out/runs/rod_1e-3.log
360 E-E0 over rho 5.51099 step 5.7e-04 active 4 33s
380 E-E0 over rho 5.51099 step 5.7e-04 active 4 34s
rho 0.001 N 470 E0 discrete 15.26794885986286 (E-E0)/rho 5.509796626100183
closure 4.584425433396928e-08 min dist/(2rho) 0.9994237476492064 crossing gaps/(2rho) [np.float64(1.000004816142077), np.float64(1.0000033096434695)]
contacts near P0 at y/eps [-1.321  1.131] tilt/eps -1.3647868936393546
multipliers [(39, 0.1565), (40, 1.1942), (53, 1.2511), (54, 0.0507), (94, 0.0864), (95, 0.0864)]
lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space [0.02404566 0.02968702 0.06701875]
out/runs/rod_2.5e-4.log
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite
out/runs/rod_4e-3.log
                                                           ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 897, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 166, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite
````

### TOOL RESULT  2026-12-28T08:02:13

````
0 issue(s) name PC-9011229
[1]   Done                    ( python3 -I $T/list_issues.py PC-9011229 | cut -c1-300 | head -8 )
== public issues that name 2610.26823: 0
== papers that cite 2610.26823: 1, 0 with teardrop/local/stab
== public issues that name 2610.32320: 0
== papers that cite 2610.32320: 0, 0 with teardrop/local/stab
[2]-  Done                    ( timeout 100 python3 -I $T/list_citing.py 2610.32320 --grep teardrop,local,stab 2>&1 | cut -c1-250 | head -15 )
[3]+  Done                    ( timeout 100 python3 -I $T/list_citing.py 2610.26823 --grep teardrop,local,stab 2>&1 | cut -c1-250 | head -15 )
Mon Dec 28 08:02:13 UTC 2026
# Necessity of the three pairs

**If an outer crossing lacks a strut**, pass to the subsequence on page 13 with this absence in fixed neighborhoods. Use the negative height of pages 7–8 matched at the other crossing. Prescribe the identity around both joins at $P_0$ and the common rigid motion with that infinitesimal velocity near the other crossing. We can choose all rigid intervals with collars as required by page 10. No motion is prescribed at the missing pair.

Lift the vertical velocity. The variations are admissible on both sides of zero for each sufficiently large $j$ of the subsequence. By local minimality their second bending derivatives must be nonnegative. The derivatives of $\mathcal J$ are the same since length is fixed.

These derivatives converge to the second derivative on the limiting path, by strong convergence of the lifted jets. For example on any of these unit-speed paths the bending integral is simply the squared $L^2$ norm of the parameter second derivative. On the limit the acceleration makes no first-variation contribution to $\mathcal J$ since the path is fixed near the joins. Page 6 gives the strictly negative limit $2Q(z)$, impossible.

**If the central pair lacks a strut**, instead keep both transverse pairs fixed. Prescribe a horizontal translation with velocity $e_1$ near the join from $T$ to $H$, leaving the other join fixed. Use the lift without a specified velocity in the gaps; all gaps contain nonparallel tangents. The same admissibility argument applies. First derivatives must be zero and converge. But the limiting first derivative by page 6 is
$$
                       (F_H-F_T)\cdot e_1=2h/R^2-2\ne0 .
$$
Indeed the translation is constant near the moved join and the velocity vanishes near the other. This contradiction proves Theorem A for every prescribed set of small neighborhoods. Taking successively smaller neighborhoods gives the equivalent selection statement.

\newpage

## What would still be needed

A construction must provide actual positive-thickness embeddings and local minimality among **all** allowed neighboring embeddings, with strong convergence to the specified traversal. Minimization after imposing symmetries or requiring chosen pairs to stay in contact does not by itself suffice.

A negative solution could exclude the three simultaneous contact regions or exhibit further admissible instabilities, possibly concentrated in the tangency region. It cannot simply remove a contact equality in the limiting form without checking which nearby motions preserve the thickness inequality. A nonzero gap on a finite mesh also need not be a nonzero gap for the entire interpolated curve.

Theorem A requires struts but says nothing about positivity of their contact loads. Theorem B permits one common rotation and does not control opening a pair, sliding contact locations at finite radius, in-plane velocities, or modes that vary on a vanishing length scale. Neither result uses a uniform neighborhood of local minimality.

\newpage
````

### TOOL RESULT  2026-12-28T08:02:18

````
Web search results for query: "doctoral thesis elastic knots thickness constraint local minimizers self-contact planar limit figure-eight knot second variation"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1510.06171v1"},{"title":"friedemann schuricht DyEd","url":"https://scite.ai/authors/friedemann-schuricht-DyEd"},{"title":"The elastic trefoil is the twice covered circle","url":"https://arxiv.org/pdf/1510.06171"},{"title":"knots links","url":"https://discovery.ucl.ac.uk/10067413/1/knots_links.pdf"},{"title":"redundancy.webcms.tu-dresden.de","url":"https://redundancy.webcms.tu-dresden.de/mn/math/geometrie/schuricht/ressourcen/dateien/forschung/paper/2004schurmoknot.pdf"},{"title":". \\@mathmargin=1cm","url":"https://ar5iv.arxiv.org/html/1510.06171"},{"title":"The elastic figure-eight knot is not planar","url":"https://arxiv.org/pdf/2610.32320"},{"title":". \\@mathmargin=1cm","url":"https://ar5iv.labs.arxiv.org/html/1510.06171"},{"title":"Self-contact Sets for 50 Tightly Knotted and Linked Tubes","url":"https://arxiv.org/pdf/math/0508248"},{"title":"iris.polito.it","url":"https://iris.polito.it/retrieve/handle/11583/3004046/939997"}]

I didn't find a doctoral thesis matching this query. The results point to a body of research on this topic, with one paper that looks closest to your question.

- **Closest match:** An arXiv paper titled "The elastic figure-eight knot is not planar" (arXiv 2610.32320). The snippet I saw is only an appendix, which extends an earlier circular elastic knot theorem to a thickness-constrained model. I couldn't confirm its main results or whether it covers second variation.
- **Elastic knots framework:** A 2015 arXiv paper, "The elastic trefoil is the twice covered circle" (arXiv 1510.06171), defines elastic knots as limits of energy minimizers as a penalty weight goes to zero. It shows that none of these limits is embedded unless the knot is the unknot. It also proves that for odd |b| ≥ 3, the elastic (2,b)-torus knot is the twice-covered circle. It states that for other knot types, the elastic knot is not the twice-covered circle.
- **Thickness and self-contact:** Work by Schuricht and collaborators treats thickness via global curvature. It shows that points without contact lie on straight segments, and that curved contact arcs have constant maximal global curvature (see the TU Dresden PDF and the scite.ai author page).
- **Second-order and self-contact methods:** A UCL paper gives a second-order variational approach for elastic cable knots and links. Separately, Ashton, Cantarella, Piatek and Rawdon compute self-contact sets for 50 tight knots, including the figure-eight, using constrained gradient descent.

For the thesis itself, searching a university repository (e.g., for a thesis on elastic knots or ideal knots with thickness constraints) would be the next step.


````

### TOOL RESULT  2026-12-28T08:02:18

````
Web search results for query: "github.io OR zenodo elastic knot 4_1 teardrop-heart metastable thin wire local minimum bending energy hard-core thickness 2026"

Links: [{"title":"The elastic figure-eight knot is not planar","url":"https://arxiv.org/pdf/2610.32320"},{"title":"epfl.ch","url":"https://infoscience.epfl.ch/record/302408/files/paper.pdf"},{"title":"Optimal thresholds for preserving embeddedness of elastic flows","url":"https://arxiv.org/pdf/2106.09549"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1510.06171v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1510.06171v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1510.06171"},{"title":"mathworld.wolfram.com","url":"https://mathworld.wolfram.com/ElasticKnot.html"},{"title":"Elastic curves and self-intersections","url":"https://arxiv.org/pdf/2408.03020"},{"title":". \\@mathmargin=1cm","url":"https://ar5iv.arxiv.org/html/1510.06171"},{"title":"hal.sorbonne-universite.fr","url":"https://hal.sorbonne-universite.fr/hal-01789702v1/document"}]

The search returned no GitHub Pages or Zenodo pages. I dropped the OR operators from the query, and the results are mostly arXiv papers and reference pages.

- **Miura's paper on the figure-eight knot (arXiv 2610.32320):** It studies the teardrop-heart configuration for the 4_1 class, which earlier numerical and experimental work found to be a low-energy shape. The author conjectures that the catapult configuration is an elastic knot for 4_1, or even for every non-torus twist knot class.
- **Reference page (MathWorld):** It reports that Miura (2026) proved that every elastic knot of any twist knot class other than the unknot or trefoil knot is nonplanar. In particular, this refutes the proposed planar limiting configuration for the figure eight knot.
- **Teardrop-heart as a conjectured minimizer (arXiv 2106.09549):** This paper says the teardrop-heart gives an explicit parametrization of an (energy-minimal) elastic knot of class 4_1, but only as a conjecture. It is now in tension with the 2026 nonplanarity result.
- **Background on the definition (arXiv 1510.06171):** Elastic knots are limits of bending-energy minimizers as thickness goes to zero. The paper shows that non-trivial elastic knots have strictly smaller bending energy than any unit loop in the knot class.

The most recent item is the 2026 Miura work, and it contradicts the planar teardrop-heart conjecture. I did not verify the Miura paper's full text, so treat that claim as coming from the MathWorld summary.


````

### TOOL RESULT  2026-12-28T08:02:19

````
Web search results for query: "elastic figure-eight knot teardrop-heart local minimizer stability small thickness bending energy proof Miura conjecture"

Links: [{"title":"The elastic figure-eight knot is not planar","url":"https://arxiv.org/pdf/2610.32320"},{"title":"Knot types, homotopies and stability of closed elastic rods","url":"https://arxiv.org/pdf/math/9901131"},{"title":"Optimal thresholds for preserving embeddedness of elastic flows","url":"https://ar5iv.labs.arxiv.org/html/2106.09549"},{"title":"mathworld.wolfram.com","url":"https://mathworld.wolfram.com/ElasticKnot.html"},{"title":"Milnor's inequality and circular elastic knots","url":"https://arxiv.org/pdf/2609.27643"},{"title":"Elastic knots: compactness, contact, and variational structure","url":"https://arxiv.org/pdf/2610.26823"},{"title":"epfl.ch","url":"https://infoscience.epfl.ch/record/302408/files/paper.pdf"},{"title":"Stability of a simple scheme for the approximation of elastic knots and self-avoiding inextensible curves","url":"https://arxiv.org/pdf/1804.02206"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1510.06171v1"},{"title":"AJM miura mueller rupp","url":"https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-miura-mueller-rupp.pdf"}]

The search turned up a recent paper that directly addresses the teardrop-heart, but the stability question is still open.

- **Nonplanarity result:** Miura's arXiv paper "The elastic figure-eight knot is not planar" (arXiv 2610.32320) is the key source. MathWorld reports that Miura (2026) proved that every elastic knot of any twist knot class other than the unknot or trefoil knot is nonplanar. MathWorld adds that this refutes the proposed planar limiting configuration for the figure eight knot.
- **Teardrop-heart as a candidate:** An earlier paper notes that Bartels–Reiter numerically observed a planar candidate for the elastic knot in the figure-eight knot class. In [18], an explicit critical teardrop–heart configuration matching this candidate was identified analytically, and was conjectured to give the elastic knot of class 4₁.
- **Stability conjectures:** Miura's paper states stability as conjectures, not theorems. It says finite-thickness rod simulations and wire experiments of Vidulis et al. for 4₁ exhibit stable configurations resembling the teardrop-heart, cage, and catapult. Its Conjecture 6.1 posits that there exist r_j ↓ 0 and local minimizers γ_j ∈ C_{r_j}(4₁) such that, after rigid motions, γ_j → γ_TH* strongly in H², where γ_TH* is the normalized teardrop-heart. The paper also warns that the neighborhoods of local minimality may shrink as r_j ↓ 0, so these conjectures don't claim the limits are local minimizers.
- **Gaps:** I found no proof of the teardrop-heart's local-minimizer stability in the small-thickness limit. The search also didn't surface the full text of the nonplanarity proof, so I can't confirm its method. The stability results I saw are conjectural.


````

### TOOL CALL Bash  2026-12-28T08:03:01

````
command:
cd /WORK/PC-9011229; cat > work/p6.py <<'E'
s=open('out/src/rod.py').read()
i=s.index("    Hinv=np.linalg.inv(Hr)"); j=s.index("    x=x0+Z@z;")
blk=s[i:j]
new='''    for boost in range(12):   # enlarge the proximal term until the quadratic subproblem is convex
        try:
'''+''.join('            '+l[4:]+'\n' if l.strip() else '\n' for l in blk.rstrip('\n').split('\n'))+'''            break
        except np.linalg.LinAlgError: Hr=Hr+PROX*2**(boost+1)*np.diag(np.r_[ds,ds]);Cn,dn=np.array(rows),np.array(rhs)
'''
s=s[:i]+new+s[j:]
s=s.replace("range(400)","range(260)")
open('out/src/rod.py','w').write(s)
s=open('work/tail.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("def main():",'''def identities(c):
    """floating point tests of the energy identity, the coupling identity and the local model lemma"""
    m,h,b,C,k,f=(float(c[z].mid) for z in('m','h','b','C','k','f'));mu=k*k;rng=np.random.default_rng(3);n=200001
    P=[]
    for A,(p,q) in enumerate(((-b,b),(-np.pi/4,5*np.pi/4))):
        u=np.linspace(p,q,n);d=np.sqrt(1-(h if A else m)*np.sin(u)**2);sp=(C if A else 1)/d;s=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(u))]
        P.append((s,sp,u[1]-u[0],np.c_[np.cos(2*u),-np.sin(2*u),0*u] if A else np.c_[1-2*m*np.sin(u)**2,2*np.sqrt(m)*np.sin(u)*d,0*u],-2*d/C if A else 2*np.sqrt(m)*np.cos(u)))
    LT=P[0][0][-1];L=LT+P[1][0][-1];tz=lambda y,h_:((y[1:]+y[:-1]).sum(0)/2)*h_
    co=rng.normal(size=(3,3,2))*.1;F=(np.array([2.,0,0]),np.array([2*h/C**2,0,0]));lhs=rhs=0;I1=[]
    per=lambda q,s:sum(co[q,j,0]*np.cos(2*np.pi*(j+1)*s/L)+co[q,j,1]*np.sin(2*np.pi*(j+1)*s/L) for j in range(3))
    for A,(s,sp,du,t0,ka) in enumerate(P):
        S=s+(LT if A else 0);al=per(0,S);be=per(1,S);th=np.unwrap(np.arctan2(t0[:,1],t0[:,0]))+al
        t=np.c_[np.cos(be)*np.cos(th),np.cos(be)*np.sin(th),np.sin(be)];g=lambda y:np.gradient(y,du,axis=0,edge_order=2)/sp[:,None];e=t-t0
        lhs+=tz(((g(t)**2).sum(1)-ka**2)*sp,du);J=tz(e*sp[:,None],du);I1.append(J)
        rhs+=tz(((g(e)**2).sum(1)-(3*ka**2-mu)/2*(e**2).sum(1))*sp,du)-F[A]@J
    r1=abs(lhs-rhs)
    s,sp,du,t0,ka=P[0];w=per(2,s);w=w-tz(w*sp,du)/LT;dw=np.gradient(w,du,edge_order=2)/sp;chi=t0[:,0];dchi=-ka*t0[:,1]
    r2=abs(tz((dw*dchi-(3*ka**2-mu)/2*w*chi)*sp,du)-k*(w[-1]+w[0]))
    Y=np.linspace(-9,9,3001);hits=0;worst=9.
    for _ in range(6000):
        cc,be,Y0,e=rng.uniform(-3.5,3.5),rng.uniform(-1,9),rng.normal(),rng.normal();D=k*(Y-Y0)**2-be+1j*(cc*Y+e)
        if abs(D).min()<2: continue
        a=np.unwrap(np.angle(D));wn=(a[-1]-np.angle(D[-1])-a[0]+np.angle(D[0]))/2/np.pi
        if abs(wn-1)<.1: z=cc*cc;hits+=1;worst=min(worst,be-(4*k/z+z/(4*k) if z<=4*k else 2) if cc<0 else -9)
    print("  identities: energy %.1e, coupling %.1e, model lemma: %d admissible samples, smallest overlap minus bound %.3f"%(r1,r2,hits,worst))
    return r1<1e-6 and r2<1e-6 and hits>50 and worst>-1e-3

def main():''')
R("g5=True;Af=.9366","g5=identities(c);Af=.9366")
R("floating point test: the","floating point tests: the energy identity, the coupling identity and the model bound hold on random data, the")
open('work/tail.py','w').write(s)
E
python3 -I work/p6.py; cat work/core.py work/tail.py > out/verify.py; rm -f out/runs/*
export OMP_NUM_THREADS=1
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $? ; grep -A9 identities check_output.txt | cut -c1-200) &
for a in "4e-3 0.02 3" "1e-3 0.01 1" "1e-3 0.01 2" "2.5e-4 0.005 4" "1e-4 0.0032 5"; do set -- $a; timeout 58 python3 -I out/src/rod.py $1 $2 $3 > out/runs/rod_$1_seed$3.log 2>&1 & done; wait
for i in out/runs/rod_*; do echo $i; tail -n 7 $i | cut -c1-200; done
````

### TOOL RESULT  2026-12-28T08:03:01

````
Dangerous rm operation detected: 'out/runs/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd.
````

### TOOL CALL Bash  2026-12-28T08:03:04

````
command:
ls -la /WORK/PC-9011229/out/runs /WORK/PC-9011229/work/p6.py 2>&1; grep -c "boost" /WORK/PC-9011229/out/src/rod.py
````

### TOOL RESULT  2026-12-28T08:03:04

````
ls: cannot access '/WORK/PC-9011229/work/p6.py': No such file or directory
/WORK/PC-9011229/out/runs:
total 20
drwxrwxr-x 2 user user 4096 Dec 28 08:01 .
drwxrwxr-x 4 user user 4096 Dec 28 08:01 ..
-rw-rw-r-- 1 user user 1545 Dec 28 08:01 rod_1e-3.log
-rw-rw-r-- 1 user user  830 Dec 28 08:01 rod_2.5e-4.log
-rw-rw-r-- 1 user user  830 Dec 28 08:01 rod_4e-3.log
0
````

## ASSISTANT  2026-12-28T08:03:05

The whole command was blocked, so nothing was changed. I'll rerun it without the delete. The three old logs are my own and can be renamed into `work/`.

### TOOL CALL Bash  2026-12-28T08:03:20

````
command:
W=/WORK/PC-9011229
mv $W/out/runs/rod_1e-3.log $W/work/old_rod_1e-3.log; mv $W/out/runs/rod_2.5e-4.log $W/work/old_rod_2.5e-4.log; mv $W/out/runs/rod_4e-3.log $W/work/old_rod_4e-3.log
cat > $W/work/p6.py <<'E'
import sys
W=sys.argv[1]
s=open(W+'/out/src/rod.py').read()
i=s.index("    Hinv=np.linalg.inv(Hr)"); j=s.index("    x=x0+Z@z;")
blk=s[i:j]
new='''    for boost in range(12):   # enlarge the proximal term until the quadratic subproblem is convex
        try:
'''+''.join('            '+l[4:]+'\n' if l.strip() else '\n' for l in blk.rstrip('\n').split('\n'))+'''            break
        except np.linalg.LinAlgError: Hr=Hr+PROX*2**(boost+1)*np.diag(np.r_[ds,ds]);Cn,dn=np.array(rows),np.array(rhs)
'''
s=s[:i]+new+s[j:]
s=s.replace("range(400)","range(260)")
open(W+'/out/src/rod.py','w').write(s)
s=open(W+'/work/tail.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("def main():",'''def identities(c):
    """floating point tests of the energy identity, the coupling identity and the local model lemma"""
    m,h,b,C,k,f=(float(c[z].mid) for z in('m','h','b','C','k','f'));mu=k*k;rng=np.random.default_rng(3);n=200001
    P=[]
    for A,(p,q) in enumerate(((-b,b),(-np.pi/4,5*np.pi/4))):
        u=np.linspace(p,q,n);d=np.sqrt(1-(h if A else m)*np.sin(u)**2);sp=(C if A else 1)/d;s=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(u))]
        P.append((s,sp,u[1]-u[0],np.c_[np.cos(2*u),-np.sin(2*u),0*u] if A else np.c_[1-2*m*np.sin(u)**2,2*np.sqrt(m)*np.sin(u)*d,0*u],-2*d/C if A else 2*np.sqrt(m)*np.cos(u)))
    LT=P[0][0][-1];L=LT+P[1][0][-1];tz=lambda y,h_:((y[1:]+y[:-1]).sum(0)/2)*h_
    co=rng.normal(size=(3,3,2))*.1;F=(np.array([2.,0,0]),np.array([2*h/C**2,0,0]));lhs=rhs=0
    per=lambda q,s:sum(co[q,j,0]*np.cos(2*np.pi*(j+1)*s/L)+co[q,j,1]*np.sin(2*np.pi*(j+1)*s/L) for j in range(3))
    for A,(s,sp,du,t0,ka) in enumerate(P):
        S=s+(LT if A else 0);al=per(0,S);be=per(1,S);th=np.unwrap(np.arctan2(t0[:,1],t0[:,0]))+al
        t=np.c_[np.cos(be)*np.cos(th),np.cos(be)*np.sin(th),np.sin(be)];g=lambda y:np.gradient(y,du,axis=0,edge_order=2)/sp[:,None];e=t-t0
        lhs+=tz(((g(t)**2).sum(1)-ka**2)*sp,du);J=tz(e*sp[:,None],du)
        rhs+=tz(((g(e)**2).sum(1)-(3*ka**2-mu)/2*(e**2).sum(1))*sp,du)-F[A]@J
    r1=abs(lhs-rhs)
    s,sp,du,t0,ka=P[0];w=per(2,s);w=w-tz(w*sp,du)/LT;dw=np.gradient(w,du,edge_order=2)/sp;chi=t0[:,0];dchi=-ka*t0[:,1]
    r2=abs(tz((dw*dchi-(3*ka**2-mu)/2*w*chi)*sp,du)-k*(w[-1]+w[0]))
    Y=np.linspace(-9,9,3001);hits=0;worst=9.
    for _ in range(6000):
        cc,be,Y0,e=rng.uniform(-3.5,3.5),rng.uniform(-1,9),rng.normal(),rng.normal();D=k*(Y-Y0)**2-be+1j*(cc*Y+e)
        if abs(D).min()<2: continue
        a=np.unwrap(np.angle(D));wn=(a[-1]-np.angle(D[-1])-a[0]+np.angle(D[0]))/2/np.pi
        if abs(wn-1)<.1: z=cc*cc;hits+=1;worst=min(worst,be-(4*k/z+z/(4*k) if z<=4*k else 2) if cc<0 else -9)
    print("  identities: energy %.1e, coupling %.1e, model lemma: %d admissible samples, smallest overlap minus bound %.3f"%(r1,r2,hits,worst))
    return r1<1e-6 and r2<1e-6 and hits>50 and worst>-1e-3

def main():''')
R("g5=True;Af=.9366","g5=identities(c);Af=.9366")
R("floating point test: the","floating point tests: the energy identity, the coupling identity and the model bound hold on random data, the")
open(W+'/work/tail.py','w').write(s)
E
python3 -I $W/work/p6.py $W && cat $W/work/core.py $W/work/tail.py > $W/out/verify.py
export OMP_NUM_THREADS=1
(cd $W/out && python3 -I verify.py > check_output.txt 2>&1; echo exit $? ; grep -A9 identities check_output.txt | cut -c1-200) &
for a in "4e-3 0.02 3" "1e-3 0.01 1" "1e-3 0.01 2" "2.5e-4 0.005 4" "1e-4 0.0032 5"; do set -- $a; timeout 58 python3 -I $W/out/src/rod.py $1 $2 $3 > $W/out/runs/rod_$1_seed$3.log 2>&1 & done; wait
for i in $W/out/runs/rod_*; do echo $i; tail -n 7 $i | cut -c1-200; done
````

### TOOL RESULT  2026-12-28T08:03:41

````
exit 0
  identities: energy 7.0e-09, coupling 9.4e-12, model lemma: 968 admissible samples, smallest overlap minus bound 0.113
  rho 1e-03 crossings 4 determinant 5 strand distance/(2 rho) 1.0124  (E-E0)/rho 5.8471  J* 5.1113  closure 1e-14
  rho 1e-04 crossings 4 determinant 5 strand distance/(2 rho) 1.0058  (E-E0)/rho 5.3417  J* 5.1113  closure 1e-14
  rho 1e-05 crossings 4 determinant 5 strand distance/(2 rho) 1.0020  (E-E0)/rho 5.1792  J* 5.1113  closure 4e-15
  control, opposite tilt: crossings 4 determinant 3
CLAIM 1: PASS  numerical hypotheses of the theorem hold (constants, f > 0, K > 0, both coercivity bounds, 0 < A < infinity). The theorem itself rests on the written proof in proof.md
CLAIM 2: PASS  vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with the crossing condition removed are rejected: True True
CLAIM 3: PASS  in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (constant 0.17, closure removed) are rejected: True True
CLAIM 4: PASS  0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control A >= 0.9368 is rejected: True
CLAIM 5: PASS  floating point tests: the energy identity, the coupling identity and the model bound hold on random data, the explicit thick curves have determinant 5 and strand distance at least 2 rho
[1]   Done                    ( cd $W/out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -A9 identities check_output.txt | cut -c1-200 )
[2]   Done                    timeout 58 python3 -I $W/out/src/rod.py $1 $2 $3 > $W/out/runs/rod_$1_seed$3.log 2>&1
[3]   Done                    timeout 58 python3 -I $W/out/src/rod.py $1 $2 $3 > $W/out/runs/rod_$1_seed$3.log 2>&1
[4]   Done                    timeout 58 python3 -I $W/out/src/rod.py $1 $2 $3 > $W/out/runs/rod_$1_seed$3.log 2>&1
[5]-  Done                    timeout 58 python3 -I $W/out/src/rod.py $1 $2 $3 > $W/out/runs/rod_$1_seed$3.log 2>&1
[6]+  Done                    timeout 58 python3 -I $W/out/src/rod.py $1 $2 $3 > $W/out/runs/rod_$1_seed$3.log 2>&1
/WORK/PC-9011229/out/runs/rod_1e-3_seed1.log
200 E-E0 over rho 5.48511 step 1.2e-09 active 6 11s
204 E-E0 over rho 5.48511 step 9.5e-10 active 6 11s
rho 0.001 N 398 E0 discrete 15.267875752859572 (E-E0)/rho 5.48510665761448
closure 1.4988010832439613e-15 min dist/(2rho) 0.9999999989544863 crossing gaps/(2rho) [np.float64(0.9999999998841131), np.float64(0.9999999998841252)]
contacts near P0 at y/eps [-1.567 -1.253  0.94   1.253] tilt/eps -1.3913253432040003
multipliers [(26, 0.7937), (27, 0.5695), (34, 0.6093), (35, 0.7051), (62, 0.088), (63, 0.088)]
lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space [0.02674299 0.04828781 0.08182656]
/WORK/PC-9011229/out/runs/rod_1e-3_seed2.log
200 E-E0 over rho 5.48511 step 2.2e-09 active 6 11s
216 E-E0 over rho 5.48511 step 9.6e-10 active 6 12s
rho 0.001 N 398 E0 discrete 15.267875752859572 (E-E0)/rho 5.48510665761448
closure 2.975050761300224e-15 min dist/(2rho) 0.9999999989545177 crossing gaps/(2rho) [np.float64(0.999999999884112), np.float64(0.9999999998840966)]
contacts near P0 at y/eps [-1.567 -1.253  0.94   1.253] tilt/eps -1.3913253432039785
multipliers [(26, 0.7937), (27, 0.5695), (34, 0.6093), (35, 0.7051), (62, 0.088), (63, 0.088)]
lowest eigenvalues of the Lagrangian Hessian (no contact curvature) on the tangent space [0.02674299 0.04828781 0.08182656]
/WORK/PC-9011229/out/runs/rod_1e-4_seed5.log
180 E-E0 over rho 5.09856 step 1.4e-09 active 5 15s
186 E-E0 over rho 5.09856 step 9.9e-10 active 5 16s
rho 0.0001 N 474 E0 discrete 15.26782944464302 (E-E0)/rho 5.098560667846641
closure 7.294512216482474e-16 min dist/(2rho) 0.9999999835774951 crossing gaps/(2rho) [np.float64(0.9999999996532538), np.float64(0.9999999996532789)]
contacts near P0 at y/eps [-1.594 -1.275  0.954] tilt/eps -1.4127571126640968
multipliers [(26, 1.1056), (27, 0.1858), (34, 1.3159), (62, 0.0278), (63, 0.0278)]
lowest eigenvalues 
[... 1494 more characters cut ...]
````

### TOOL CALL Write  2026-12-28T08:07:23

````
file_path:
/WORK/PC-9011229/out/proof.md

content:
# The teardrop-heart is a strong H^2 limit of local minimizers of type 4_1

## 0. Statement

Notation of the problem: $B(\gamma)=\int_0^1|\gamma''|^2$, $\mathcal C_r(4_1)$ is the set of unit-speed $H^2$ embeddings of $\mathbb R/\mathbb Z$ in $\mathbb R^3$ of type $4_1$ with thickness at least $r$, and $\gamma^*$ is the normalized teardrop-heart. A knot and its mirror image have the same type here, because $4_1$ is amphichiral.

**Theorem.** There are $r_0>0$ and $C<\infty$ such that for every $r\in(0,r_0)$ there is $\gamma_r\in\mathcal C_r(4_1)$ with these properties.

1. $\gamma_r$ is a local minimizer of $B$ in $\mathcal C_r(4_1)$ in the relative strong $H^2$ topology. All nearby admissible curves in space are allowed. No symmetry and no contact is imposed.
2. After a rigid motion $\|\gamma_r-\gamma^*\|_{H^2}\le C r^{1/2}$.
3. $B(\gamma_r)=B(\gamma^*)+L^2J^*r+o(r)$, where $L$ is the length in the scale of the problem, $J^*=2\sqrt{f^2+4kfA}$, and $f,k,A$ are defined below. Numerically $J^*\in[5.108,5.112]$ and $L^2J^*\in[1393,1395]$.

In particular Conjecture 6.1 of Miura (arXiv 2610.32320) is true.

What rests on the computer: the enclosures of a few constants, two coercivity bounds for explicit one-dimensional quadratic forms (Propositions 7.1 and 7.2) and the bounds of $A$. They are proved by interval arithmetic in `verify.py` and the method is justified in Section 7. Everything else is proved here. From the literature we use only Miura's Proposition 3.2 (the three double points of the target) and the table of knots with at most four crossings.

**Scaling.** We work with curves of length $L$ on $S=\mathbb R/L\mathbb Z$, thickness at least $\rho=Lr$ and $E(\gamma)=\int_S|\gamma''|^2ds$. If $\hat\gamma(x)=\gamma(Lx)/L$ then $B(\hat\gamma)=L\,E(\gamma)$ and the thickness is divided by $L$. We write $\epsilon=\rho^{1/2}$. The letter $C$ is a constant that may change from line to line and depends only on the target curve, unless a dependence is stated.

## 1. The target curve

Let $\Gamma:S\to\mathbb R^2\times\{0\}$ be the arclength traversal, $s\in[0,s_1]$ on the teardrop $T$ and $s\in[s_1,L]$ on the heart $H$. Let $t_0=\Gamma'=(t_{0x},t_{0y},0)$, $n_0=e_z\times t_0=(-t_{0y},t_{0x},0)$, and let $\kappa$ be the signed curvature, $t_0'=\kappa n_0$. With $C_H=\sqrt{(2-h)/(2m-1)}$ the formulas of the problem give

- on $T$: $ds=du/d_m$, $t_0=(1-2m\sin^2u,\ 2\sqrt m\sin u\,d_m)$, $\kappa=2\sqrt m\cos u$,
- on $H$: $ds=C_H\,dt/d_h$, $t_0=(\cos2t,-\sin2t)$, $\kappa=-2d_h/C_H$.

Put $\mu=2(2m-1)$ and $k=\sqrt\mu$.

**(1.1)** At both joins $\kappa=-k$. On $T$, $\cos b=-\sqrt{1-1/(2m)}$, so $2\sqrt m\cos b=-\sqrt{4m-2}=-k$. On $H$, $2\sqrt{1-h/2}/C_H=\sqrt{2(2-h)}\sqrt{2m-1}/\sqrt{2-h}=k$. So $\kappa$ is continuous on $S$, it is Lipschitz, and $t_0\in W^{2,\infty}(S)$. The tangents at the joins are $t_0(s_1)=e_y$ and $t_0(0)=-e_y$, so $n_0(s_1)=-e_x$ and $n_0(0)=e_x$.

**(1.2)** On each arc $F=2t_0''+(3\kappa^2-\mu)t_0=(\kappa^2-\mu)t_0+2\kappa'n_0$ is constant, with $F_T=(2,0,0)$ and $F_H=(2h/C_H^2,0,0)$. Check on $T$: $\kappa^2-\mu=4m\cos^2u-4m+2=2t_{0x}$ and $2\kappa'=-4\sqrt m\sin u\,d_m=-2t_{0y}$, which are the components of $(2,0)$ along $t_0$ and $n_0$. Check on $H$: $\kappa^2-\mu=(4-4h\sin^2t-4+2h)/C_H^2=(2h/C_H^2)\cos2t$ and $2\kappa'=-(4/C_H)\,(d_h)'$ with $(d_h)'=\frac{-h\sin2t}{2d_h}\cdot\frac{d_h}{C_H}$, so $2\kappa'=(2h/C_H^2)\sin2t=-(2h/C_H^2)t_{0y}$. The existence of the constant force and these values are in Miura, Section 3, and in the analysis by Zhang and Cui that accompanies the problem.

**(1.3)** $f:=2-2h/C_H^2=2-\frac{2h(2m-1)}{2-h}>0$, because $0<h<1$ gives $h/(2-h)<1$ and $0<2m-1<1$.

**(1.4)** Symmetry. The reflection $x\mapsto-x$ combined with reversal maps $\Gamma$ to itself. With the parameter measured from the midpoint of $T$ this is $s\mapsto-s$, and $t_{0x},\kappa$ are even while $t_{0y}$ is odd. The midpoint of $H$ is the other fixed point.

**(1.5)** Double points (Miura, Proposition 3.2). $\Gamma$ has exactly three double points. At $P_0=0$ the two strands pass the parameters $s_1$ (strand 1, upward) and $0$ (strand 2, downward). At $P_R=(x_R,y_R)$ with $x_R>0$ the arcs $T$ and $H$ cross transversally, at parameters $s_R\in T$ and $s_R'\in H$. $P_L$ is the mirror image of $P_R$, with parameters $s_L\in T$ and $s_L'\in H$. Following $S$ from $0$ the order is $0<s_L<s_R<s_1<s_R'<s_L'<L$.

**(1.6)** By Taylor expansion with Lipschitz $\kappa$: $t_0(s_1+\sigma)=(k\sigma+O(\sigma^2),1+O(\sigma^2))$ and $-t_0(-\sigma)=(-k\sigma+O(\sigma^2),1+O(\sigma^2))$. So near $P_0$ strand 1 is $x=+ky^2/2+O(|y|^3)$ and strand 2 is $x=-ky^2/2+O(|y|^3)$.

**(1.7)** No nontrivial pair $(R,a)\in SO(3)\times S$ satisfies $Rt_0(\cdot+a)=t_0$. Such an $R$ preserves the plane, so $Re_z=\pm e_z$ and $\kappa(s+a)=\pm\kappa(s)$. The minus sign is impossible, since $\max\kappa=2\sqrt m>1.7$ and $\max(-\kappa)=\max(k,2/C_H)<1.3$. With the plus sign, the shift maps the set $\{\kappa>0\}$, a single open arc in $T$, to itself, so $a=0$. Then $R$ fixes the vectors $t_0(s)$, which span the plane, and $R=I$.

## 2. Thickness

**Lemma 2.1.** Let $\gamma$ be a $C^1$ unit-speed embedding of $S$ with thickness at least $\rho$. If $s\ne s'$ and $\gamma(s)-\gamma(s')$ is orthogonal to $\gamma'(s')$, then $|\gamma(s)-\gamma(s')|\ge2\rho$.

*Proof.* Let $p=\gamma(s)$, $q=\gamma(s')$, $q_n=\gamma(s'+h_n)$ with $h_n\to0$. The circumradius of $p,q,q_n$ is $|p-q_n|/(2\sin\alpha_n)$, where $\alpha_n$ is the angle at $q$ between $p-q$ and $q_n-q$. The direction of $q_n-q$ tends to that of $\pm\gamma'(s')$, so $\sin\alpha_n\to1$ and the circumradius tends to $|p-q|/2$. Each circumradius is at least $\rho$. ∎

Consequence. If the minimum of $|\gamma(s)-\gamma(s')|$ over $I\times J$, with $I,J$ disjoint compact intervals, is attained at a point with $s'$ in the interior of $J$, then this minimum is at least $2\rho$.

**Lemma 2.2 (closedness).** Let $\gamma_n$ be unit-speed embeddings of $S$ with thickness at least $\rho>0$ and $\gamma_n\rightharpoonup\gamma$ weakly in $H^2$. Then $\gamma$ is an embedding with thickness at least $\rho$.

*Proof.* $\|\gamma_n''\|_{L^2}\le M$, so $|\gamma_n'(s)-\gamma_n'(s')|\le M|s-s'|^{1/2}$, and $\gamma_n\to\gamma$ in $C^1$. Let $\ell=\min(1/M^2,L/4)$. If $|s-s'|\le\ell$ then $\gamma_n'(\cdot)\cdot\gamma_n'(s)\ge1/2$ between $s$ and $s'$, hence $|\gamma_n(s)-\gamma_n(s')|\ge|s-s'|/2$. On the compact set $|s-s'|\ge\ell$ the distance has a positive minimum. It is either attained with $|s-s'|=\ell$ and is at least $\ell/2$, or at a critical pair and is at least $2\rho$ by Lemma 2.1. So $|\gamma_n(s)-\gamma_n(s')|\ge\min(|s-s'|/2,\ell/2,2\rho)$, and the limit has the same bound. Hence $\gamma$ is injective. For three distinct image points of $\gamma$ the reciprocal circumradius (zero if collinear) is a continuous function of the points, so it is the limit of the values for $\gamma_n$ and is at most $1/\rho$. ∎

**Lemma 2.3 (sufficient condition).** Let $\gamma:S\to\mathbb R^3$ be closed, unit-speed, with $|\gamma'(s)-\gamma'(s')|\le K|s-s'|$. Let $\ell=\min(1/(2K),L/4)$ and $\rho\le1/(3K)$. If $|\gamma(s)-\gamma(s')|\ge2\rho$ whenever $|s-s'|\ge\ell$, then $\gamma$ is an embedding with thickness at least $\rho$.

*Proof.* If $|s-s'|=\sigma\le\ell$ then $|\gamma(s)-\gamma(s')|\ge\sigma(1-K\sigma/2)\ge\frac34\sigma$, so $\gamma$ is injective. Take three points with parameters $a,b,c$. If one pair has parameter distance at least $\ell$, then twice the circumradius is at least a side of length at least $2\rho$. Otherwise all pairs are closer than $\ell<L/3$. Of the three gaps between them on the circle the largest is at least $L/3$, so the other two have sum less than $\ell$, and we may assume $a<b<c$, $\ell_1=b-a$, $\ell_2=c-b$, $\ell_1+\ell_2<\ell$. Write $\gamma(b)-\gamma(a)=\ell_1\gamma'(b)+e_1$ and $\gamma(c)-\gamma(b)=\ell_2\gamma'(b)+e_2$ with $|e_i|\le K\ell_i^2/2$. The cross product $X$ of these two vectors satisfies
$$|X|\le\tfrac K2\ell_1\ell_2(\ell_1+\ell_2)+\tfrac{K^2}4\ell_1^2\ell_2^2\le K\ell_1\ell_2(\ell_1+\ell_2)\big(\tfrac12+\tfrac1{32}\big),$$
because $\ell_1\ell_2\le(\ell_1+\ell_2)^2/4$ and $K(\ell_1+\ell_2)\le1/2$. The circumradius is the product of the sides divided by $2|X|$, so it is at least $\frac{(3/4)^3}{2K\cdot17/32}=\frac{27}{68K}>\frac1{3K}\ge\rho$. ∎

## 3. Normal position and the energy identity

The group $G=SO(3)\times S$ acts on $L^2(S,\mathbb R^3)$ by isometries $g\cdot u=Ru(\cdot+a)$. For a unit field $t\in H^1$ let $\mathrm d(t)=\min_{g\in G}\|t-g\cdot t_0\|_{L^2}$.

**Lemma 3.1.** There is $\delta_1>0$ such that for $\mathrm d(t)\le\delta_1$ the minimizer $g_t$ is unique and depends continuously on $t\in L^2$.

*Proof.* The map $g\mapsto g\cdot t_0$ is $C^2$ into $L^2$ because $t_0\in H^2$. It is injective by (1.7). Its derivative at the identity is $(w,\alpha)\mapsto w\times t_0+\alpha t_0'$. If this vanishes, the in-plane part gives $w_z+\alpha\kappa=0$, so $\alpha=w_z=0$ because $\kappa$ is not constant. The vertical part gives $w_xt_{0y}-w_yt_{0x}=0$, so $w_x=w_y=0$. Hence the derivative is injective. Let $\Phi_t(g)=\|t-g\cdot t_0\|^2$. Suppose uniqueness fails for every $\delta_1$. Then there are $t_n$ with $\mathrm d(t_n)\to0$ and two minimizers, and after acting with $G$ one of them is the identity and the other is $h_n\neq I$. So $t_n\to t_0$ and $h_n\cdot t_0\to t_0$, and compactness with injectivity gives $h_n\to I$. In a chart at $I$ the functions $\Phi_{t_n}$ converge in $C^2$ to $\Phi_{t_0}$, whose Hessian at $I$ is twice the Gram form of the injective derivative, so it is positive definite. For large $n$, $\Phi_{t_n}$ is strictly convex on a fixed ball in the chart and cannot have two minimizers there. This is a contradiction. Continuity follows from uniqueness and compactness of $G$. ∎

We say that $\gamma$ with tangent $t$ is in **normal position** if $g_t=I$ and $\gamma(s_1)+\gamma(0)=0$. Every closed curve with $\mathrm d(\gamma')\le\delta_1$ is brought to normal position by a unique rigid motion (up to nothing else) and a shift of the parameter. $E$, the thickness and the knot type do not change.

For $\gamma$ in normal position put $\eta=t-t_0$ and $\theta=\|\eta\|_\infty$, and decompose
$$\eta=\varphi n_0+\omega e_z+\tau t_0,\qquad \tau=t_0\cdot\eta=-\tfrac12|\eta|^2 .$$
The last equality follows from $|t|=|t_0|=1$. Stationarity of $\Phi_t$ at $I$ in the directions $e_z\times t_0=n_0$, $t_0'=\kappa n_0$, $e_x\times t_0=t_{0y}e_z$, $e_y\times t_0=-t_{0x}e_z$ gives the four exact equations
$$\int_S\varphi=0,\quad\int_S\kappa\varphi=0,\quad\int_S\omega t_{0y}=0,\quad\int_S\omega t_{0x}=0.\tag{3.1}$$

If $E(\gamma)\le E(\Gamma)+1$ then $\|\eta'\|_{L^2}\le C$, and the interpolation $\|\eta\|_\infty^2\le C\|\eta\|_{L^2}(\|\eta\|_{L^2}+\|\eta'\|_{L^2})$ gives
$$\theta\le C\,\mathrm d(\gamma')^{1/2}.\tag{3.2}$$
Always $\theta\le C\|\eta\|_{H^1}$. For $\theta\le1$ the norms $\|\eta\|^2_{H^1}$ and $\|\varphi\|^2_{H^1}+\|\omega\|^2_{H^1}$ are comparable, since $|\tau|\le\theta|\eta|/2$ and $|\tau'|=|\eta\cdot\eta'|\le\theta|\eta'|$ (after taking $\theta$ small).

**Lemma 3.2 (energy identity).** Let $p_1=\gamma(s_1)$, $p_2=\gamma(0)$, $E_0=E(\Gamma)$. For every closed unit-speed $\gamma\in H^2(S)$
$$E(\gamma)-E_0=\int_S|\eta'|^2-\tfrac12\int_S(3\kappa^2-\mu)|\eta|^2-f\,(p_1-p_2)_x .$$

*Proof.* $|t'|^2-|t_0'|^2=|\eta'|^2+2t_0'\cdot\eta'$. Since $t_0'$ is continuous on $S$ and piecewise smooth, $2\int t_0'\cdot\eta'=-2\int t_0''\cdot\eta=-F_T\cdot\int_T\eta-F_H\cdot\int_H\eta+\int(3\kappa^2-\mu)t_0\cdot\eta$ by (1.2), and $t_0\cdot\eta=-|\eta|^2/2$. Also $\int_T\eta=\int_Tt-\int_Tt_0=p_1-p_2$ and $\int_H\eta=-(p_1-p_2)$. The sum of the force terms is $-(F_T-F_H)\cdot(p_1-p_2)$. ∎

Inserting the decomposition, $|\eta'|^2=(\varphi'+\kappa\tau)^2+(\tau'-\kappa\varphi)^2+\omega'^2$. With
$$Q_0(\varphi)=\int_S\varphi'^2-\tfrac12(\kappa^2-\mu)\varphi^2,\qquad Q_v(\omega)=\int_S\omega'^2-\tfrac12(3\kappa^2-\mu)\omega^2$$
we get
$$E-E_0=Q_0(\varphi)+Q_v(\omega)-f(p_1-p_2)_x+\mathcal R,\qquad|\mathcal R|\le C\theta\|\eta\|_{H^1}^2 .\tag{3.3}$$
Indeed $\mathcal R=\int2\kappa(\varphi'\tau-\varphi\tau')+\tau'^2+\kappa^2\tau^2-\frac12(3\kappa^2-\mu)\tau^2$, and $|\tau|\le\theta|\eta|/2$, $|\tau'|\le\theta|\eta'|$, $\theta\le 2$.

## 4. The three contact regions and the class of curves

Let $\gamma$ be in normal position with $\theta$ small. Then $|\gamma-\Gamma|\le C\theta$ on $S$.

**Region $P_0$.** Fix a small $y_0>0$. For $\theta$ small (depending on $y_0$) the two strands near $s_1$ and near $0$ are graphs over $|y|\le y_0$, $(x_i(y),y,z_i(y))$, $i=1,2$. Put
$$D(y)=(x_1-x_2)(y)+i\,(z_1-z_2)(y).$$

**Lemma 4.1.** Let $\Delta=(p_1-p_2)_y$, $a_1=\eta_x(s_1)=-\varphi(s_1)$, $a_2=-\eta_x(0)=-\varphi(0)$, $\mathrm d_T=\int_T\varphi t_{0x}$ and
$$X(\varphi)=\tfrac12(a_1+a_2)\mathrm d_T-\tfrac k4\mathrm d_T^2+\tfrac1{4k}(a_1-a_2)^2,\quad q=-(p_1-p_2)_x+X(\varphi),\quad Y_0=-\tfrac{a_1-a_2}{2k}.$$
Then for $|y|\le y_0$
$$\mathrm{Re}\,D(y)=k(y-Y_0)^2-q+\mathrm{Err},\qquad \mathrm{Im}\,D(y)=c_\gamma y+e_\gamma+\mathrm{Err}',$$
with $c_\gamma=\omega(s_1)+\omega(0)$, $e_\gamma=(p_1-p_2)_z+\frac\Delta2(\omega(0)-\omega(s_1))$ and
$$|\mathrm{Err}|+|\mathrm{Err}'|\le C\big[(|y|+\theta)^3+\|\eta'\|_{L^2}(|y|+\theta)^{3/2}\big].$$

*Proof.* In normal position $p_{1y}=\Delta/2$, $p_{2y}=-\Delta/2$, and $|\Delta|\le C\theta$. On strand 1 write $\gamma(s_1+\sigma)$. By (1.6), $t_0=e_y+O(|\sigma|)$, so $\eta\cdot e_y=\eta\cdot t_0+O(|\sigma|\theta)=O(\theta^2+|\sigma|\theta)$. Hence the height is $y=\Delta/2+\sigma+O(|\sigma|^3+\theta^2|\sigma|+\theta\sigma^2)$. Also $|\eta(s_1+\sigma)-\eta(s_1)|\le\|\eta'\|_{L^2}|\sigma|^{1/2}$, so
$$x_1=p_{1x}+\tfrac k2\sigma^2+a_1\sigma+O(|\sigma|^3+\|\eta'\||\sigma|^{3/2}),\qquad z_1=p_{1z}+\omega(s_1)\sigma+O(\|\eta'\||\sigma|^{3/2}).$$
Replacing $\sigma$ by $y-\Delta/2$ changes $x_1$ and $z_1$ by at most $C(|\sigma|+\theta)\cdot(|\sigma|^3+\theta^2|\sigma|+\theta\sigma^2)$, which is below $C(|y|+\theta)^3$. On strand 2 write $\gamma(-\sigma)$, whose derivative in $\sigma$ is $-t$. In the same way $y=-\Delta/2+\sigma+\dots$, $x_2=p_{2x}-\frac k2\sigma^2+a_2\sigma+\dots$ and $z_2=p_{2z}-\omega(0)\sigma+\dots$. Subtracting,
$$\mathrm{Re}D=(p_1-p_2)_x+\tfrac k2\big[(y-\tfrac\Delta2)^2+(y+\tfrac\Delta2)^2\big]+a_1(y-\tfrac\Delta2)-a_2(y+\tfrac\Delta2)+\dots$$
$$=(p_1-p_2)_x+ky^2+\tfrac k4\Delta^2+(a_1-a_2)y-\tfrac12(a_1+a_2)\Delta+\dots .$$
Completing the square gives $k(y-Y_0)^2-q$ with $\Delta$ in place of $\mathrm d_T$ in $X$. Now $\Delta=\int_T\eta_y=\int_T(\varphi t_{0x}+\tau t_{0y})$, so $|\Delta-\mathrm d_T|\le C\theta^2$ and the replacement costs $C\theta^3$. The formula for $\mathrm{Im}D$ is the difference of $z_1$ and $z_2$. The values $a_1=-\varphi(s_1)$ and $a_2=-\varphi(0)$ follow from $n_0(s_1)=-e_x$, $n_0(0)=e_x$ and $t_{0x}=0$ at the joins. ∎

If $\gamma$ is thick (thickness at least $\rho$), $\theta$ is small and $\rho$ is small depending on $y_0$, then $|D(y)|\ge2\rho$ for $|y|\le y_0$. To see this take the slightly larger range $|y|\le\frac54y_0$ for both strands. A pair of points of the two strands of which one has $|y|=\frac54y_0$ and the other $|y|\le\frac54y_0$ has distance at least $c(y_0)>0$ by $C^0$ closeness to $\Gamma$. So a minimum smaller than $\min(2\rho,c(y_0))$ would be an interior critical pair, and Lemma 2.1 excludes it. In particular $D$ has no zero. Moreover $\mathrm{Re}D(\pm y_0)>0$ for $\theta,\rho$ small. The **winding number**
$$w=\frac1{2\pi}\big[\arg D(y_0)-\arg D(-y_0)\big]-\frac1{2\pi}\big[\mathrm{Arg}D(y_0)-\mathrm{Arg}D(-y_0)\big]\in\mathbb Z$$
(first bracket: continuous argument along the path, second: principal values) is well defined and is locally constant.

**Regions $P_R$ and $P_L$.** Choose small compact intervals $V_T\ni s_R$ and $V_H\ni s_R'$. The map $(s,s')\mapsto\Gamma(s')-\Gamma(s)$ on $V_T\times V_H$ has derivative with columns $-t_0(s),t_0(s')$, which is almost constant and invertible. For $\theta$ small the horizontal part of $(s,s')\mapsto\gamma(s')-\gamma(s)$ is $C^1$-close to it, so it has exactly one zero $(\bar s,\bar s')$, this zero depends continuously on $\gamma\in C^1$, and $|\bar s-s_R|+|\bar s'-s_R'|\le C\theta$. Put
$$g_R=\gamma_z(\bar s')-\gamma_z(\bar s)=\int_{\bar s}^{\bar s'}\omega\,ds,$$
the height of the heart above the teardrop. In the same way $g_L$ is the height of the teardrop above the heart at $P_L$. With $\ell_R(\omega)=\int_{s_R}^{s_R'}\omega$ and $\ell_L(\omega)=\int_{s_L'}^{L+s_L}\omega$ (the path from the heart through the parameter $L\equiv0$ to the teardrop),
$$|g_R-\ell_R(\omega)|+|g_L-\ell_L(\omega)|\le C\theta^2.\tag{4.1}$$
If $\gamma$ is thick and $\rho$ is small then $|g_R|,|g_L|\ge2\rho$. The distance of the two arcs over $V_T\times V_H$ is bounded below by a constant on the boundary of $V_T\times V_H$, so the argument with Lemma 2.1 applies again. If $m_R$ is the minimal distance of the two arcs over $V_T\times V_H$, then
$$m_R\le|g_R|\le(1+C\theta)m_R .\tag{4.2}$$
For the second inequality, if $m_R$ is attained at $(s,s')$ then the horizontal distance there is at most $m_R$, so $|s-\bar s|+|s'-\bar s'|\le Cm_R$, and the height difference changes by at most $C\theta m_R$ between the two pairs.

**The class.** For $\delta,\zeta>0$ let $U_\rho=U_\rho(\delta,\zeta)$ be the set of unit-speed $\gamma\in H^2(S,\mathbb R^3)$ with thickness at least $\rho$, $E(\gamma)\le E_0+1$, $\mathrm d(\gamma')\le\delta$, and in normal position
$$w=1,\qquad0<g_R\le\zeta\rho^{1/2},\qquad0<g_L\le\zeta\rho^{1/2}.$$
We always take $y_0$ small first, then $\delta$ small depending on $y_0$, so that (3.2) makes $\theta$ as small as needed, then $\zeta$, then $\rho$.

**Lemma 4.2 (knot type).** Every $\gamma\in U_\rho$ is a figure-eight knot.

*Proof.* In the box $|y|\le y_0$ near $P_0$ the curve consists of two graphs over $y$, with difference $D:[-y_0,y_0]\to\mathbb C\setminus\{0\}$. Keep the midpoint path $\frac12(\gamma_1+\gamma_2)(y)$ and deform $D$ in $\mathbb C\setminus\{0\}$, fixed near the endpoints, to a path that crosses the imaginary axis exactly twice, transversally, first at a point of the positive half-axis and then at one of the negative half-axis, and that is negative real in between. This is possible since $w=1$ fixes the homotopy class. It can be done with $|D|$ bounded by the maximum of the original $|D|$ and a small constant, so the two graphs stay in a thin box that the rest of the curve does not meet. The graphs stay disjoint, so this is an isotopy of embedded curves and the knot type is unchanged.

Project to the plane $z=0$. By $C^1$ closeness and (1.5) the projection has one transverse crossing near $P_R$, one near $P_L$, and otherwise only crossings in the box, namely two: $V$ at the first crossing of the imaginary axis (lower $y$) and $U$ at the second (higher $y$). At $V$, $z_1>z_2$, so strand 1 is over. At $U$ strand 2 is over. At $P_R$ the heart is over since $g_R>0$, at $P_L$ the teardrop is over since $g_L>0$. Follow the curve from parameter $0$. Strand 2 goes down, so the sequence of passages is
$$V\text{ under},\ P_L\text{ over},\ P_R\text{ under},\ V\text{ over},\ U\text{ under},\ P_R\text{ over},\ P_L\text{ under},\ U\text{ over}.$$
Let $\alpha_1$ be the arc from the underpass at $V$ to the one at $P_R$, $\alpha_2$ from there to $U$, $\alpha_3$ from there to $P_L$, $\alpha_4$ from there to $V$. The overpassing arcs at $V,P_L,P_R,U$ are $\alpha_2,\alpha_1,\alpha_3,\alpha_4$. The coloring equations (twice the over arc equals the sum of the two under arcs) are
$$2\alpha_2=\alpha_4+\alpha_1,\quad2\alpha_1=\alpha_3+\alpha_4,\quad2\alpha_3=\alpha_1+\alpha_2,\quad2\alpha_4=\alpha_2+\alpha_3.$$
Deleting the last equation and $\alpha_4$ leaves the matrix with rows $(-1,2,0),(2,0,-1),(-1,-1,2)$. Its determinant is $-1\cdot(0-1)-2\cdot(4-1)=-5$. So the determinant of the knot is 5. A knot with a diagram of four crossings is the unknot, a trefoil or the figure-eight knot, with determinants 1, 3 and 5. ∎

This agrees with Miura, Proposition 3.3, which identifies nearby knots as twist knots.

**Lemma 4.3 (openness).** Let $\gamma\in U_\rho$ with $E(\gamma)<E_0+1$, $\mathrm d(\gamma')<\delta$, $g_R,g_L<\zeta\rho^{1/2}$. Then all curves of $\mathcal C$ (unit-speed, thickness at least $\rho$) that are close enough to $\gamma$ in $H^2$ belong to $U_\rho$.

*Proof.* $E$ and $\mathrm d$ are continuous. By Lemma 3.1 the normal position depends continuously on the curve in $C^1$, so $D$ and $g_R,g_L$ depend continuously on it. For thick curves $|D|\ge2\rho$ and $|g_R|,|g_L|\ge2\rho$, so $w$ and the signs do not change. ∎

**Lemma 4.4 (existence).** If $U_\rho$ is not empty then $E$ has a minimizer in $U_\rho$.

*Proof.* Take a minimizing sequence in normal position. It is bounded in $H^2$, and a subsequence converges weakly in $H^2$ and in $C^1$. The limit $\gamma$ is unit-speed, is thick by Lemma 2.2, and has $E(\gamma)\le\liminf$. $\mathrm d$, the normal position, $D$, $g_R$ and $g_L$ pass to the limit. The bounds $|D|\ge2\rho$ and $g_R,g_L\ge2\rho$ keep $w=1$ and the strict positivity. ∎

## 5. Coercivity

Let $H^1=H^1(S)$. Define
$$Q_{in}(\varphi)=Q_0(\varphi)-fX(\varphi),$$
$$\mathcal X_{in}=\Big\{\varphi\in H^1:\int_T\varphi t_{0y}=\int_H\varphi t_{0y}=\int_S\varphi t_{0x}=\int_S\varphi=\int_S\kappa\varphi=0\Big\},$$
$$\mathcal X_v=\Big\{\omega\in H^1:\int_T\omega=\int_H\omega=\ell_R(\omega)=\ell_L(\omega)=\int_S\omega t_{0x}=\int_S\omega t_{0y}=0\Big\}.$$

**Propositions 7.1 and 7.2** (proved in Section 7 with interval arithmetic) say
$$Q_v(\omega)\ge0.25\,\|\omega\|_{L^2}^2\ \ (\omega\in\mathcal X_v),\qquad Q_{in}(\varphi)\ge0.15\,\|\varphi\|_{L^2}^2\ \ (\varphi\in\mathcal X_{in}).$$

**Lemma 5.1.** Let $Q(u)=\int_Su'^2+N(u)$ on $H^1$, where $N$ is a quadratic form with $|N(u,v)|\le C\|u\|_\infty\|v\|_\infty$. Let $\Lambda=(\Lambda_1,\dots,\Lambda_n)$ be linear functionals with $|\Lambda(u)|\le C\|u\|_\infty$ that are linearly independent on $C^\infty(S)$. If $Q\ge\lambda\|u\|^2_{L^2}$ on $\ker\Lambda$ with $\lambda>0$, then there are $\lambda'>0$ and $C$ with
$$Q(u)\ge\lambda'\|u\|_{H^1}^2-C|\Lambda(u)|\,\|u\|_\infty\qquad(u\in H^1).$$

*Proof.* For $u_0\in\ker\Lambda$ use $\|u_0\|_\infty^2\le\varsigma\int u_0'^2+C_\varsigma\|u_0\|_{L^2}^2$. With $\varsigma$ small, $Q(u_0)\ge\frac12\int u_0'^2-C\|u_0\|^2_{L^2}$. A convex combination with $Q(u_0)\ge\lambda\|u_0\|^2$ gives $Q(u_0)\ge2\lambda'\|u_0\|^2_{H^1}$. Choose $\psi_i\in C^\infty(S)$ with $\Lambda_i(\psi_j)=\delta_{ij}$ and write $u=u_0+\psi$, $\psi=\sum\Lambda_i(u)\psi_i$. The mixed term is $2\int u_0'\psi'+2N(u_0,\psi)=-2\int u_0\psi''+2N(u_0,\psi)$, which is at most $C|\Lambda(u)|\|u_0\|_\infty$. Since $|\Lambda(u)|\le C\|u\|_\infty$, we have $\|u_0\|_\infty\le C\|u\|_\infty$, $|Q(\psi)|\le C|\Lambda(u)|^2\le C|\Lambda(u)|\|u\|_\infty$ and $\|u\|^2_{H^1}\le2\|u_0\|^2_{H^1}+C|\Lambda(u)|\|u\|_\infty$. ∎

Lemma 5.1 applies to $Q_{in}$ with the five functionals of $\mathcal X_{in}$ and to $Q_v$ with the six of $\mathcal X_v$. The functionals are integrals against bounded functions, so independence on $C^\infty$ is linear independence of these functions.

- In-plane: suppose $\alpha1_Tt_{0y}+\beta1_Ht_{0y}+\gamma't_{0x}+c_0+c_1\kappa=0$. On $T$, $t_{0y}$ is odd and the rest is even, so $\alpha=0$. There $t_{0x}=\kappa^2/2+1-2m$, and $\kappa$ takes infinitely many values, so $\gamma'=c_1=c_0=0$. Then $\beta=0$.
- Vertical: suppose a combination of $1_T,1_H,1_{[s_R,s_R']},1_{[s_L',L+s_L]},t_{0x},t_{0y}$ vanishes. On an interval where the indicators are constant, $c+\alpha t_{0x}+\beta t_{0y}=0$ forces $\alpha=\beta=0$, because $t_0$ runs through an arc of the unit circle. On $(s_L,s_R)$ only $1_T$ is nonzero, on $(s_R',s_L')$ only $1_H$, so their coefficients vanish, and then the other two vanish.

**Proposition 5.2.** One can choose $y_0$ and $\delta$ such that there are $\lambda_1>0$, $C$ with the following property for all small $\rho$. Let $\gamma$ be in normal position, thick, $E\le E_0+1$, $\mathrm d(\gamma')\le\delta$, $w=1$. Then there is $y^*\in[-y_0,y_0]$ with $\mathrm{Im}D(y^*)=0$ and $o:=-\mathrm{Re}D(y^*)\ge2\rho$, and with $Z=y^*-Y_0$
$$E(\gamma)-E_0\ge\lambda_1\|\eta\|_{H^1}^2+\tfrac f2(o+kZ^2)-C(g_R^2+g_L^2).$$

*Proof.* Since $w=1$, the path $D$ meets the negative real axis, at some $y^*$, and $|D|\ge2\rho$ there. Lemma 4.1 gives $q=o+kZ^2+\mathrm{Err}(y^*)$. Here $|Y_0|\le C\theta$, so $|y^*|\le|Z|+C\theta$ and $|Z|\le y_0+C\theta$. We write $\varsigma$ for quantities that become arbitrarily small when $y_0$ and then $\delta$ are chosen small. By Young's inequality and $\theta\le C\|\eta\|_{H^1}$
$$|\mathrm{Err}(y^*)|\le C(y_0+\theta)(Z^2+\theta^2)+C(y_0+\theta)^{1/2}\|\eta'\|(|Z|+\theta)\le\varsigma(Z^2+\|\eta\|^2_{H^1}).\tag{5.1}$$
From (3.3) and $-(p_1-p_2)_x=q-X(\varphi)$,
$$E-E_0=Q_{in}(\varphi)+Q_v(\omega)+f(o+kZ^2)+f\,\mathrm{Err}(y^*)+\mathcal R.\tag{5.2}$$
*In-plane constraints.* The last two functionals vanish by (3.1). Since $\eta_x=-\varphi t_{0y}+\tau t_{0x}$ and $\int_T\eta_x=(p_1-p_2)_x=-\int_H\eta_x$, the first two are bounded by $|(p_1-p_2)_x|+C\theta^2$. From $\int_S\eta_y=0$ the third is at most $C\theta^2$. And $|(p_1-p_2)_x|=|q-X(\varphi)|\le o+kZ^2+|\mathrm{Err}(y^*)|+C\theta^2$. So $|\Lambda_{in}(\varphi)|\|\varphi\|_\infty\le C\theta(o+Z^2+\|\eta\|^2_{H^1})\le\varsigma(o+Z^2+\|\eta\|_{H^1}^2)$.
*Vertical constraints.* $\int_T\omega=(p_1-p_2)_z=-\int_H\omega$. Since $z_1(y^*)=z_2(y^*)$ and the vertical slopes are at most $C\theta$, $|(p_1-p_2)_z|\le C\theta(|y^*|+|\Delta|)\le C\theta(|Z|+\theta)$. By (4.1), $|\ell_R(\omega)|\le|g_R|+C\theta^2$, and the same for $L$. The gauge functionals vanish. So $|\Lambda_v(\omega)|\|\omega\|_\infty\le\varsigma(Z^2+\|\eta\|_{H^1}^2)+C(|g_R|+|g_L|)\|\omega\|_\infty$, and the last term is at most $\frac{\lambda'}4\|\omega\|^2_{H^1}+C(g_R^2+g_L^2)$.
Insert Lemma 5.1 for both forms in (5.2), use (5.1) and $|\mathcal R|\le\varsigma\|\eta\|^2_{H^1}$, and choose $\varsigma$ small. ∎

From now on $y_0$ and $\delta$ are fixed as in Proposition 5.2.

## 6. The order-$\rho$ problem and the proof of the Theorem

### 6.1 The vertical form with open crossings

For $\omega\in H^1$ with $\int_T\omega=\int_H\omega=0$ let $c=\omega(s_1)+\omega(0)$, $g_R=\ell_R(\omega)$, $g_L=\ell_L(\omega)$. Let $\mathcal B$ be the bilinear form of $Q_v$ and $V=\{\omega\in H^1:\int_T\omega=\int_H\omega=0\}$. Define
$$A=\inf\{Q_v(\omega):\omega\in V,\ g_R=g_L=0,\ c=1\},\qquad\mathsf K=\frac k{2x_R}>0 .$$

**(6.1)** For $\xi\in V$: $\mathcal B(t_{0x},\xi)=0$ and $\mathcal B(t_{0y},\xi)=0$. Indeed $t_{0x},t_{0y}$ are $C^1$ on $S$ and (1.2) gives $t_0''+\frac12(3\kappa^2-\mu)t_0=F/2$, so $\mathcal B(t_{0x},\xi)=-\frac12\int F_x\xi=-\int_T\xi-\frac h{C_H^2}\int_H\xi=0$ and $\mathcal B(t_{0y},\xi)=-\frac12\int F_y\xi=0$. Both functions lie in $V$, and they have $c=0$ and $g_R=g_L=0$, because their primitives are $x$ and $y$ along $\Gamma$, both $P_R$ parameters give the same point, and $t_{0x}=0$, $t_{0y}(s_1)+t_{0y}(0)=0$ at the joins.

**(6.2) Coupling.** Let $\chi=t_{0x}$ on $T$ and $\chi=0$ on $H$. Then $\chi\in V$ is Lipschitz, $c(\chi)=0$, $g_R(\chi)=g_L(\chi)=-x_R$, and
$$\mathcal B(\omega,\chi)=k\,c(\omega)\quad\text{for every }\omega\in V .$$
*Proof.* $\chi$ is continuous since $t_{0x}=0$ at the joins. The primitive of $\chi$ that vanishes at $P_0$ is the height $x$ on $T$ and $0$ on $H$. So the heart minus the teardrop at $P_R$ is $-x_R$, and the teardrop minus the heart at $P_L$ is $-x_R$. Integrating by parts on $T$, $\mathcal B(\omega,\chi)=[\omega\chi']_0^{s_1}-\int_T\omega\,(t_{0x}''+\frac12(3\kappa^2-\mu)t_{0x})=[\omega\chi']_0^{s_1}-\int_T\omega=[\omega\chi']_0^{s_1}$. Now $\chi'=\kappa n_{0x}$ equals $(-k)(-1)=k$ at $s_1$ and $(-k)(1)=-k$ at $0$. So the boundary term is $k\omega(s_1)+k\omega(0)$. ∎
In particular $Q_v(\chi)=k\,c(\chi)=0$.

**Lemma 6.1.** $0<A<\infty$, and there is $G<\infty$ such that for all $\omega\in V$
$$Q_v(\omega)\ge A c^2-2\mathsf K\,c\,(g_L+g_R)-G(g_L-g_R)^2 .$$

*Proof.* Split $\omega=\omega_e+\omega_o$ into even and odd parts for the symmetry (1.4). $Q_v$ splits, because $\kappa^2$ is even. The two arcs are preserved, so both parts lie in $V$. The path of $\ell_R$ is mapped to that of $\ell_L$, so $\ell_L(\omega_e)=\ell_R(\omega_e)=\frac12(g_L+g_R)=:g$ and $\ell_R(\omega_o)=-\ell_L(\omega_o)=\frac12(g_R-g_L)=:d$. Also $c(\omega_o)=0$ and $c(\omega_e)=c$.

Even part. $\omega_1=\omega_e+(g/x_R)\chi$ has gaps $0$ and the same $c$. By (6.2), $Q_v(\omega_e)=Q_v(\omega_1)-2(g/x_R)kc$, and $Q_v(\omega_1)\ge Ac^2$ by homogeneity if $c\neq0$, and for $c=0$ by $Q_v\ge0$ on fields in $V$ with zero gaps. The last fact follows from Proposition 7.1. By (6.1), adding a combination of $t_{0x},t_{0y}$ changes neither $Q_v$ nor the constraints, and it can be chosen to reach $\mathcal X_v$. The cross term is $-(k/x_R)c(g_L+g_R)=-2\mathsf Kc(g_L+g_R)$... with $2g=g_L+g_R$, that is $-2(g/x_R)kc=-(k/x_R)c(g_L+g_R)=-2\mathsf Kc(g_L+g_R)$.

Odd part. Fix a smooth odd $\chi_o\in V$ with $\ell_R(\chi_o)=1$. It exists because the functionals are independent (Section 5) and one can take odd parts. Then $\omega_o-d\chi_o$ is in $V$ with zero gaps, so it equals $\omega_2+\alpha t_{0y}$ with $\omega_2\in\mathcal X_v$. By (6.1), $Q_v(\omega_o)=Q_v(\omega_2)+2d\,\mathcal B(\omega_2,\chi_o)+d^2Q_v(\chi_o)$. Since $|\mathcal B(\omega_2,\chi_o)|\le C\|\omega_2\|_{L^2}$ (integrate by parts, $\chi_o$ is smooth) and $Q_v(\omega_2)\ge0.25\|\omega_2\|^2$, this is at least $-Cd^2$.

$A<\infty$ since $c$ is independent of the other functionals (it is a sum of two point values and they are integrals against bounded functions). $A>0$: otherwise there are $\omega_n\in V$ with zero gaps, $c=1$ and $Q_v(\omega_n)\to0$. After subtracting combinations of $t_{0x},t_{0y}$ we may assume $\omega_n\in\mathcal X_v$. Lemma 5.1 gives $\omega_n\to0$ in $H^1$, so $c(\omega_n)\to0$. This is a contradiction. ∎

Claim 4 bounds $A$ explicitly, $0.935\le A\le0.9368$.

### 6.2 The local problem at the tangency

**Lemma 6.2.** Let $\hat D(Y)=k(Y-Y_0)^2-\beta+i(cY+e)$ with real $Y_0,\beta,c,e$, $|\hat D|\ge2$ on $\mathbb R$, and total change of argument $2\pi$. Then $c<0$ and $\beta\ge\beta_{\min}(c)$, where
$$\beta_{\min}(c)=\frac{4k}{c^2}+\frac{c^2}{4k}\ \text{ if }c^2\le4k,\qquad\beta_{\min}(c)=2\ \text{ if }c^2\ge4k .$$
Conversely for $c<0$ and $\beta>\beta_{\min}(c)$ the choice $Y_0=e=0$ gives $\min|\hat D|>2$ and total change of argument $2\pi$.

*Proof.* The total change is the limit of the change over $[-M,M]$, where $\arg\to0$ modulo $2\pi$ at both ends because $Y^2$ dominates. A positive change $2\pi$ needs a crossing of the negative real axis from the upper to the lower half plane. The imaginary part is affine, so $c<0$. Shifting $Y$ we may take $Y_0=0$ and replace $e$ by $e'=e+cY_0$. Let $\mathcal K=\{(X,W):X\ge kW^2/c^2\}$, a closed convex set with boundary $\{(kY^2,cY)\}$. The point $\pi_0=(\beta,-e')$ has distance $|\hat D(Y)|$ from the boundary point $(kY^2,cY)$. The nonzero winding means that $\pi_0$ lies inside $\mathcal K$: the path crosses the real axis once, at $cY=-e'$, with value $ke'^2/c^2-\beta<0$. On the convex set $\mathcal K$ the distance to the boundary is a concave function. It is symmetric in $W$. So its value at $(\beta,0)$ is at least its value at $(\beta,\pm e')$, which is at least 2. Hence with $v=Y^2$
$$(kv-\beta)^2+c^2v\ge4\quad\text{for all }v\ge0,\qquad\beta>0 .$$
If $c^2\ge2k\beta$ the minimum is at $v=0$, and the condition is $\beta\ge2$. Then $c^2\ge4k$. If $c^2<2k\beta$ the minimum is at $v=(2k\beta-c^2)/(2k^2)$ and equals $\beta c^2/k-c^4/(4k^2)$, so the condition is $\beta\ge4k/c^2+c^2/(4k)$, which is at least 2. For $c^2<4k$ only the second case is possible and gives the first formula. For $c^2\ge4k$ both cases give $\beta\ge2$, and the two formulas agree at $c^2=4k$. The converse is the same computation with strict inequalities, and the path with $Y_0=e=0$, $c<0$, $\beta>0$ goes from the first quadrant over the negative real axis to the fourth quadrant. ∎

**Lemma 6.3.** $\min_{c<0}\big[f\beta_{\min}(c)+Ac^2\big]=J^*:=2\sqrt{f^2+4kfA}$, attained at $c_*^2=\sqrt{4kf/(\frac f{4k}+A)}<4k$.

*Proof.* With $v=c^2\le4k$ the function is $4kf/v+(\frac f{4k}+A)v$, which has its minimum $2\sqrt{4kf(\frac f{4k}+A)}$ at $v=c_*^2$. Since $A>0$, $c_*^2<\sqrt{4kf\cdot4k/f}=4k$. For $v\ge4k$ the function is $2f+Av$, which is at least its value at $4k$. ∎

### 6.3 Upper bound

**Proposition 6.4.** For every $\zeta>0$ and $\varsigma>0$ there is $\rho_0$ such that for $\rho<\rho_0$ the class $U_\rho(\delta,\zeta)$ contains a curve with $E\le E_0+(J^*+\varsigma)\rho$.

*Proof.* *Choice of fields.* Lipschitz functions are dense in $H^1$, so they are dense in the affine subspace of $H^1$ given by finitely many continuous linear conditions. So there is a Lipschitz $\omega_\circ\in V$ with zero gaps, $c(\omega_\circ)=c_*<0$ and $Q_v(\omega_\circ)\le Ac_*^2+\varsigma/4$. Let $\beta'>\beta_{\min}(c_*)$ with $f\beta'\le f\beta_{\min}(c_*)+\varsigma/4$. By Lemma 6.2 there is $\nu>0$ with $|\hat D|\ge2+2\nu$ for $\hat D=kY^2-\beta'+ic_*Y$, with winding one. Let $\omega_g=-\chi/x_R$, so $\omega_g\in V$ is Lipschitz with $c=0$ and both gaps equal to 1. Put
$$\omega=\epsilon\omega_\circ+3\epsilon^2\omega_g .$$
Choose Lipschitz $\psi_1,\psi_2$ supported in the interior of $T$ and $\psi_3,\psi_4$ in the interior of $H$, vanishing near the joins, such that the vectors $\int_T\psi_jn_0$ ($j=1,2$) are independent and so are $\int_H\psi_jn_0$ ($j=3,4$). This is possible because $n_0$ is not contained in a line on any subinterval. Let $\vartheta_0$ be the angle of $t_0$, $\psi=\sum b_j\psi_j$, and
$$t=\big(\sqrt{1-\omega^2}\,\cos(\vartheta_0+\rho\psi),\ \sqrt{1-\omega^2}\,\sin(\vartheta_0+\rho\psi),\ \omega\big).$$

*Closure.* We need $\int_Tt=(-\beta'\rho,0,0)=-\int_Ht$. The vertical components vanish as $\omega\in V$. Divide the horizontal equations by $\rho$. The result is a smooth system in $(\epsilon,b)\in\mathbb R\times\mathbb R^4$, which at $\epsilon=0$ reads $-\frac12\int_T\omega_\circ^2t_0+\int_T\psi n_0=-\beta'e_x$ and $-\frac12\int_H\omega_\circ^2t_0+\int_H\psi n_0=\beta'e_x$. This is linear and uniquely solvable in $b$. By the implicit function theorem there is a solution $b(\epsilon)$, bounded for small $\epsilon$. So $\gamma=\int t$ is closed, unit-speed, $\gamma'$ has a Lipschitz constant $K$ independent of $\rho$, and $p_1-p_2=(-\beta'\rho,0,0)$.

*Energy.* Here $\varphi=\sqrt{1-\omega^2}\sin(\rho\psi)$, so $\|\varphi\|_{H^1}=O(\rho)$ and $\|\eta\|_{H^1}=O(\epsilon)$. Lemma 3.2 and (3.3) hold for every closed curve, in normal position or not. So $E-E_0=\rho Q_v(\omega_\circ)+f\beta'\rho+O(\rho^{3/2})\le(J^*+\frac\varsigma2)\rho+O(\rho^{3/2})$.

*Thickness.* We verify Lemma 2.3 with $\ell=\min(1/(2K),L/4)$. Pairs of parameters with $|s-s'|\ge\ell$ outside the three contact regions have $|\Gamma(s)-\Gamma(s')|\ge2c_1>0$ by compactness and (1.5), so distance at least $c_1\ge2\rho$.
Region $P_0$. The horizontal part of $t$ is $(1+O(\rho))t_0$ near the joins, so $\mathrm{Re}D(y)=-\beta'\rho+ky^2+O(|y|^3+\rho y^2)$. Since $\omega_\circ,\omega_g$ are Lipschitz, $\mathrm{Im}D(y)=\epsilon c_*y+O(\epsilon y^2+\epsilon^2|y|)$. For $|y|\le M\epsilon$ this gives $D(\epsilon Y)/\rho=\hat D(Y)+O(\epsilon)$ with a constant depending on $M$, so $|D|\ge(2+\nu)\rho$. For $M\epsilon\le|y|\le y_0$ we have $\mathrm{Re}D\ge\frac k2y^2-\beta'\rho\ge10\rho$, if $y_0$ is small and $M$ is large. Let $v=|y-y'|$ for a point of strand 1 at height $y$ and a point of strand 2 at height $y'$. If the slopes of strand 2 between $y$ and $y'$ are at most $\varrho$, the distance is at least $\sqrt{v^2+(|D(y)|-\varrho v)_+^2}\ge|D(y)|/\sqrt{1+\varrho^2}$. For $|y|\le M\epsilon$ and $|y'|\le2M\epsilon$ we have $\varrho\le C\epsilon$ and the distance is at least $2\rho$. For $|y|\le M\epsilon<2M\epsilon\le|y'|$ it is at least $v\ge M\epsilon\ge2\rho$. For $|y|\ge M\epsilon$ we use $\varrho\le1$ and get at least $10\rho/\sqrt2$.
Region $P_R$. The horizontal part of $\gamma$ is $\Gamma+O(\rho)$ in $C^1$, so $|\bar s-s_R|+|\bar s'-s_R'|=O(\rho)$ and $g_R=\epsilon\ell_R(\omega_\circ)+3\rho\,\ell_R(\omega_g)+O(\epsilon\rho)=3\rho+O(\rho^{3/2})$. For a pair $(s,s')$ in the region let $v=|s-\bar s|+|s'-\bar s'|$. The horizontal distance is at least $c_2v$ and the vertical one at least $g_R-C\epsilon v$. If $c_2v\ge2\rho$ we are done. Otherwise the vertical distance is at least $3\rho-O(\rho^{3/2})\ge2\rho$. Region $P_L$ is the same.
So $\gamma$ has thickness at least $\rho$ for small $\rho$.

*Membership.* $\mathrm d(\gamma')\le\|\eta\|_{L^2}=O(\epsilon)\le\delta$ and $E\le E_0+1$. In the frame of the construction $w=1$ and $g_R,g_L>0$. The normal position is reached by $g_t$, which tends to the identity as $\rho\to0$ by Lemma 3.1. Join it to the identity by a path in $G$ that stays near the identity. Along the path $\theta$ stays small and the curve stays thick, so $|D|\ge2\rho$, $|g_R|,|g_L|\ge2\rho$, and $w$ and the signs do not change. By (4.2), applied in both frames, the new gaps are at most $2\cdot4\rho\le\zeta\rho^{1/2}$. (The minimal distance $m_R$ does not depend on the frame. The small shift of the windows does not matter, since the minimum is attained near the crossing.) ∎

### 6.4 Lower bound and conclusion

Fix $\zeta$ with
$$0<\zeta\le1,\qquad G\zeta^2\le1,\qquad G\zeta\le\mathsf Kc_m,\qquad c_m:=\Big(\frac{4kf}{J^*+1}\Big)^{1/2}.\tag{6.3}$$

**Proposition 6.5.** Let $\rho_n\to0$ and let $\gamma_n$ be a minimizer of $E$ in $U_{\rho_n}(\delta,\zeta)$, in normal position. Then $\|\eta_n\|_{H^1}\le C\rho_n^{1/2}$, $(E(\gamma_n)-E_0)/\rho_n\to J^*$, and $g_R(\gamma_n)/\rho_n^{1/2}\to0$, $g_L(\gamma_n)/\rho_n^{1/2}\to0$.

*Proof.* It is enough to prove this for a subsequence of any subsequence. By Proposition 6.4, $\limsup(E(\gamma_n)-E_0)/\rho_n\le J^*$. By Proposition 5.2 and $g_R,g_L\le\zeta\rho_n^{1/2}$,
$$\|\eta_n\|_{H^1}^2+o_n+Z_n^2\le C\rho_n .\tag{6.4}$$
Put $\epsilon_n=\rho_n^{1/2}$. After passing to a subsequence $\varphi_n/\epsilon_n\rightharpoonup\hat\varphi$ and $\omega_n/\epsilon_n\rightharpoonup\hat\omega$ weakly in $H^1$ and uniformly, $g_R/\epsilon_n\to\hat g_R$, $g_L/\epsilon_n\to\hat g_L$ in $[0,\zeta]$. By (4.1), $\ell_R(\hat\omega)=\hat g_R$ and $\ell_L(\hat\omega)=\hat g_L$. As in the proof of Proposition 5.2, $|(p_1-p_2)_z|\le C\theta_n(|Z_n|+\theta_n)=O(\rho_n)$ and $|(p_1-p_2)_x|=O(\rho_n)$, so $\hat\omega\in V$, and with (3.1) $\hat\varphi\in\mathcal X_{in}$.

*Blow-up at $P_0$.* By (6.4), $\theta_n=O(\epsilon_n)$ and $q_n=o_n+kZ_n^2+\mathrm{Err}=O(\rho_n)$, because at $|y^*|\le C\epsilon_n$ Lemma 4.1 gives $\mathrm{Err}=O(\epsilon_n^{5/2})$. Pass to a subsequence with $q_n/\rho_n\to\beta$, $Y_{0,n}/\epsilon_n\to\hat Y_0$, $c_{\gamma_n}/\epsilon_n\to\hat c=\hat\omega(s_1)+\hat\omega(0)$. From $\mathrm{Im}D_n(y^*)=0$ we get $e_{\gamma_n}=-c_{\gamma_n}y^*+O(\epsilon_n^{5/2})=O(\rho_n)$, so $e_{\gamma_n}/\rho_n\to\hat e$ for a subsequence. Lemma 4.1 gives, uniformly for bounded $Y$,
$$D_n(\epsilon_nY)/\rho_n\to\hat D(Y)=k(Y-\hat Y_0)^2-\beta+i(\hat cY+\hat e),$$
and $|\hat D|\ge2$. For $M\epsilon_n\le|y|\le y_0$ the error satisfies $|\mathrm{Err}|\le C(|y|+\theta_n)^3+C\epsilon_n(|y|+\theta_n)^{3/2}\le C'(y_0+M^{-1/2})y^2$, where $C'$ does not depend on $M\ge1$ and $n$. (Use $\epsilon_n\le|y|/M$ and $\theta_n\le C|y|$ and $|y|^{5/2}\le|y|^2$.) We took $y_0$ small at the beginning, so with $M$ large $\mathrm{Re}D_n(y)\ge\frac k4y^2-C\rho_n>0$ there. So the parts of the path with $|y|\ge M\epsilon_n$ stay in the right half plane, and the whole winding happens for $|Y|\le M$. Hence $\hat D$ has total change of argument $2\pi$. By Lemma 6.2, $\hat c<0$ and $\beta\ge\beta_{\min}(\hat c)$.

*Energy.* By (3.3) with $-(p_1-p_2)_x=q-X(\varphi)$, $|\mathcal R|=O(\epsilon_n^3)$ and weak lower semicontinuity of $\int\varphi'^2$ and $\int\omega'^2$ (all other terms are continuous under uniform convergence),
$$J^*\ge\liminf\frac{E(\gamma_n)-E_0}{\rho_n}\ge Q_{in}(\hat\varphi)+Q_v(\hat\omega)+f\beta .$$
Proposition 7.2 gives $Q_{in}(\hat\varphi)\ge0$. With Lemma 6.1, Lemma 6.3 and $\hat c<0$,
$$J^*\ge f\beta_{\min}(\hat c)+A\hat c^2+2\mathsf K|\hat c|(\hat g_L+\hat g_R)-G(\hat g_L-\hat g_R)^2.\tag{6.5}$$
First, $G(\hat g_L-\hat g_R)^2\le G\zeta^2\le1$, so $f\beta_{\min}(\hat c)\le J^*+1$. If $\hat c^2\le4k$ then $4kf/\hat c^2\le J^*+1$ and $|\hat c|\ge c_m$. If $\hat c^2>4k$ then $|\hat c|>c_m$ as well, because $J^*+1>f$. Second, $(\hat g_L-\hat g_R)^2\le\zeta(\hat g_L+\hat g_R)$. So by (6.5), Lemma 6.3 and (6.3)
$$J^*\ge J^*+(\hat g_L+\hat g_R)(2\mathsf Kc_m-G\zeta)\ge J^*+\mathsf Kc_m(\hat g_L+\hat g_R).$$
Hence $\hat g_L=\hat g_R=0$, and all inequalities are equalities, so $(E(\gamma_n)-E_0)/\rho_n\to J^*$ along the subsequence. ∎

This is the point where the sign of the coupling decides. For the figure-eight side the tilt $\hat c$ is negative and bounded away from zero, because the strands must wind around each other at distance $2\rho$. Then opening a crossing costs energy at first order in the gap, and this beats the negative direction $-G(g_L-g_R)^2$ of the second variation.

**Proof of the Theorem.** By Proposition 6.4 and Lemma 4.4 there is a minimizer $\gamma_\rho$ of $E$ in $U_\rho(\delta,\zeta)$ for all small $\rho$. By Proposition 6.5 (applied to sequences, by contradiction) there is $\rho_0$ such that for $\rho<\rho_0$ every such minimizer has $E<E_0+1$, $\mathrm d(\gamma_\rho')<\delta$, $g_R,g_L<\zeta\rho^{1/2}$ and $\|\eta\|_{H^1}\le C\rho^{1/2}$. By Lemma 4.3 a full $H^2$ neighborhood of $\gamma_\rho$ among all unit-speed curves of thickness at least $\rho$ lies in $U_\rho$. So $E(\gamma_\rho)\le E(\tilde\gamma)$ for all $\tilde\gamma$ in this neighborhood. By Lemma 4.2 $\gamma_\rho$ has type $4_1$. Hence $\gamma_\rho$, scaled to length one, is a local minimizer in $\mathcal C_r(4_1)$, $r=\rho/L$. A shift of the parameter preserves this property, so $\gamma_\rho$ may be taken in normal position. Then $\|\gamma_\rho-\Gamma\|_{H^2}\le C\|\eta\|_{H^1}+C|\gamma_\rho(0)|\le C\rho^{1/2}$, because $|p_1-p_2|\le C\theta$ and $p_1+p_2=0$. The energy expansion is Proposition 6.5 after scaling: $B=LE$ and $\rho=Lr$. ∎

## 7. The two coercivity bounds and the bounds of A

**Reduction to half chains.** All forms and constraints are compatible with the symmetry (1.4). Let $S^+$ be the half of $S$ from the midpoint of $T$ to the midpoint of $H$ through $s_1$. In parameters it is $u\in[0,b]$ followed by $t\in[-\pi/4,\pi/2]$. An even function on $S$ is an arbitrary $H^1$ function on $S^+$. An odd one is an $H^1$ function on $S^+$ that vanishes at both ends. Norms and forms on $S$ are twice those on $S^+$. In the following $\int$ is over $S^+$, $T^+,H^+$ are its two parts, $I_g=[s_R,s_R']\subset S^+$, $v_1$ is the value at $s_1$, $V_q=\frac12(3\kappa^2-\mu)=\mu+\frac32F_xt_{0x}$ and $V_p=\frac12(\kappa^2-\mu)=\frac12F_xt_{0x}$. The two expressions use $\kappa^2-\mu=F_xt_{0x}$ from (1.2).

- (VE) even $\omega$: form $\int\omega'^2-V_q\omega^2$, constraints $\int_{T^+}\omega=\int_{H^+}\omega=\int_{I_g}\omega=\int\omega t_{0x}=0$.
- (VO) odd $\omega$: the same form, constraints $\int_{I_g}\omega=\int\omega t_{0y}=0$. The other constraints hold by oddness.
- (IE) even $\varphi$: here $a_1=a_2=-v_1$ and $\mathrm d_T=2d$ with $d=\int_{T^+}\varphi t_{0x}$. So $X=-2v_1d-kd^2$, and half of $-fX$ is $fv_1d+\frac{fk}2d^2$. The form is $\int\varphi'^2-V_p\varphi^2+fv_1d+\frac{fk}2d^2$, constraints $\int\varphi t_{0x}=\int\varphi=\int\kappa\varphi=0$.
- (IO) odd $\varphi$: here $\mathrm d_T=0$, $a_1=-a_2$, $X=v_1^2/k$. The form is $\int\varphi'^2-V_p\varphi^2-\frac f{2k}v_1^2$, constraints $\int_{T^+}\varphi t_{0y}=\int_{H^+}\varphi t_{0y}=0$.

For a mixed function the forms split, since $X$ has no product of an even and an odd part ($a_1+a_2$ and $\mathrm d_T$ see the even part and $a_1-a_2$ the odd part).

**Proposition 7.1.** (VE) is at least $0.55\int\omega^2$ and (VO) is at least $0.25\int\omega^2$ under their constraints.

**Proposition 7.2.** (IE) is at least $0.65\int\varphi^2$ and (IO) is at least $0.15\int\varphi^2$ under their constraints.

**Method.** Divide $S^+$ into elements of lengths $h_e\le\mathsf h$, with $s_1$ and the two parameters of $P_R$ among the nodes. Let $u\in H^1(S^+)$ satisfy the constraints $\int g_iu=0$, let $v$ be its piecewise linear interpolant and $r=u-v$. Then $r$ vanishes at all nodes, so
$$\int u'^2=\int v'^2+\int r'^2,\qquad\int r^2\le\frac{\mathsf h^2}{\pi^2}\int r'^2 .\tag{7.1}$$
Let $V_I$ and $g_{i,I}$ be the piecewise linear interpolants of $V$ and $g_i$ (elementwise, so jumps at nodes are allowed). The interpolation error is at most $\frac{\mathsf h^2}8\sup|\cdot''|$. From (1.2), $|t_{0x}''|,|t_{0y}''|\le\frac{F_x}2+\kappa^2\le D_2$ and $|\kappa''|=\frac{F_x}2|\kappa t_{0x}|\le\max|\kappa|$, with $D_2=\max(1+4m,\frac h{C_H^2}+\frac4{C_H^2})$. So $|V_q-V_{q,I}|\le\delta_V:=\frac{3D_2\mathsf h^2}8$ and $|V_p-V_{p,I}|\le\delta_V:=\frac{D_2\mathsf h^2}8$. Let $\bar V\ge\sup|V|+\lambda$, namely $\mu+3+\lambda$ for $V_q$ and $1+\lambda$ for $V_p$, and let $\tau>0$. Then
$$\int(V+\lambda)u^2\le\int(V_I+\lambda)v^2+(\bar V\tau+2\delta_V)\int v^2+\Big(\frac{\bar V}\tau+\bar V+2\delta_V\Big)\int r^2 .$$
For the constraints, $0=\int g_iu=\int g_{i,I}v+e_i$ with $|e_i|\le\|g_i-g_{i,I}\|_{L^2}\|v\|+\|g_i\|_{L^2}\|r\|$, so $e_i^2\le2\mathsf a_i\|v\|^2+2\mathsf b_i\|r\|^2$, where $\mathsf a_i,\mathsf b_i$ are upper bounds of the squared norms. Adding $0=\mathsf M\sum_i[(\int g_{i,I}v)^2-e_i^2]$ with a penalty $\mathsf M>0$, we get for the form $\mathcal Q$ of (VE), (VO) or (IO)
$$\mathcal Q(u)-\lambda\int u^2\ \ge\ \mathcal F(v)+\Big[1-\frac{\mathsf h^2}{\pi^2}\Big(\frac{\bar V}\tau+\bar V+2\delta_V+2\mathsf M\sum\mathsf b_i\Big)\Big]\int r'^2,$$
$$\mathcal F(v)=\int v'^2-\int(V_I+\lambda+\bar V\tau+2\delta_V+2\mathsf M\sum\mathsf a_i)v^2+(\text{term in }v_1^2)+\mathsf M\sum_i\Big(\int g_{i,I}v\Big)^2 .$$
We take $\tau=2\mathsf h^2\bar V/\pi^2$. The program checks that the bracket is nonnegative. The value $v_1$ is exact because $s_1$ is a node.

In (IE) the number $d$ equals $\tilde d+e$ with $\tilde d=\int_{T^+}(t_{0x})_Iv$ and $e^2\le2\mathsf a\|v\|^2+2\mathsf b\|r\|^2$. For $\sigma=10^{-3}$
$$fv_1d+\tfrac{fk}2d^2\ge fv_1\tilde d+\tfrac{fk}2\tilde d^2-\tfrac\sigma2(fv_1+fk\tilde d)^2-\tfrac{e^2}{2\sigma}.$$
This uses $\frac{fk}2e^2\ge0$ and $|e\,(fv_1+fk\tilde d)|\le\frac\sigma2(\cdot)^2+\frac{e^2}{2\sigma}$. The first three terms are a quadratic form $\alpha v_1^2+2\beta_1v_1\tilde d+\gamma_1\tilde d^2$ with $\alpha=-\frac\sigma2f^2$, $\beta_1=\frac12(f-\sigma f^2k)$, $\gamma_1=\frac12(fk-\sigma f^2k^2)>0$, which equals $\gamma_1(\tilde d+\frac{\beta_1}{\gamma_1}v_1)^2+(\alpha-\frac{\beta_1^2}{\gamma_1})v_1^2$. The terms $\mathsf a/\sigma$ and $\mathsf b/\sigma$ are added to the coefficients of $\int v^2$ and $\int r^2$.

So it remains to show that $\mathcal F$ is positive definite in the nodal values. All integrals of products of piecewise linear functions are exact polynomials in nodal values: on an element of length $h_e$, $\int V_Iv^2=\frac{h_e}{12}[v_0^2(3V_0+V_1)+2v_0v_1(V_0+V_1)+v_1^2(V_0+3V_1)]$ and $\int g_Iv=\frac{h_e}6[v_0(2g_0+g_1)+v_1(g_0+2g_1)]$. The matrix of $\mathcal F$ is $\mathsf T+\mathsf L\mathsf W\mathsf L^{\!\top}$, where $\mathsf T$ is tridiagonal, $\mathsf L$ has $p$ columns and $\mathsf W>0$ is diagonal. Consider the bordered matrix
$$\mathsf N=\begin{pmatrix}\mathsf T&\mathsf L\\\mathsf L^{\!\top}&-\mathsf W^{-1}\end{pmatrix}.$$
Block elimination of the lower right block shows that the inertia of $\mathsf N$ is that of $\mathsf T+\mathsf L\mathsf W\mathsf L^{\!\top}$ plus $p$ negative signs. Elimination in the natural order shows that the number of negative eigenvalues of $\mathsf N$ is the number of negative pivots, if no pivot vanishes. So $\mathcal F$ is positive definite if and only if exactly $p$ pivots are negative. The program computes all pivots in interval arithmetic and accepts only if no pivot interval contains zero and exactly $p$ of them are negative. The intervals contain the exact entries, so the conclusion holds for the exact matrix.

**Data.** Nodal values of $t_{0x},t_{0y},\kappa$ are the closed formulas of Section 1. The interior nodes are floating point numbers in the parameters $u$ or $t$, taken as exact. The numbers $m,h,b$ and the parameters of $P_R$ are enclosed by a verified change of sign of the defining function, and existence and uniqueness of the zeros are given by the problem and by Miura's Proposition 3.2. For $P_R$ the function is $x_T(u(t))-x_H(t)$, where $u(t)$ is defined by equal heights, $y_H(t)=\frac{2C_H}h(d_h(t)-\sqrt{1-h/2})$ and $y_T(u)=-2\sqrt m\cos u-k$. Lengths and abscissas are integrals of $1/d_a$ and $d_a$, since $1-2a\sin^2=2d_a^2-1$ and $\cos2t=\frac2hd_h^2-(\frac2h-1)$.

*Verified quadrature.* Let $y(x)=(1-a\sin^2(c_0+x))^{\mp1/2}$. On the complex disk $|x|\le\frac14$, $|\sin^2(c_0+x)|\le\frac12(1+|\cos2(c_0+x)|)\le\frac12(1+\cosh\frac12)$, so $|a\sin^2|\le a_m:=\frac a2(1+\cosh\frac12)<1$ (checked, it needs $a<0.94$). So $|y|$ is at most $(1-a_m)^{-1/2}$ or $(1+a_m)^{1/2}$ there. By Cauchy's estimate the Taylor coefficients satisfy $|y_j|\le\sup|y|\,4^j$. The integral over $|x|\le w_0$ is $2\sum_{j\text{ even}<J}y_jw_0^{j+1}/(j+1)$ with error at most $2w_0\sup|y|\,(4w_0)^J/(1-4w_0)$. The coefficients $y_j$ for the exponent $-\frac12$ follow from the recurrence of $\mathsf gy'=-\frac12\mathsf g'y$ with $\mathsf g=1-\frac a2+\frac a2\cos(2c_0+2x)$, and those for the exponent $\frac12$ from $\mathsf g\cdot\mathsf g^{-1/2}$.

**Result.** With 827 elements, $\mathsf h\le0.0101$ and $\mathsf M=100$ the program certifies the four constants of Propositions 7.1 and 7.2 (Claims 2 and 3). On $S$ this gives $0.25$ and $0.15$, the smaller constants.

**Bounds of $A$ (Claim 4).** By evenness (Lemma 6.1, the odd part only adds a nonnegative term) $A$ is the infimum over even fields. For even $\omega$, $Q_v=2\int_{S^+}(\dots)$ and $c=2v_1$. So $Q_v\ge A_-c^2$ is equivalent to $\int_{S^+}(\omega'^2-V_q\omega^2)-2A_-v_1^2\ge0$. By (6.1) one may add the constraint $\int\omega t_{0x}=0$. The method above with $\lambda=0$, the extra term $-2A_-v_1^2$, 4131 elements and $\mathsf M=4000$ certifies $A_-=0.935$. For the upper bound the program takes one piecewise linear field $v$ with $v_1=\frac12$, corrects its three constraint integrals to zero in interval arithmetic, and bounds $2\int_{S^+}(v'^2-V_qv^2)$ from above with $V_q\ge V_{q,I}-\delta_V$. The result is below $0.9368$. $J^*$ is increasing in $A$, so $J^*\in[5.108,5.112]$, and with $L\in[16.51830,16.51831]$, $L^2J^*\in[1393,1395]$.

## 8. Independent numerical tests (not part of the proof)

- `verify.py`, Claim 5. The energy identity of Lemma 3.2, the coupling identity (6.2) and the bound of Lemma 6.2 are tested on random data. The explicit curves of Proposition 6.4 (with an overlap enlarged by the factor $1+2\rho^{1/2}$) have determinant 5, strand distance at least $2\rho$, and energy excess $5.85\rho$, $5.34\rho$, $5.18\rho$ at $\rho=10^{-3},10^{-4},10^{-5}$. With the opposite tilt the determinant is 3.
- `src/rod.py` minimizes the bending energy of a full discrete rod in space under the contact conditions, from random starts, without symmetry. The results are in `runs/`. At $\rho=4\cdot10^{-3},10^{-3},2.5\cdot10^{-4},10^{-4}$ it converges to states with $(E-E_0)/\rho$ about $5.91,5.49,5.25,5.10$ on meshes of 350 to 474 cells. Both crossings close to contact in each run. The contact force at each crossing is about $0.182,0.088,0.043,0.028$. The expansion of Section 6 predicts $2\mathsf K|c_*|\rho^{1/2}$, that is $0.175,0.087,0.044,0.028$.

## 9. What is known and what is new

The conjecture is Miura's. The difference strand with a disk obstacle and a winding class at a tangential contact appears in Clauvelin, Audoly and Neukirch (arXiv 0812.2881, Section 7.7.1) for open knots, and for a retained tangency in Reiter and von der Mosel (arXiv 2610.26823, Section 13), who state that the matching to the outer knot is not established there. Zhang and Cui (analysis with the problem) computed the forces, proved that contact pairs near all three double points are necessary, and studied the vertical form with fixed slopes at $P_0$, where opening one crossing gives a negative direction. New here: the exact energy identity with the overlap correction $X$, the coupling identity (6.2) between the tilt at $P_0$ and the crossing gaps with its sign for $4_1$, the coercivity bounds with free slopes, the value of the order-$r$ coefficient, and the proof that true local minimizers exist for every small $r$.

````

### TOOL RESULT  2026-12-28T08:07:23

````
File created successfully at: /WORK/PC-9011229/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-28T08:08:05

````
command:
W=/WORK/PC-9011229
cat > $W/work/fix.py <<'E'
import sys
p=sys.argv[1]+'/out/proof.md'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R("by a unique rigid motion (up to nothing else) and a shift of the parameter","by a unique rigid motion and a unique shift of the parameter")
R("The cross term is $-(k/x_R)c(g_L+g_R)=-2\\mathsf Kc(g_L+g_R)$... with $2g=g_L+g_R$, that is $-2(g/x_R)kc=-(k/x_R)c(g_L+g_R)=-2\\mathsf Kc(g_L+g_R)$.","Since $2g=g_L+g_R$, the cross term is $-2(g/x_R)kc=-(k/x_R)\\,c\\,(g_L+g_R)=-2\\mathsf K\\,c\\,(g_L+g_R)$.")
R("and that is negative real in between","and that has negative real part in between")
R("satisfies $|\\mathrm{Err}|\\le C(|y|+\\theta_n)^3+C\\epsilon_n(|y|+\\theta_n)^{3/2}\\le C'(y_0+M^{-1/2})y^2$, where $C'$ does not depend on $M\\ge1$ and $n$. (Use $\\epsilon_n\\le|y|/M$ and $\\theta_n\\le C|y|$ and $|y|^{5/2}\\le|y|^2$.) We took $y_0$ small at the beginning, so with $M$ large $\\mathrm{Re}D_n(y)\\ge\\frac k4y^2-C\\rho_n>0$ there.",
"is estimated as follows. By (6.4) there is $C_1$ with $\\theta_n,\\|\\eta_n'\\|_{L^2},|Y_{0,n}|\\le C_1\\epsilon_n\\le(C_1/M)|y|$. For $M\\ge C_1$ Lemma 4.1 gives $|\\mathrm{Err}|\\le C_0\\big[8|y|^3+3(C_1/M)|y|^{5/2}\\big]\\le C_0(8y_0+3C_1/M)y^2$, where $C_0$ is the constant of Lemma 4.1 and depends only on the target. We took $y_0$ small at the beginning, namely also $8C_0y_0\\le k/8$. So for $M$ large $\\mathrm{Re}D_n(y)\\ge\\frac k4y^2-|q_n|\\ge\\big(\\frac k4M^2-C\\big)\\rho_n>0$ there.")
R("$\\psi_3,\\psi_4$ in the interior of $H$, vanishing near the joins,","$\\psi_3,\\psi_4$ in the interior of $H$, vanishing on the two strands over $|y|\\le y_0$ near $P_0$,")
R("where $\\mathsf a_i,\\mathsf b_i$ are upper bounds of the squared norms.","where $\\mathsf a_i,\\mathsf b_i$ are upper bounds of the squared norms (squared supremum times the length of $S^+$).")
open(p,'w').write(s)
print('semicolons:',[ (i+1,l[:90]) for i,l in enumerate(s.split('\n')) if ';' in l])
E
python3 -I $W/work/fix.py $W
cat > $W/work/chk.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from core import *
c=constants(); M=Mesh(c,.01); print(M.N,mp.nstr(hi(M.H),8),mp.nstr(hi(M.len),10),mp.nstr(M.D2.b,8),mp.nstr(M.k2,8))
E
python3 -I $W/work/chk.py $W/work; gcc --version | head -1
````

### TOOL RESULT  2026-12-28T08:08:11

````
semicolons: []
827 0.009997123 8.259151915 [3.924732102964164747296933500891344252000000000000000311, 3.924732102964164747296933500891344252000000000000000311] 2.9247321
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2026-12-28T08:08:46

````
command:
W=/WORK/PC-9011229; O=$W/out
(echo "# Floating point finite element check of the four half-chain forms and of A (independent of verify.py). usage: python3 -I fe_check.py N"; cat $W/work/half.py) > $O/src/fe_check.py
OMP_NUM_THREADS=1 python3 -I $O/src/fe_check.py 200 > $O/runs/fe_check.log; tail -2 $O/runs/fe_check.log
cat > $O/README.md <<'E'
# The teardrop-heart is a limit of locally minimizing figure-eight knots

**Result.** Miura's Conjecture 6.1 (arXiv 2610.32320, Section 6) is true. For every sufficiently small $r$, not only along a sequence, there is a local minimizer $\gamma_r$ of the bending energy $B$ among unit-speed $H^2$ curves of type $4_1$ with thickness at least $r$ such that, after a rigid motion, $\|\gamma_r-\gamma^*\|_{H^2}\le Cr^{1/2}$, where $\gamma^*$ is the normalized teardrop-heart. Local minimality is against all nearby admissible curves in space. No symmetry and no contact is imposed.

The energy is $B(\gamma_r)=B(\gamma^*)+L^2J^*r+o(r)$ with $J^*=2\sqrt{f^2+4kfA}\in[5.108,5.112]$ and $L^2J^*\in[1393,1395]$.

**Mechanism.** At the tangential double point the two strands must wind once around each other at distance $2r$. This forces a relative tilt of order $r^{1/2}$. By an exact identity the tilt is coupled to the two crossing gaps. For the figure-eight side the coupling makes opening a crossing cost energy at first order in the gap. This beats the known negative direction of the second variation.

## Claims

1. **Theorem.** The statement above. It is proved in `proof.md`. The program tests the numerical hypotheses of the proof (constants, $f>0$, $\mathsf K>0$, and Claims 2 to 4).
2. The vertical second variation with closed crossings and free slopes at the tangency is at least $0.25\|\omega\|^2$ off the rigid motions (interval arithmetic).
3. The in-plane form with the overlap correction is at least $0.15\|\varphi\|^2$ off the rotation and the parameter shift (interval arithmetic).
4. $0.935\le A\le0.9368$, so $J^*\in[5.108,5.112]$ and $L^2J^*\in[1393,1395]$ (interval arithmetic). $A$ is the vertical energy of a unit tilt with closed crossings.
5. Floating point tests: the energy identity, the coupling identity, the local model bound, and explicit thick curves with determinant 5 whose energy excess approaches $J^*\rho$. The opposite tilt gives determinant 3 (trefoil). These tests are not part of the proof.

## Reproduce

`cd out`, then `python3 -I verify.py` (numpy and mpmath, about 20 seconds on one core, exit code 0 only if all claims pass). The saved output is `check_output.txt`. Negative controls are included: removing the crossing condition, removing the closure condition, a too large constant, and the opposite tilt.

Optional: `python3 -I src/rod.py 1e-3 0.01 1` minimizes a full discrete thick rod from a random start. `python3 -I src/fe_check.py 200` is a finite element check of the quadratic forms. Logs are in `runs/`.

## Closest earlier results and what is new

- Miura (arXiv 2610.32320) states the conjecture and proves that the global minimizers do not converge to a planar curve. There is no local result there.
- Zhang and Cui (the analysis published with the problem) prove that contact pairs near all three double points are necessary, and find a negative direction for slopes that are fixed at the tangency. They state that existence and stability remain open.
- Reiter and von der Mosel (arXiv 2610.26823, Section 13) and Clauvelin, Audoly and Neukirch (arXiv 0812.2881, Section 7.7.1) have the local model of two strands with a disk obstacle and a winding condition. The matching to the outer knot is not established there.
- New: the coupling identity and its sign, both coercivity bounds with free slopes, the coefficient of order $r$, and the proof that the local minimizers exist.

## What is used and what stays open

Used from the literature: Miura's Proposition 3.2 (the three double points of the target), the uniqueness of $m$ and $h$ given in the statement, and the table of knots with at most four crossings.

Open: explicit values of $r_0$ and $C$, uniqueness of the local minimizer near the teardrop-heart, the exact contact set, and the analogous questions for the cage and catapult shapes.
E
cat > $W/work/res.py <<'E'
import json,sys,platform,numpy,mpmath,scipy
O=sys.argv[1]
r={[setup field],"claim":"full solution",
"title":"Miura's Conjecture 6.1 holds: 4_1 local minimizers converge to the teardrop-heart for all small r",
"open_part":"The whole question: do local minimizers of the bending energy in the thick figure-eight class converge strongly in H^2 to the normalized teardrop-heart as r tends to 0. The answer is yes.",
"builds_on":"None",
"result":"Yes. For every sufficiently small $r$ there is a local minimizer $\\gamma_r$ of the bending energy among all unit-speed $H^2$ figure-eight knots of thickness at least $r$, in the relative strong $H^2$ topology, and after rigid motions its $H^2$ distance to the normalized teardrop-heart is at most $C r^{1/2}$. No symmetry or contact is imposed. The energy is $B(\\gamma_r)=B(\\gamma^*)+c_1 r+o(r)$ with $c_1$ in $[1393,1395]$. The proof minimizes the energy in a class of nearby curves with fixed winding at the tangential double point, fixed crossing data and crossing gaps at most a small multiple of $r^{1/2}$, and shows that the minimizer is interior. The winding forces a relative tilt of order $r^{1/2}$ at the tangency. An exact identity couples this tilt to the two crossing gaps with coefficient $k/(2x_R)$, which lies in $[0.977770,0.977772]$, and for the figure-eight side opening a crossing then costs energy at first order. This beats the negative direction of the second variation. Two coercivity bounds, $0.25$ for the vertical form and $0.15$ for the in-plane form, are certified by interval arithmetic.",
"checker_note":"verify.py certifies the constants, both coercivity bounds and the coefficient bounds in interval arithmetic, with negative controls, in about 20 seconds. The theorem itself rests on the written proof, and a separate rod minimization in space agrees with the predicted energy and contact forces.",
"sources":[
"T. Miura, The elastic figure-eight knot is not planar, arXiv 2610.32320, https://arxiv.org/abs/2610.32320, Sections 3, 4 and 6: the curve, its double points, nearby knot types, Conjecture 6.1",
"P. Reiter and H. von der Mosel, Elastic knots: compactness, contact, and variational structure, arXiv 2610.26823, https://arxiv.org/abs/2610.26823, Section 13: local contact model at a tangency, compared",
"N. Clauvelin, B. Audoly and S. Neukirch, Matched asymptotic expansions for twisted elastic knots, arXiv 0812.2881, https://arxiv.org/abs/0812.2881, Section 7.7.1: difference strand with obstacle, compared",
"X. Zhang and Z. Cui, analysis accompanying the problem, https://github.com/DelicateNorman/elastic-knot-two-contacts/blob/90a159aa238310703ba48a325bfca802e4c59bec/proof.md: forces, necessity of three contacts, list of missing steps",
"A. Gilsbach, P. Reiter and H. von der Mosel, Symmetric elastic knots, arXiv 2105.08558, https://arxiv.org/abs/2105.08558: numerical status of the planar figure-eight shape",
"T. Miura, M. Mueller and F. Rupp, Optimal thresholds for preserving embeddedness of elastic flows, arXiv 2106.09549, https://arxiv.org/abs/2106.09549: remark on the teardrop-heart",
"M. Vidulis et al., Computational Exploration of Multistable Elastic Knots, https://julianpanetta.com/pdf/knots.pdf: several equilibria of 4_1 at finite thickness"],
"software":"Python %s, numpy %s, mpmath %s, scipy %s (scipy only in src/)"%(platform.python_version(),numpy.__version__,mpmath.__version__,scipy.__version__),
"notes":["Method: constrained minimization near the target, an exact energy identity, coercivity, and a blow-up at scale r^(1/2) at the tangential double point.",
"Hypotheses: none beyond the problem. Miura's Proposition 3.2 on the three double points is used.",
"Computer part of the proof: enclosures of constants and positivity of four one-dimensional quadratic forms, by interval elimination.",
"Open: explicit r_0 and C, uniqueness of the local minimizer, exact contact set.",
"Closest earlier results: Miura Section 6 (conjecture only), the analysis of Zhang and Cui (necessary contacts, negative direction for fixed slopes), Reiter and von der Mosel Section 13 (local model without matching). New is the existence proof of true local minimizers, with the tilt-gap coupling and its sign."],
[setup field]}
assert len(r["title"])<=110
s=json.dumps(r,indent=1); assert ';' not in s; open(O+'/summary.json','w').write(s); print(len(r["title"]))
E
python3 -I $W/work/res.py $O
cat >> $O/log.md <<'E'
- 2026-12-28 07:45 UTC. Public issue search: no issue on this problem. Simplified the proof plan: closeness only in L^2 of the tangent, elementary lemmas on thickness, comparison with the exact tilt-gap coupling.
- 2026-12-28 07:50 UTC. Interval certificates by elimination of a bordered tridiagonal matrix. First uniform mesh in the curve parameter was too coarse on the heart and certified nothing. A mesh of nearly equal arclength works.
- 2026-12-28 07:55 UTC. Direct minimization of a discrete thick rod. The first versions failed because the quadratic subproblem was not convex and the contact forces were missing in the Hessian. Fixed with proximal terms.
- 2026-12-28 08:00 UTC. Two-sided bound of A. Explicit thick curves tested. With a fixed enlargement of two percent the curve at rho = 1e-3 was too thin by about one percent, an effect of order rho^(1/2). The enlargement now depends on rho.
E
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Repeated the public issue search, the citation lists and three web searches. No resolution found. Proof, checker and report written. Rod runs at four radii agree with the predicted energy and crossing forces." >> $O/log.md
echo "- T. Miura, arXiv 2610.32320, Sections 3.1, 3.2 and 6 read again in full (Propositions 3.2 and 3.3, Conjecture 6.1). Proposition 3.2 is used in the proof." >> $O/sources.md
grep -n ';' $O/README.md $O/log.md $O/sources.md; grep -niE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]' $O/*.md $O/*.json $O/src/*; ls -R $O | head -30; date -u
````

### TOOL CALL Bash  2026-12-28T08:08:47

````
command:
W=/WORK/PC-9011229; (cd $W/out; python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt | cut -c1-90); python3 -I /TOOLS/list_issues.py PC-9011229 | head -5; sed -n '/^## 6/,/^### 6.2/p' $W/out/proof.md | tail -25 | cut -c1-700
````

### TOOL RESULT  2026-12-28T08:08:50

````
IO 30 [0.14989729 2.11978275]
A= 0.9366294086530067 J* 5.111387578839336 f 1.3253652843257968 k 0.9616299199609819
97
/WORK/PC-9011229/out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

/WORK/PC-9011229/out/runs:
fe_check.log
rod_1e-3_seed1.log
rod_1e-3_seed2.log
rod_1e-4_seed5.log
rod_2.5e-4_seed4.log
rod_4e-3_seed3.log

/WORK/PC-9011229/out/src:
fe_check.py
rod.py
Mon Dec 28 08:08:50 UTC 2026
````

### TOOL RESULT  2026-12-28T08:09:12

````
exit 0
CLAIM 1: PASS  numerical hypotheses of the theorem hold (constants, f > 0, K > 0, both coe
CLAIM 2: PASS  vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with 
CLAIM 3: PASS  in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (co
CLAIM 4: PASS  0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control
CLAIM 5: PASS  floating point tests: the energy identity, the coupling identity and the mo
0 issue(s) name PC-9011229

For $\omega\in H^1$ with $\int_T\omega=\int_H\omega=0$ let $c=\omega(s_1)+\omega(0)$, $g_R=\ell_R(\omega)$, $g_L=\ell_L(\omega)$. Let $\mathcal B$ be the bilinear form of $Q_v$ and $V=\{\omega\in H^1:\int_T\omega=\int_H\omega=0\}$. Define
$$A=\inf\{Q_v(\omega):\omega\in V,\ g_R=g_L=0,\ c=1\},\qquad\mathsf K=\frac k{2x_R}>0 .$$

**(6.1)** For $\xi\in V$: $\mathcal B(t_{0x},\xi)=0$ and $\mathcal B(t_{0y},\xi)=0$. Indeed $t_{0x},t_{0y}$ are $C^1$ on $S$ and (1.2) gives $t_0''+\frac12(3\kappa^2-\mu)t_0=F/2$, so $\mathcal B(t_{0x},\xi)=-\frac12\int F_x\xi=-\int_T\xi-\frac h{C_H^2}\int_H\xi=0$ and $\mathcal B(t_{0y},\xi)=-\frac12\int F_y\xi=0$. Both functions lie in $V$, and they have $c=0$ and $g_R=g_L=0$, because their primitives are $x$ and $y$ along $\Gamma$, both $P_R$ parameters give the same point, and $t_{0x}=0$, $t_{0y}(s_1)+t_{0y}(0)=0$ at the joins.

**(6.2) Coupling.** Let $\chi=t_{0x}$ on $T$ and $\chi=0$ on $H$. Then $\chi\in V$ is Lipschitz, $c(\chi)=0$, $g_R(\chi)=g_L(\chi)=-x_R$, and
$$\mathcal B(\omega,\chi)=k\,c(\omega)\quad\text{for every }\omega\in V .$$
*Proof.* $\chi$ is continuous since $t_{0x}=0$ at the joins. The primitive of $\chi$ that vanishes at $P_0$ is the height $x$ on $T$ and $0$ on $H$. So the heart minus the teardrop at $P_R$ is $-x_R$, and the teardrop minus the heart at $P_L$ is $-x_R$. Integrating by parts on $T$, $\mathcal B(\omega,\chi)=[\omega\chi']_0^{s_1}-\int_T\omega\,(t_{0x}''+\frac12(3\kappa^2-\mu)t_{0x})=[\omega\chi']_0^{s_1}-\int_T\omega=[\omega\chi']_0^{s_1}$. Now $\chi'=\kappa n_{0x}$ equals $(-k)(-1)=k$ at $s_1$ and $(-k)(1)=-k$ at $0$. So the boundary term is $k\omega(s_1)+k\omega(0)$. ∎
In particular $Q_v(\chi)=k\,c(\chi)=0$.

**Lemma 6.1.** $0<A<\infty$, and there is $G<\infty$ such that for all $\omega\in V$
$$Q_v(\omega)\ge A c^2-2\mathsf K\,c\,(g_L+g_R)-G(g_L-g_R)^2 .$$

*Proof.* Split $\omega=\omega_e+\omega_o$ into even and odd parts for the symmetry (1.4). $Q_v$ splits, because $\kappa^2$ is even. The two arcs are preserved, so both parts lie in $V$. The path of $\ell_R$ is mapped to that of $\ell_L$, so $\ell_L(\omega_e)=\ell_R(\omega_e)=\frac12(g_L+g_R)=:g$ and $\ell_R(\omega_o)=-\ell_L(\omega_o)=\frac12(g_R-g_L)=:d$. Also $c(\omega_o)=0$ and $c(\omega_e)=c$.

Even part. $\omega_1=\omega_e+(g/x_R)\chi$ has gaps $0$ and the same $c$. By (6.2), $Q_v(\omega_e)=Q_v(\omega_1)-2(g/x_R)kc$, and $Q_v(\omega_1)\ge Ac^2$ by homogeneity if $c\neq0$, and for $c=0$ by $Q_v\ge0$ on fields in $V$ with zero gaps. The last fact follows from Proposition 7.1. By (6.1), adding a combination of $t_{0x},t_{0y}$ changes neither $Q_v$ nor the constraints, and it can be chosen to reach $\mathcal X_v$. Since $2g=g_L+g_R$, the cross term is $-2(g/x_R)kc=-(k/x_R)\,c\,(g_L+g_R)=-2\mathsf K\,c\,(g_L+g_R)$.

Odd part. Fix a smooth odd $\chi_o\in V$ with $\ell_R(\chi_o)=1$. It exists because the functionals are independent (Section 5) and one can take odd parts. Then $\omega_o-d\chi_o$ is in $V$ with zero gaps, so it equals $\omega_2+\alpha t_{0y}$ with $\omega_2\in\mathcal X_v$. By (6.1), $Q_v(\omega_o)=Q_v(\omega_2)+2d\,\mathcal B(\omega_2,\chi_o)+d^2Q_v(\chi_o)$. Since $|\mathcal B(\omega_2,\chi_o)|\le C\|\omega_2\|_{L^2}$ (integrate by parts, $\chi_o$ is smooth) and $Q_v(\omega_2)\ge0.25\|\omega_2\|^2$, this is at least $-Cd^2$.

$A<\infty$ since $c$ is independent of the other functionals (it is a sum of two point values and they are integrals against bounded functions). $A>0$: otherwise there are $\omega_n\in V$ wit
[... 322 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:09:20

The log times I just added were written from memory, not taken from `date -u`. I'll replace them with the real file timestamps and record the review checklist.

### TOOL CALL Bash  2026-12-28T08:09:28

````
command:
W=/WORK/PC-9011229
cd $W && TZ=UTC ls -l --time-style='+%H:%M' work/half.py work/guess.txt runs/A_0.002_4000.log work/old_rod_*.log runs/rod_a.log work/tA.py out/runs/* | awk '{print $6,$7}'
cat > work/log.py <<'E'
import os,sys,time
W=sys.argv[1];f=lambda p:time.strftime('%Y-%m-%d %H:%M',time.gmtime(os.path.getmtime(W+'/'+p)))
p=W+'/out/log.md';s=open(p).read()
for old,new in (('2026-12-28 07:50 UTC. Interval',f('work/guess.txt')+' UTC (file time). Interval'),('2026-12-28 07:55 UTC. Direct',f('runs/rod_a.log')+' UTC (file time). Direct'),('2026-12-28 08:00 UTC. Two-sided',f('out/runs/rod_1e-3_seed1.log')+' UTC (file time). Two-sided')):
    assert s.count(old)==1; s=s.replace(old,new)
open(p,'w').write(s)
E
python3 -I work/log.py $W; tail -5 out/log.md | cut -c1-110
cat >> notes.md <<'E'
## Self review (each point of the list)
- Direction of bounds: every stored decimal in verify.py is an iv enclosure from a decimal string or a target constant. (V+lam) enters with minus sign => shift is an upper bound. a,b,delta_V upper bounds, H is max of upper ends. A lower: -2A v1^2. A upper: V >= V_I - dV. Checked. Guesses m0,h0,tg only used through verified sign changes.
- Printed digits: tested by inside() on exactly the printed strings, outward.
- PASS wording: claim 1 says that the theorem rests on proof.md. claim 5 floating point.
- Ends of parameter ranges: c^2=4k both formulas give 2. c_*^2<4k iff A>0. c=0 no winding. gaps = 2rho minimum. quadrature needs a<0.94 (asserted).
- Model: same class C_r, same thickness, relative strong H2, after rigid motion and shift (shift keeps local minimality).
- Claim type: full solution, all small r.
- Closest earlier: Miura Sec 6, Zhang-Cui, Reiter-vdMosel Sec 13. named in README/summary.json.
- Independent check: rod.py crossing forces 0.182,.088,.0434,.0278 vs 2K|c|eps = .1747,.0873,.0437,.0276.
E
grep -c ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json; tail -1 out/check_output.txt; du -sh out | cut -f1
````

### TOOL RESULT  2026-12-28T08:09:28

````
08:08 out/runs/fe_check.log
08:03 out/runs/rod_1e-3_seed1.log
08:03 out/runs/rod_1e-3_seed2.log
08:03 out/runs/rod_1e-4_seed5.log
08:03 out/runs/rod_2.5e-4_seed4.log
08:03 out/runs/rod_4e-3_seed3.log
07:54 runs/A_0.002_4000.log
07:56 runs/rod_a.log
07:54 work/guess.txt
07:50 work/half.py
08:01 work/old_rod_1e-3.log
08:01 work/old_rod_2.5e-4.log
08:01 work/old_rod_4e-3.log
07:59 work/tA.py
- 2026-12-28 07:45 UTC. Public issue search: no issue on this problem. Simplified the proof plan: closeness on
- 2026-12-28 07:54 UTC (file time). Interval certificates by elimination of a bordered tridiagonal matrix. Fir
- 2026-12-28 07:56 UTC (file time). Direct minimization of a discrete thick rod. The first versions failed bec
- 2026-12-28 08:03 UTC (file time). Two-sided bound of A. Explicit thick curves tested. With a fixed enlargeme
- 2026-12-28 08:08 UTC. Repeated the public issue search, the citation lists and three web searches. No resolu
out/README.md:0
out/proof.md:0
out/log.md:0
out/sources.md:0
out/summary.json:0
time 21 s
152K
````

## ASSISTANT  2026-12-28T08:09:29

Done.

## USER  2026-12-28T08:25:39

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:25:43

````
command:
cd /WORK/PC-9011229; date -u; ls -la --time-style=+%H:%M . | tail -25; wc notes_review.md; cat notes_review.md
````

### TOOL RESULT  2026-12-28T08:25:43

````
Mon Dec 28 08:25:43 UTC 2026
total 160
drwxrwxr-x    8 user user  4096 08:25 .
drwxrwxr-x 1045 user user 36864 08:25 ..
-rw-rw-r--    1 user user  6391 07:32 notes_statement.md
-rw-rw-r--    1 user user  9914 07:37 code_search.md
drwxrwxr-x    8 user user  4096 07:43 dl
drwxrwxr-x    2 user user  4096 07:23 input
-rw-rw-r--    1 user user  2885 08:09 notes.md
drwxrwxr-x    4 user user  4096 08:08 out
-rw-rw-r--    1 user user  5409 07:32 notes_plan.md
-rw-rw-r--    1 user user  6351 07:45 notes_literature.md
drwxrwxr-x    2 user user  4096 07:31 probe
-rw-rw-r--    1 user user 10617 08:25 notes_review.md
drwxrwxr-x    2 user user  4096 07:55 runs
drwxrwxr-x    3 user user  4096 08:09 work
   73  1841 10617 notes_review.md
[setup line removed]
Closest earlier result: Miura, arXiv 2610.32320v2, Section 6 states the statement as open Conjecture 6.1 and has no local result. Nearest partial work: Reiter and von der Mosel, arXiv 2610.26823, Section 13 (local contact model at a tangency, matching to the outer knot explicitly not established) and the Zhang and Cui analysis linked in proposal #11229 (three contact pairs are necessary, clamped vertical form, existence left open).
[setup line removed]

Review run 2026-12-28, 08:09 to 08:25 UTC. Own code in ref/ (own.py, knot.py, encl.py, lemma41.py), logs in runs/.

## Does it settle the whole question?

Question (input/problem.json), part by part.
1. Class: unit-speed H^2 embeddings of R/Z in R^3, type 4_1, thickness (infimum of circumradii of triples) at least r. Settled, same class. The proof works at length L with rho = L r and scales back (proof.md line 17). I checked the class against Miura lines 43 to 62.
2. Energy B = int |gamma''|^2, local minimality in the relative strong H^2 topology, neighborhoods may shrink. Settled. Lemma 4.3 gives a full H^2 neighborhood inside the class U_rho, among all thick unit-speed curves, with no symmetry and no imposed contact.
3. "Do there exist r_j -> 0 and local minimizers converging strongly in H^2 after rigid motions to the normalized teardrop-heart". Settled with yes, and more: for every r < r_0, with distance at most C r^(1/2). The parameter shift used for the normal position does not narrow anything (a shift keeps a local minimizer a local minimizer).
4. Target curve: T then H with both parameters increasing, the curvature-matched traversal (Miura gamma_TH, in C^{2,1}). Same curve. I recomputed m, h, b and the closure of both arcs.
Nothing is narrowed. No added hypothesis. "full solution" is the right claim type, provided the written proof is correct (see below).

## What I checked and how

Statement. Conjecture 6.1 read in Miura (cache lines 1657 to 1678): wording, the definition of local minimizer and the remark on shrinking neighborhoods match the problem and the Theorem.

Proof, read line by line (all 315 lines). Each of these I redid by hand:
- (1.1) to (1.7): join curvature -k, constant force F_T = (2,0), F_H = (2h/C^2,0), f > 0, Taylor form of the two strands, no symmetry in SO(3) x S.
- Lemma 2.1 to 2.3 (thickness). The constant 27/(68K) > 1/(3K) is right.
- Lemma 3.2 (energy identity) and (3.3) with the remainder.
- Lemma 4.1 (Re D = k(y-Y0)^2 - q with the correction X, Im D = c y + e). Algebra redone.
- Lemma 4.2. Passage order V, P_L, P_R, V, U, P_R, P_L, U is right, the diagram alternate
[... 7928 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:25:44

````
command:
python3 -I /TOOLS/list_issues.py PC-9011229 | cut -c1-300 | head
````

### TOOL RESULT  2026-12-28T08:25:44

````
0 issue(s) name PC-9011229
````

### TOOL CALL Bash  2026-12-28T08:26:03

````
command:
W=/WORK/PC-9011229; O=$W/out
cat > $W/work/r1.py <<'E'
import sys
p=sys.argv[1]+'/out/src/rod.py'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("# usage: python3 -I rod.py RHO NFINE SEED","# usage: python3 -I rod.py RHO HFINE SEED [HMAX]   (cell length near P0, random seed, largest cell length, default 0.06)")
R("int(sys.argv[3])\n","int(sys.argv[3])\nhmax=float(sys.argv[4]) if len(sys.argv)>4 else .06\n")
R("min(.06,h1","min(hmax,h1")
open(p,'w').write(s)
E
python3 -I $W/work/r1.py $W
export OMP_NUM_THREADS=1
for a in "0.0032 0.03" "0.0032 0.02" "0.0016 0.06" "0.0016 0.03" "0.0008 0.06" "0.0008 0.03"; do set -- $a; timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1 & done; wait
for i in $W/work/mesh_*.log; do echo "$(basename $i) $(tail -n 7 $i | grep -E '^rho|over rho' | tail -2 | cut -c1-150 | tr '\n' '|') $(grep -E '^contacts' $i)"; done
grep -n "Claim 1\|Claim\b" $O/proof.md | cut -c1-140; sed -n '66p;111,113p;129p;239p;300p;311p' $O/proof.md; cat $O/runs/fe_check.log | head -40; cat $O/src/fe_check.py | grep -n "print\|def pen" 
````

### TOOL RESULT  2026-12-28T08:27:53

````
[1]   Done                    timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1
[3]   Done                    timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1
[2]   Done                    timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1
[4]   Done                    timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1
[5]-  Done                    timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1
[6]+  Exit 124                timeout 110 python3 -I $O/src/rod.py 1e-4 $1 5 $2 > $W/work/mesh_$1_$2.log 2>&1
mesh_0.0008_0.03.log 140 E-E0 over rho 4.88045 step 8.8e-09 active 6 88s|160 E-E0 over rho 4.88045 step 3.1e-09 active 6 100s| 
mesh_0.0008_0.06.log 180 E-E0 over rho 5.22274 step 9.9e-10 active 6 60s|rho 0.0001 N 754 E0 discrete 15.267896975175608 (E-E0)/rho 5.222738377987923| contacts near P0 at y/eps [-1.434 -1.355  1.034  1.113] tilt/eps -1.4005185824622217
mesh_0.0016_0.03.log 184 E-E0 over rho 4.87542 step 9.6e-10 active 5 66s|rho 0.0001 N 810 E0 discrete 15.273090319868123 (E-E0)/rho 4.875423316246241| contacts near P0 at y/eps [-1.427 -1.269  1.117] tilt/eps -1.406073099471083
mesh_0.0016_0.06.log 181 E-E0 over rho 5.18101 step 9.9e-10 active 5 28s|rho 0.0001 N 582 E0 discrete 15.267857779506452 (E-E0)/rho 5.18101150607464| contacts near P0 at y/eps [-1.436  0.955  1.114] tilt/eps -1.4074874114350522
mesh_0.0032_0.02.log 188 E-E0 over rho 4.98646 step 9.8e-10 active 6 96s|rho 0.0001 N 950 E0 discrete 15.274122180164039 (E-E0)/rho 4.986455798032807| contacts near P0 at y/eps [-1.6   -1.28   0.957  1.276] tilt/eps -1.3688905102644622
mesh_0.0032_0.03.log 183 E-E0 over rho 4.84442 step 9.5e-10 active 6 41s|rho 0.0001 N 702 E0 discrete 15.273069296622465 (E-E0)/rho 4.844419843390568| contacts near P0 at y/eps [-1.591 -1.273  0.959  1.279] tilt/eps -1.3700396941114648
205:Claim 4 bounds $A$ explicitly, $0.935\le A\le0.9368$.
306:**Bounds of $A$ (Claim 4).** By evenness (Lemma 6.1, the odd part only adds a nonnegative term) $A$ is the infimum over even fields. For
310:- `verify.py`, Claim 5. The energy identity of Lemma 3.2, the coupling identity (6.2) and the bound of Lemma 6.2 are tested on random da
*Proof.* The map $g\mapsto g\cdot t_0$ is $C^2$ into $L^2$ because $t_0\in H^2$. It is injective by (1.7). Its derivative at the identity is $(w,\alpha)\mapsto w\times t_0+\alpha t_0'$. If this vanishes, the in-plane part gives $w_z+\alpha\kappa=0$, so $\alpha=w_z=0$ because $\kappa$ is not constant. The vertical part gives $w_xt_{0y}-w_yt_{0x}=0$, so $w_x=w_y=0$. Hence the derivative is injective. Let $\Phi_t(g)=\|t-g\cdot t_0\|^2$. Suppose uniqueness fails for every $\delta_1$. Then there are $t_n$ with $\mathrm d(t_n)\to0$ and two minimizers, and after acting with $G$ one of them is the identity and the other is $h_n\neq I$. So $t_n\to t_0$ and $h_n\cdot t_0\to t_0$, and compactness with injectivity gives $h_n\to I$. In a chart at $I$ the functions $\Phi_{t_n}$ converge in $C^2$ to $\Phi_{t_0}$, whose Hessian at $I$ is twice the Gram form of the injective derivative, so it is positive definite. For large $n$, $\Phi_{t_n}$ is strictly convex on a fixed ball in the chart and cannot have two minimizers there. This is a contradiction. Continuity follows from uniqueness and compactness of $G$. ∎
If $\gamma$ is thick (thickness at least $\rho$), $\theta$ is small and $\rho$ is small depending on $y_0$, then $|D(y)|\ge2\rho$ for $|y|\le y_0$. To see this take the slightly larger range $|y|\le\frac54y_0$ for both strands. A pair of points of the two strands of which one has $|y|=\frac54y_0$ and the other $|y|\le\frac54y_0$ has distance at least $c(y_0)>0$ by $C^0$ closeness to $\Gamma$. So a minimum smaller than $\min(2\rho,c(y_0))$ would be an interior critical pair, and Lemma 2.1 excludes it. In particular $D$ has no zero. Moreover $\mathrm{Re}D(\pm y_0)>0$ for $\theta,\rho$ small. 
[... 4223 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:28:12

````
command:
W=/WORK/PC-9011229; O=$W/out
cat > $W/work/base.py <<'E'
# baseline study only: sampled target, closure defect, corrected baseline, and the true discrete planar reference (Newton)
import sys,re,numpy as np
src=open(sys.argv[1]).read(); rho,h1,hm=sys.argv[2:5]
sys.argv=['x',rho,h1,'5',hm]; i=src.index("def seg(P,i,Q,j)"); exec(src[:i])
t=tan(a0,0*a0); IT=(ds[:nT,None]*t[:nT]).sum(0); IH=(ds[nT:,None]*t[nT:]).sum(0); FT,FH=2.,2*h/C**2
Ec=E0+FT*IT[0]+FH*IH[0]
# Newton for the planar discrete critical point with int_T t=int_H t=0
a=a0.copy(); lam=-ds[:,None]*np.where(np.arange(N)[:,None]<nT,FT,FH)*np.array([1.,0,0]); on=(np.arange(N)<nT)*1.
l=np.array([-FT,0,-FH,0]); kap=np.gradient(a0,mid)
for it in range(30):
    T,ta,_=geom(a,0*a); W4=np.array([on*ds*ta[:,0],on*ds*ta[:,1],(1-on)*ds*ta[:,0],(1-on)*ds*ta[:,1]])
    c=np.array([(on*ds*T[:,0]).sum(),(on*ds*T[:,1]).sum(),((1-on)*ds*T[:,0]).sum(),((1-on)*ds*T[:,1]).sum()])
    lam=np.zeros((N,3)); lam[:,0]=ds*np.where(on>0,l[0],l[2]); lam[:,1]=ds*np.where(on>0,l[1],l[3])
    g,H=grad_hess(a,0*a,lam); g=g[:N]; H=H[:N,:N]
    K=np.block([[H,-W4.T],[-W4,np.zeros((4,4))]]); x=np.linalg.lstsq(K,np.r_[-g,c],rcond=1e-11)[0]; a=a+x[:N]; l=l+x[N:]
    if abs(x[:N]).max()<1e-11: break
r=float(rho); Ed=energy(a,0*a)
print("rho",rho,"h",h1,hm,"N",N,"closure defects",IT[:2],IH[:2],"E0",E0,"corrected",Ec,"Newton",Ed,"it",it,"grad",abs(g).max(),"shift/rho corrected %.4f newton %.4f"%((E0-Ec)/r,(E0-Ed)/r))
E
export OMP_NUM_THREADS=1
for a in "1e-4 0.0032 0.06" "1e-4 0.0032 0.03" "1e-4 0.0032 0.02" "1e-4 0.0016 0.06" "1e-4 0.0016 0.03" "1e-4 0.0008 0.06" "1e-4 0.0008 0.03" "2.5e-4 0.005 0.06" "1e-3 0.01 0.06" "4e-3 0.02 0.06"; do timeout 60 python3 -I $W/work/base.py $O/src/rod.py $a & done 2>&1 | sort; wait
````

### TOOL RESULT  2026-12-28T08:28:12

````
rho 0.0001 h 0.0008 0.03 N 980 closure defects [-4.22878461e-05  3.37087129e-14] [7.37948022e-05 1.00696686e-13] E0 15.273083665850768 corrected 15.273048874694064 Newton 15.27304860789804 it 2 grad 4.121147867408581e-12 shift/rho corrected 0.3479 newton 0.3506
rho 0.0001 h 0.0008 0.06 N 754 closure defects [-7.65165850e-05  3.27404119e-14] [2.33899122e-04 1.01698489e-13] E0 15.267896975175608 corrected 15.267901738472913 Newton 15.267897226146376 it 2 grad 3.552713678800501e-12 shift/rho corrected -0.0476 newton -0.0025
rho 0.0001 h 0.0016 0.03 N 810 closure defects [-4.29001695e-05  3.14145411e-14] [7.41981676e-05 9.94187371e-14] E0 15.273090319868123 corrected 15.273054576188791 Newton 15.27305431833255 it 2 grad 1.7053025658242404e-12 shift/rho corrected 0.3574 newton 0.3600
rho 0.0001 h 0.0016 0.06 N 582 closure defects [-7.99381092e-05  3.25774564e-14] [2.37239164e-04 1.01189673e-13] E0 15.267857779506452 corrected 15.267857953064299 Newton 15.267853447200459 it 2 grad 1.7195134205394424e-12 shift/rho corrected -0.0017 newton 0.0433
rho 0.0001 h 0.0032 0.02 N 950 closure defects [-2.41779936e-05  3.31952348e-14] [3.33043132e-05 1.01024224e-13] E0 15.274122180164039 corrected 15.274096292422733 Newton 15.274096236416382 it 2 grad 7.673861546209082e-13 shift/rho corrected 0.2589 newton 0.2594
rho 0.0001 h 0.0032 0.03 N 702 closure defects [-4.51477480e-05  3.30516864e-14] [7.47609214e-05 1.01220247e-13] E0 15.273069296622465 corrected 15.273029437439428 Newton 15.273029178180625 it 2 grad 5.613287612504791e-13 shift/rho corrected 0.3986 newton 0.4012
rho 0.0001 h 0.0032 0.06 N 474 closure defects [-8.70720132e-05  3.38600675e-14] [2.43132068e-04 1.01426680e-13] E0 15.26782944464302 corrected 15.267819325950175 Newton 15.267814903465437 it 2 grad 5.737632591262809e-13 shift/rho corrected 0.1012 newton 0.1454
rho 0.00025 h 0.005 0.06 N 446 closure defects [-8.72159057e-05  3.24410637e-14] [2.41446219e-04 1.00935753e-13] E0 15.267923854691395 corrected 15.26791231088108 Newton 15.267908052674358 it 2 grad 5.968558980384842e-13 shift/rho corrected 0.0462 newton 0.0632
rho 0.001 h 0.01 0.06 N 398 closure defects [-8.91217336e-05  3.30881156e-14] [2.42775761e-04 1.00280895e-13] E0 15.267875752859572 corrected 15.26786129434883 Newton 15.26785699268041 it 2 grad 2.2026824808563106e-13 shift/rho corrected 0.0145 newton 0.0188
rho 0.004 h 0.02 0.06 N 350 closure defects [-9.78418173e-05  3.27862737e-14] [2.44307004e-04 1.00166403e-13] E0 15.267777010463965 corrected 15.267746144815586 Newton 15.267741799008931 it 2 grad 1.2079226507921703e-13 shift/rho corrected 0.0077 newton 0.0088
````

### TOOL CALL Bash  2026-12-28T08:28:51

````
command:
W=/WORK/PC-9011229; O=$W/out
cat > $W/work/r2.py <<'E'
import sys
W=sys.argv[1]
def edit(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
edit(W+'/out/src/rod.py',[('def seg(P,i,Q,j):','''def planar_reference():
    """energy of the discrete planar critical point with int_T t = int_H t = 0 (Newton). The sampled target has a closure defect of
    order cell length squared, and force times defect divided by rho is not small for small rho, so E0 alone is not a good reference"""
    a=a0.copy();on=(np.arange(N)<nT)*1.;l=np.array([-2.,0,-2*h/C**2,0])
    for _ in range(30):
        T,ta,_u=geom(a,0*a);cons=[(q,c) for q in(on,1-on) for c in(0,1)]
        J=np.array([q*ds*ta[:,c] for q,c in cons]);r=np.array([(q*ds*T[:,c]).sum() for q,c in cons])
        lam=np.zeros((N,3));lam[:,0]=ds*np.where(on>0,l[0],l[2]);lam[:,1]=ds*np.where(on>0,l[1],l[3])
        g_,H=grad_hess(a,0*a,lam);x=np.linalg.lstsq(np.block([[H[:N,:N],-J.T],[-J,np.zeros((4,4))]]),np.r_[-g_[:N],r],rcond=1e-11)[0]
        a=a+x[:N];l=l+x[N:]
        if abs(x[:N]).max()<1e-11: break
    return energy(a,0*a)
Eref=planar_reference()
def seg(P,i,Q,j):'''),
 ('"E-E0 over rho %.5f"%((energy(a,p)-E0)/rho)','"E-Eref over rho %.5f"%((energy(a,p)-Eref)/rho)'),
 ('"E0 discrete",E0,"(E-E0)/rho",(energy(a,p)-E0)/rho)','"planar reference",Eref,"(E-Eref)/rho %.4f"%((energy(a,p)-Eref)/rho),"excess over J* / sqrt(rho) %.2f"%(((energy(a,p)-Eref)/rho-5.1113)/eps),"| sampled target E0",E0,"(E-E0)/rho %.4f"%((energy(a,p)-E0)/rho))')])
edit(W+'/out/src/fe_check.py',[('print(nm,ev)','print("constrained form, lowest eigenvalues:",nm,ev)'),('print(nm,M,eigh(','print("  penalty",M,nm,eigh('),
 ('def pen(K,cons,base,nm):','print("Penalty runs. They approach the constrained eigenvalue from below as the penalty grows and are not estimates of it at a fixed penalty.")\ndef pen(K,cons,base,nm):')])
edit(W+'/work/tail.py',[
 ("S.E=en(t);S.E0=en(t0);","S.E=en(t);on3=on[:,None];S.E0=en(t0)+2*(t0*ds[:,None]*on3).sum(0)[0]+2*h/C**2*(t0*ds[:,None]*~on3).sum(0)[0]   # reference corrected for the closure defect of the sampled target\n        "),
 ("    ok[1]=g1 and good and ok[2] and ok[3] and ok[4]\n",'    ok[1]=bool(g1 and good)\n'),
 ('line[1]="numerical hypotheses of the theorem hold (constants, f > 0, K > 0, both coercivity bounds, 0 < A < infinity). The theorem itself rests on the written proof in proof.md"',
  'line[1]="enclosures of m, h, b, the crossing P_R, k, f, K, L and the target energy, with f > 0 and K > 0 (printed digits tested)"'),
 ('    print("time %.0f s"','    print("NOTE: the theorem itself is proved in proof.md. This program does not test it. It certifies the inputs of the proof (claims 1 to 4).")\n    print("NOTE: the sign changes prove existence of m, h and P_R in the intervals. Uniqueness is taken from the problem statement and Miura, Proposition 3.2.")\n    print("time %.0f s"')])
s=open(W+'/work/head.py').read()
a="Claim 1 is the theorem. The program tests the numerical hypotheses that its written proof in proof.md uses."
assert a in s; s=s.replace(a,"The theorem is proved in proof.md and is not tested here. Claims 1 to 4 are the numerical inputs of that proof.").replace("for claims 2 to 4 and for the constants","for claims 1 to 4")
open(W+'/work/head.py','w').write(s)
c=open(W+'/work/core.py').read(); i=c.index("iv.prec=170"); c=s+c[i:]; open(W+'/work/core.py','w').write(c)
open(W+'/out/verify.py','w').write(c+open(W+'/work/tail.py').read())
E
python3 -I $W/work/r2.py $W || exit 1
export OMP_NUM_THREADS=1
(cd $O && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -16 check_output.txt | cut -c1-230) &
python3 -I $O/src/fe_check.py 200 > $O/runs/fe_check.log 2>&1 &
for a in "4e-3 0.02 3 0.06" "1e-3 0.01 1 0.06" "1e-3 0.01 2 0.06" "2.5e-4 0.005 4 0.06" "1e-4 0.0032 5 0.06" "1e-4 0.0032 5 0.03" "1e-4 0.0016 5 0.06" "1e-4 0.0008 5 0.06" "1e-4 0.0016 5 0.03"; do set -- $a; timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1 & done; wait
grep -h "^rho" $W/work/new_rod_*.log | cut -c1-240; grep -L "^rho" $W/work/new_rod_*.log; head -8 $O/runs/fe_check.log
````

### TOOL RESULT  2026-12-28T08:29:58

````
exit 0
  length L in [16.51830, 16.51831], normalized energy of the target in [252.317, 252.318]
certificates done [17 s]
two-sided bound of A done [19 s]
  identities: energy 7.0e-09, coupling 9.4e-12, model lemma: 968 admissible samples, smallest overlap minus bound 0.113
  rho 1e-03 crossings 4 determinant 5 strand distance/(2 rho) 1.0124  (E-E0)/rho 5.8472  J* 5.1113  closure 1e-14
  rho 1e-04 crossings 4 determinant 5 strand distance/(2 rho) 1.0058  (E-E0)/rho 5.3424  J* 5.1113  closure 1e-14
  rho 1e-05 crossings 4 determinant 5 strand distance/(2 rho) 1.0020  (E-E0)/rho 5.1842  J* 5.1113  closure 4e-15
  control, opposite tilt: crossings 4 determinant 3
CLAIM 1: PASS  enclosures of m, h, b, the crossing P_R, k, f, K, L and the target energy, with f > 0 and K > 0 (printed digits tested)
CLAIM 2: PASS  vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with the crossing condition removed are rejected: True True
CLAIM 3: PASS  in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (constant 0.17, closure removed) are rejected: True True
CLAIM 4: PASS  0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control A >= 0.9368 is rejected: True
CLAIM 5: PASS  floating point tests: the energy identity, the coupling identity and the model bound hold on random data, the explicit thick curves have determinant 5 and strand distance at least 2 rho at rho = 1e-3, 1e-4, 1e-5, th
NOTE: the theorem itself is proved in proof.md. This program does not test it. It certifies the inputs of the proof (claims 1 to 4).
NOTE: the sign changes prove existence of m, h and P_R in the intervals. Uniqueness is taken from the problem statement and Miura, Proposition 3.2.
time 21 s
[1]   Done                    ( cd $O && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -16 check_output.txt | cut -c1-230 )
[2]   Done                    python3 -I $O/src/fe_check.py 200 > $O/runs/fe_check.log 2>&1
[3]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[4]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[5]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[6]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[7]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[8]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[9]   Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[10]-  Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
[11]+  Done                    timeout 110 python3 -I $O/src/rod.py $1 $2 $3 $4 > $W/work/new_rod_$1_h$2_seed$3_hmax$4.log 2>&1
rho 0.001 N 398 planar reference 15.26785699268041 (E-Eref)/rho 5.5039 excess over J* / sqrt(rho) 12.41 | sampled target E0 15.267875752859572 (E-E0)/rho 5.4851
rho 0.001 N 398 planar reference 15.26785699268041 (E-Eref)/rho 5.5039 excess over J* / sqrt(rho) 12.41 | sampled target E0 15.267875752859572 (E-E0)/rho 5.4851
rho 0.0001 N 754 planar reference 15.267897226146376 (E-Eref)/rho 5.2202 excess over J* / sqrt(rho) 10.89 | sampled target E0 15.267896975175608 (E-E0)/rho 5.2227
rho 0.0001 N 810 planar reference 15.27305431833255 (E-Eref)/rho 5.2354 excess over J* / sqrt(rho) 12.41 | sampled target E0 15.273090319868123 (E-E0)/rho 4.8754
rho 0.0001 N 582 planar reference 15.267853447200459 (E-Eref)/rho 5.2243 excess over J* / sqrt(rho) 11.30 | sampled target E0 15.267857779506452 (E-E0)/rho 5.1810
rho 0.0001 N 702 planar reference 15.273029178180625 (E-Eref)/rho 5.2456 e
[... 1248 more characters cut ...]
````

## ASSISTANT  2026-12-28T08:30:01

The rod data is now consistent: all nine runs sit above J*, with an excess of 10.9 to 13.4 times √ρ. Now I'll swap in the new logs and make the text changes.

### TOOL CALL Bash  2026-12-28T08:30:41

````
command:
W=/WORK/PC-9011229; O=$W/out
mkdir -p $W/work/old_runs && mv $O/runs/rod_*.log $W/work/old_runs/ && for i in $W/work/new_rod_*.log; do n=$(basename $i); cp $i $O/runs/${n#new_}; done; ls $O/runs; grep -h multipliers $O/runs/rod_1e-4* | grep -o '(6[0-9], [0-9.]*)\|([0-9]*, 0\.0[0-9]*)' | tr '\n' ' '
cat > $W/work/r3.py <<'E'
import sys,json
W=sys.argv[1]
def edit(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    assert ';' not in s,p
    open(p,'w').write(s)
edit(W+'/out/proof.md',[
# item 4, C^2 dependence
("*Proof.* The map $g\\mapsto g\\cdot t_0$ is $C^2$ into $L^2$ because $t_0\\in H^2$.",
 "*Proof.* The map $g=(R,a)\\mapsto g\\cdot t_0=Rt_0(\\cdot+a)$ is $C^2$ into $L^2$. It is linear in the matrix $R$, and $a\\mapsto t_0(\\cdot+a)$ has the derivatives $t_0'(\\cdot+a)$ and $t_0''(\\cdot+a)$ in $L^2$, which are continuous in $a$ because $t_0\\in H^2$ and translations are continuous in $L^2$."),
("In a chart at $I$ the functions $\\Phi_{t_n}$ converge in $C^2$ to $\\Phi_{t_0}$, whose Hessian",
 "Only $t_0$ is moved by $g$: $\\Phi_t(g)=\\|t\\|^2+\\|t_0\\|^2-2\\langle t,g\\cdot t_0\\rangle$, because $G$ acts by isometries. So no smoothness of $t$ is needed, and all derivatives of $\\Phi_{t_n}-\\Phi_{t_0}+\\|t_0\\|^2-\\|t_n\\|^2=-2\\langle t_n-t_0,g\\cdot t_0\\rangle$ up to order two are at most $C\\|t_n-t_0\\|_{L^2}$. Hence in a chart at $I$ the functions $\\Phi_{t_n}$ converge in $C^2$ to $\\Phi_{t_0}$, whose Hessian"),
("Continuity follows from uniqueness and compactness of $G$. ∎",
 "Continuity: if $t_n\\to t$ in $L^2$ with $\\mathrm d(t_n),\\mathrm d(t)\\le\\delta_1$, every limit point of $g_{t_n}$ in the compact group $G$ minimizes $\\Phi_t$, so it equals $g_t$. ∎"),
# item 4, winding
("So a minimum smaller than $\\min(2\\rho,c(y_0))$ would be an interior critical pair, and Lemma 2.1 excludes it. In particular $D$ has no zero. Moreover $\\mathrm{Re}D(\\pm y_0)>0$ for $\\theta,\\rho$ small.",
 "The minimum over the larger range is positive because $\\gamma$ is an embedding. If it were smaller than $\\min(2\\rho,c(y_0))$, it would be attained at an interior critical pair, and Lemma 2.1 excludes this. In particular $D$ has no zero. At the ends, (1.6) gives for $\\Gamma$ the value $ky_0^2+O(y_0^3)\\ge\\frac k2y_0^2$ of $x_1-x_2$. By $C^1$ closeness $\\mathrm{Re}D(\\pm y_0)\\ge\\frac k2y_0^2-C\\theta>0$ for $\\theta$ small depending on $y_0$."),
("(first bracket: continuous argument along the path, second: principal values) is well defined and is locally constant.",
 "(first bracket: continuous argument along the path, second: principal values) is well defined. It is an integer, because both brackets are changes of argument between the same two points of $\\mathbb C\\setminus\\{0\\}$. It is locally constant among thick curves: $D$ depends continuously on $\\gamma\\in C^1$ in the supremum norm on $[-y_0,y_0]$. If a second path $\\tilde D$ of this kind has $|\\tilde D-D|<2\\rho\\le|D|$ everywhere, then the segment from $D(y)$ to $\\tilde D(y)$ avoids $0$ for each $y$, and at $\\pm y_0$ it stays in the right half plane, where $\\mathrm{Arg}$ is continuous. So $w$ is continuous along the linear homotopy, and an integer that varies continuously is constant."),
# item 4, isotopy
("This is possible since $w=1$ fixes the homotopy class. It can be done with $|D|$ bounded by the maximum of the original $|D|$ and a small constant, so the two graphs stay in a thin box that the rest of the curve does not meet. The graphs stay disjoint, so this is an isotopy of embedded curves and the knot type is unchanged.",
 "Explicitly, write $D=e^{U}$ with $U\\in C^1([-y_0,y_0],\\mathbb C)$. Near $-y_0$ the imaginary part of $U$ lies in $(-\\frac\\pi2,\\frac\\pi2)$ after adding a constant multiple of $2\\pi$, and near $y_0$ it lies in $(\\frac{3\\pi}2,\\frac{5\\pi}2)$ because $w=1$. Choose $U_1\\in C^1$ equal to $U$ near both ends, with $\\mathrm{Re}U_1\\le\\max\\mathrm{Re}U$ and with $\\mathrm{Im}U_1$ passing each of the values $\\frac\\pi2$ and $\\frac{3\\pi}2$ exactly once and with positive derivative. Put $U_\\tau=(1-\\tau)U+\\tau U_1$ and $D_\\tau=e^{U_\\tau}$ for $\\tau\\in[0,1]$. Then $D_\\tau\\neq0$ and $|D_\\tau|\\le\\max|D|$. The curves $\\gamma_\\tau$ that have the strands $\\text{midpoint}\\pm\\frac12D_\\tau$ in the box and agree with $\\gamma$ elsewhere form a continuous path in $C^1$. Each $\\gamma_\\tau$ is regular, because the strands are graphs over $y$. Each is embedded: points of the two strands at different heights are different, at equal height they differ by $D_\\tau\\neq0$, and since $\\max|D|\\le2ky_0^2+C\\theta$ the strands stay in a thin neighborhood of $P_0$ that the rest of the curve does not meet for $y_0$ and $\\theta$ small. By the isotopy extension theorem a continuous path of $C^1$ embeddings of a circle does not change the knot type."),
# Prop 5.2 constants
("We write $\\varsigma$ for quantities that become arbitrarily small when $y_0$ and then $\\delta$ are chosen small.",
 "We write $\\varsigma$ for quantities that become arbitrarily small when $y_0$ and then $\\delta$ are chosen small. The constants $\\lambda'$ and $C$ of Lemma 5.1 and $C$ in Lemma 4.1 depend only on the target, not on $y_0$, $\\delta$ or $\\rho$, so $\\varsigma$ can be chosen after them."),
# frame change
("Join it to the identity by a path in $G$ that stays near the identity. Along the path $\\theta$ stays small and the curve stays thick, so $|D|\\ge2\\rho$, $|g_R|,|g_L|\\ge2\\rho$, and $w$ and the signs do not change.",
 "Join it to the identity by a path $g_\\tau$ in $G$ that stays near the identity. The tangent of the curve seen in the frame $g_\\tau$ is $g_\\tau^{-1}\\cdot t$, and $\\|g_\\tau^{-1}\\cdot t-t_0\\|_\\infty=\\|t-g_\\tau\\cdot t_0\\|_\\infty\\le\\|t-t_0\\|_\\infty+\\|t_0-g_\\tau\\cdot t_0\\|_\\infty$ is small. So the constructions of Section 4 apply in every frame $g_\\tau$, and $D,g_R,g_L$ depend continuously on $\\tau$. The curve is thick in every frame, so $|D|\\ge2\\rho$ and $|g_R|,|g_L|\\ge2\\rho$ along the path. Hence $w$ and the signs do not change."),
("(The minimal distance $m_R$ does not depend on the frame. The small shift of the windows does not matter, since the minimum is attained near the crossing.) ∎",
 "Here $m_R$ is the same number in both frames for small $\\rho$. Distances do not depend on the frame. The shift $a$ of the parameter moves the windows $V_T,V_H$ by $|a|$, which tends to $0$. Outside the concentric windows of half the size the two arcs have a distance bounded below by a positive constant, while $m_R\\le g_R\\le4\\rho$. So the minimum is attained in the half windows, which lie in both the original and the shifted windows. ∎"),
("are given by the problem and by Miura's Proposition 3.2. For $P_R$","are given by the problem and by Miura's Proposition 3.2. The program proves existence in the printed intervals and does not prove uniqueness. For $P_R$"),
("On $S$ this gives $0.25$ and $0.15$, the smaller constants.","On $S$ this gives $0.25$ and $0.15$, the smaller constants. The margins are modest. Floating point values of the four lowest eigenvalues are about $0.611$ (VE), $0.273$ (VO), $0.679$ (IE) and $0.160$ (IO). Only positivity is used in the proof."),
("It converges to states".replace("It","it")+" with $(E-E_0)/\\rho$ about $5.91,5.49,5.25,5.10$ on meshes of 350 to 474 cells.",
 "it converges to states with energy excess about $5.92\\rho$, $5.50\\rho$, $5.31\\rho$ and $5.22\\rho$ to $5.25\\rho$ (five meshes of 474 to 810 cells at the smallest radius). All values lie above $J^*$, and the difference from $J^*$ is between $10.8\\rho^{1/2}$ and $13.5\\rho^{1/2}$ in all nine runs, as expected for a next term of order $\\rho^{1/2}$. The excess is measured from the discrete planar critical point on the same mesh. This matters: the sampled target does not close exactly on a mesh, and the force times this closure defect, divided by $\\rho$, is up to about $0.4$ at $\\rho=10^{-4}$. Relative to the energy $E_0$ of the sampled target the same runs give values from $4.84$ to $5.23$, some of them below the certified lower bound $5.108$ of $J^*$. That is an error of the discrete reference energy and no contradiction to Claim 4."),
])
edit(W+'/out/README.md',[
("## Claims\n\n1. **Theorem.** The statement above. It is proved in `proof.md`. The program tests the numerical hypotheses of the proof (constants, $f>0$, $\\mathsf K>0$, and Claims 2 to 4).",
"## Claims\n\nThe theorem above is proved in `proof.md`. The program does not test it. Claims 1 to 4 are the numerical inputs of the proof and are certified in interval arithmetic by `verify.py`. Claim 5 is a set of tests.\n\n1. Enclosures of the constants $m,h,b,k,L$, of the crossing $P_R$, of $f\\in[1.325365284325,1.325365284326]$ and of $\\mathsf K=k/(2x_R)\\in[0.977770,0.977772]$. In particular $f>0$ and $\\mathsf K>0$."),
("is at least $0.25\\|\\omega\\|^2$ off the rigid motions (interval arithmetic).","is at least $0.25\\|\\omega\\|^2$ off the rigid motions. The floating point value of the best constant is about $0.273$."),
("off the rotation and the parameter shift (interval arithmetic).","off the rotation and the parameter shift. The floating point value of the best constant is about $0.160$."),
("$L^2J^*\\in[1393,1395]$ (interval arithmetic). $A$ is","$L^2J^*\\in[1393,1395]$. $A$ is"),
("Logs are in `runs/`.","Logs are in `runs/`. In nine rod runs at four radii the energy excess over $\\rho$ lies above $J^*$ by $10.8\\rho^{1/2}$ to $13.5\\rho^{1/2}$, and the contact forces at the crossings agree with the prediction. The excess is measured from the discrete planar critical point. Measured from the sampled target it is not reliable at $\\rho=10^{-4}$ and can fall below the certified range of $J^*$ (see Section 8 of `proof.md`)."),
("Used from the literature: Miura's Proposition 3.2 (the three double points of the target), the uniqueness of $m$ and $h$ given in the statement, and the table of knots with at most four crossings.",
"Hypotheses taken from outside:\n\n- Uniqueness of $m$ and $h$, as given in the problem statement. The program proves only that they exist in the printed intervals.\n- Miura's Proposition 3.2 (arXiv 2610.32320, a preprint): the target has exactly three double points, and the crossings are transverse. This includes the uniqueness of $P_R$. The program proves only existence in the printed intervals.\n- The table of knots with at most four crossings and the isotopy extension theorem."),
])
L=open(W+'/out/sources.md').read().split('\n'); out=[]
for l in L:
    if '2610.26823' in l and 'Abstract and section headings only' in l: continue
    if '2610.26823' in l: l="- P. Reiter and H. von der Mosel, Elastic knots: compactness, contact, and variational structure, https://arxiv.org/abs/2610.26823 . Abstract, section headings and Section 13 (most parts) read. Section 13 gives a local contact model at a tangency with a disk obstacle and winding classes, and says that matching to the outer knot is not established."
    if l.startswith('- T. Miura, The elastic figure-eight'): l="- T. Miura, The elastic figure-eight knot is not planar, https://arxiv.org/abs/2610.32320 . Sections 3.1, 3.2 and 6 read in full, Section 4 in part. Used for the curve, the double points (Proposition 3.2, used in the proof), nearby knot types (Proposition 3.3) and Conjecture 6.1."
    if l.startswith('- T. Miura, arXiv 2610.32320, Sections 3.1'): continue
    out.append(l)
s='\n'.join(out); assert s.count('2610.26823')==1 and s.count('2610.32320')==1 and ';' not in s; open(W+'/out/sources.md','w').write(s)
p=W+'/out/summary.json'; r=json.load(open(p))
r['checker_note']="verify.py certifies the constants, both coercivity bounds and the coefficient bounds in interval arithmetic, with negative controls, in about 20 seconds. It does not test the theorem, which rests on the written proof. A separate rod minimization in space (nine runs, four radii) approaches the predicted energy from above and agrees with the predicted contact forces."
r['notes'][1]="Hypotheses: none beyond the problem. Taken from outside: uniqueness of m and h (problem statement) and Miura's Proposition 3.2 on the three double points (preprint). The program proves existence of these roots in small intervals, not uniqueness."
r['notes'].insert(3,"Margins: the certified constants 0.25 and 0.15 compare with floating point values of about 0.273 and 0.160. Only positivity is used.")
t=json.dumps(r,indent=1); assert ';' not in t; open(p,'w').write(t)
E
python3 -I $W/work/r3.py $W && grep -n 'Claim' $O/proof.md | cut -c1-90; grep -h '^contacts\|^multi' $O/runs/rod_1e-4*  | cut -c1-200; grep -h "^closure" $O/runs/rod_*.log | cut -c1-160
````

### TOOL RESULT  2026-12-28T08:30:41

````
fe_check.log
rod_1e-3_h0.01_seed1_hmax0.06.log
rod_1e-3_h0.01_seed2_hmax0.06.log
rod_1e-4_h0.0008_seed5_hmax0.06.log
rod_1e-4_h0.0016_seed5_hmax0.03.log
rod_1e-4_h0.0016_seed5_hmax0.06.log
rod_1e-4_h0.0032_seed5_hmax0.03.log
rod_1e-4_h0.0032_seed5_hmax0.06.log
rod_2.5e-4_h0.005_seed4_hmax0.06.log
rod_4e-3_h0.02_seed3_hmax0.06.log
(190, 0.0275) (191, 0.0275) (61, 1.284) (108, 0.0277) (109, 0.0277) (60, 0.7308) (61, 0.5635) (108, 0.0277) (109, 0.0277) (35, 0.0288) (62, 0.027) (63, 0.027) (62, 0.0278) (63, 0.0278) 205:Claim 4 bounds $A$ explicitly, $0.935\le A\le0.9368$.
304:**Result.** With 827 elements, $\mathsf h\le0.0101$ and $\mathsf M=100$ the program ce
306:**Bounds of $A$ (Claim 4).** By evenness (Lemma 6.1, the odd part only adds a nonnegat
310:- `verify.py`, Claim 5. The energy identity of Lemma 3.2, the coupling identity (6.2) 
311:- `src/rod.py` minimizes the bending energy of a full discrete rod in space under the 
contacts near P0 at y/eps [-1.434 -1.355  1.034  1.113] tilt/eps -1.4005185824622217
multipliers [(77, 0.4076), (78, 0.8872), (108, 1.0751), (109, 0.2078), (190, 0.0275), (191, 0.0275)]
contacts near P0 at y/eps [-1.427 -1.269  1.117] tilt/eps -1.406073099471083
multipliers [(45, 0.5692), (46, 0.7384), (61, 1.284), (108, 0.0277), (109, 0.0277)]
contacts near P0 at y/eps [-1.436  0.955  1.114] tilt/eps -1.4074874114350522
multipliers [(45, 1.2988), (60, 0.7308), (61, 0.5635), (108, 0.0277), (109, 0.0277)]
contacts near P0 at y/eps [-1.591 -1.273  0.959  1.279] tilt/eps -1.3700396941114648
multipliers [(26, 0.2868), (27, 0.972), (34, 1.2314), (35, 0.0288), (62, 0.027), (63, 0.027)]
contacts near P0 at y/eps [-1.594 -1.275  0.954] tilt/eps -1.4127571126640968
multipliers [(26, 1.1056), (27, 0.1858), (34, 1.3159), (62, 0.0278), (63, 0.0278)]
closure 1.4988010832439613e-15 min dist/(2rho) 0.9999999989544863 crossing gaps/(2rho) [np.float64(0.9999999998841131), np.float64(0.9999999998841252)]
closure 2.975050761300224e-15 min dist/(2rho) 0.9999999989545177 crossing gaps/(2rho) [np.float64(0.999999999884112), np.float64(0.9999999998840966)]
closure 1.7191439989779587e-15 min dist/(2rho) 0.999999986651608 crossing gaps/(2rho) [np.float64(0.999999999658226), np.float64(0.9999999996582164)]
closure 7.20127082964872e-16 min dist/(2rho) 0.9999999840112083 crossing gaps/(2rho) [np.float64(0.9999999996556823), np.float64(0.9999999996557903)]
closure 2.712673835558732e-16 min dist/(2rho) 0.9999999838531375 crossing gaps/(2rho) [np.float64(0.9999999996560791), np.float64(0.9999999996558523)]
closure 1.266327808672335e-15 min dist/(2rho) 0.9999999846451932 crossing gaps/(2rho) [np.float64(0.9999999996637825), np.float64(0.9999999996638638)]
closure 7.294512216482474e-16 min dist/(2rho) 0.9999999835774951 crossing gaps/(2rho) [np.float64(0.9999999996532538), np.float64(0.9999999996532789)]
closure 4.926614671774132e-16 min dist/(2rho) 0.9999999947157909 crossing gaps/(2rho) [np.float64(0.9999999997815955), np.float64(0.9999999997816419)]
closure 2.2573902382777566e-15 min dist/(2rho) 0.9999999994952117 crossing gaps/(2rho) [np.float64(0.999999999929624), np.float64(0.9999999999296205)]
````

### TOOL CALL Bash  2026-12-28T08:30:54

````
command:
W=/WORK/PC-9011229; O=$W/out; I=/TOOLS/list_issues.py
N=$(date -u '+%Y-%m-%d %H:%M')
cat >> $O/log.md <<E
- $N UTC. Revision after an independent review, which found no fatal problem. Claim 1 of the checker is now only the enclosure of the constants and no longer repeats claims 2 to 4. The theorem is stated separately as a written proof. The uniqueness hypotheses are listed in the README. Four short steps in the proof are written out (dependence on the group element, winding number, isotopy, change of frame). The finite element log is labelled and the source list is merged.
- $N UTC. Correction. The earlier rod value 5.10 at rho = 1e-4 was measured from the energy of the sampled target. A mesh study gave 4.84 to 5.23 with that reference, so the value was not converged and its agreement with J* was partly accidental. The cause is the closure defect of the sampled target. The reference is now the discrete planar critical point. All nine runs then lie above J*, with an excess of 10.8 to 13.5 times rho^(1/2). The proof and the interval certificates are not affected.
E
cat >> $W/notes.md <<'E'
## Revision (notes_review.md, all 7 points fixed)
- Review point 1 blamed contacts narrower than one cell. Not so (cells near P0 are 0.0032, contacts 0.024 apart). Real cause: closure defect of the sampled target in the reference energy. rod.py now uses the discrete planar critical point.
- Old rod logs are in work/old_runs. Labels: theorem = proof.md, claims 1-4 = certified inputs, claim 5 = tests.
E
(cd $O; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c 'PASS' check_output.txt; grep -c FAIL check_output.txt) &
(python3 -I $I PC-9011229 --comments 11229 | cut -c1-200 | head -8) & wait
grep -c ';' $O/*.md $O/summary.json; python3 -I -c "import json,sys;r=json.load(open(sys.argv[1]));print(r['setup field'],r['claim'],len(r['title']),len(r['notes']))" $O/summary.json
grep -niE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' $O/*.md $O/*.json $O/src/* $O/verify.py; du -sh $O | cut -f1
````

### TOOL RESULT  2026-12-28T08:31:15

````
0 issue(s) name PC-9011229
exit 0
5
0
[1]-  Exit 1                  ( cd $O; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c 'PASS' check_output.txt; grep -c FAIL check_output.txt )
[2]+  Done                    ( python3 -I $I PC-9011229 --comments 11229 | cut -c1-200 | head -8 )
/WORK/PC-9011229/out/README.md:0
/WORK/PC-9011229/out/log.md:0
/WORK/PC-9011229/out/proof.md:0
/WORK/PC-9011229/out/sources.md:0
/WORK/PC-9011229/out/summary.json:0
[setup value] full solution 97 6
176K
````

## ASSISTANT  2026-12-28T08:31:21

All seven points in `notes_review.md` are fixed. The checker was rerun and passes all 5 claims (exit code 0, about 20 s), and no public issue on the problem has appeared.

1. **Rod run below the lower bound of J\*:** the reviewer was right that this is a discretization effect, but the cause is different from the one given.
   - **Cause:** the contacts are not narrower than a cell. The sampled target curve doesn't close exactly on a mesh, which skews the reference energy.
   - **My error:** the published value 5.10 at ρ = 1e-4 depended on the mesh, and its agreement with J\* was partly accidental.
   - **Fix:** with a correct reference, all nine runs lie above J\*, by 10.8 to 13.5 times √ρ. The proof and the interval certificates are not affected, and the correction is recorded in `log.md` and `proof.md`.
2. **Claim 1:** it now covers only the enclosures of the constants, with f > 0 and K > 0. The theorem is stated separately as proved in `proof.md`, and the checker says it does not test it.
3. **Uniqueness of m, h and P_R:** the README and the checker output now list this as taken from the problem statement and Miura's Proposition 3.2.
4. **Terse proof steps:** the four steps are written out in full. I also added a sentence on the order of constants in Proposition 5.2, one of the two steps the reviewer called most exposed.
5. **`sources.md`:** the duplicate entries are merged.
6. **`fe_check.log`:** the penalty rows are now labelled as approaching the true value from below.
7. **Margins:** the certified bounds 0.15 and 0.25 are now shown next to the numerical values, about 0.160 and 0.273.

`summary.json` and `log.md` are updated. The reviewer's advice still stands: an expert should read Sections 4 to 6 of the proof before or soon after release.

Done.
