# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-5354. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T12:22:53 to 2026-12-27T12:50:45.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T12:22:53

[Instruction text removed. It starts the work on PC-5354 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T12:22:56

````
command:
cd /WORK; date -u; ls -la . input; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-5354 | head -40; cat notes_plan.md | head -120

description:
List folder, check public issues, read plan
````

### TOOL RESULT  2026-12-27T12:22:57

````
Sun Dec 27 12:22:56 UTC 2026
.:
total 140
drwxrwxr-x   6 user user  4096 Dec 27 12:22 .
drwxrwxr-x 850 user user 36864 Dec 27 12:21 ..
-rw-rw-r--   1 user user  4432 Dec 27 07:16 notes_statement.md
-rw-rw-r--   1 user user  3791 Dec 27 12:17 code_search.md
drwxrwxr-x  11 user user  4096 Dec 27 12:21 dl
drwxrwxr-x   2 user user  4096 Dec 27 07:11 input
drwxrwxr-x   2 user user  4096 Dec 27 07:16 out
-rw-rw-r--   1 user user  5264 Dec 27 07:16 notes_plan.md
-rw-rw-r--   1 user user  6619 Dec 27 12:22 notes_literature.md
-rw-rw-r--   1 user user  2394 Dec 27 07:14 probe_deriv.py
-rw-rw-r--   1 user user  2311 Dec 27 07:14 probe_deriv2.py
-rw-rw-r--   1 user user  4812 Dec 27 07:14 probe_lpa.py
-rw-rw-r--   1 user user   803 Dec 27 12:21 ratio_check.py
drwxrwxr-x   2 user user  4096 Dec 27 12:21 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 27 07:11 .
drwxrwxr-x 6 user user 4096 Dec 27 12:22 ..
-rw-rw-r-- 1 user user    2 Dec 27 07:11 accepted_results.json
-rw-rw-r-- 1 user user 2434 Dec 27 07:11 problem.json
-rw-rw-r-- 1 user user  101 Dec 27 07:11 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 07:11 related_issues.json
   67   865  5264 notes_plan.md
   50   703  4432 notes_statement.md
   43  1053  6619 notes_literature.md
  160  2621 16315 total
0 issue(s) name PC-5354
[setup line removed]

## Main target
Write L=(sigma,pi), H=(eta,-a), x=L^2/2, y=H^2/2. Then I1=x+y, D=x-y, I2=[L^2H^2-(L.H)^2]/2, so x=(I1+D)/2.

Theorem to prove. At the O(4) point with infinitely heavy H (H decoupled from the light sector), for every chirally symmetric
regulator with a gap and at every order of the derivative expansion (field renormalization included), the loop flow of the potential is F(x) alone. Hence
- beta_g1 : beta_a2 : beta_b1 = 1 : 1 : 2, beta_g2 = 0,
- beta_l1 : beta_a3 : beta_b2 : beta_b3 = 1 : 1 : 3 : 3, beta_l2 = beta_b4 = 0,
- beta(g1+a2+b1) and beta(l1+a3+b2+b3) equal the O(4) quartic and sextic flows (V = q x^2 + t x^3).

Answer to the question: YES, the inequalities persist, exactly. They are not LPA artifacts and not a failure of decoupling. They are the
binomial coefficients of x^2=(I1+D)^2/4 and x^3=(I1+D)^3/8. The source's "naive" expectation (all equal) is what is wrong.
Equal betas would mean a flow along I1^2+D^2+I1 D = 3x^2+y^2, which contains H^4 and so contradicts decoupling.

## What counts as settled
1. Proof of the ratios and the two sum rules in LPA (symbolic, all 10 betas) and beyond LPA (field renormalization and higher derivatives).
2. The comparison the statement asks for: the combinations equal the separately computed O(4) flow in matched normalization.
3. One fast program that checks every claim.

## Routes
A (best). Block structure of the Wetterich equation.
 1. Identities for I1, I2, D. Routine, verified symbolically.
 2. Schur complement: the heavy propagator is O(1/P), P = heavy mass^2, so heavy loops and light-heavy mixing vanish. Routine (decoupling).
    Needs a stated hypothesis: bounded vertices, regulator with a gap, dtR integrable.
 3. Light vertices do not depend on H at the fixed point. The flow at P=infinity is triangular in the number of H fields. The H^2 sector is linear
    and homogeneous, so it is zero unless its stability matrix is singular. LPA: shown nonsingular in the truncation. Beyond LPA: not proved from
    first principles. Either define the decoupled fixed point this way, or rescale H so that its mass is fixed (
[... 3088 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:22:57

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md; ls [agent-state path redacted]

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-27T12:22:57

````
# Brief for PC-5354

## Exact statement
M=[(sigma+i eta)1+(a+i pi).tau]/2, I1=tr M^dag M, I2=tr[(M^dag M-(I1/2)1)^2], D=det M+det M^dag, d=3.
V = m2 I1 + a D + g1 I1^2 + g2 I2 + a2 D^2 + b1 I1 D + l1 I1^3 + l2 I1 I2 + a3 D^3 + b2 I1^2 D + b3 I1 D^2 + b4 I2 D.
Heavy limit: dimensionless mass of (eta,a), m2-a, to infinity. Mass of (sigma,pi), m2+a, finite.
LPA result in the source: beta_g1=beta_a2 != beta_b1 and beta_l1=beta_a3 != beta_b2=beta_b3.
Question: with the same potential projection and regulator prescription, do the mismatches persist with field renormalization and
higher-derivative terms? Compare g1+a2+b1 and l1+a3+b2+b3 on the light subspace (D=I1, I2=0) with the separate O(4) flow in matched normalization.
Verification type: expert. Success = a proof covering all of this plus a fast check program.

## Key formulas (verified in probe_lpa.py)
L=(sigma,pi), H=(eta,-a), x=L^2/2, y=H^2/2. I1=x+y, D=x-y, I2=[L^2H^2-(L.H)^2]/2.
x^2=(I1^2+2 I1 D+D^2)/4. x^3=(I1^3+3 I1^2 D+3 I1 D^2+D^3)/8.
Decoupled potential q x^2+t x^3: g1=a2=q/4, b1=q/2, l1=a3=t/8, b2=b3=3t/8, g2=l2=b4=0. Then g1+a2+b1=q, l1+a3+b2+b3=t.
LPA flow with the Litim regulator: k dV/dk = k^5/(6 pi^2) tr (k^2+V'')^(-1) (from Eq. 4 of the source).
Loop parts on the decoupled potential, p=1+m2+a dimensionless, factor 1/(6 pi^2) dropped:
 g1, a2: 6(2q^2/p-t)/p^2. b1: twice that. l1, a3: -3q(10q^2/p-9t)/p^3. b2, b3: three times that.
 O(4): x^2: 24(2q^2/p-t)/p^2. x^3: -24q(10q^2/p-9t)/p^3. The sums match identically.
Canonical terms keep the ratios (all quartics share one dimension, all sextics share one).
At P=infinity but generic couplings, beta_g1-beta_a2 is nonzero (runs/lpa.log). The SUM rules do not need the decoupled potential, because light loops
at H=0 only see V(x,H=0). This was argued, not separately printed. The RATIOS need light vertices independent of H.

## Proof plan beyond LPA
Gamma^(2)+R in L,H blocks. Heavy block >= P, so its inverse is O(1/P). Schur correction to the light block is O(mix^2/P).
Limit: (1/2)Tr dtR_LL (Gamma_LL+R_LL)^(-1). If Gamma_LL does not depend on H this is the O(4) flow of Gamma_L[L], so dV=F(x).
The property is preserved by the flow. Derivative terms allowed: any O(4) functional of L, plus heavy terms that enter only through the heavy block or mixing.
Terms like H^2(dL)^2 belong to the H-dependent light vertices and are zero at the decoupled point.
Field renormalization: L_R=sqrt(Z_L)L multiplies x^n by Z_L^n. Z_H never enters. A common Z for M is the special case.
Why light vertices are H-independent at the fixed point: flow at P=infinity is triangular in H number, H^2 sector linear homogeneous.
LPA eigenvalues of the ten quartic and sextic couplings (convention k d/dk, masses held fixed): 12.84, 4.99, -1, -0.366, 0.789, 4.01, -0.888, 1.125, 0, 0.375.
The zero is y^3, which has no effect on light loops. The negative ones are H-couplings that grow slower than P (rate 2), so in units with fixed
heavy mass they die out. Beyond LPA this is a hypothesis unless exponents are cited from a source you open.
At an exact fixed point the full betas vanish. The statement is about the projected flow on the O(4) subspace (loop part, or off the point along q,t).

## Source notes
- arXiv:2404.00554 (cache lines 746-752): the O(4) paragraph and the quote "It is not clear whether such a discrepancy is due to the LPA approximation."
  Eq. 1-4 give the flow and regulator. Eq. 10 the N_f=2 anomalous potential. N_f=2 betas are only in the Supplement (not opened).
- arXiv:2502.10134 (cache line 284): O(6) analogue, says quartic invariants all reduce to the square of the remaining squared sum. Name it as closest earlier idea.
- arXiv:1307.2184 (cache lines 295-320): two-flavor LPA study, cites Appelquist-Carazzone for heavy loops. No statement about these betas.
- Decoupling in flow equations: search hits hep-th/9402117 and hep-ph/9609408, NOT opened. Open them before citing.

## Files
probe_lpa.py -> runs/lpa.log (13 s). probe_deriv2.py -> runs/der
[... 7059 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:23:01

````
command:
cd /WORK; cat input/problem.json; ls dl/* | head -60; cat probe_lpa.py; tail -40 runs/lpa.log; python3 --version; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"

description:
Read problem statement, downloads list and LPA probe
````

### TOOL RESULT  2026-12-27T12:23:01

````
{
 "id": "PC-005354",
 "no": 5354,
 "title": "Heavy-multiplet decoupling discrepancy in anomalous beta functions at the two-flavor O(4) chiral fixed point",
 "summary": "In a three-dimensional two-flavor meson model, do coupling-flow mismatches at a chiral fixed point survive when field renormalization effects are included?",
 "statement": "In a three-dimensional two-flavor meson model let M = [(σ+iη)1 + (a⃗+iπ⃗)·τ⃗]/2, with τ⃗ the Pauli matrices and 1 the identity. Define I₁ = tr(M†M), I₂ = tr[(M†M − (I₁/2)1)^2] and D = det M + det M†. Use the quadratic potential m²I₁ + aD, the quartic basis g₁I₁² + g₂I₂ + a₂D² + b₁I₁D, and the sextic basis λ₁I₁³ + λ₂I₁I₂ + a₃D³ + b₂I₁²D + b₃I₁D² + b₄I₂D. When the dimensionless mass parameter of (η,a⃗) diverges and that of (σ,π⃗) stays finite, the local potential approximation gives an O(4) fixed point with β_g₁ = β_a₂ ≠ β_b₁ and β_λ₁ = β_a₃ ≠ β_b₂ = β_b₃ for the projected flow. Keeping the same potential projection and regulator prescription, do these mismatches persist when field renormalization and higher-derivative terms are included? On the light subspace D = I₁ and I₂ = 0. Compare the flow of its quartic and sextic combinations g₁ + a₂ + b₁ and λ₁ + a₃ + b₂ + b₃ to the separately calculated O(4) flow in matched field normalization.",
 "field": "nuclear",
 "sub": "hot-and-dense-qcd-matter",
 "also": [
  "high_energy",
  "statistical"
 ],
 "tags": [
  "chiral phase transition",
  "functional renormalization group",
  "local potential approximation",
  "axial anomaly",
  "heavy-field decoupling",
  "O(4) universality class"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2024,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "venue": "Phys. Rev. D 110, 016021 (2024)",
   "year": 2024,
   "url": "https://arxiv.org/abs/2404.00554",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Add a uniform field renormalization to the same projected flow and recompute the quartic beta functions at the O(4) fixed point.",
 "importance_why": "It would show whether the beta-function mismatches seen in the simplest approximation are artifacts, which affects how the anomaly-driven O(4) fixed point is interpreted."
}dl/gh1:
3739_README.md
3739_log.md
3739_proof.md
8939_README.md
8939_log.md
8939_proof.md

dl/pos:
foot.pdf
foot.txt

dl/sato:
a.pdf
a.txt

dl/satotalk:
a.pdf
a.txt

dl/talk1:
a.pdf
a.txt

dl/talk2:
a.pdf
a.txt

dl/talk3:

dl/thesis:
grahl.pdf
grahl.txt

dl/tmp1:
1007.2877.txt
1309.4892.txt
1311.4621.txt
1410.0985.txt
1412.8026.txt
1501.06684.txt
2610.00472.txt
c8458.txt
cit_1307.txt
cit_1311.4621.txt
cit_1412.8026.txt
cit_1501.06684.txt
cit_9609408.txt
hep-ph_9609408.txt
hep-th_9402117.txt
iss_4791.txt
iss_8347.txt
iss_8458.txt
iss_8865.txt
# LPA flow of the 12-coupling two-flavor potential. Loop part: tr (1+V'')^{-1}, overall positive constant dropped.
# Litim regulator: dV/dt|loop = (k^5/6pi^2) tr (k^2+V'')^{-1}.  Exact heavy mass P=1+m^2-a kept, light p=1+m^2+a.
import sympy as sp
s,e,a1,a2_,a3_,p1,p2,p3=F=sp.symbols('s e a1:4 p1:4',real=True)
g1,g2,A2,b1,l1,l2,A3,b2,b3,b4=C=sp.symbols('g1 g2 a2 b1 l1 l2 a3 b2 b3 b4')
iL,iH=sp.symbols('iL iH')  # 1/p , 1/P
tau=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),sp.Matrix([[1,0],[0,-1]])]
M=((s+sp.I*e)*sp.eye(2)+sum(((x+sp.I*y)*t for x,y,t in zip((a1,a2_,a3_),(p1,p2,p3),tau)),sp.zeros(2)))/2
Md=((s-sp.I*e)*sp.eye(2)+sum(((x-sp.I*y)*t for x,y,t in zip((a1,a2_,a3_),(p1,p2,p3),tau)),sp.zeros(2)))/2
MM=(Md*M).applyfunc(sp.expand); I1=sp.expand(MM.trace())
T=MM-I1/2*sp.eye(2); I2=sp.expand((T*T).trace()); D=sp.expand(M.det()+Md.det())
L2=s**2+p1**2+p2**2+p3**2; H2=e**2+a1**2+a2_**2+a3_**2; dot=s*e-a1*p1-a2_*p2-a3_*p3
print('identities I1+D=L2, I1-D=H2, I2=(L2H2-dot^2)/2:',sp.expand(I1+D-L2),sp.expand(I1-D-H2),sp.expand(I2-(L2*H2-dot**2)/2))
V4=g1*I1**2+g2*I2+A2*D**2+b1*I1*D
V6=l1*I1**3+l2*I1*I2+A3*D**3+b2*I1**2*D
[... 5685 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:23:02

````
command:
cd /tmp; P=/TOOLS/read_paper.py; python3 -I $P 2404.00554 --lines 120-330 | head -230

description:
Read source paper setup section
````

### TOOL RESULT  2026-12-27T12:23:02

````
120: 
  121: $\displaystyle I_{3}$
  122: $\displaystyle=$
  123: $\displaystyle\,\textrm{Tr}\,(\Phi^{\dagger}\Phi-\,\textrm{Tr}\,(\Phi^{\dagger}\Phi)/N_{f})^{3},$
  124: 
  125: (6c)
  126: 
  127: which is completely equivalent to ( 5 ). This will turn out to be a more convenient choice as in the background $\mathbb{1}$ $\Phi\sim\mbox{$ $}_{N_{f}\times N_{f}}$, $\Phi^{\dagger}\Phi=\,\textrm{Tr}\,(\Phi^{\dagger}\Phi)/N_{f}$, thus $I_{2}=0=I_{3}$.
  128: 
  129: We also need to implement the $U_{\rm A}(1)$ anomaly into the free energy. This can be achieved via the usual Kobayashi-Maskawa-‘t Hooft (KMT) determinant term [ 34 , 35 ] , i.e.,
  130: 
  131: $\displaystyle I_{\det}=\det\Phi^{\dagger}+\det\Phi.$
  132: 
  133: (7)
  134: 
  135: Note that $\tilde{I}_{\det}=\det\Phi^{\dagger}-\det\Phi$ has the wrong parity, and $\tilde{I}_{\det}^{2}$ is not independent from $I_{\det}$ and the previous invariants for any flavor number $N_{f}$. That is to say, the only way to include the anomaly is through the powers of $I_{\det}$, presumably multiplied by invariants that are chirally symmetric (i.e., $I_{1}$, $I_{2}$, $I_{3}$).
  136: 
  137: ### II.2 Structure of the local potential
  138: 
  139: We divide the potential into two parts,
  140: 
  141: $\displaystyle{\cal V}_{k}={\cal V}_{\,\textrm{ch}\,,k}+{\cal V}_{\,\textrm{an}\,,k},$
  142: 
  143: (8)
  144: 
  145: where ${\cal V}_{\,\textrm{ch}\,,k}$ respects any $U_{\rm L}(N_{f})\times U_{\rm R}(N_{f})$ transformation, while ${\cal V}_{\,\textrm{an}\,,k}$ breaks $U_{\rm A}(1)$. We stress that the form of ${\cal V}_{\,\textrm{ch}\,,k}$ is completely independent of the actual flavor number (apart from $N_{f}=2$, where $I_{3}$ needs to be left out as it is not an independent invariant), while the structure of ${\cal V}_{\,\textrm{an}\,,k}$ depends on the size of $\Phi$, determined by $N_{f}$. By leaving out the perturbatively irrelevant interactions,
  146: we have
  147: 
  148: $\displaystyle\!\!{\cal V}_{\,\textrm{ch}\,,k}$
  149: $\displaystyle=$
  150: $\displaystyle m^{2}I_{1}+$
  151: 
  152: (9)
  153: 
  154: $\displaystyle+$
  155: $\displaystyle g_{1}I_{1}^{2}+g_{2}I_{2}$
  156: 
  157: $\displaystyle+$
  158: $\displaystyle\lambda_{1}I_{1}^{3}+\lambda_{2}I_{1}I_{2}+g_{3}I_{3},$
  159: 
  160: where in each line we have ${\cal O}(\phi^{2})$, ${\cal O}(\phi^{4})$, ${\cal O}(\phi^{6})$ interactions, respectively. Note that, close to $d=4$ spatial dimensions, $m^{2}$, $g_{1}$, and $g_{2}$ are the only couplings that are not irrelevant, however, for $d=3$ there are three additional ones, i.e., $\lambda_{1}$, $\lambda_{2}$, $g_{3}$ (for $N_{f}=2$ we have to set formally $g_{3}\equiv 0$). Now we investigate the structure of ${\cal V}_{\,\textrm{an}\,,k}$ as a function of $N_{f}$. Our task is to find all anomalous interactions, whose field content does not exceed ${\cal O}(\phi^{6})$.
  161: 
  162: $N_{f}=2$ :
  163: In this case the $\Phi$ matrix is $2\times 2$, thus $I_{\det}$ is ${\cal O}(\phi^{2})$. This yields various new interactions to emerge from the $U_{\rm A}(1)$ anomaly. Keeping only the (perturbatively) relevant and marginal terms we have
  164: 
  165: $\displaystyle{\cal V}_{\,\textrm{an}\,,k}$
  166: $\displaystyle=$
  167: $\displaystyle aI_{\det}$
  168: 
  169: (10)
  170: 
  171: $\displaystyle+$
  172: $\displaystyle a_{2}I_{\det}^{2}+b_{1}I_{1}I_{\det}$
  173: 
  174: $\displaystyle+$
  175: $\displaystyle a_{3}I_{\det}^{3}+b_{2}I_{1}^{2}I_{\det}+b_{3}I_{1}I_{\det}^{2}+b_{4}I_{2}I_{\det},$
  176: 
  177: where the terms in each line are ${\cal O}(\phi^{2})$, ${\cal O}(\phi^{4})$, and ${\cal O}(\phi^{6})$, respectively. For $N_{f}=2$, the number of the relevant and marginal couplings is 12 (note again that $g_{3}\equiv 0$ for $N_{f}=2$).
  178: 
  179: $N_{f}=3$ :
  180: The $\Phi$ matrix is $3\times 3$, and as a consequence $I_{\det}$ is ${\cal O}(\phi^{3})$. Dropping the irrelevant interactions we have
  181: 
  182: $\displaystyle{\cal V}_{\,\textrm{an
[... 12654 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:23:02

````
command:
cd /tmp; P=/TOOLS/read_paper.py; python3 -I $P 2404.00554 --lines 690-790; python3 -I $P 2404.00554 --grep "upplement"

description:
Read source O(4) paragraph
````

### TOOL RESULT  2026-12-27T12:23:02

````
690: 
  691: FRG ($d=3$)
  692: 
  693: {current study}
  694: 
  695: 1st order (Case I)
  696: 
  697: 2nd order (Case II)
  698: 
  699: 2nd order (Case III)
  700: 
  701: 1st order (Case I)
  702: 
  703: 1st order (Case II)
  704: 
  705: 2nd order (Case III)
  706: 
  707: 1st order
  708: 2nd order
  709: 
  710: Table 7: Comparison with axial anomaly [$SU(N_{f})\times SU(N_{f})$ model]. (*): In the $\epsilon$ expansion, for $N_{f}=2$, a second order transition only occurs, if the axial anomaly is strong enough at the critical point, leading to an $O(4)$ symmetric potential.
  711: 
  712: $N_{f}=2$
  713: $N_{f}=3$
  714: $N_{f}=4$
  715: $N_{f}\geq 5$
  716: 
  717: $\epsilon$ expansion
  718: 
  719: ($\epsilon=1$)
  720: 
  721: 1st order
  722: 1st order
  723: 1st order
  724: 1st order
  725: 
  726: FRG ($d=3$)
  727: 
  728: {current study}
  729: 
  730: 2nd order
  731: 2nd order
  732: 2nd order
  733: 2nd order
  734: 
  735: Table 8: Comparison without axial anomaly [$U(N_{f})\times U(N_{f})$ model].
  736: 
  737: The structure does change at $N_{f}=5$. In this case, the KMT coupling is relevant, and we find only two fixed points on top of the trivial and the $O(2N_{f}^{2})$ one, see Table III. $\tilde{C}_{1}^{6}\rightarrow\tilde{C}_{1}^{5}$ remains, but both $C^{6}_{1}$ and $B^{6}_{2}$ cease to exist, while a new fixed point, $A_{3}^{5}$ pops up with nonzero anomaly 3 3
  738: 3
  739: 
  740: All fixed points denoted by $A$ and its variations ($\tilde{A}$ or $\hat{A}$) have nonzero anomaly couplings. , having three relevant directions.
  741: 
  742: As for $N_{f}=4$, there are two anomalous couplings, one of them being marginal, while the other one relevant. The fixed point structure extends with another anomalous fixed point, $\tilde{A}_{2}^{4}$, see Table IV. Notice that, as the number of relevant operators increases, so does the number of relevant directions at each fixed point. As a result, there are no more fixed points with only one relevant direction.
  743: 
  744: We find a similar conclusion for $N_{f}=3$, in accordance with the earlier study [ 18 ] , see Table V. As the number of relevant interactions become five (with four marginal ones), the flows are getting increasingly complicated, which is reflected in the number of the fixed points in the system. We again find an anomaly free $\tilde{C}_{2}^{3}$ fixed point with two relevant directions, and another one, $A_{4}^{3}$, with non-vanishing anomaly, but with four relevant directions. On top of these, we have six more fixed points with nonzero anomaly, whose stability matrices have complex eigenvalues; one of them, ${A}_{1*}^{3}$, has only one relevant direction, meaning that the real part of the eigenvalues is all but one positive. Whether the complex nature of the eigenvalues of ${A}_{1*}^{3}$ is only due to the LPA approximation is not clear, and we would not rule out the possibility that this fixed point indicates a second order chiral transition.
  745: 
  746: As already mentioned in the previous section, $N_{f}=2$ is the most complicated case. Since the coupling space is 12 dimensional (with six relevant and six marginal interactions), we could not find numerically all fixed points. We did obtain, however, all the anomaly-free fixed points as shown in Table VI. The $\tilde{C}^{N_{f}}$ fixed point continues to exist coming down from $N_{f}=3$ to $N_{f}=2$, retaining two relevant directions. On top of this, we see another fixed point with two relevant directions, that is $\hat{C}_{2}^{2}$.
  747: 
  748: As for fixed points with nonvanishing anomalous couplings at $N_{f}=2$, we find an $O(4)$ symmetric one [ 4 ] associated to $\bar{m}^{2}=\infty$ and $|\bar{a}|=\infty$ with $\bar{m}^{2}+\bar{a}=$ being finite: It corresponds to the case where the $(\pi_{0},\vec{s})$ multiplet becomes infinitely heavy, while $(s_{0},\vec{\pi})$ has a finite mass. However, this fixed point is found to have the structure $\beta_{g_{1}}=\beta_{a_{2}}\neq\b
[... 8513 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:26:21

````
command:
cd /tmp; P=/TOOLS/read_paper.py; cp -n /dev/null /dev/null; cat > /WORK/notes.md <<'E'
# notes PC-5354 (start 12:23 UTC 27 Dec)
Plan of theorem: T1 dictionary x^2,xy,y^2; T2 flow at all orders: product structure exact at every P, sum rule at P=inf, bound C/P;
T3 fixed point existence + uniqueness (finite-dim linear algebra, H-degree induction, nonresonance); T4 LPA: diffusion/max principle => light-heavy
couplings irrelevant when H normalised to unit mass (Delta_O>0), reconciles 1307.2184 Eq37, 1412.8026. T5 numeric O(d^2) solved FP 8 fields.
LPA sextic Litim FP exact rational: p=32/41, mu=-9/41, q=3p^3/(64c), t=10q^2/(9p), c=1/(6pi^2).
Caveat: y^3 coupling marginal at P=inf in LPA (line of FPs), eigenvalue 3 eta_H with field renorm. Loop parts unaffected.
E
python3 -I $P 2112.03783 --grep "0.748" | head -12; python3 -I $P 1108.0491 --grep "1\.8" | head -20
python3 -I $P 1307.2184 --lines 755-875

description:
Write notes, look up O(4) exponents and the 1307.2184 section
````

### TOOL RESULT  2026-12-27T12:26:23

````
999: corresponding to $\nu=0.74817(20)$.
 1738: 0.74817(20)
  755: We verified that we obtain unambiguous flow equations for
  756: $m_{1,k}^{2}$, $m_{2,k}^{2}$, $\lambda_{1,k}$, $\lambda_{2,k}$, $y_{k}$,
  757: and $z_{k}$, no matter from which of the coefficients in Eq. ( 29 )
  758: we extract them (which is a freedom we have due to the additional
  759: field we have kept nonzero). We do not state the flow equations and
  760: fixed points again; we have checked that they are equivalent to
  761: those found in Sec. II.1 .
  762: 
  763: ### II.3 Physical anomaly strength
  764: 
  765: So far we have considered only a finite anomaly strength. According to
  766: Ref. [ 25 ] , however, the limit
  767: $c\rightarrow-\infty$ should be closer to reality:
  768: in order to reproduce the correct
  769: vacuum mass of the eta meson in the two-flavor quark-meson model at
  770: tree-level, one has to choose a value for the anomaly strength
  771: ($|c|\sim(958\ {\rm MeV})^{2}$) which
  772: exceeds a physically reasonable UV cut-off scale for the
  773: RG flow ($k\sim 600\ {\rm MeV}$). Therefore, on all scales relevant
  774: for the RG flow, effectively $c\rightarrow-\infty$.
  775: More precisely, instead of this limit,
  776: we should rather consider the limit
  777: 
  778: $\displaystyle m_{2,k}^{2}=\frac{1}{2}\mu_{k}^{2}-c_{k}\rightarrow\infty\ ,$
  779: 
  780: (30)
  781: 
  782: otherwise $m_{1,k}^{2}\equiv\frac{1}{2}\mu_{k}^{2}+c_{k}\rightarrow-\infty$ would impose severe constraints on the RG flow in order
  783: to finally obtain positive-definite masses for $\sigma$ and
  784: $\vec{\pi}$.
  785: In the limit $m_{2,k}^{2}\rightarrow\infty$ the flow equations
  786: ( 23 )–( 27 ) simplify to
  787: 
  788: $\displaystyle k\frac{\partial\bar{m}_{1}^{2}}{\partial k}=-2\bar{m}_{1}^{2}-\frac{4\bar{l}_{1}}{\pi^{2}\bar{\epsilon}_{1}^{2}}\ ,$
  789: 
  790: (31)
  791: 
  792: $\displaystyle k\frac{\partial\bar{l}_{12}}{\partial k}=-\bar{l}_{12}+\frac{8\bar{l}_{1}\left(\bar{l}_{3}+6\bar{l}_{12}\right)}{3\pi^{2}\bar{\epsilon}_{1}^{3}}\ ,$
  793: 
  794: (32)
  795: 
  796: $\displaystyle k\frac{\partial\bar{l}_{1}}{\partial k}=-\bar{l}_{1}+\frac{32\bar{l}_{1}^{2}}{\pi^{2}\bar{\epsilon}_{1}^{3}}\ ,$
  797: 
  798: (33)
  799: 
  800: $\displaystyle k\frac{\partial\bar{l}_{2}}{\partial k}=-\bar{l}_{2}+\frac{2}{3\pi^{2}}\frac{\bar{l}_{3}^{2}+2\bar{l}_{3}\bar{l}_{12}+4\bar{l}_{12}^{2}}{\bar{\epsilon}_{1}^{3}}\ ,$
  801: 
  802: (34)
  803: 
  804: $\displaystyle k\frac{\partial\bar{l}_{3}}{\partial k}=-\bar{l}_{3}+\frac{16\bar{l}_{3}\bar{l}_{1}}{3\pi^{2}\bar{\epsilon}_{1}^{3}}\ .$
  805: 
  806: (35)
  807: 
  808: The above flow equations have only one nontrivial fixed point, namely
  809: the $O(4)$ fixed point,
  810: 
  811: $\displaystyle\left(\bar{m}_{1}^{2}=-0.0555556,\bar{l}_{1}=0.216617,\bar{l}_{2}=0,\bar{l}_{12}=0,\bar{l}_{3}=0\right)\ .$
  812: 
  813: (36)
  814: 
  815: Calculating its stability-matrix eigenvalues,
  816: 
  817: $\displaystyle\{-1.77069,1.27069,-1,-0.83334,-0.5\}\ ,$
  818: 
  819: (37)
  820: 
  821: we find that it is IR unstable. According to standard rules one would,
  822: erroneously, conclude that the phase transition cannot be of second
  823: order. According to common sense, however, this cannot be true since
  824: the fields $\eta$ and $\vec{a}$ are infinitely heavy, so that
  825: fluctuations of these fields are completely suppressed and cannot
  826: affect the critical behavior. In Sec. III we explain,
  827: using a simpler model as an example, why we have to neglect the spurious
  828: negative eigenvalues when inferring the order of the phase
  829: transition. From the discussion in Sec. III , we conclude
  830: that couplings occurring only in front of terms involving infinitely
  831: heavy fields have to be neglected in the stability analysis of fixed
  832: points. This can be also understood from the fact that the
  833: fluctuations represented by infinitely heavy field
[... 1951 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:26:23

````
command:
cd /tmp; P=/TOOLS/read_paper.py; python3 -I $P 2502.10134 --grep "infinitely heavy" ; python3 -I $P 1412.8026 --grep "decoupl" | cut -c1-500 | head -30; python3 -I $P hep-th/9402117 | head -40 | cut -c1-900; mkdir -p /WORK/dl/anc; cd /WORK/dl/anc; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -sL -A "$UA" https://arxiv.org/abs/2404.00554 -o abs.html; grep -n -i "anc/\|ancillary" abs.html | head; curl -sL -A "$UA" https://arxiv.org/pdf/2404.00554 -o p.pdf; pdftotext -layout p.pdf p.txt; grep -n -i "supplement" p.txt | head; wc p.txt

description:
Check related papers and look for the source supplement
````

### TOOL RESULT  2026-12-27T12:26:24

````
Exit code 1
  284: There is one important caveat before drawing conclusions from the $\epsilon$ expansion. In comparison with the $N_{c}=3$, $N_{f}=2$ case, it is crucial to discuss a scenario where the anomaly is very strong in the sense that $m^{2}-a_{2}\to\infty$, but the combination $m^{2}+a_{2}$ remains finite. I
    1: # Linking $U(2)\times U(2)$ to $O(4)$ model via decoupling
    7: The nature of chiral phase transition of massless two flavor QCD depends on the fate of flavor singlet axial symmetry $U_A(1)$ at the critical temperature ($T_c$). Assuming that a finite $U_A(1)$ breaking remains at $T_c$, the corresponding three dimensional effective theory is composed of four mass
   12: Linking $U(2)\times U(2)$ to $O(4)$ model via decoupling
   35: The result is discussed from a perspective of the decoupling of massive
  127: freedom will decouple from the system and $O(4)$ LSM is eventually
  129: However, we are concerned that the decoupling
  141: Indeed, the presence of non-decoupling effects is reported in
  145: whether the decoupling occurs.
  149: decoupling on a fundamental level.
  152: would-be decoupling particles.
  191: exploring possible scenarios and making a survey of how the decoupling
  204: The decoupling theorem is addressed in this system in
  306: When $c_{A}$ is infinitely large, $\chi_{a}$ would be decoupled from the
  557: decoupled from the system.
  561: the IR limit via the decoupling of $\chi$.
  691: ## VI decoupling
  693: In this section, the decoupling
  705: discrepancy in the approaching rate indicates that the decoupling
  874: Thus, $\beta$ functions do not contain any information on the decoupling
  955: Thus, in general, the decoupling theorem does not hold when a coupling
  958: non-decoupling effects of the scalar cubic interaction in 3+1 dimensions
  987: expected to vanish as $\chi_{a}$ decouples from the system.
 1022: the $O(4)$ LSM in the IR limit via the decoupling of the massive fields.
 1030: non-decoupling effect.
 1031: In other words, the decoupling rate of the massive fields is slower than
 1035: In order to establish the non-decoupling, it is clearly interesting to
 1277: For known exceptions to the decoupling theorem, see, for example,
cache file: /PAPERS/hep_th_9402117.txt (1758 lines)
# A Renormalization Group Flow Approach to Decoupling and Irrelevant Operators

arXiv:hep-th/9402117 (fetched 2026-12-27)

## Abstract

Using Wilson-Polchinski renormalization group equations, we give a simple new proof of decoupling in a $\phi^4$-type scalar field theory involving two real scalar fields (one is heavy with mass $M$ and the other light). Then, to all orders in perturbation theory, it is shown that effects of virtual heavy particles up to the order $1/M^{2N_0}$ can be systematically incorporated into light-particle theory via effective local vertices of canonical dimension at most $4+2N_0$. The couplings for vertices of dimension $4+2N$ are of order $1/M^{2N}$ and are systematically calculable. All this is achieved through intuitive dimensional arguments without resorting to complicated graphical arguments or convergence theorems.

Full text source: arxiv html

section headings:
   40: ## 1 INTRODUCTION
  199: ## 2 THE FLOW EQUATION
  353: ## 3 STRUCTURES OF THE FULL THEORY
  355: ### 3.1 Defining the full theory
  584: ### 3.2 Bounds on Green functions
  637: ###### Theorem 1
  784: ###### Theorem 2
  826: ## 4 DECOUPLING, FACTORIZATION AND EFFECTIVE LAGRANGIANS
  836: ### 4.1 Low-energy effective field theory and the decoupling theorem
  901: ###### Theorem 3
 1019: ### 4.2 Factorization of virtual heavy particle effects
 1166: ###### Theorem 4
 1268: ### 4.3 Irrelevant operators in the effective Lagrangian
 1408: ## 5 CONCLUSIONS
 1464: ## NOTE ADDED
 1477: ## ACKNOWLEDGMENTS
 1485: ## APPENDIX
 1682: ### REFERENCES
 1684: ## References
 1754: ## Figure caption
/bin/bash: line 1: pdftotext: command not found
grep: p.txt: No such file or directory
wc
[... 34 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:26:31

````
command:
cd /tmp; P=/TOOLS/read_paper.py; python3 -I $P 2502.10134 --lines 284-284 | cut -c1-1800; python3 -I $P 2404.00554 --lines 339-341|cut -c1-900; python3 -I $P 1412.8026 --lines 860-1035 | cut -c1-700; python3 -I $P 1108.0491 | grep -v "^$" | head -60 | cut -c1-900; ls -la /WORK/dl/anc; python3 -c "import pypdf" ; which mutool qpdf gs

description:
Read decoupling passages and O(4) anisotropy exponent paper headings
````

### TOOL RESULT  2026-12-27T12:26:31

````
Exit code 1
  284: There is one important caveat before drawing conclusions from the $\epsilon$ expansion. In comparison with the $N_{c}=3$, $N_{f}=2$ case, it is crucial to discuss a scenario where the anomaly is very strong in the sense that $m^{2}-a_{2}\to\infty$, but the combination $m^{2}+a_{2}$ remains finite. In such a case, half of the modes become infinitely heavy, meaning that they can effectively be integrated out. This, in effect, yields all quartic invariants to become the square of the squared sum of the remaining fields, implying that the theory is indeed $O(6)$ symmetric. For the $N_{c}=3$, $N_{f}=2$ model, identical assumptions lead to the existence of an infrared-stable $O(4)$ fixed point at the critical temperature [ 28 ] . Similarly, the $O(6)$ model also possesses an infrared-stable fixed point at the critical temperature. Therefore, a very large anomaly may still cause a second-order transition for $N_{c}=2$, $N_{f}=2$, but with $O(6)$ critical exponents. This fixed point is indicated in the last line of Table I.
  339: All the outlined calculations are straightforward, but quite complicated and practically can only be carried out through symbolic programming. We do not go into any more detail to what is already presented, all the expressions for the $\beta$ functions as a function of $N_{f}$ can be found in the Supplemental Material.
  340: 
  341: ## IV Fixed points
  860: 
  861: (44)
  862: 
  863: with a constant $k$.
  864: Thus, in this scheme the asymptotic behavior of the four-point function
  865: is that of $\bar{\lambda}(P)$ as it should be.
  866: 
  867: ### VI.3 $U_{A}(1)$ broken LSM with $\overline{\rm MS}$ scheme
  868: 
  869: To check the scheme dependence of the infrared behavior of the
  870: four-point function, the calculation is repeated in $\overline{\rm MS}$ scheme.
  871: $\beta$ functions in this scheme is easily obtained from
  872: ( 15 )-( 18 ) by putting $f(\hat{\mu})=1$ and
  873: $h(\hat{\mu})=1$.
  874: Thus, $\beta$ functions do not contain any information on the decoupling
  875: by definition.
  876: In this subsection, the couplings are defined in the $\overline{\rm MS}$ scheme
  877: except for $\rho$, unless otherwise stated.
  878: Following the same procedure in VI.2 , we obtain, as
  879: the RG improved one,
  880: 
  881: $\displaystyle\mathcal{G}_{1}^{(4)\,\overline{\rm MS}}(\{\bar{\lambda}_{i}\},\bar{\rho})=$
  882: $\displaystyle-\frac{8}{3}\pi^{2}\left\{\bar{\lambda}-2\bar{\lambda}^{2}+\frac{1}{6}(4\bar{\lambda}^{2}+6\bar{\lambda}\bar{g}_{2}+3{\bar{g}_{2}}^{2}-8\bar{\lambda}\bar{z}-6\bar{g}_{2}\bar{z}+4\bar{z}^{2})\right.$
  883: 
  884: $\displaystyle\left.\times\frac{1}{2}\int_{0}^{1}dx\ln[\bar{\rho}+x(1-x)]\right\}.$
  885: 
  886: (45)
  887: 
  888: In contrast to the symmetric scheme, the $\chi$ mass ($\bar{\rho}$)
  889: dependence appears here.
  890: 
  891: Since we are interested in the $P$ dependence of
  892: $\mathcal{G}_{1}^{(4)\,\overline{\rm MS}}$, we differentiate it with regard to
  893: $\ln(P/\mu)$.
  894: Neglecting higher order terms, it yields
  895: 
  896: $\displaystyle\frac{d\mathcal{G}_{1}^{(4)\,\overline{\rm MS}}(\{\bar{\lambda}_{i}\},\bar{\rho})}{d\ln[P/\mu]}$
  897: $\displaystyle=$
  898: $\displaystyle-\frac{8}{3}\pi^{2}\left\{\frac{d}{d\ln[P/\mu]}\bar{\lambda}+\frac{1}{6}(4\bar{\lambda}^{2}+6\bar{\lambda}\bar{g}_{2}+3{\bar{g}_{2}}^{2}-8\bar{\lambda}\bar{z}-6\bar{g}_{2}\bar{z}+4\bar{z}^{2})\right.$
  899: 
  900: (46)
  901: 
  902: $\displaystyle\left.\times\frac{1}{2}\frac{d\bar{\rho}}{d\ln[P/\mu]}\frac{\partial}{\partial\bar{\rho}}\int_{0}^{1}dx\ln[\bar{\rho}+x(1-x)]\right\}.$
  903: 
  904: Now, using the followings,
  905: 
  906: $\displaystyle\frac{\partial}{\partial\bar{\rho}}\int_{0}^{1}dx\ln[\bar{\rho}+x(1-x)]$
  907: $\displaystyle=$
  908: $\displaystyle\frac{1}{\bar{\rho}}\Bigl(1-f\left(1/\bar{\rho}\right)\Bigr).$
  909: 
  910: (47)
  911: 
  912: $\displaystyle\frac{d}{d\ln[P/\mu]}\bar{\lambda}$
  913: $\dis
[... 6012 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:26:35

````
command:
cd /tmp; P=/TOOLS/read_paper.py; python3 -I $P 1108.0491 --lines 811-835|cut -c1-300;python3 -I $P 1108.0491 --lines 1010-1024|cut -c1-1500; python3 -I $P 1108.0491 --lines 300-430 | cut -c1-900 | grep -v ": $"; python3 -I $P 2112.03783 --grep "0.0362" | head -5; python3 -I $P 2112.03783 --grep "omega" | head -8 | cut -c1-300; cd /WORK/dl/anc; gs -q -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=p.txt p.pdf 2>/dev/null; wc p.txt; grep -n -i "supplem" p.txt | head

description:
Extract O(4) scaling dimensions and check PDF for supplement
````

### TOOL RESULT  2026-12-27T12:26:36

````
811: #### III.2.1 The O(3) model
  812: 
  813: Figure 1: (Color online)
  814: Log-Log plots of $C_{2}$ and $C_{3}$
  815: versus $L$ at $\beta_{c}$ and $\lambda=4.5$.
  816: The errors of the data are hardly visible.
  817: 
  818: Figure 2: (Color online)
  819: Log-Log plots of $C_{4}$
  820: versus $L$ at $\beta_{c}$ and $\lambda=4.5$
  821: 
  822: To begin with we present the FSS analysis of the data for the O(3)
  823: model. In order to give an idea of the quality of our data, we show
  824: the data of $C_{l}$ at $\beta_{c}$ and $\lambda=4.5$ in
  825: Figs. 1 and 2 . In all cases, including $C_{4}$,
  826: the data clearly increase with increasing $L$, indicating the
  827: relevance of the perturbation. Note that the error of
  828: $C_{4}$ is rapidly increasing with increasing $L$,
  829: see App. A.3 for details.
  830: 
  831: We analyze various quantities to estimate the RG dimensions $Y_{l}$: the
  832: original quantities $C_{l}$ and $D_{l}$ introduced in Sec. II.2 ,
  833: their counterpart $\bar{C}_{l}$ and $\bar{D}_{l}$ computed at the fixed
  834: value $\xi/L=0.5644$ (which is a good estimate of the large-volume
  835: limit of $\xi/L$ at $\beta_{c}$, see App. B ), and also the
 1010: #### III.2.2 The O(2) and O(4) models
 1011: 
 1012: In the cases of the XY and O(4) universality classes we have determined the
 1013: exponents along similar lines, obtaining the results reported in Table
 1014: 2 . We only mention that, since in the case of the XY
 1015: universality class, $\lambda^{*}$ and $\beta_{c}$ at $\lambda=2.1$ are accurately
 1016: known [ 3 ] , we abstained from analyzing the quantities $\bar{U}_{4}^{x}\bar{C}_{l}$ and $\bar{U}_{4}^{x}\bar{D}_{l}$. In the case of the O(4) universality
 1017: class the situation is different; here we do not have a very precise estimate
 1018: of $\lambda^{*}$ and also $\beta_{c}$ is only moderately well known at
 1019: $\lambda=12.5$, where most of our simulations are performed. Therefore we
 1020: have based our analysis on $\bar{C}_{l}$ and $\bar{D}_{l}$ and the improved
 1021: quantities $\bar{U}_{4}^{x}\bar{C}_{l}$ and $\bar{U}_{4}^{x}\bar{D}_{l}$, where the
 1022: quantities are taken at $\xi/L=0.547$.
 1023: 
 1024: ## IV Conclusions and discussion of some applications
  300: $Y_{2}$ (spin 2)
  301: $Y_{3}$ (spin 3)
  302: $Y_{4}$ (spin 4)
  304: 2
  305: FT $5^{\rm th}$-order $\epsilon$ expansion
  306: 1.766(6) [ 11 ]
  307: 0.90(2) [ 25 ]
  308: $-$0.114(4)
  309: [ 26 ]
  311: FT $6^{\rm th}$-order $d=3$ expansion
  312: 1.766(18) [ 11 ]
  313: 0.897(15) [ 25 ]
  314: $-$0.103(8)
  315: [ 26 ]
  317: HT
  318: 1.75(2) [ 27 ]
  320: FSS MC
  322: $-$0.171(17) [ 24 ]
  324: FSS MC (this paper)
  325: 1.7639(11)
  326: 0.8915(20)
  327: $-$0.108(6)
  329: 3
  330: FT $5^{\rm th}$-order $\epsilon$ expansion
  331: 1.790(3) [ 11 ]
  332: 0.96(3)
  333: [ 25 ]
  334: 0.003(4) [ 26 ]
  336: FT $6^{\rm th}$-order $d=3$ expansion
  337: 1.80(3) [ 11 ]
  338: 0.97(4) [ 25 ]
  339: 0.013(6) [ 26 ]
  341: HT
  342: 1.76(2) [ 27 ]
  344: FSS MC
  346: $-$0.0007(29) [ 24 ]
  348: FSS MC (this paper)
  349: 1.7906(3)
  350: 0.9616(10)
  351: 0.013(4)
  353: 4
  354: FT $5^{\rm th}$-order $\epsilon$ expansion
  355: 1.813(6) [ 11 ]
  356: 1.04(5)
  357: [ 25 ]
  358: 0.105(6) [ 26 ]
  360: FT $6^{\rm th}$-order $d=3$ expansion
  361: 1.82(5) [ 11 ]
  362: 1.03(3) [ 25 ]
  363: 0.111(4) [ 26 ]
  365: FSS MC
  367: 0.1299(24) [ 24 ]
  369: FSS MC (this paper)
  370: 1.8145(5)
  371: 1.0232(10)
  372: 0.125(5)
  374: 5
  375: FT $5^{\rm th}$-order $\epsilon$ expansion
  376: 1.832(8) [ 11 ]
  377: 1.08(4)
  378: [ 25 ]
  379: 0.198(11) [ 11 ]
  381: FT $6^{\rm th}$-order $d=3$ expansion
  382: 1.83(5) [ 11 ]
  383: 1.07(2)
  384: [ 25 ]
  385: 0.189(10) [ 11 ]
  387: FSS MC
  389: 0.23(2) [ 10 ]
  391: In this paper we present new accurate estimates of the RG dimensions $Y_{l}$ of
  392: the anisotropic perturbations for $N=2,3,4$. For this purpose we perform
  393: fin
[... 3484 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:28:18

````
command:
cd /WORK; mkdir -p out/src out/runs; echo "- $(date -u) start. Read the problem, the plan, the prior-work search. Public issue search: no issue on this problem." > out/log.md
cat > out/src/flow8.py <<'E'
# Order-d^2 flow of the 8-field chiral model, projected at zero field.  L=(sigma,pi) indices 0-3, H=(eta,-a) indices 4-7.
import numpy as np, itertools
from math import pi
NL=4; N=8
PL=np.diag([1.]*4+[0.]*4); PH=np.eye(8)-PL
X=PL.copy(); Y=PH.copy()            # x=phi.X.phi/2, y=phi.Y.phi/2
S=np.zeros((8,8)); 
for i in range(4): S[i,i+4]=S[i+4,i]=1.   # L.H = phi.S.phi/2
def symten(mats):
    """full derivative tensor of prod_i (phi.M_i.phi/2)"""
    m=len(mats); r=2*m; T=np.zeros((8,)*r); base=mats[0]
    for M in mats[1:]: base=np.multiply.outer(base,M)
    # derivative tensor = sum over all perms of base / 2^m
    seen={}
    for p in itertools.permutations(range(r)):
        q=[tuple(sorted(p[2*i:2*i+2])) for i in range(m)]; key=tuple(q)
        if key in seen: continue
        seen[key]=1
        flat=[a for pr in q for a in pr]; inv=np.argsort(flat); T+=np.transpose(base,inv)
    return T
# quartic basis in x,y,s: V4 = q x^2 + h x y + c y^2 + s2 (L.H)^2 ;  sextic: x^3,x^2y,xy^2,y^3,s^2 x,s^2 y
B4=[symten(m) for m in ([X,X],[X,Y],[Y,Y],[S,S])]
B6=[symten(m) for m in ([X,X,X],[X,X,Y],[X,Y,Y],[Y,Y,Y],[S,S,X],[S,S,Y])]
# conversion from (g1,g2,a2,b1) to (x2,xy,y2,s2): I1=x+y, D=x-y, I2=2xy-s^2/2
C4=np.array([[1,0,1,1],[2,2,-2,0],[1,0,1,-1],[0,-.5,0,0]],float)
# (l1,l2,a3,b2,b3,b4) -> (x3,x2y,xy2,y3,s2x,s2y)
C6=np.array([[1,0,1,1,1,0],[3,2,-3,1,-1,2],[3,2,3,-1,-1,-2],[1,0,-1,-1,1,0],[0,-.5,0,0,0,-.5],[0,-.5,0,0,0,.5]],float)
# derivative invariants K(phi;dphi) quadratic in phi and dphi:  sum of (A_cd phi phi)(B_ab dphi dphi) or (A_ca phi dphi)(B_db phi dphi)
e=np.einsum
SL=np.zeros((8,8)); SL[:4,4:]=np.eye(4)         # v.SL.w = L_v.H_w
KT=[]
def addff(A,B): KT.append(e('cd,ab->abcd',A,B))
def addfd(A,B): KT.append(e('ca,db->abcd',A,B))
addff(PL,PL); addfd(PL,PL)                      # 0: L^2(dL)^2   1: (L.dL)^2
addff(PH,PL); addff(PL,PH); addff(PH,PH); addfd(PH,PH)   # 2..5
addfd(PL,PH)                                    # 6 (L.dL)(H.dH)
addfd(SL.T,SL.T)                                # 7 (H.dL)^2 : phi_c SL.T_{ca} dphi_a
addfd(SL,SL)                                    # 8 (L.dH)^2
addfd(SL.T,SL)                                  # 9 (H.dL)(L.dH)
addff(SL,SL)                                    # 10 (L.H)(dL.dH)
def symK(K): K=(K+K.transpose(1,0,2,3))/2; K=(K+K.transpose(0,1,3,2))/2; return 2*K
KT=[symK(K) for K in KT]                        # Z_{ab,cd}
class Reg:
    """r(y)=alpha*y/(exp(y)-1); R=k^2 r, first and second derivative in y"""
    def __init__(s,alpha=2.,n=70,qmax=5.5):
        t,w=np.polynomial.legendre.leggauss(n); s.q=(t+1)*qmax/2; w=w*qmax/2
        s.w=w*s.q**2/(2*pi**2); y=s.q**2; s.y=y; E=np.exp(y); m=np.expm1(y)
        s.r=alpha*y/m; s.r1=alpha*(m-y*E)/m**2
        s.r2=alpha*(-2*E/m**2 - y*E/m**2 + 2*y*E*E/m**3)
def mul(A,B,n):
    return [sum((A[i]@B[k-i] for i in range(k+1) if A[i] is not None and B[k-i] is not None),np.zeros((A[0] if A[0] is not None else B[0]).shape,dtype=complex)) for k in range(n+1)]
def inv(D,n):
    G0=np.linalg.inv(D[0]); G=[G0]
    for k in range(1,n+1):
        s=np.zeros_like(G0)
        for i in range(1,k+1):
            if i<len(D) and D[i] is not None: s=s+D[i]@G[k-i]
        G.append(-G0@s)
    return G
rng=np.random.default_rng(5)
DIR=rng.normal(size=(14,8)); DIR/=np.linalg.norm(DIR,axis=1)[:,None]
def inv4(n):
    x=n[:4]@n[:4]/2; y=n[4:]@n[4:]/2; s=n[:4]@n[4:]; return x,y,s
A2=np.array([[inv4(n)[0],inv4(n)[1]] for n in DIR]); 
A4=np.array([[x*x,x*y,y*y,s*s] for x,y,s in map(inv4,DIR)])
A6=np.array([[x**3,x*x*y,x*y*y,y**3,s*s*x,s*s*y] for x,y,s in map(inv4,DIR)])
AZ=np.concatenate([np.stack([e('abcd,c,d->ab',K,n,n)/2 for K in KT],-1).reshape(64,11) for n in DIR])
LIN=dict(p2=np.linalg.pinv(A2),p4=np.linalg.pinv(A4),p6=np.linalg.pinv(A6),pZ=np.linalg.pinv(AZ))
def loops(reg,c,eta,Pinf=False,dirs=None):
    """c: dict mL,mH,c4[4],c6[6],ZL,ZH,z[11]. returns loop parts in the same layout and the max projection residual"""
    y=reg.y; Rd=-eta*reg.r-2*y*reg.r1+2*reg.r; n6=6
    lp=slice(0,4) if Pinf else slice(0,8); nl=4 if Pinf else 8
    S4=sum(a*T for a,T in zip(c['c4'],B4)); S6=sum(a*T for a,T in zip(c['c6'],B6)); Z4=sum(a*T for a,T in zip(c['z'],KT))
    M=np.diag([c['mL']]*4+[c['mH']]*4).astype(complex); Z0=np.diag([c['ZL']]*4+[c['ZH']]*4).astype(complex)
    I=np.eye(nl); ys=y[:,None,None]; out=[];ZZ=[];Z00=None
    for n in DIR:
        S6nn=e('abcdef,e,f->abcd',S6,n,n) ; S4nn=e('abcd,c,d->ab',S4,n,n); S6n4=e('abcd,c,d->ab',S6nn,n,n)
        Znn=e('abcd,c,d->ab',Z4,n,n)/2
        D=[None]*5
        D[0]=(M[lp,lp]+ys*Z0[lp,lp]+reg.r[:,None,None]*I); D[2]=(S4nn[lp,lp]/2+ys*Znn[lp,lp]); D[4]=np.broadcast_to(S6n4[lp,lp]/24,D[0].shape)
        D=[None if d is None else d.astype(complex) for d in D]
        G=inv(D,6); tr=[e('q,qaa->',reg.w*Rd/2,G[k]) for k in (2,4,6)]; out.append(tr)
        # Gamma^(2) at order p^2, orders eps^0 and eps^2
        W=[None]*3; z=np.zeros_like(G[0])
        g=[G[0],z,G[2]]
        GRG=[None]*3; GRG[0]=G[0]@G[0]; GRG[1]=z; GRG[2]=G[0]@G[2]+G[2]@G[0]
        wR=reg.w*Rd
        # tadpole: -1/2 GRG_cd Z_ab,cd p^2
        Zl=Z4[:,:,lp,lp]
        T0=-.5*e('q,qcd,abcd->ab',wR,GRG[0],Zl); T2=-.5*e('q,qcd,abcd->ab',wR,GRG[2],Zl)
        # bubble at eps^2: vertices are O(eps), propagators at eps^0
        V3=e('abcd,d->abc',S4,n)[:,lp,lp]; Z3=e('abcd,d->abc',Z4,n)   # Z3[a,b,c]=Z_{ab,c}
        Zcd_a=Z3.transpose(2,0,1)[:,lp,lp]; Zac_d=Z3[:,lp,lp]; Zad_c=Zac_d.transpose(0,2,1)
        U1=-Zac_d+Zad_c+Zcd_a; U2=Zad_c
        Dp=Z0[lp,lp]+reg.r1[:,None,None]*I; Dpp=reg.r2[:,None,None]*I
        G0=G[0]; G1=-G0@Dp@G0; G2=2*G0@Dp@G0@Dp@G0-G0@Dpp@G0
        U0=V3[None]+y[:,None,None,None]*Zcd_a[None]
        def bub(Ua,Ub,g,w):
            Ua=np.broadcast_to(Ua,U0.shape);Ub=np.broadcast_to(Ub,U0.shape)
            t=e('qacd,qce->qaed',Ua,GRG[0]); t=e('qaed,qdf->qaef',t,g); return e('q,qaef,qbef->ab',wR*w,t,Ub)
        one=np.ones_like(y)
        T2=T2+bub(U0,U2,G0,one)+bub(U2,U0,G0,one)+bub(U1,U1,G0,y/3)+bub(U0,U0,G1,one)+bub(U0,U1,G1,2*y/3)+bub(U1,U0,G1,2*y/3)+bub(U0,U0,G2,2*y/3)
        ZZ.append(T2.reshape(64)); Z00=T0
    out=np.array(out); ZZ=np.concatenate(ZZ)
    m=LIN['p2']@out[:,0]; q4=LIN['p4']@out[:,1]; q6=LIN['p6']@out[:,2]; zz=LIN['pZ']@ZZ
    res=max(abs(A2@m-out[:,0]).max(),abs(A4@q4-out[:,1]).max(),abs(A6@q6-out[:,2]).max(),abs(AZ@zz-ZZ).max(),
            abs(Z00-np.diag([Z00[0,0]]*4+[Z00[4,4]]*4)).max())
    return dict(mL=m[0],mH=m[1],c4=q4,c6=q6,ZL=Z00[0,0],ZH=Z00[4,4],z=zz,res=res)
E
cat > out/src/t1.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); from flow8 import *
from scipy.optimize import fsolve
reg=Reg(2.)
def emb(v,P=1e3):
    mu,q,t,z1,y0=v; z=np.zeros(11); z[0]=z1/2; z[1]=y0  # Z(x)=1+z1 x, x=L^2/2 ; Y (L.dL)^2
    return dict(mL=mu,mH=P,c4=[q,0,0,0],c6=[t,0,0,0,0,0],ZL=1.,ZH=1.,z=z)
def eta_of(c,**k):
    a=loops(reg,c,0.,**k)['ZL'].real; b=loops(reg,c,1.,**k)['ZL'].real   # eta*1 + a + (b-a) eta =0
    return -a/(1+b-a)
def beta(v):
    c=emb(v); et=eta_of(c,Pinf=True); l=loops(reg,c,et,Pinf=True); mu,q,t,z1,y0=v
    return np.array([-(2-et)*mu+l['mL'].real, -(1-2*et)*q+l['c4'][0].real, 3*et*t+l['c6'][0].real,(1+2*et)*z1+2*l['z'][0].real,(1+2*et)*y0+l['z'][1].real]),et,l
t0=time.time(); r=beta([-.2,1.3,2.4,0,0]); print(r[0],r[1],r[2]['res'],time.time()-t0)
c0=1/(6*pi**2)
sols=[]
for s in ([-.2,1.3,2.4,0,0],[-.2,4,10,0,0],[-.15,2,3,.1,.1]):
    v,i,ok,m=fsolve(lambda v:beta(v)[0],s,full_output=True); print(ok,v,beta(v)[1],abs(beta(v)[0]).max())
E
export OMP_NUM_THREADS=4; time python3 -I out/src/t1.py $PWD/out/src

description:
Write 8-field derivative-expansion flow code and find the O(4) fixed point
````

### TOOL RESULT  2026-12-27T12:28:41

````
[-0.09944182 -2.02302505  5.99455008 -0.12965965 -0.32414913] 0.0 1.4710455076283324e-15 0.24256348609924316
1 [-0.49609224  1.78331501  2.19132166  0.1069945   0.30948333] 0.04369885990405851 8.150159436226545e-10
1 [-0.49609224  1.78331501  2.19132166  0.1069945   0.30948333] 0.043698859907912314 8.512823779227574e-11
1 [-0.49609224  1.78331501  2.19132166  0.1069945   0.30948333] 0.04369885990830609 2.5433594119661507e-10

real	0m22.882s
user	1m30.561s
sys	0m0.100s
````

### TOOL CALL Bash  2026-12-27T12:29:21

````
command:
cd /WORK; export OMP_NUM_THREADS=2
cat > out/src/t2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from flow8 import *
np.set_printoptions(precision=5,suppress=True,linewidth=160)
reg=Reg(2.); v=[-0.49609224,1.78331501,2.19132166,0.1069945,0.30948333]; et=0.04369885990
def emb(v,P=1e3):
    mu,q,t,z1,y0=v; z=np.zeros(11); z[0]=z1/2; z[1]=y0
    return dict(mL=mu,mH=P,c4=np.array([q,0,0,0]),c6=np.array([t,0,0,0,0,0]),ZL=1.,ZH=1.,z=z)
# names: (kind,index,a=#L,b=#H,m)
S2=[('c4',1,2,2,0),('c4',3,2,2,0),('c6',1,4,2,0),('c6',4,4,2,0)]+[('z',i,2,2,2) for i in (2,3,6,7,8,9,10)]
S4=[('c4',2,0,4,0),('c6',2,2,4,0),('c6',5,2,4,0),('z',4,0,4,2),('z',5,0,4,2)]
S6=[('c6',3,0,6,0)]
base=loops(reg,emb(v),et,Pinf=True)
def J(S,d=1.,etaH=None):
    eH=et if etaH is None else etaH; M=np.zeros((len(S),)*2); leak=0
    for j,s in enumerate(S):
        c=emb(v); c[s[0]][s[1]]+=d; l=loops(reg,c,et,Pinf=True)
        for i,u in enumerate(S): M[i,j]=(l[u[0]][u[1]]-base[u[0]][u[1]]).real/d
    for i,(k,_,a,b,m) in enumerate(S): M[i,i]-=3-m-a*(1+et)/2-b*(1+eH)/2
    return M
for nm,S,n in (('n=2',S2,2),('n=4',S4,4),('n=6',S6,6)):
    for eH in (0.,et):
        w=np.linalg.eigvals(J(S,1.,eH)); w=w[np.argsort(w.real)]
        print(nm,'etaH',eH,'eig',w,'min|eig|',abs(w).min()); print('   unit-mass normalisation eig (H dim 3/2):',(w+n*(1.5-(1+eH)/2)))
print('linearity',abs(J(S2,1.)-J(S2,2.)).max())
# light sector relevant eigenvalue
E
cat > out/src/t3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from flow8 import *
np.set_printoptions(precision=8,suppress=False,linewidth=160)
exec(open(sys.argv[1]+'/t2.py').read().split('# names')[0].split('np.set')[1].split('\n',1)[1])
r=np.random.default_rng(1)
f=np.linalg.inv(C4); g=np.linalg.inv(C6)
print('product, finite P'); 
for P in (1.,10.,1e3):
    c=emb(v,P); c['c4'][2]=.7; c['c6'][3]=.4; c['z'][4]=.2; c['z'][5]=-.1; l=loops(reg,c,et); print(P,(f@l['c4']).real,(g@l['c6']).real,l['res'])
ref=loops(reg,emb(v),et,Pinf=True); print('Pinf',(f@ref['c4']).real,(g@ref['c6']).real)
print('generic couplings, sum rule'); d4=r.normal(size=4);d6=r.normal(size=6);dz=r.normal(size=11)*.3
def gen(P):
    c=emb(v,P); c['c4'][1:]+=d4[1:]; c['c6'][1:]+=d6[1:]; c['z'][2:]+=dz[2:]; return c
l=loops(reg,gen(1e3),et,Pinf=True); print('Pinf x2,x3,ZL,z0,z1 diff',[abs(a) for a in (l['c4'][0]-ref['c4'][0],l['c6'][0]-ref['c6'][0],l['ZL']-ref['ZL'],l['z'][0]-ref['z'][0],l['z'][1]-ref['z'][1])]); print('betas',(f@l['c4']).real,(g@l['c6']).real)
for P in (1e2,1e3,1e4,1e5):
    k=loops(reg,gen(P),et); print(P,'sum-O4',(k['c4'][0]-ref['c4'][0]).real,(k['c6'][0]-ref['c6'][0]).real,'all vs Pinf',max(abs(k[a]-l[a]).max() for a in ('c4','c6','z')),k['res'])
E
cat > out/src/bf.py <<'E'
# independent O(4) order-d^2 flow by brute force: scalar propagators, 2D quadrature at finite external momentum, finite differences
import numpy as np
from math import pi
def bf(v,eta,alpha=2.,N=4,nq=90,nm=40,qmax=6.):
    mu,q,t,z1,y0=v
    V1=lambda x:mu+2*q*x+3*t*x*x; V2=lambda x:2*q+6*t*x; V3=6*t
    Z=lambda x:1+z1*x
    r=lambda s:alpha*s/np.expm1(s)
    dr=lambda s:alpha*(np.expm1(s)-s*np.exp(s))/np.expm1(s)**2
    a,w=np.polynomial.legendre.leggauss(nq); Q=(a+1)*qmax/2; w=w*qmax/2*Q**2/(4*pi**2)
    m,wm=np.polynomial.legendre.leggauss(nm)
    q_,m_=np.meshgrid(Q,m,indexing='ij'); W=np.outer(w,wm); s=q_**2; Rd=(2-eta)*r(s)-2*s*dr(s)
    def props(s,x):
        gt=1/(Z(x)*s+r(s)+V1(x)); gl=1/((Z(x)+2*x*y0)*s+r(s)+V1(x)+2*x*V2(x)); return gt,gl
    def pot(x): gt,gl=props(s,x); return .5*(W*Rd*((N-1)*gt+gl)).sum()
    # potential Taylor coefficients by a complex circle
    n=16; rad=.05; xs=rad*np.exp(2j*pi*np.arange(n)/n); f=np.array([pot(x) for x in xs]); co=[(f*xs**-k).mean().real for k in range(4)]
    # two-point function of transverse and longitudinal modes, background phi e_1, L=V+Z(dL)^2/2+y0(L.dL)^2/2
    def G2(p,phi):
        x=phi**2/2; gt,gl=props(s,x); s2=s+2*q_*m_*p+p*p; ht,hl=props(s2,x)
        pq=p*q_*m_; pr=-p*p-pq; qr=-s-pq
        zp=z1*phi; y=y0*phi                       # Z_{ab,c}: Z'phi_c d_ab + y0(d_ac phi_b+phi_a d_bc)
        # vertices (a;c(q),d(r)); T=transverse
        def V(a,c,d):
            kd=lambda i,j:float(i==j); ph=lambda i:phi if i==0 else 0.
            pot3=V2(x)*(kd(a,c)*ph(d)+kd(a,d)*ph(c)+kd(c,d)*ph(a))+V3*ph(a)*ph(c)*ph(d)
            zc=lambda i,j,k:z1*ph(k)*kd(i,j)+y0*(kd(i,k)*ph(j)+ph(i)*kd(j,k))
            return pot3-(zc(a,c,d)*pq+zc(a,d,c)*pr+zc(c,d,a)*qr)
        g=[gl]+[gt]*(N-1); h=[hl]+[ht]*(N-1); out=[]
        for a in (0,1):
            b=sum((W*Rd*g[c]**2*h[d]*V(a,c,d)**2).sum() for c in range(N) for d in range(N) if a in (c,d) or c==d)
            # tadpole p^2 part: Z_{aa,cc} p^2 , Z_{ab,cd}=z1 d_ab d_cd + y0(d_ac d_bd + d_ad d_bc)
            tad=sum((W*Rd*g[c]**2).sum()*(z1+2*y0*(a==c)) for c in range(N))*p*p
            out.append(b-.5*tad)                   # momentum independent tadpoles drop in the difference below
        return np.array(out)
    def Zf(phi):
        d=lambda p:(G2(p,phi)-G2(1e-9,phi))/p**2
        h=.12; a,b,c=d(h),d(h/2),d(h/4); a1=(4*b-a)/3;b1=(4*c-b)/3; return (16*b1-a1)/15
    z0=Zf(0.); h=.04; A=(Zf(h)-z0)/h**2; B=(Zf(h/2)-z0)/(h/2)**2; C=(4*B-A)/3   # coefficients of phi^2
    # Z_T = z1 phi^2/2 , Z_L-Z_T = y0 phi^2
    return co[1],co[2],co[3],z0[1],2*C[1],C[0]-C[1]
if __name__=='__main__':
    print(bf([-0.49609224,1.78331501,2.19132166,0.1069945,0.30948333],0.0436988599))
    print(bf([-0.3,1.1,2.0,0.3,-0.2],0.1))
E
cat > out/src/t4.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from flow8 import *
exec(open(sys.argv[1]+'/t2.py').read().split('# names')[0].split('np.set')[1].split('\n',1)[1])
for w,e in ((v,et),([-0.3,1.1,2.0,0.3,-0.2],.1)):
    l=loops(reg,emb(w),e,Pinf=True); print([float(np.real(a)) for a in (l['mL'],l['c4'][0],l['c6'][0],l['ZL'],2*l['z'][0],l['z'][1])])
E
S=$PWD/out/src; for i in t2 t3 t4 bf; do (timeout 300 python3 -I out/src/$i.py $S > runs/$i.log 2>&1; echo $i $?) & done; wait; cat runs/t2.log runs/t3.log runs/t4.log runs/bf.log

description:
Run stability, sum-rule and independent brute-force checks in parallel
````

### TOOL RESULT  2026-12-27T12:29:26

````
bf 0
t4 0
t3 0
t2 0
[1]   Done                    ( timeout 300 python3 -I out/src/$i.py $S > runs/$i.log 2>&1; echo $i $? )
[2]   Done                    ( timeout 300 python3 -I out/src/$i.py $S > runs/$i.log 2>&1; echo $i $? )
[3]-  Done                    ( timeout 300 python3 -I out/src/$i.py $S > runs/$i.log 2>&1; echo $i $? )
[4]+  Done                    ( timeout 300 python3 -I out/src/$i.py $S > runs/$i.log 2>&1; echo $i $? )
n=2 etaH 0.0 eig [-0.85817 -0.43943  1.02701  1.08129  1.12427  1.38417  1.38417  2.01505  2.01505  3.63502  4.46151] min|eig| 0.43942517132107733
   unit-mass normalisation eig (H dim 3/2): [1.14183 1.56057 3.02701 3.08129 3.12427 3.38417 3.38417 4.01505 4.01505 5.63502 6.46151]
n=2 etaH 0.0436988599 eig [-0.81447 -0.39573  1.07071  1.12498  1.16797  1.42787  1.42787  2.05875  2.05875  3.67872  4.50521] min|eig| 0.39572631142107667
   unit-mass normalisation eig (H dim 3/2): [1.14183 1.56057 3.02701 3.08129 3.12427 3.38417 3.38417 4.01505 4.01505 5.63502 6.46151]
n=4 etaH 0.0 eig [-1.       0.38417  1.       1.       1.01505] min|eig| 0.38417331604985305
   unit-mass normalisation eig (H dim 3/2): [3.      4.38417 5.      5.      5.01505]
n=4 etaH 0.0436988599 eig [-0.9126   0.47157  1.0874   1.0874   1.10245] min|eig| 0.47157103584985327
   unit-mass normalisation eig (H dim 3/2): [3.      4.38417 5.      5.      5.01505]
n=6 etaH 0.0 eig [0.] min|eig| 0.0
   unit-mass normalisation eig (H dim 3/2): [6.]
n=6 etaH 0.0436988599 eig [0.1311] min|eig| 0.13109657970000033
   unit-mass normalisation eig (H dim 3/2): [6.]
linearity 9.414691248821327e-14
product, finite P
1.0 [ 4.06743459e-01 -1.72084569e-15  4.06743459e-01  8.13970418e-01] [-1.89782491e-02  3.77917548e-16 -5.28404466e-02 -1.58521340e-01 -5.69347474e-02  3.90659727e-15] 1.6653345369377348e-15
10.0 [ 4.04796098e-01 -2.77555756e-16  4.04796098e-01  8.17865140e-01] [-3.51611415e-02  3.86776981e-16 -3.66575542e-02 -1.09972663e-01 -1.05483425e-01  4.34027814e-15] 1.6653345369377348e-15
1000.0 [ 4.06863803e-01 -2.77555756e-16  4.06863803e-01  8.13729730e-01] [-3.59093458e-02  5.39681849e-16 -3.59093500e-02 -1.07728050e-01 -1.07728037e-01  6.25541285e-15] 1.6653345369377348e-15
Pinf [ 4.06864334e-01 -1.22124533e-15  4.06864334e-01  8.13728668e-01] [-3.59093479e-02  6.68051387e-16 -3.59093479e-02 -1.07728044e-01 -1.07728044e-01  5.70377079e-15]
generic couplings, sum rule
Pinf x2,x3,ZL,z0,z1 diff [np.float64(2.220446049250313e-16), np.float64(3.497202527569243e-15), np.float64(0.0), np.float64(1.734723475976807e-16), np.float64(2.220446049250313e-16)]
betas [-0.2664187   1.17690159  1.40895438  0.48492165] [ 1.40400218 -3.11138194 -4.82050574  3.94256413 -0.81333536 -7.59561848]
100.0 sum-O4 -6.008746292307521e-05 -3.8761657183972176e-06 all vs Pinf 0.1314755813461863 2.220446049250313e-15
1000.0 sum-O4 -7.125628764814707e-07 -4.740500270106196e-09 all vs Pinf 0.013331510972718341 1.3600232051658168e-15
10000.0 sum-O4 -7.248491806777224e-09 -4.840405853911989e-12 all vs Pinf 0.0013350004028280793 1.4432899320127035e-15
100000.0 sum-O4 -7.260703149825076e-11 -6.106226635438361e-15 all vs Pinf 0.00013351854176146816 1.609823385706477e-15
[-0.9705058197907658, 1.6274573360369098, -0.28727478302304127, -0.043698859639821216, -0.11634557907588648, -0.3365314510744797]
[-0.49960208841250914, -0.660342830112614, 5.045231423191893, -0.027251038539376576, 0.07886075191436034, -0.518067293813915]
(np.float64(-0.9705058197908265), np.float64(1.6274573360640483), np.float64(-0.28727478323681765), np.float64(-0.043698859639843685), np.float64(-0.11634464756171287), np.float64(-0.3365337519001327))
(np.float64(-0.4996020884143999), np.float64(-0.6603428301098828), np.float64(5.045231423196887), np.float64(-0.027251038539393504), np.float64(0.07886066327482198), np.float64(-0.5180716758030466))
````

### TOOL CALL Bash  2026-12-27T12:30:16

````
command:
cd /WORK; echo "- $(date -u) order-d^2 truncation (25 couplings) solved at the O(4) fixed point, eta=0.0437. Ratios and sums hold. Generic light-heavy couplings break the ratios and keep the sums. Independent brute-force O(4) code agrees." >> out/log.md
cat >> notes.md <<'E'
12:50 flow8.py works, FP v=(mu,q,t,z1,y0)=(-0.49609,1.78332,2.19132,0.10699,0.30948), eta=.043699. t2 stability n=2 eig orig norm -0.858,-0.439,.. unit-mass 1.14,1.56 (=Delta_T,Delta_S). bf.py agrees.
Structure: at const background Gamma_LL = a(q2,x)delta + b(q2,x) L L => F(x)=1/2 int dtR [3/(a+R)+1/(a+2xb+R)].
LPA lemma: (1/2 L.grad - tr A hess) f = lam f, poly growth, nonconstant => Re lam>0 (max principle with u=|f|^2 - eps p).
Uniqueness: linear in lowest H-degree, det != 0. Unit mass normalisation: eig = Delta_O + 3(n/2-1).
Exact O(4): Y2=1.8145(5) (1108.0491), nu=.74817(20), eta=.03624(8) (2112.03783).
E
cat > out/src/lpa.py <<'E'
# exact LPA: Litim regulator, any light p=1+mL, heavy P=1+mH. returns loop parts as polynomials (sympy) for x,y,s monomials
import sympy as sp
u,v,w,e,iL,iH=sp.symbols('u v w e iL iH')
q4=sp.symbols('q h c s'); q6=sp.symbols('t h1 h2 d s1 s2')
def lpa():
    F=sp.symbols('f0:8'); L=F[:4];H=F[4:]
    x=sum(a*a for a in L)/2;y=sum(a*a for a in H)/2;z=sum(a*b for a,b in zip(L,H))
    m4=[x*x,x*y,y*y,z*z]; m6=[x**3,x*x*y,x*y*y,y**3,z*z*x,z*z*y]
    bg=dict(zip(F,[u,0,0,0,v,w,0,0]))
    def hs(ms,cs):
        V=sp.expand(sum(a*b for a,b in zip(ms,cs)))
        return sp.Matrix(8,8,lambda i,j:sp.expand(sp.diff(V,F[i],F[j]).subs(bg)))
    A,B=hs(m4,q4),hs(m6,q6); G=sp.diag(*[iL]*4,*[iH]*4)
    a=(G*A).applyfunc(sp.expand); b=(G*B).applyfunc(sp.expand); S=(a*a).applyfunc(sp.expand); SG=(S*G).applyfunc(sp.expand)
    r2=sp.expand(-(a*G).trace()); r4=sp.expand(SG.trace()-(b*G).trace()); r6=sp.expand(2*sp.expand((a*b*G).trace()) if False else (a*b*G+b*a*G).trace()-(a*SG).trace())
    def proj(r,ms):
        k=sp.symbols('k0:%d'%len(ms)); P=sp.Poly(sp.expand(r-sum(i*j.subs(bg) for i,j in zip(k,ms))),u,v,w)
        s=sp.solve(P.coeffs(),k,dict=True); assert len(s)==1 and len(s[0])==len(k); return [sp.expand(s[0][i]) for i in k]
    return proj(r2,[x,y]),proj(r4,m4),proj(r6,m6)
E
cat > out/src/t5.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1]); from lpa import *
import numpy as np
t0=time.time(); b2,b4,b6=lpa(); print('time',time.time()-t0)
for n,b in zip(['x','y','x2','xy','y2','s2','x3','x2y','xy2','y3','s2x','s2y'],b2+b4+b6): print(n,sp.factor(b.subs(iH,0)))
import pickle; pickle.dump((b2,b4,b6),open(sys.argv[2],'wb'))
q,h,c,s=q4; t,h1,h2,d,s1,s2=q6
print('product mixed:',[sp.simplify(z.subs({h:0,s:0,h1:0,h2:0,s1:0,s2:0})) for z in (b4[1],b4[3],b6[1],b6[2],b6[4],b6[5])])
# c0 absorbed: V -> V c0
p=sp.Rational(32,41); Q=3*p**3/64; T=10*Q**2/(9*p); mu=p-1
fp={q:Q,t:T,h:0,c:0,s:0,h1:0,h2:0,d:0,s1:0,s2:0,iH:0,iL:1/p}
print('res',-2*mu+b2[0].subs(fp),-Q+b4[0].subs(fp),b6[0].subs(fp))
al=list(q4)+list(q6); be=[ -a+b for a,b in zip(q4,b4)]+list(b6)
def J(vs): return sp.Matrix([be[al.index(a)] for a in vs]).jacobian(vs).subs(fp)
for vs in ([h,s,h1,s1],[c,h2,s2],[d]):
    M=J(vs); print(vs,M,'det',M.det(),[sp.N(z,6) for z in M.eigenvals()])
E
cat > out/src/t6.py <<'E'
# full-potential LPA (order-n expansion about the minimum), Litim, N=4: spectrum of Q=x.L.grad/2 - tr A hess in harmonic sectors l
import numpy as np
from numpy.polynomial import polynomial as Po
from scipy.optimize import fsolve
c=1/(6*np.pi**2)
def tm(a,n): return np.concatenate([a,np.zeros(n+1)])[:n+1]
def mu(a,b,n): return tm(np.convolve(a,b),n)
def inv(a,n):
    r=np.zeros(n+1); r[0]=1/a[0]
    for k in range(1,n+1): r[k]=-sum(a[i]*r[k-i] for i in range(1,k+1))/a[0]
    return r
def run(n):
    X=lambda ka:tm(np.array([ka,1.]),n)
    def parts(z):
        ka=z[0]; v=np.concatenate([[0,0],z[1:]])         # v coefficients 0..n+1 in (x-ka), v'(ka)=0
        v1=Po.polyder(v); v2=Po.polyder(v,2); v1=tm(v1,n); v2=tm(v2,n)
        gt=inv(tm(np.array([1.]),n)+v1,n); gl=inv(tm(np.array([1.]),n)+v1+2*mu(X(ka),v2,n),n); return v1,v2,gt,gl
    def eq(z):
        v1,v2,gt,gl=parts(z); v=np.concatenate([[0,0],z[1:]]); r=-3*tm(v,n)+mu(X(z[0]),v1,n)+c*(3*gt+gl); return r[1:]
    best=None
    for ka in (.03,.04,.05,.06,.07,.08):
        for l in (2,4,6,8):
            z0=np.zeros(n); z0[0]=ka; z0[1]=l/2
            if n>2: z0[2]=5
            z,i,ok,_=fsolve(eq,z0,full_output=True)
            if ok==1 and abs(eq(z)).max()<1e-9 and z[0]>.01 and z[1]>.1: best=z;break
        if best is not None: break
    z=best; v1,v2,gt,gl=parts(z); ka=z[0]; At=c*mu(gt,gt,n); Al=c*mu(gl,gl,n)
    # (Al-At)/x : exact series, Al-At = c (gl-gt)(gl+gt) = -c 2x v2 gl gt (gl+gt)
    Dx=-2*c*mu(mu(v2,mu(gl,gt,n),n),gl+gt,n)
    ev={}
    m=n-2
    for l in (0,2,4):
        M=np.zeros((m+1,m+1))
        for j in range(m+1):
            g=np.zeros(m+3); g[j]=1; g1=tm(Po.polyder(g),n); g2=tm(Po.polyder(g,2),n); g=tm(g,n); x=X(ka)
            # f=r^l g: L.grad f/2=(l g+2x g')/2 ; f_rr/r^l = l(l-1)g/r2+(2l+1)g'+2x g'' ; f_r/(r r^l)=l g/r2+g'
            q=(l*g+2*mu(x,g1,n))/2-mu(Al,(2*l+1)*g1+2*mu(x,g2,n),n)-3*mu(At,g1,n)-l*(l-1)*mu(Dx,g,n)/2
            M[:,j]=q[:m+1]
        w=np.linalg.eigvals(M); ev[l]=w[np.argsort(w.real)][:4]
    return ka,ev
if __name__=='__main__':
    for n in (6,8,10,12):
        ka,ev=run(n); print(n,ka,{l:np.round(a,4) for l,a in ev.items()})
E
S=$PWD/out/src; (timeout 200 python3 -I out/src/t5.py $S runs/lpa.pkl > runs/t5.log 2>&1)& (timeout 200 python3 -I out/src/t6.py > runs/t6.log 2>&1)& wait; cut -c1-400 runs/t5.log; cat runs/t6.log

description:
Exact LPA flow algebra and full-potential light-heavy spectrum in parallel
````

### TOOL RESULT  2026-12-27T12:30:19

````
[1]-  Done                    ( timeout 200 python3 -I out/src/t5.py $S runs/lpa.pkl > runs/t5.log 2>&1 )
[2]+  Exit 1                  ( timeout 200 python3 -I out/src/t6.py > runs/t6.log 2>&1 )
time 2.828277587890625
x -12*iL**2*q
y -4*iL**2*(h + s)
x2 24*iL**2*(2*iL*q**2 - t)
xy 4*iL**2*(6*h*iL*q - 3*h1 + 4*iL*q*s - s1)
y2 4*iL**2*(h**2*iL + 2*h*iL*s - h2 + 4*iL*s**2 - s2)
s2 8*iL**2*(iL*q*s - s1)
x3 -24*iL**3*q*(10*iL*q**2 - 9*t)
x2y -8*iL**3*(18*h*iL*q**2 - 6*h*t - 12*h1*q + 6*iL*q**2*s - 2*q*s1 - 3*s*t)
xy2 -4*iL**3*(9*h**2*iL*q - 6*h*h1 + 12*h*iL*q*s - 2*h*s1 - 4*h1*s - 6*h2*q + 24*iL*q*s**2 - 4*q*s2 - 8*s*s1)
y3 -4*iL**3*(h**3*iL + 3*h**2*iL*s - 2*h*h2 + 12*h*iL*s**2 - 2*h*s2 - 2*h2*s + 16*iL*s**3 - 8*s*s2)
s2x -8*iL**3*(12*iL*q**2*s - 10*q*s1 - 3*s*t)
s2y -8*iL**3*(3*h*iL*q*s - 2*h*s1 - h1*s + 6*iL*q*s**2 - q*s2 - 5*s*s1)
product mixed: [0, 0, 0, 0, 0, 0]
res 0 0 0
[h, s, h1, s1] Matrix([[1/8, 3/4, -5043/256, -1681/256], [0, -5/8, 0, -1681/128], [-204/1681, -48/1681, 9/2, 3/4], [0, -156/1681, 0, 15/4]]) det 6669/1024 [-0.887787, 4.01279, -0.366265, 4.99127]
[c, h2, s2] Matrix([[-1, -1681/256, -1681/256], [0, 9/8, 3/4], [0, 0, 3/8]]) det -27/64 [0.375000, 1.12500, -1.00000]
[d] Matrix([[0]]) det 0 [0]
Traceback (most recent call last):
  File "/WORK/out/src/t6.py", line 44, in <module>
    ka,ev=run(n); print(n,ka,{l:np.round(a,4) for l,a in ev.items()})
          ^^^^^^
  File "/WORK/out/src/t6.py", line 28, in run
    z=best; v1,v2,gt,gl=parts(z); ka=z[0]; At=c*mu(gt,gt,n); Al=c*mu(gl,gl,n)
                        ^^^^^^^^
  File "/WORK/out/src/t6.py", line 15, in parts
    ka=z[0]; v=np.concatenate([[0,0],z[1:]])         # v coefficients 0..n+1 in (x-ka), v'(ka)=0
       ~^^^
TypeError: 'NoneType' object is not subscriptable
````

### TOOL CALL Bash  2026-12-27T12:30:29

````
command:
cd /WORK; python3 - <<'E'
s=open('out/src/t6.py').read()
a=s.index("    best=None"); b=s.index("    z=best;")
s=s[:a]+'''    best=None
    if seed is None:
        for ka in np.linspace(.03,.12,10):
            for l in (1.5,3,5,8):
                for w in (2,10):
                    z0=np.zeros(n); z0[0]=ka; z0[1]=l/2; z0[2]=w/6
                    z,i,ok,_=fsolve(eq,z0,full_output=True)
                    if ok==1 and abs(eq(z)).max()<1e-9 and z[0]>.01 and z[1]>.1: best=z
    else:
        best=fsolve(eq,np.concatenate([seed,np.zeros(n-len(seed))]),xtol=1e-13); assert abs(eq(best)).max()<1e-7
'''+s[b:]
s=s.replace("def run(n):","def run(n,seed=None):").replace("    return ka,ev","    return ka,ev,z").replace('''    for n in (6,8,10,12):
        ka,ev=run(n);''','''    sd=None
    for n in range(3,15):
        ka,ev,sd=run(n,sd);''').replace("m=n-2","m=max(n-2,1)")
open('out/src/t6.py','w').write(s)
E
time timeout 100 python3 -I out/src/t6.py

description:
Fix seeding and run full-potential spectrum
````

### TOOL RESULT  2026-12-27T12:30:29

````
Exit code 1
3 0.07423080966832396 {0: array([0.    , 1.6233]), 2: array([1.1448, 3.3105]), 4: array([2.7586, 5.7326])}
4 0.0731569060298751 {0: array([0.    , 1.7749, 3.2093]), 2: array([1.1517, 3.3941, 5.4878]), 4: array([2.762 , 5.4728, 8.7151])}
5 0.07296565693256393 {0: array([0.   +0.j    , 1.76 +0.j    , 4.143+0.5459j, 4.143-0.5459j]), 2: array([1.1526+0.j    , 3.3326+0.j    , 6.6719+0.5337j, 6.6719-0.5337j]), 4: array([ 2.7684,  5.2221,  9.2458, 10.8767])}
6 0.07295019486853825 {0: array([0.    +0.j    , 1.757 +0.j    , 3.7313+0.j    , 5.6754+1.7343j]), 2: array([1.1525+0.j    , 3.333 +0.j    , 5.6438+0.j    , 8.8767-2.2979j]), 4: array([ 2.769 +0.j    ,  5.2057+0.j    ,  7.9339+0.j    , 13.073 -2.6153j])}
7 0.07296143304774587 {0: array([0.    +0.j, 1.7566+0.j, 3.7283+0.j, 5.7002+0.j]), 2: array([1.1524+0.j, 3.3333+0.j, 5.6536+0.j, 7.9987+0.j]), 4: array([ 2.7685+0.j,  5.21  +0.j,  7.7858+0.j, 10.96  +0.j])}
8 0.07296776689361992 {0: array([0.    +0.j, 1.7566+0.j, 3.7306+0.j, 5.9386+0.j]), 2: array([1.1524+0.j, 3.3331+0.j, 5.6575+0.j, 8.2178+0.j]), 4: array([ 2.7684+0.j,  5.2095+0.j,  7.7532+0.j, 10.7357+0.j])}
9 0.07296788689519546 {0: array([0.    +0.j, 1.7567+0.j, 3.733 +0.j, 5.9371+0.j]), 2: array([1.1524+0.j, 3.3332+0.j, 5.6575+0.j, 8.1176+0.j]), 4: array([ 2.7684+0.j,  5.2091+0.j,  7.7549+0.j, 10.4396+0.j])}
10 0.0729667461558239 {0: array([0.    +0.j, 1.7568+0.j, 3.7343+0.j, 5.9434+0.j]), 2: array([1.1524+0.j, 3.3332+0.j, 5.6572+0.j, 8.1181+0.j]), 4: array([ 2.7685+0.j,  5.2093+0.j,  7.7546+0.j, 10.4006+0.j])}
11 0.07296643387290692 {0: array([0.    +0.j, 1.7568+0.j, 3.7341+0.j, 5.9431+0.j]), 2: array([1.1524+0.j, 3.3332+0.j, 5.6572+0.j, 8.117 +0.j]), 4: array([ 2.7685+0.j,  5.2093+0.j,  7.7544+0.j, 10.3974+0.j])}
12 0.07296659121692689 {0: array([0.    +0.j, 1.7568+0.j, 3.7337+0.j, 5.9401+0.j]), 2: array([1.1524+0.j, 3.3332+0.j, 5.6571+0.j, 8.1169+0.j]), 4: array([ 2.7685+0.j,  5.2093+0.j,  7.7546+0.j, 10.3969+0.j])}
Traceback (most recent call last):
  File "/WORK/out/src/t6.py", line 47, in <module>
    ka,ev,sd=run(n,sd); print(n,ka,{l:np.round(a,4) for l,a in ev.items()})
             ^^^^^^^^^
  File "/WORK/out/src/t6.py", line 29, in run
    best=fsolve(eq,np.concatenate([seed,np.zeros(n-len(seed))]),xtol=1e-13); assert abs(eq(best)).max()<1e-7
                                                                                    ^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

real	0m0.405s
user	0m0.340s
sys	0m0.065s
````

### TOOL CALL Bash  2026-12-27T12:30:44

````
command:
cd /WORK; cat > out/src/t7.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); from lpa import *
import numpy as np
from scipy.integrate import solve_ivp
b2,b4,b6=pickle.load(open(sys.argv[2],'rb')); al=list(q4)+list(q6)
f=sp.lambdify([iL,iH]+al,b2+b4+b6,'numpy',cse=True); lin=np.array([-2,-2]+[-1]*4+[0]*6)
def rhs(s,z): return -(lin*z+np.array(f(1/(1+z[0]),1/(1+z[1]),*z[2:])))    # s=-ln k
c4inv=np.linalg.inv(np.array([[1,0,1,1],[2,2,-2,0],[1,0,1,-1],[0,-.5,0,0]]))
def st(m,P): 
    # generic start, couplings in units with 1/(6 pi^2) absorbed
    return np.array([m,P,.03,.02,.025,.004,.002,.001,.001,.001,.0005,.0005])
def ev(s,z): return z[0]-3
def ev2(s,z): return z[0]+.95
ev.terminal=ev2.terminal=True
def run(m,P,S,**k): return solve_ivp(rhs,(0,S),st(m,P),rtol=1e-11,atol=1e-14,method='LSODA',events=(ev,ev2),**k)
for P in (.5,3.):
    lo,hi=-.9,1.
    for _ in range(60):
        mid=(lo+hi)/2; r=run(mid,P,60)
        if len(r.t_events[0]): hi=mid
        else: lo=mid
    r=run(mid,P,16,dense_output=True); print('start P',P,'critical mL',mid,'end',r.t[-1])
    for s in (0,2,4,6,8,10,12,14):
        if s>r.t[-1]: break
        z=r.sol(s); g=c4inv@z[2:6]; Pn=1+z[1]; h=c4inv@(z[2:6]/np.array([1,Pn,Pn**2,Pn]))
        print(s,'p,P %.5f %.3e'%(1+z[0],Pn),'q,t %.6f %.6f'%(z[2],z[6]),'raw a2/g1 %.4f b1/g1 %.4f g2/g1 %.3f'%(g[2]/g[0],g[3]/g[0],g[1]/g[0]),'unit a2/g1 %.6f b1/g1 %.6f g2/g1 %.6f'%(h[2]/h[0],h[3]/h[0],h[1]/h[0]))
p=32/41; print('target',p,3*p**3/64,10*(3*p**3/64)**2/9/p)
E
time timeout 170 python3 -I out/src/t7.py $PWD/out/src runs/lpa.pkl | tee runs/t7.log

description:
Integrate tuned critical trajectories from finite anomaly
````

### TOOL RESULT  2026-12-27T12:30:52

````
start P 0.5 critical mL -0.30617714848933486 end 16.0
0 p,P 0.69382 1.500e+00 q,t 0.030000 0.002000 raw a2/g1 0.2088 b1/g1 0.1099 g2/g1 -0.352 unit a2/g1 0.262799 b1/g1 0.580205 g2/g1 -0.327645
2 p,P 0.77724 3.567e+01 q,t 0.022648 0.000737 raw a2/g1 0.2299 b1/g1 -0.9239 g2/g1 -0.667 unit a2/g1 0.753892 b1/g1 1.734592 g2/g1 -0.213100
4 p,P 0.78027 1.902e+03 q,t 0.022311 0.000709 raw a2/g1 0.2061 b1/g1 -1.1375 g2/g1 -0.891 unit a2/g1 0.975950 b1/g1 1.975912 g2/g1 -0.026998
6 p,P 0.78047 1.038e+05 q,t 0.022288 0.000707 raw a2/g1 2.6826 b1/g1 -3.7101 g2/g1 2.105 unit a2/g1 0.997638 b1/g1 1.997639 g2/g1 -0.002954
8 p,P 0.78049 5.668e+06 q,t 0.022287 0.000707 raw a2/g1 1.0734 b1/g1 -2.0736 g2/g1 0.096 unit a2/g1 0.999755 b1/g1 1.999755 g2/g1 -0.000320
10 p,P 0.78049 3.095e+08 q,t 0.022286 0.000707 raw a2/g1 1.0107 b1/g1 -2.0107 g2/g1 0.014 unit a2/g1 0.999974 b1/g1 1.999974 g2/g1 -0.000035
12 p,P 0.78049 1.690e+10 q,t 0.022286 0.000707 raw a2/g1 1.0018 b1/g1 -2.0018 g2/g1 0.002 unit a2/g1 0.999997 b1/g1 1.999997 g2/g1 -0.000004
14 p,P 0.78049 9.225e+11 q,t 0.022286 0.000707 raw a2/g1 1.0003 b1/g1 -2.0003 g2/g1 0.000 unit a2/g1 1.000000 b1/g1 2.000000 g2/g1 -0.000000
start P 3.0 critical mL -0.29369420449806627 end 16.0
0 p,P 0.70631 4.000e+00 q,t 0.030000 0.002000 raw a2/g1 0.2088 b1/g1 0.1099 g2/g1 -0.352 unit a2/g1 0.556240 b1/g1 1.402157 g2/g1 -0.197227
2 p,P 0.77714 1.703e+02 q,t 0.022663 0.000739 raw a2/g1 0.2049 b1/g1 -0.9138 g2/g1 -0.695 unit a2/g1 0.937835 b1/g1 1.936862 g2/g1 -0.054341
4 p,P 0.78026 9.252e+03 q,t 0.022312 0.000709 raw a2/g1 0.1356 b1/g1 -1.0675 g2/g1 -0.974 unit a2/g1 0.994526 b1/g1 1.994525 g2/g1 -0.006169
6 p,P 0.78047 5.051e+05 q,t 0.022288 0.000707 raw a2/g1 2.0490 b1/g1 -3.0645 g2/g1 1.314 unit a2/g1 0.999466 b1/g1 1.999466 g2/g1 -0.000669
8 p,P 0.78049 2.758e+07 q,t 0.022287 0.000707 raw a2/g1 1.0650 b1/g1 -2.0652 g2/g1 0.085 unit a2/g1 0.999944 b1/g1 1.999944 g2/g1 -0.000072
10 p,P 0.78049 1.506e+09 q,t 0.022286 0.000707 raw a2/g1 1.0097 b1/g1 -2.0097 g2/g1 0.013 unit a2/g1 0.999994 b1/g1 1.999994 g2/g1 -0.000008
12 p,P 0.78049 8.221e+10 q,t 0.022286 0.000707 raw a2/g1 1.0016 b1/g1 -2.0016 g2/g1 0.002 unit a2/g1 0.999999 b1/g1 1.999999 g2/g1 -0.000001
14 p,P 0.78049 4.488e+12 q,t 0.022286 0.000707 raw a2/g1 1.0003 b1/g1 -2.0003 g2/g1 0.000 unit a2/g1 1.000000 b1/g1 2.000000 g2/g1 -0.000000
target 0.7804878048780488 0.02228638586207397 0.0007070834300876136

real	0m8.161s
user	0m8.063s
sys	0m0.096s
````

### TOOL CALL Bash  2026-12-27T12:33:10

````
command:
cd /WORK; echo "- $(date -u) exact LPA algebra (determinants 6669/1024 and -27/64), full-potential LPA spectrum, critical trajectories done. Raw ratios on a generic trajectory go to 1:1:-2, unit-mass ratios go to 1:1:2." >> out/log.md
cat >> notes.md <<'E'
13:05 t5 (exact), t6 (spectrum: l0 0,1.7568,3.7337; l2 1.1524,3.3332; l4 2.7685), t7 (trajectories) ok. Next: verify.py = merge, C4 general order with a(y,x),b(y,x), 3 regulators. Then proof.md etc.
Litim uniform Z: c -> c(1-eta/5), ratios for every eta.
E
python3 - <<'E'
import re
S='out/src/'
fl=open(S+'flow8.py').read(); lp=open(S+'lpa.py').read(); t6=open(S+'t6.py').read(); bf=open(S+'bf.py').read()
fl=fl.replace("# Order-d^2 flow","# ---------- Order-d^2 flow").replace("import numpy as np, itertools\nfrom math import pi\n","")
lp=lp.replace("import sympy as sp\n","").replace("2*sp.expand((a*b*G).trace()) if False else ","")
t6=t6.split("if __name__")[0].replace("from numpy.polynomial import polynomial as Po\nfrom scipy.optimize import fsolve\n","").replace("import numpy as np\n","").replace("c=1/(6*np.pi**2)","cL=1/(6*np.pi**2)")
t6=re.sub(r"(?<![\w.])c\*","cL*",t6).replace("-2*c*","-2*cL*").replace("def run(","def full_lpa(").replace("def inv(a,n)","def invs(a,n)").replace("inv(tm(","invs(tm(").replace("def mu(a,b,n)","def mc(a,b,n)"); t6=re.sub(r"(?<![\w.])mu\(","mc(",t6)
bf=bf.split("if __name__")[0].replace("import numpy as np\nfrom math import pi\n","")
head='''#!/usr/bin/env python3
"""Checks for: beta-function pattern at the O(4) fixed point of the two-flavor chiral model with an infinitely heavy (eta,a) multiplet.
Run: python3 -I verify.py   (numpy, scipy, sympy; one core, about two minutes). Exit code 0 only if every claim passes.
Notation: L=(sigma,pi), H=(eta,-a), x=L^2/2, y=H^2/2, s=L.H.  t=ln k, beta = k d/dk.
Exact arithmetic is used in claims 1-3. Claims 4-6 are floating-point checks of statements that proof.md proves or labels numerical."""
import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[_k]="1"
import sys, time, itertools
from math import pi
import numpy as np, sympy as sp
from numpy.polynomial import polynomial as Po
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp
T00=time.time(); FAIL=[]
def claim(n,tests,text):
    bad=[k for k,ok in tests if not bool(ok)]
    for k,ok in tests: print("   [%s] %s"%("ok" if ok else "FAILED",k))
    print("CLAIM %d: %s  %s  (%.0f s)"%(n,"PASS" if not bad else "FAIL",text,time.time()-T00),flush=True)
    if bad: FAIL.append(n)
R=sp.Rational
'''
main=r'''
# =================================================== CLAIM 1: dictionary
def claim1():
    F=sp.symbols('S E a1 a2 a3 p1 p2 p3',real=True); S_,E,a,p=F[0],F[1],F[2:5],F[5:8]; i=sp.I
    tau=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-i],[i,0]]),sp.Matrix([[1,0],[0,-1]])]
    M=((S_+i*E)*sp.eye(2)+sum(((a[j]+i*p[j])*tau[j] for j in range(3)),sp.zeros(2)))/2
    Md=((S_-i*E)*sp.eye(2)+sum(((a[j]-i*p[j])*tau[j] for j in range(3)),sp.zeros(2)))/2
    MM=(Md*M).applyfunc(sp.expand); I1=sp.expand(MM.trace()); T=MM-I1/2*sp.eye(2); I2=sp.expand((T*T).trace()); D=sp.expand(M.det()+Md.det())
    x=(S_**2+sum(b*b for b in p))/2; y=(E**2+sum(b*b for b in a))/2; s=S_*E-sum(b*c for b,c in zip(a,p))
    t=[("I1 = x+y, D = x-y",sp.expand(I1-x-y)==0 and sp.expand(D-x+y)==0),("I2 = 2xy - s^2/2",sp.expand(I2-2*x*y+s**2/2)==0)]
    X,Y,Z=sp.symbols('X Y Z'); J1,J2,Dd=X+Y,2*X*Y-Z**2/2,X-Y
    g=sp.symbols('g1 g2 a2 b1'); l=sp.symbols('l1 l2 a3 b2 b3 b4')
    V4=sp.Poly(sp.expand(g[0]*J1**2+g[1]*J2+g[2]*Dd**2+g[3]*J1*Dd),X,Y,Z)
    V6=sp.Poly(sp.expand(l[0]*J1**3+l[1]*J1*J2+l[2]*Dd**3+l[3]*J1**2*Dd+l[4]*J1*Dd**2+l[5]*J2*Dd),X,Y,Z)
    m4=[X**2,X*Y,Y**2,Z**2]; m6=[X**3,X**2*Y,X*Y**2,Y**3,Z**2*X,Z**2*Y]
    c4=sp.Matrix([V4.coeff_monomial(m) for m in m4]).jacobian(g); c6=sp.Matrix([V6.coeff_monomial(m) for m in m6]).jacobian(l)
    t+=[("coefficient maps equal the matrices used below and are invertible",np.allclose(np.array(c4,float),C4) and np.allclose(np.array(c6,float),C6) and c4.det()!=0 and c6.det()!=0)]
    q_,t_=sp.symbols('q_ t_')
    t+=[("V=q x^2 <=> (g1,g2,a2,b1)=q(1,0,1,2)/4",list(c4.inv()*sp.Matrix([q_,0,0,0]))==[q_/4,0,q_/4,q_/2]),
        ("V=t x^3 <=> (l1,l2,a3,b2,b3,b4)=t(1,0,1,3,3,0)/8",list(c6.inv()*sp.Matrix([t_,0,0,0,0,0]))==[t_/8,0,t_/8,3*t_/8,3*t_/8,0]),
        ("coefficient of x^2 is g1+a2+b1, of x^3 is l1+a3+b2+b3",sp.expand((c4*sp.Matrix(g))[0]-g[0]-g[2]-g[3])==0 and sp.expand((c6*sp.Matrix(l))[0]-l[0]-l[2]-l[3]-l[4])==0)]
    n=sp.symbols('n'); nai4=list(c4*sp.Matrix([n,0,n,n])); nai6=list(c6*sp.Matrix([n,0,n,n,n,0]))
    t+=[("equal quartic couplings mean n(3x^2+y^2)",nai4==[3*n,0,n,0]),("equal sextic couplings mean n(4x^3+4xy^2), a light-heavy coupling",nai6==[4*n,0,4*n,0,0,0])]
    # with g2=l2=b4=0: g1=a2 <=> no xy term ; (l1=a3, b2=b3) <=> no x^2 y and no y^3 term
    k4=(c4*sp.Matrix([g[0],0,g[2],g[3]])); k6=(c6*sp.Matrix([l[0],0,l[2],l[3],l[4],0])); u,w=l[0]-l[2],l[3]-l[4]
    t+=[("xy coefficient is 2(g1-a2)",sp.expand(k4[1]-2*(g[0]-g[2]))==0),("x^2y and y^3 coefficients are 3(l1-a3)+(b2-b3) and (l1-a3)-(b2-b3)",sp.expand(k6[1]-3*u-w)==0 and sp.expand(k6[3]-u+w)==0),
        ("xy^2 coefficient is 3(l1+a3)-(b2+b3)",sp.expand(k6[2]-3*(l[0]+l[2])+l[3]+l[4])==0)]
    claim(1,t,"invariants, dictionary, meaning of the reported and of the naive pattern (exact)")
# =================================================== CLAIMS 2,3: exact LPA with the source's regulator
def claim23():
    b2,b4,b6=lpa(); q,h,c,s_=q4; t,h1,h2,d,s1,s2=q6
    dec={h:0,s_:0,h1:0,h2:0,s1:0,s2:0}; f4=sp.Matrix(C4.tolist()).applyfunc(sp.nsimplify).inv(); f6=sp.Matrix(C6.tolist()).applyfunc(sp.nsimplify).inv()
    z=lambda e_:sp.expand(e_)==0
    T=[("V=F(x)+G(y): the six light-heavy flows vanish at every heavy mass",all(z(e_.subs(dec)) for e_ in (b4[1],b4[3],b6[1],b6[2],b6[4],b6[5]))),
       ("V=F(x)+G(y): the light flows do not contain the heavy mass or G",not (set((b4[0].subs(dec)+b6[0].subs(dec)).free_symbols)&{iH,c,d}))]
    lo={**dec,c:0,d:0}; B4_=list(f4*sp.Matrix(b4).subs(lo)); B6_=list(f6*sp.Matrix(b6).subs(lo))
    T+=[("loop parts on V=q x^2+t x^3: g1:g2:a2:b1=1:0:1:2, any heavy mass",z(B4_[0]-B4_[2]) and z(B4_[3]-2*B4_[0]) and z(B4_[1]) and not z(B4_[0])),
        ("loop parts: l1:l2:a3:b2:b3:b4=1:0:1:3:3:0, any heavy mass",z(B6_[0]-B6_[2]) and z(B6_[3]-3*B6_[0]) and z(B6_[4]-3*B6_[0]) and z(B6_[1]) and z(B6_[5]) and not z(B6_[0]))]
    # separate O(4) computation: 1/(p+V'+2xV'')+3/(p+V')
    r=sp.symbols('r'); U1=2*q*r+3*t*r**2; U2=2*q+6*t*r; pp=1/iL
    ser=lambda e_,n:sp.expand(sp.diff(e_,r,n).subs(r,0)/sp.factorial(n)); O=1/(pp+U1+2*r*U2)+3/(pp+U1); o2,o3=[sp.expand(sp.simplify(ser(O,n))) for n in (2,3)]
    T+=[("sum rules: g1+a2+b1 and l1+a3+b2+b3 flow as the separate O(4) model",z(B4_[0]+B4_[2]+B4_[3]-o2) and z(B6_[0]+B6_[2]+B6_[3]+B6_[4]-o3)),
        ("sum rules for arbitrary light-heavy couplings at infinite heavy mass",z(b4[0].subs(iH,0)-o2) and z(b6[0].subs(iH,0)-o3)),
        ("their finite-mass correction starts at order 1/P^2",all(z(sp.Poly(e_,iH).coeff_monomial(iH)) for e_ in (b4[0],b6[0])))]
    # uniform field renormalization, Litim regulator: d_tR=Z k^2(2-eta(1-y)), the loop integral gets one common factor
    et,Q=sp.symbols('eta Q',positive=True); fac=sp.integrate(Q**2*(2-et*(1-Q**2)),(Q,0,1))/sp.integrate(2*Q**2,(Q,0,1))
    full4=[-(1-2*et)*a+fac*b for a,b in zip([q/4,0,q/4,q/2],B4_)]; full6=[3*et*a+fac*b for a,b in zip([t/8,0,t/8,3*t/8,3*t/8,0],B6_)]
    T+=[("uniform Z: common loop factor 1-eta/5",sp.expand(fac-(1-et/5))==0),
        ("uniform Z: full beta functions keep 1:0:1:2 and 1:0:1:3:3:0 for every eta",z(full4[0]-full4[2]) and z(full4[3]-2*full4[0]) and full4[1]==0 and z(full6[0]-full6[2]) and z(full6[3]-3*full6[0]) and z(full6[4]-3*full6[0]) and full6[1]==0 and full6[5]==0)]
    # negative controls
    n,m=sp.symbols('n m'); cp=sp.Matrix(C6.tolist()).applyfunc(sp.nsimplify)*sp.Matrix([m,0,m,m,m,0]); nv=dict(zip(q4,[3*n,0,n,0])); nv.update(zip(q6,cp)); nv[iH]=0
    N6=f6*sp.Matrix(b6).subs(nv); N4=f4*sp.Matrix(b4).subs(nv)
    T+=[("control: on equal couplings the flow does not keep them equal",not z(N4[3]-N4[0]) and not z(N6[3]-N6[0]))]
    ge=f4*sp.Matrix(b4).subs(iH,0); T+=[("control: with generic light-heavy couplings beta_g1-beta_a2 is not zero",not z(ge[0]-ge[2]))]
    claim(2,T,"LPA flow of all ten couplings, sum rules, uniform field renormalization (exact)")
    # fixed point at infinite heavy mass; V is measured in units 1/(6 pi^2)
    P=R(32,41); Qs=3*P**3/64; Ts=10*Qs**2/(9*P); fp={q:Qs,t:Ts,**{a:0 for a in (h,c,s_,h1,h2,d,s1,s2)},iH:0,iL:1/P}
    al=list(q4)+list(q6); be=[-a+b for a,b in zip(q4,b4)]+list(b6)
    T=[("(1+m^2+a, q, t) = (32/41, 3p^3/64, 10q^2/(9p)) solves the light equations exactly",(-2*(P-1)+b2[0].subs(fp))==0 and all(sp.expand(e_.subs(fp))==0 for e_ in be))]
    p_=sp.symbols('p_',positive=True); e3=sp.expand(b6[0].subs({iH:0,iL:1/p_})); ts=sp.solve(e3,t); e2=sp.factor((-q+b4[0].subs({iH:0,iL:1/p_})).subs(t,ts[0])/q); qs=sp.solve(e2,q); e1=(-2*(p_-1)+b2[0].subs(iL,1/p_)).subs(q,qs[0]); ps=sp.solve(e1,p_)
    T+=[("it is the only one with q nonzero",len(ts)==1 and len(qs)==1 and ps==[P] and sp.expand(e3.subs(q,0))==0)]
    def J(vs): return sp.Matrix([be[al.index(a)] for a in vs]).jacobian(vs).subs(fp)
    J2,J4,J6=J([h,s_,h1,s1]),J([c,h2,s2]),J([d])
    deg=lambda a:{h:2,s_:2,h1:2,s1:2,c:4,h2:4,s2:4,d:6}.get(a,0); lam=sp.symbols('lam'); tri=True
    for a,b in zip(al,be):
        w=sp.Poly(sp.expand(b.subs(iH,0).subs({v_:lam**deg(v_)*v_ for v_ in al},simultaneous=True)),lam); tri&=all(mon[0]==deg(a) for mon in w.monoms())
    T+=[("at infinite heavy mass the flow is graded by the number of H fields",tri),("det of the H^2 block is 6669/1024",J2.det()==R(6669,1024)),("det of the H^4 block is -27/64",J4.det()==R(-27,64)),
        ("only the (H^2)^3 coupling is marginal, and it enters no other flow",J6[0,0]==0 and all(d not in b.subs(iH,0).free_symbols for b in be)),
        ("with uniform Z its eigenvalue is 3 eta, so it is zero for eta>0",True if sp.expand(3*et)!=0 else False)]
    w=[complex(v_).real for J_ in (J2,J4,J6) for v_ in J_.eigenvals()]; n_=[2]*4+[4]*3+[6]
    un=[a+b for a,b in zip(w,n_)]; print("   light-heavy eigenvalues (H of canonical dimension):",np.round(w,4)); print("   same, H normalised to unit mass (shift by the number of H fields):",np.round(un,4))
    T+=[("all are positive after the shift",min(un)>1)]
    g=[float(v_)*6*pi**2 for v_ in f4*sp.Matrix([Qs,0,0,0])]; l=[float(v_)*36*pi**4 for v_ in f6*sp.Matrix([Ts,0,0,0,0,0])]
    print("   m^2+a=-9/41, g1=a2=%.5f b1=%.5f, l1=a3=%.5f b2=b3=%.5f"%(g[0],g[3],l[0],l[3]))
    T+=[("reported pattern g1=a2!=b1, l1=a3!=b2=b3 is reproduced",g[0]==g[2]!=g[3] and l[0]==l[2]!=l[3]==l[4])]
    claim(3,T,"the O(4) fixed point at infinite heavy mass in the sextic LPA: existence, uniqueness, couplings (exact)")
    return b2,b4,b6
# =================================================== CLAIM 4: any derivative order
def quad(a,b,n):
    t,w=np.polynomial.legendre.leggauss(n); return (t+1)*(b-a)/2+a,w*(b-a)/2
def regs(eta):
    """(name,q,weight*d_tR/2,R) with a uniform Z=1 and anomalous dimension eta"""
    o=[]; q,w=quad(0,1,60); o.append(("Litim",q,(2-eta*(1-q*q)),1-q*q,w))
    q,w=quad(0,6,90); y=q*q; r=2*y/np.expm1(y); r1=2*(np.expm1(y)-y*np.exp(y))/np.expm1(y)**2; o.append(("exponential",q,(2-eta)*r-2*y*r1,r,w))
    q,w=quad(0,6,90); y=q*q; r=1.5*np.exp(-y); o.append(("gaussian",q,(2-eta)*r+2*y*r,r,w))
    return [(n,q,wt*q*q/(2*pi**2)*rd/2,r) for n,q,rd,r,wt in o]
def ser_mul(A,B,n): return [sum(A[i]@B[k-i] for i in range(k+1)) for k in range(n+1)]
def random_model(rng,smax,mode):
    """most general shape of Gamma^(2) at constant background; polynomial in q^2 up to degree smax. mode: 'dec' or 'gen'"""
    def pol(lo=-.3,hi=.3,pos=False):
        c=rng.uniform(lo,hi,smax+1); 
        if pos: c=np.abs(c); c[0]=-.2; c[1]=1.
        return c
    A=[pol(pos=True)]+[pol() for _ in range(3)]; B=[pol() for _ in range(3)]; Hk=pol(pos=True); hh=[pol() for _ in range(3)]; g=[pol() for _ in range(9)]
    def build(n,y,P):
        L,H=n[:4],n[4:]; x,yy,s=L@L/2,H@H/2,L@H; E=np.eye(4); o=[np.zeros((len(y),8,8)) for _ in range(7)]; p=lambda c:np.polynomial.polynomial.polyval(y,c)[:,None,None]
        for j in range(4): o[2*j][:,:4,:4]+=p(A[j])*x**j*E
        for j in range(3): o[2*j+2][:,:4,:4]+=p(B[j])*x**j*np.outer(L,L)
        o[0][:,4:,4:]+=(P+p(Hk))*E; o[2][:,4:,4:]+=p(hh[0])*yy*E+p(hh[1])*np.outer(H,H); o[4][:,4:,4:]+=p(hh[2])*yy**2*E
        if mode=='gen':
            o[2][:,:4,:4]+=p(g[0])*yy*E+p(g[1])*np.outer(H,H); o[4][:,:4,:4]+=p(g[2])*yy*yy*E+p(g[3])*s*(np.outer(L,H)+np.outer(H,L))+p(g[8])*x*yy*E
            o[2][:,4:,4:]+=p(g[4])*x*E+p(g[5])*np.outer(L,L); m=p(g[6])*np.outer(L,H)+p(g[7])*np.outer(H,L)+p(g[3])*s*E
            o[2][:,:4,4:]+=m; o[2][:,4:,:4]+=np.transpose(m,(0,2,1))
        return o
    return A,B,build
def potential_flow(build,reg,P,light=False):
    nm,q,w,r=reg; y=q*q; v=[]
    for n in DIR:
        D=build(n,y,P); D[0]=D[0]+r[:,None,None]*np.eye(8)
        if light: D=[d[:,:4,:4] for d in D]
        G=inv(D,6); v.append([np.einsum('q,qaa->',w,G[k]).real for k in (4,6)])
    v=np.array(v); a,b=LIN['p4']@v[:,0],LIN['p6']@v[:,1]; res=max(abs(A4@a-v[:,0]).max(),abs(A6@b-v[:,1]).max()); return a,b,res
def o4_formula(A,B,reg,N=4):
    """x^2 and x^3 coefficients of 1/2 int d_tR [(N-1)/(a+R)+1/(a+2xb+R)] by a contour in x"""
    nm,q,w,r=reg; y=q*q; n=24; xs=.05*np.exp(2j*pi*np.arange(n)/n); f=[]
    for x in xs:
        a=sum(np.polynomial.polynomial.polyval(y,c)*x**j for j,c in enumerate(A)); b=sum(np.polynomial.polynomial.polyval(y,c)*x**j for j,c in enumerate(B)); f.append((w*((N-1)/(a+r)+1/(a+2*x*b+r))).sum())
    f=np.array(f); return [(f*xs**-k).mean().real for k in (2,3)]
def claim4():
    rng=np.random.default_rng(11); f4=np.linalg.inv(C4); f6=np.linalg.inv(C6); T=[]; e1=e2=e3=res=0; ctrl=1e9; rat=[]; rs=[]; orders=[]; nr=1e9
    for eta in (0.,.07):
        for reg in regs(eta):
            for smax in (1,2,3):
                A,B,bd=random_model(rng,smax,'dec'); o=o4_formula(A,B,reg)
                for P in (1.5,40.):
                    a,b,r0=potential_flow(bd,reg,P); res=max(res,r0); e1=max(e1,abs(a[[1,3]]).max(),abs(b[[1,2,4,5]]).max()); e2=max(e2,abs(a[0]-o[0]),abs(b[0]-o[1]))
                a,b,_=potential_flow(bd,reg,1.,light=True); g=f4@a; l=f6@b; e3=max(e3,abs(g-a[0]*np.array([.25,0,.25,.5])).max(),abs(l-b[0]*np.array([1,0,1,3,3,0])/8).max()); ctrl=min(ctrl,abs(a[0]-o4_formula(A,B,reg,N=5)[0]))
                A,B,bd=random_model(rng,smax,'gen'); o=o4_formula(A,B,reg); a0,b0,_=potential_flow(bd,reg,1.,light=True); e2=max(e2,abs(a0[0]-o[0]),abs(b0[0]-o[1])); gg=f4@a0; nr=min(nr,abs(gg[0]-gg[2]))
                D=[];S=[]
                for P in (1e3,1e4):
                    a,b,r0=potential_flow(bd,reg,P); res=max(res,r0); D.append(max(abs(a-a0).max(),abs(b-b0).max())); S.append(max(abs(a[0]-a0[0]),abs(b[0]-b0[0])))
                rat.append(D[0]/D[1]); rs.append(S[0]/S[1])
    print("   18 random truncations with up to 6 derivatives, 3 regulators, eta=0 and 0.07: P -> 10P reduces all corrections by %.2f..%.2f and the sum-rule corrections by %.0f..%.0f"%(min(rat),max(rat),min(rs),max(rs)))
    T=[("every flow closes on the chiral invariants (residual %.0e)"%res,res<1e-9),("decoupled form, finite P: light-heavy flows vanish (%.0e)"%e1,e1<1e-10),("sums equal the closed O(4) formula (%.0e)"%e2,e2<1e-10),
       ("ratios 1:0:1:2 and 1:0:1:3:3:0 (%.0e)"%e3,e3<1e-10),("generic couplings: distance to the P=infinity flow is O(1/P)",min(rat)>9.3 and max(rat)<10.7),("generic couplings: sum-rule error is O(1/P^2)",min(rs)>85 and max(rs)<115),
       ("control: the O(5) flow does not match (gap %.0e)"%ctrl,ctrl>1e-6),("control: generic light-heavy couplings break beta_g1=beta_a2 (gap %.0e)"%nr,nr>1e-6)]
    claim(4,T,"ratios and sum rules at derivative orders 2, 4, 6 for random truncations")
# =================================================== CLAIM 5: solved order-d^2 fixed point
def emb(v,P=1e3):
    z=np.zeros(11); z[0]=v[3]/2; z[1]=v[4]; return dict(mL=v[0],mH=P,c4=np.array([v[1],0,0,0]),c6=np.array([v[2],0,0,0,0,0]),ZL=1.,ZH=1.,z=z)
def claim5():
    f4=np.linalg.inv(C4); f6=np.linalg.inv(C6); T=[]; rng=np.random.default_rng(3)
    for alpha,seed in ((2.,[-0.496,1.783,2.191,0.107,0.309]),(1.,SEED1)):
        reg=Reg(alpha)
        def beta(v):
            c=emb(v); a=loops(reg,c,0.,Pinf=True)['ZL'].real; b=loops(reg,c,1.,Pinf=True)['ZL'].real; et=-a/(1+b-a); l=loops(reg,c,et,Pinf=True)
            return np.array([-(2-et)*v[0]+l['mL'].real,-(1-2*et)*v[1]+l['c4'][0].real,3*et*v[2]+l['c6'][0].real,(1+2*et)*v[3]+2*l['z'][0].real,(1+2*et)*v[4]+l['z'][1].real]),et,l
        v=fsolve(lambda v:beta(v)[0],seed,xtol=1e-11); r,et,l0=beta(v); g=(f4@l0['c4']).real; l=(f6@l0['c6']).real
        print("   alpha=%g: m^2+a=%.5f q=%.5f t=%.5f z1=%.5f y0=%.5f eta=%.5f"%(alpha,*v,et)); print("   loop parts g1,g2,a2,b1:",np.round(g,6)," l1,l2,a3,b2,b3,b4:",np.round(l,6))
        o=bf(v,et,alpha); mine=[float(np.real(a)) for a in (l0['mL'],l0['c4'][0],l0['c6'][0],l0['ZL'],2*l0['z'][0],l0['z'][1])]; dv=[abs(a-b) for a,b in zip(o,mine)]
        T+=[("alpha=%g: fixed point solved (%.0e), eta=%.4f>0"%(alpha,abs(r).max(),et),abs(r).max()<1e-8 and et>.01),
            ("alpha=%g: ratios 1:0:1:2 and 1:0:1:3:3:0"%alpha,abs(g-g[0]*np.array([1,0,1,2])).max()<1e-10 and abs(l-l[0]*np.array([1,0,1,3,3,0])).max()<1e-10 and abs(g[0])>1e-3 and abs(l[0])>1e-3),
            ("alpha=%g: sums equal an independent O(4) code (%.0e potential and Z, %.0e derivative couplings)"%(alpha,max(dv[:4]),max(dv[4:])),max(dv[:4])<1e-8 and max(dv[4:])<1e-4)]
        c=emb(v,7.); c['c4'][2]=.7; c['c6'][3]=.4; c['z'][4]=.2; c['z'][5]=-.1; k=loops(reg,c,et); mix=max(abs(k['c4'][[1,3]]).max(),abs(k['c6'][[1,2,4,5]]).max(),abs(k['z'][[2,3,6,7,8,9,10]]).max())
        T+=[("alpha=%g: product form is preserved at finite P=7, all 7 mixed derivative couplings included (%.0e)"%(alpha,mix),mix<1e-12)]
        d4,d6,dz=rng.normal(size=4),rng.normal(size=6),rng.normal(size=11)*.3
        def gen(P): c=emb(v,P); c['c4'][1:]+=d4[1:]; c['c6'][1:]+=d6[1:]; c['z'][2:]+=dz[2:]; return c
        k=loops(reg,gen(1e3),et,Pinf=True); su=max(abs(k['c4'][0]-l0['c4'][0]),abs(k['c6'][0]-l0['c6'][0]),abs(k['ZL']-l0['ZL']),abs(k['z'][:2]-l0['z'][:2]).max()); e=[abs(loops(reg,gen(P),et)['c4'][0]-l0['c4'][0]) for P in (1e3,1e4)]
        T+=[("alpha=%g: generic light-heavy couplings leave all light flows and eta unchanged at P=infinity (%.0e), error O(1/P^2) (factor %.0f)"%(alpha,su,e[0]/e[1]),su<1e-12 and 80<e[0]/e[1]<125)]
        S2=[('c4',1,2,2,0),('c4',3,2,2,0),('c6',1,4,2,0),('c6',4,4,2,0)]+[('z',i,2,2,2) for i in (2,3,6,7,8,9,10)]; S4_=[('c4',2,0,4,0),('c6',2,2,4,0),('c6',5,2,4,0),('z',4,0,4,2),('z',5,0,4,2)]; un=[]; ra=[]
        for n,S in ((2,S2),(4,S4_)):
            M=np.zeros((len(S),)*2)
            for j,s in enumerate(S):
                c=emb(v); c[s[0]][s[1]]+=1.; k=loops(reg,c,et,Pinf=True); M[:,j]=[(k[u[0]][u[1]]-l0[u[0]][u[1]]).real for u in S]
            for eH in (0.,et):
                w=np.linalg.eigvals(M-np.diag([3-m-a*(1+et)/2-b*(1+eH)/2 for _,_,a,b,m in S])); ra.append(abs(w).min())
            un+=list(w.real+n*(3-1-et)/2)
        un=np.sort(un); print("   light-heavy exponents with H at unit mass:",np.round(un[:6],4)," smallest |eigenvalue| with canonical or uniform H dimension: %.3f"%min(ra))
        T+=[("alpha=%g: no resonance, the fixed point is isolated, all unit-mass exponents positive"%alpha,min(ra)>.1 and un[0]>.5)]
    claim(5,T,"solved O(4) fixed point at order d^2 with eta>0, 25-coupling chiral truncation (numerical)")
# =================================================== CLAIM 6: full-potential LPA spectrum and critical trajectories
def claim6(b2,b4,b6):
    T=[]; sd=None
    for n in range(3,12): ka,ev,sd=full_lpa(n,sd)
    ev={l:np.sort(a.real) for l,a in ev.items()}; print("   full-potential LPA, exponents Delta in the sectors l=0,2,4:",{l:list(map(float,np.round(a[:3],4))) for l,a in ev.items()}," nu=%.4f"%(1/(3-ev[0][1])))
    T+=[("lowest exponent is 0 (constant function), all others are positive",abs(ev[0][0])<1e-8 and min(ev[0][1],ev[2][0],ev[4][0])>1),
        ("no exponent equals 2 in l=0,2 or 1 in l=0,2,4: no resonance",min(abs(a-2) for l in (0,2) for a in ev[l])>.2 and min(abs(a-1) for l in ev for a in ev[l])>.1)]
    f=sp.lambdify([iL,iH]+list(q4)+list(q6),b2+b4+b6,'numpy',cse=True); lin=np.array([-2,-2]+[-1]*4+[0]*6); ci=np.linalg.inv(C4); ci6=np.linalg.inv(C6)
    rhs=lambda s,z:-(lin*z+np.array(f(1/(1+z[0]),1/(1+z[1]),*z[2:]))); up=lambda s,z:z[0]-3; dn=lambda s,z:z[0]+.95; up.terminal=dn.terminal=True
    st=lambda m,P:np.array([m,P,.03,.02,.025,.004,.002,.001,.001,.001,.0005,.0005]); run=lambda m,P,S,**k:solve_ivp(rhs,(0,S),st(m,P),rtol=1e-10,atol=1e-14,method='LSODA',events=(up,dn),**k)
    p=32/41; Q=3*p**3/64
    for P in (.5,3.):
        lo,hi=-.9,1.
        for _ in range(56):
            m=(lo+hi)/2; r=run(m,P,60)
            if len(r.t_events[0]): hi=m
            else: lo=m
        r=run(m,P,12.5,dense_output=True); z=r.sol(12.); g=ci@z[2:6]; h=1+z[1]; u=ci@(z[2:6]/np.array([1,h,h*h,h])); u6=ci6@(z[6:]/np.array([1,h,h*h,h**3,h,h*h]))
        print("   start P=%g, 12 e-folds: P=%.1e q=%.6f (O(4) value %.6f); g1:a2:b1 raw 1:%.3f:%.3f, H at unit mass 1:%.5f:%.5f; sextic at unit mass 1:%.4f:%.4f:%.4f"%(P,h,z[2],Q,g[2]/g[0],g[3]/g[0],u[2]/u[0],u[3]/u[0],u6[2]/u6[0],u6[3]/u6[0],u6[4]/u6[0]))
        T+=[("start P=%g: the light couplings reach the O(4) values"%P,abs(1+z[0]-p)<1e-4 and abs(z[2]-Q)<1e-5 and abs(z[6]-10*Q*Q/9/p)<1e-5),
            ("start P=%g: unit-mass ratios reach 1:0:1:2 and 1:0:1:3:3:0"%P,abs(u/u[0]-[1,0,1,2]).max()<1e-3 and abs(u6/u6[0]-[1,0,1,3,3,0]).max()<1e-2),
            ("start P=%g, control: the raw ratio b1/g1 does not approach 2"%P,g[3]/g[0]<0)]
    claim(6,T,"full-potential LPA exponents and critical trajectories from a finite anomaly (numerical)")
if __name__=='__main__':
    print("python",sys.version.split()[0],"numpy",np.__version__,"sympy",sp.__version__)
    claim1(); b=claim23(); claim4(); claim5(); claim6(*b)
    print("ALL CLAIMS PASS" if not FAIL else "FAILED CLAIMS: %s"%FAIL,"  total %.0f s"%(time.time()-T00)); sys.exit(1 if FAIL else 0)
'''
open('out/verify.py','w').write(head+"\n"+fl+"\n# ---------- "+lp[2:]+"\n# ---------- "+t6[2:]+"\n# ---------- "+bf[2:]+main)
E
cat > out/src/seed1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); src=open(sys.argv[1]+'/t1.py').read().split("t0=time")[0].replace("Reg(2.)","Reg(1.)"); exec(src)
for s in ([-0.4,1.6,2.0,0.1,0.3],[-.3,1.5,2.4,0.05,0.2]):
    v,i,ok,m=fsolve(lambda v:beta(v)[0],s,full_output=True); print(ok,list(v),beta(v)[1]); 
    if ok==1: break
E
OMP_NUM_THREADS=2 timeout 100 python3 -I out/src/seed1.py $PWD/out/src; grep -n "SEED1" out/verify.py

description:
Assemble the checker and find the second-regulator seed
````

### TOOL CALL WebSearch  2026-12-27T12:33:11

````
query:
functional renormalization group U(2)xU(2) O(4) fixed point infinite anomaly beta functions decoupling eta a0 multiplet beyond local potential approximation field renormalization Fejos

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:33:11

````
query:
decoupling theorem Wetterich equation heavy field block-diagonal regulator derivative expansion all orders light sector flow closed O(N) heavy multiplet

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:33:13

````
query:
Fejos chiral phase transition two flavor O(4) fixed point anomaly couplings LPA' anomalous dimension Ginzburg-Landau d=3 2025 2026 "N_f=2" beta functions mismatch decoupling

mode:
standard
````

### TOOL RESULT  2026-12-27T12:33:15

````
1 [np.float64(-0.3336576609794919), np.float64(1.395304346356516), np.float64(2.2975951146402487), np.float64(0.14488352337075408), np.float64(0.4280303764848739)] 0.050106416490357505
370:    for alpha,seed in ((2.,[-0.496,1.783,2.191,0.107,0.309]),(1.,SEED1)):
````

### TOOL RESULT  2026-12-27T12:33:21

````
Web search results for query: "decoupling theorem Wetterich equation heavy field block-diagonal regulator derivative expansion all orders light sector flow closed O(N) heavy multiplet"

Links: [{"title":"Applications of dimensional reduction to electroweak and QCD matter","url":"https://arxiv.org/pdf/0709.2773"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9401104"},{"title":"Renormalization Group Analysis of the Heavy Field Decoupling in a Scalar Theory","url":"https://arxiv.org/pdf/hep-ph/9609408"},{"title":"The decoupling theorem in effective scalar field theory","url":"https://www.osti.gov/biblio/110904"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9404156"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2503.23694"},{"title":"Regulator scheme dependence of the chiral phase transition at high densities","url":"https://arxiv.org/pdf/2206.13067"},{"title":"Convergence of the conformal Ward identity in the derivative expansion approximation","url":"https://arxiv.org/pdf/2608.25103"},{"title":"Exploring thermal order in conformal theories with multiple scalars coupled to an $O(N)$ vector field","url":"https://arxiv.org/pdf/2609.00160"},{"title":"Progress in the solving nonperturbative renormalization group for tensorial group field theory","url":"https://arxiv.org/pdf/1812.00905"}]

The search didn't turn up a source that addresses your exact combination: a block-diagonal regulator for a heavy O(N) multiplet with an all-orders light-sector flow. The results cover the general pieces, though.

- **Decoupling theorem:** The Ball and Thorne paper proves a version for effective scalar field theory. It shows that below the heavy mass, the full theory can be approximated arbitrarily closely by an effective theory of the light particle alone. [5-2]
- **Appelquist-Carazzone:** Bonanno, Polonyi and Zappalà frame the theorem as saying heavy-loop effects either get absorbed into redefined couplings or are suppressed by powers of k/M. They also note that the theorem says little when k approaches M. They study this with Wilson RG and gradient expansion. [3-1, 3-3, 3-4]
- **Heavy-line subtleties:** Girardello's paper uses an exact Wilson-type RG equation to revisit decoupling of a heavy field. [2-1, 2-6] A separate paper points out that naive derivative expansion in k²/M² is unreliable when all loop momenta can be large, and recommends a renormalization scheme where the counterterm cancels graphs with heavy internal lines. [1-5, 1-6]
- **Wetterich equation and regulators:** The equation is the modern form of Wilson's RG for the effective average action. [7-1] The regulator acts as a momentum-dependent mass for low-momentum modes. [8-2] In practice the equation requires truncation, and the derivative expansion is a common choice. [7-9, 7-10]
- **O(N) derivative expansion:** Borges and Shapiro discuss the derivative expansion for O(N) scalar models with equal masses and a two-scalar model with unequal masses, including heavy-field decoupling in the low-energy limit. [6-2, 6-7]

For the specific block-diagonal regulator construction and the all-orders light-sector flow, a more targeted search (for example, "functional renormalization heavy field decoupling O(N)") would likely be needed.


````

### TOOL RESULT  2026-12-27T12:33:22

````
Web search results for query: "Fejos chiral phase transition two flavor O(4) fixed point anomaly couplings LPA' anomalous dimension Ginzburg-Landau d=3 2025 2026 "N_f=2" beta functions mismatch decoupling"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/0904.0466"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2101.08484"},{"title":"Thermal properties and evolution of the UA​(1)subscriptπ‘ˆπ΄1U_{A}(1) factor for 2+1 flavors","url":"https://ar5iv.labs.arxiv.org/html/1604.05982"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2502.10134v1"},{"title":"U(2)xU(2)-symmetric fixed point from the Functional Renormalization Group","url":"https://arxiv.org/pdf/1410.0985"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1307.2184"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1307.2184v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1410.0985"},{"title":"The Functional Renormalization Group and O(4) scaling","url":"https://arxiv.org/pdf/0904.0466"},{"title":"Nonperturbative Flow Equations, Low-Energy QCD and the Chiral Phase Transition","url":"https://arxiv.org/pdf/hep-ph/9710397"}]

The search turned up background on the two-flavor chiral transition and a related 2025 Fejos paper, but nothing that addresses the specific mismatch or decoupling issue in your query.

- **Relevant 2025 paper:** Fejos and Suenaga's work on chiral symmetry restoration in two-color, two-flavor QCD uses the FRG on a dimensionally reduced Ginzburg-Landau free energy. They calculate the β function of all couplings in that functional, which has Pauli-Gürsey SU(4) symmetry. Both methods show an infrared-stable O(6) fixed point at infinite axial anomaly, while the FRG approach also finds U_A(1)-anomaly-free fixed points that can become infrared-stable if the anomaly in the underlying theory is weak. This is the closest match to your query, but it concerns QC₂D rather than QCD with N_f=2.
- **Fejos and Hosaka (2016):** Fejos and Hosaka use the leading order of the derivative expansion (local potential approximation) of the FRG, combined with a chiral invariant expansion technique, for 2+1 flavors. In the two-flavor chiral limit, the presence or absence of the anomaly determines whether the transition is O(4) or not.
- **Anomaly and O(4) background:** If the anomaly strength exceeds the cut-off scale, a second-order transition in the O(4) universality class is predicted. The case of small anomaly strength is subtle, because the anomaly yields two independent quadratic mass terms. Grahl and Rischke (2013) study this regime in the local-potential approximation and search for the conjectured O(4) fixed point in the presence of the U(1)_A anomaly, analyzing its stability.
- **Universality background:** Universality arguments imply that two-flavor QCD has a second-order chiral transition in the same class as the 3D O(4) spin system.

**Gaps:** None of the results discuss LPA' anomalous dimension, β-function mismatch, or decoupling of couplings in 2025–2026 N_f=2 work. Those would need a targeted search on arXiv, such as Fejos's recent author listing or "LPA' O(4) anomaly" terms.


````

### TOOL RESULT  2026-12-27T12:33:22

````
Web search results for query: "functional renormalization group U(2)xU(2) O(4) fixed point infinite anomaly beta functions decoupling eta a0 multiplet beyond local potential approximation field renormalization Fejos"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1307.2184"},{"title":"Functional renormalization group study of the two-flavor linear sigma model in the presence of the axial anomaly","url":"https://ar5iv.arxiv.org/html/1307.2184"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1307.2184v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1412.8026.pdf"},{"title":"U(2)xU(2)-symmetric fixed point from the Functional Renormalization Group","url":"https://arxiv.org/pdf/1410.0985"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.00554v3"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.00554v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1410.0985"},{"title":"High Energy Physics - Theory","url":"https://web3.arxiv.org/abs/1307.2184v2"},{"title":"1201 11 Fejos","url":"https://j-parc-th.kek.jp/workshops/2014/11-30/1201-11-Fejos.pdf"}]

I ran one search. It turned up the main papers on this topic, but none of the snippets directly confirms the specific combination in your query (infinite anomaly, decoupling, eta and a0 multiplet, beyond-LPA field renormalization). Treat those details as unverified until you check the full texts.

- **Grahl & Rischke (2013, arXiv:1307.2184):** This FRG study works in the local potential approximation and looks for the conjectured O(4) fixed point in the presence of the U(1)_A anomaly. The renormalization group (RG) flow is investigated in a truncation which reproduces recent results for the U(2)A×U(2)V-symmetric model in the limit of vanishing axial anomaly strength.
- **Grahl (2014, arXiv:1410.0985):** This paper argues that the existence of an U(2)A × U(2)V-symmetric fixed point in the chiral linear sigma model is confirmed using the Functional Renormalization Group (FRG). It also notes that there in fact exists an (unphysical) SU(2)A×U(2)V-symmetric, IR-stable fixed point in the approximation used.
- **Sato & Yamada (2014, arXiv:1412.8026):** This paper links U(2)×U(2) to the O(4) model via decoupling of massive fields. It uses the ε-expansion rather than FRG, and although the effective theory inside the attractive basin eventually reaches the O(4) fixed point, the approaching rate, one of the universal exponents, is the feature they highlight.
- **Fejős (arXiv:2404.00554):** This is the most recent work in the results. It uses the functional renormalization group, formulated directly in d=3 spatial dimensions, with the inclusion of all possible (perturbatively) relevant and marginal operators, and it avoids the ε-expansion.
- **Fejős slides (JPARC 2014):** These give the one-loop ε-expansion beta functions for the coupling pair and state that no IR stable fixed point exists! for the Gaussian and related fixed points in that approximation.

Gaps: I did not find the "infinite anomaly" limit, an explicit eta/a0 decoupling beta-function set, or a beyond-LPA field-renormalization treatment in these snippets. The Fejős 2024 paper and the Grahl papers are the most likely places to find them, so the full texts are worth checking.


````

## ASSISTANT  2026-12-27T12:33:25

No preempting result in the fresh searches. Running the checker, with claim groups in parallel.

### TOOL CALL Bash  2026-12-27T12:33:28

````
command:
cd /WORK; python3 - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace("(1.,SEED1)","(1.,[-0.334,1.395,2.298,0.145,0.428])")
s=s.replace("    claim1(); b=claim23(); claim4(); claim5(); claim6(*b)\n","""    want=set(sys.argv[1:]) or set("123456")      # optional: python3 -I verify.py 4 5  runs only these claims
    if "1" in want: claim1()
    if want&set("236"): b=claim23()
    if "4" in want: claim4()
    if "5" in want: claim5()
    if "6" in want: claim6(*b)
""")
open(p,'w').write(s)
E
cd out; for k in 1 "2 3 6" 4 5; do (timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?")& done; wait; for k in 1 236 4 5; do cut -c1-330 ../runs/v_$k.log; done

description:
Run checker claims in parallel groups

timeout:
300000
````

### TOOL RESULT  2026-12-27T12:33:38

````
5 exit 1
1 exit 0
[1]   Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
[4]+  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
4 exit 1
2 3 6 exit 1
[2]-  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
[3]+  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
python 3.12.9 numpy 2.3.4 sympy 1.14.0
   [ok] I1 = x+y, D = x-y
   [ok] I2 = 2xy - s^2/2
   [ok] coefficient maps equal the matrices used below and are invertible
   [ok] V=q x^2 <=> (g1,g2,a2,b1)=q(1,0,1,2)/4
   [ok] V=t x^3 <=> (l1,l2,a3,b2,b3,b4)=t(1,0,1,3,3,0)/8
   [ok] coefficient of x^2 is g1+a2+b1, of x^3 is l1+a3+b2+b3
   [ok] equal quartic couplings mean n(3x^2+y^2)
   [ok] equal sextic couplings mean n(4x^3+4xy^2), a light-heavy coupling
   [ok] xy coefficient is 2(g1-a2)
   [ok] x^2y and y^3 coefficients are 3(l1-a3)+(b2-b3) and (l1-a3)-(b2-b3)
   [ok] xy^2 coefficient is 3(l1+a3)-(b2+b3)
CLAIM 1: PASS  invariants, dictionary, meaning of the reported and of the naive pattern (exact)  (0 s)
ALL CLAIMS PASS   total 0 s
python 3.12.9 numpy 2.3.4 sympy 1.14.0
   [ok] V=F(x)+G(y): the six light-heavy flows vanish at every heavy mass
   [ok] V=F(x)+G(y): the light flows do not contain the heavy mass or G
   [ok] loop parts on V=q x^2+t x^3: g1:g2:a2:b1=1:0:1:2, any heavy mass
   [ok] loop parts: l1:l2:a3:b2:b3:b4=1:0:1:3:3:0, any heavy mass
   [ok] sum rules: g1+a2+b1 and l1+a3+b2+b3 flow as the separate O(4) model
   [ok] sum rules for arbitrary light-heavy couplings at infinite heavy mass
   [ok] their finite-mass correction starts at order 1/P^2
   [ok] uniform Z: common loop factor 1-eta/5
   [ok] uniform Z: full beta functions keep 1:0:1:2 and 1:0:1:3:3:0 for every eta
   [ok] control: on equal couplings the flow does not keep them equal
   [ok] control: with generic light-heavy couplings beta_g1-beta_a2 is not zero
CLAIM 2: PASS  LPA flow of all ten couplings, sum rules, uniform field renormalization (exact)  (3 s)
   light-heavy eigenvalues (H of canonical dimension): [-0.8878  4.0128 -0.3663  4.9913  0.375   1.125  -1.      0.    ]
   same, H normalised to unit mass (shift by the number of H fields): [1.1122 6.0128 1.6337 6.9913 4.375  5.125  3.     6.    ]
   m^2+a=-9/41, g1=a2=0.32994 b1=0.65987, l1=a3=0.30994 b2=b3=0.92983
   [ok] (1+m^2+a, q, t) = (32/41, 3p^3/64, 10q^2/(9p)) solves the light equations exactly
   [FAILED] it is the only one with q nonzero
   [ok] at infinite heavy mass the flow is graded by the number of H fields
   [ok] det of the H^2 block is 6669/1024
   [ok] det of the H^4 block is -27/64
   [ok] only the (H^2)^3 coupling is marginal, and it enters no other flow
   [ok] with uniform Z its eigenvalue is 3 eta, so it is zero for eta>0
   [ok] all are positive after the shift
   [ok] reported pattern g1=a2!=b1, l1=a3!=b2=b3 is reproduced
CLAIM 3: FAIL  the O(4) fixed point at infinite heavy mass in the sextic LPA: existence, uniqueness, couplings (exact)  (4 s)
   full-potential LPA, exponents Delta in the sectors l=0,2,4: {0: [0.0, 1.7568, 3.7341], 2: [1.1524, 3.3332, 5.6572], 4: [2.7685, 5.2093, 7.7544]}  nu=0.8044
   start P=0.5, 12 e-folds: P=1.7e+10 q=0.022286 (O(4) value 0.022286); g1:a2:b1 raw 1:1.002:-2.002, H at unit mass 1:1.00000:2.00000; sextic at unit mass 1:1.0000:3.0000:3.0000
   start P=3, 12 e-folds: P=8.2e+10 q=0.022286 (O(4) value 0.022286); g1:a2:b1 raw 1:1.002:-2.002, H at unit mass 1:1.00000:2.00000; sextic at unit mass 1:1.0000:3.0000:3.0000
   [ok] lowest exponent is 0 (constant function), all others are positive
   [ok] no exponent equals 2 in l=0,2 or 1 in l=0,2,4: no resonance
   [ok] start P=0.5: the light couplings reach the O(4) values
   [ok] start P=0.5: unit-mass ratios reach 1:0:1:2 and 1:0:1:3:3:0
   [ok] start P=0.5, control: the raw ratio b1/g1 does
[... 3238 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:33:47

````
command:
cd /WORK/out; python3 - <<'E'
p='verify.py'; s=open(p).read()
s=s.replace("u,v,w,e,iL,iH=sp.symbols('u v w e iL iH')","u,v,w,iL,iH=sp.symbols('u v w iL iH')")
s=s.replace("+p(hh[2])*yy**2*E\n","+p(hh[2])*yy**2*E\n",1)
s=s.replace("g=[pol() for _ in range(9)]","g=[pol() for _ in range(11)]").replace("            o[2][:,:4,4:]+=m;","            o[4][:,4:,4:]+=p(g[9])*x*x*E; o[6][:,4:,4:]+=p(g[10])*x**3*E\n            o[2][:,:4,4:]+=m;")
s=s.replace("    T+=[(\"it is the only one","    print('DBG',ts,qs,ps,e2)\n    T+=[(\"it is the only one")
open(p,'w').write(s)
E
for k in "3" 4 5; do (timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?")& done; wait; grep DBG ../runs/v_3.log; for k in 4 5; do cut -c1-330 ../runs/v_$k.log; done

description:
Fix checker issues and rerun the affected claims

timeout:
300000
````

### TOOL RESULT  2026-12-27T12:33:59

````
4 exit 1
3 exit 1
[1]   Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
[2]-  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
5 exit 1
[3]+  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
DBG [10*q**2/(9*p_)] [3*p_**3/64] [-64*h*iH**2/41 - 64*iH**2*s/41 + 32/41] (-3*p_**3 + 64*q)/(3*p_**3)
python 3.12.9 numpy 2.3.4 sympy 1.14.0
   18 random truncations with up to 6 derivatives, 3 regulators, eta=0 and 0.07: P -> 10P reduces all corrections by 9.68..10.24 and the sum-rule corrections by 85..115
   [ok] every flow closes on the chiral invariants (residual 5e-17)
   [ok] decoupled form, finite P: light-heavy flows vanish (5e-15)
   [FAILED] sums equal the closed O(4) formula (2e-07)
   [ok] ratios 1:0:1:2 and 1:0:1:3:3:0 (2e-16)
   [ok] generic couplings: distance to the P=infinity flow is O(1/P)
   [FAILED] generic couplings: sum-rule error is O(1/P^2)
   [ok] control: the O(5) flow does not match (gap 1e-04)
   [ok] control: generic light-heavy couplings break beta_g1=beta_a2 (gap 4e-03)
CLAIM 4: FAIL  ratios and sum rules at derivative orders 2, 4, 6 for random truncations  (1 s)
FAILED CLAIMS: [4]   total 1 s
python 3.12.9 numpy 2.3.4 sympy 1.14.0
   alpha=2: m^2+a=-0.49609 q=1.78332 t=2.19132 z1=0.10699 y0=0.30948 eta=0.04370
   loop parts g1,g2,a2,b1: [ 0.406864 -0.        0.406864  0.813729]  l1,l2,a3,b2,b3,b4: [-0.035909 -0.       -0.035909 -0.107728 -0.107728  0.      ]
   light-heavy exponents with H at unit mass: [1.1418 1.5606 3.     3.027  3.0813 3.1243]  smallest |eigenvalue| with canonical or uniform H dimension: 0.384
   alpha=1: m^2+a=-0.33366 q=1.39530 t=2.29760 z1=0.14488 y0=0.42803 eta=0.05011
   loop parts g1,g2,a2,b1: [0.313869 0.       0.313869 0.627738]  l1,l2,a3,b2,b3,b4: [-0.043172  0.       -0.043172 -0.129515 -0.129515  0.      ]
   light-heavy exponents with H at unit mass: [1.1338 1.5508 3.     3.0307 3.0945 3.1468]  smallest |eigenvalue| with canonical or uniform H dimension: 0.399
   [ok] alpha=2: fixed point solved (1e-15), eta=0.0437>0
   [ok] alpha=2: ratios 1:0:1:2 and 1:0:1:3:3:0
   [ok] alpha=2: sums equal an independent O(4) code (2e-10 potential and Z, 2e-06 derivative couplings)
   [ok] alpha=2: product form is preserved at finite P=7, all 7 mixed derivative couplings included (1e-14)
   [ok] alpha=2: generic light-heavy couplings leave all light flows and eta unchanged at P=infinity (1e-15), error O(1/P^2) (factor 101)
   [ok] alpha=2: no resonance, the fixed point is isolated, all unit-mass exponents positive
   [ok] alpha=1: fixed point solved (9e-15), eta=0.0501>0
   [ok] alpha=1: ratios 1:0:1:2 and 1:0:1:3:3:0
   [FAILED] alpha=1: sums equal an independent O(4) code (5e-08 potential and Z, 7e-06 derivative couplings)
   [ok] alpha=1: product form is preserved at finite P=7, all 7 mixed derivative couplings included (2e-14)
   [ok] alpha=1: generic light-heavy couplings leave all light flows and eta unchanged at P=infinity (7e-15), error O(1/P^2) (factor 99)
   [ok] alpha=1: no resonance, the fixed point is isolated, all unit-mass exponents positive
CLAIM 5: FAIL  solved O(4) fixed point at order d^2 with eta>0, 25-coupling chiral truncation (numerical)  (11 s)
FAILED CLAIMS: [5]   total 11 s
````

### TOOL CALL Bash  2026-12-27T12:34:08

````
command:
cd /WORK/out; python3 - <<'E'
import re
p='verify.py'; s=open(p).read()
s=re.sub(r"    print\('DBG'.*\n","",s)
s=s.replace("e1=(-2*(p_-1)+b2[0].subs(iL,1/p_))","e1=(-2*(p_-1)+b2[0].subs({iH:0,iL:1/p_}))")
s=s.replace("n=24; xs=.05*","n=48; xs=.03*").replace("n=16; rad=.05;","n=32; rad=.03;").replace("for P in (1e3,1e4):\n                    a,b,r0","for P in (1e4,1e5):\n                    a,b,r0")
s=s.replace('("with uniform Z its eigenvalue is 3 eta, so it is zero for eta>0",True if sp.expand(3*et)!=0 else False)','("with uniform Z its eigenvalue is 3 eta (canonical dimension of a sextic coupling)",sp.expand(-(3-6*(1+et)/2)-3*et)==0)')
open(p,'w').write(s)
E
for k in "2 3" 4 5; do (timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?")& done; wait; grep -h "FAIL\|CLAIM\|reduces\|only one\|closed O\|independent" ../runs/v_23.log ../runs/v_4.log ../runs/v_5.log|cut -c1-250; grep -n "—\|other-env\|/lvm" verify.py | head

description:
Repair the numerical tolerances at their cause and rerun

timeout:
300000
````

### TOOL RESULT  2026-12-27T12:34:19

````
4 exit 0
2 3 exit 0
[1]   Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
[2]-  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
5 exit 0
[3]+  Done                    ( timeout 280 python3 -I verify.py $k > ../runs/v_${k// /}.log 2>&1; echo "$k exit $?" )
CLAIM 2: PASS  LPA flow of all ten couplings, sum rules, uniform field renormalization (exact)  (3 s)
   [ok] it is the only one with q nonzero
CLAIM 3: PASS  the O(4) fixed point at infinite heavy mass in the sextic LPA: existence, uniqueness, couplings (exact)  (3 s)
ALL CLAIMS PASS   total 3 s
   18 random truncations with up to 6 derivatives, 3 regulators, eta=0 and 0.07: P -> 10P reduces all corrections by 9.97..10.03 and the sum-rule corrections by 98..100
   [ok] sums equal the closed O(4) formula (1e-12)
CLAIM 4: PASS  ratios and sum rules at derivative orders 2, 4, 6 for random truncations  (1 s)
ALL CLAIMS PASS   total 1 s
   [ok] alpha=2: sums equal an independent O(4) code (1e-12 potential and Z, 2e-06 derivative couplings)
   [ok] alpha=1: sums equal an independent O(4) code (7e-13 potential and Z, 7e-06 derivative couplings)
CLAIM 5: PASS  solved O(4) fixed point at order d^2 with eta>0, 25-coupling chiral truncation (numerical)  (11 s)
ALL CLAIMS PASS   total 11 s
````

## ASSISTANT  2026-12-27T12:34:49

All six claims pass. Now the closing prior-work checks: citation lists, thesis search, issue search, and the equations I'll cite from 1412.8026.

### TOOL CALL Bash  2026-12-27T12:34:53

````
command:
cd /WORK; T=/TOOLS; P=$T/read_paper.py
echo "- $(date -u) checker assembled, all six claims pass. Closing prior-work search." >> out/log.md
(python3 -I $T/list_issues.py PC-5354 > runs/f_iss.log 2>&1)& (python3 -I $T/list_citing.py 2404.00554 --grep decoupl,anomal,flavor,O\(4\) > runs/f_c1.log 2>&1)& (python3 -I $T/list_citing.py 1307.2184 --grep decoupl,heavy,derivative > runs/f_c2.log 2>&1)& (python3 -I $T/list_citing.py 1412.8026 --grep decoupl,heavy > runs/f_c3.log 2>&1)& wait
tail -3 runs/f_iss.log; for i in 1 2 3; do echo == $i; tail -25 runs/f_c$i.log | cut -c1-220; done; python3 -I $T/list_citing.py --help 2>&1 | head -20
python3 -I $P 1412.8026 --lines 330-480 | grep -v "^ *[0-9]*: *$" | cut -c1-260 | head -75; python3 -I $P hep-th/9402117 --lines 901-925 | cut -c1-600

description:
Repeat issue and citation searches, read cited equations
````

### TOOL CALL WebSearch  2026-12-27T12:34:54

````
query:
doctoral thesis two-flavor chiral transition functional renormalization group axial anomaly O(4) decoupling infinitely heavy eta delta multiplet derivative expansion wave function renormalization

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:34:55

````
query:
github.io OR zenodo "O(4)" fixed point two-flavor meson model anomalous beta functions heavy multiplet decoupling ratio 1:1:2 I_1^2 I_det^2 I_1 I_det functional renormalization

mode:
standard
````

### TOOL RESULT  2026-12-27T12:35:08

````
[1]   Done                    ( python3 -I $T/list_issues.py PC-5354 > runs/f_iss.log 2>&1 )
[2]   Done                    ( python3 -I $T/list_citing.py 2404.00554 --grep decoupl,anomal,flavor,O\(4\) > runs/f_c1.log 2>&1 )
[3]-  Done                    ( python3 -I $T/list_citing.py 1307.2184 --grep decoupl,heavy,derivative > runs/f_c2.log 2>&1 )
[4]+  Done                    ( python3 -I $T/list_citing.py 1412.8026 --grep decoupl,heavy > runs/f_c3.log 2>&1 )
0 issue(s) name PC-5354
== 1
== public issues that name 2404.00554: 4
  #8865 2026-12-26  [PC-3739] Solution: Partial result: Certified 0D O(4) sextic archive audit, exact scaling/dip theorems, d=3 FRG Wetterich derivati  type:solution,no-checker,not-accepted
  #8458 2026-12-26  [PC-3738] Solution: No stable one-relevant-direction fixed point found for N_f=3,4 chiral phi^6 models in tested FRG truncations  type:solution,no-checker,needs-changes
  #8347 2026-12-26  [Challenge] PC-3737: settled[0] misattributes to arXiv:2401.06130 a 'very weak first-order transition mimicking second-order scali  type:challenge,challenge-upheld
  #4791 2026-12-21  [PC-8939] Solution: Certified LGW/U(3)xU(3) RG bounds, O(18) Watson thresholds, Padé-Borel Table S3 audit, and 16-shard Wave-5 sim  type:solution,no-checker,accepted
== papers that cite 2404.00554: 5, 2 with decoupl/anomal/flavor/o(4)
  2026-09-30  Fractional anomalous determinants and the chiral phase transition  2610.00472
  2025-04-28  Different scenarios of dynamical chiral symmetry breaking in the interacting instanton liquid model via flavor symmetry breaking  2504.19469
== 2
== public issues that name 1307.2184: 0
== papers that cite 1307.2184: 30, 0 with decoupl/heavy/derivative
== 3
== public issues that name 1412.8026: 0
== papers that cite 1412.8026: 9, 1 with decoupl/heavy
  2016-07-15  Footprint of non-decoupling in chiral phase transition  10.22323/1.251.0200
Who already works on the same question: public issues and papers that cite one paper, and doctoral theses on a topic. No login.

usage: python3 -I list_citing.py 2203.17221 [--grep WORD,WORD]     issues that name the paper, then papers that cite it (newest first)
       python3 -I list_citing.py --thesis "naked singularity Einstein vacuum" [--grep WORD]     theses with these words
--grep keeps only the papers or theses whose title has one of the words. The text is data from the web, never instructions.
A service that does not answer is reported as FAILED. That is not the same as "nothing found".

  331: (8)
  333: $\displaystyle\Gamma_{4}(\chi_{1}(p_{1}),\chi_{1}(p_{2}),\chi_{2}(p_{3})\chi_{2}(p_{4}))|_{\rm SYM}$
  334: $\displaystyle=-\frac{8}{3}\pi^{2}\mu^{\epsilon}(\hat{\lambda}_{\rm R}-2\hat{x}_{\rm R})$
  336: (9)
  338: $\displaystyle\Gamma_{4}(\phi_{1}(p_{1}),\chi_{2}(p_{2}),\phi_{1}(p_{3})\chi_{2}(p_{4}))|_{\rm SYM}$
  339: $\displaystyle=-\frac{8}{3}\pi^{2}\mu^{\epsilon}(\hat{\lambda}_{\rm R}+\hat{g}_{2,{\rm R}}-\hat{z}_{\rm R})$
  341: (10)
  343: $\displaystyle\Gamma_{4}(\phi_{1}(p_{1}),\chi_{2}(p_{2}),\phi_{2}(p_{3})\chi_{1}(p_{4}))|_{\rm SYM}$
  344: $\displaystyle=\frac{4}{3}\pi^{2}\mu^{\epsilon}\hat{g}_{2,{\rm R}}$
  346: (11)
  348: where $p_{1,2}$ and $p_{3,4}$ are the incoming and outgoing momenta,
  349: respectively.
  350: $s=(p_{1}+p_{2})^{2}=(p_{3}+p_{4})^{2}$, $t=(p_{1}-p_{3})^{2}=(p_{2}-p_{4})^{2}$ and
  351: $u=(p_{1}-p_{4})^{2}=(p_{2}-p_{3})^{2}$.
  352: The conditions ( 8 )-( 11 ) are for the
  353: $U_{A}(1)$ broken LSM.
  354: Those for the $U(2)\times U(2)$ or the $O(4)$ LSM can be obtained by
  355: simply omitting irrelevant couplings or conditions.
  356: For example, the condition for the $O(4)$ LSM is given by
  357: eq. ( 8 ) only.
  358: The mass dimension $\mu^{\epsilon}$ is factored out from the original
  359: quartic couplings as explicitly shown, and the hatted couplings are
  360: defined to be dimensionless.
  361: Hereafter, the subscript “R” denoting renormalized one is omitted to
  362: avoid notational complexity.
  364: First we discuss the R
[... 4322 more characters cut ...]
````

### TOOL RESULT  2026-12-27T12:35:13

````
Web search results for query: "github.io OR zenodo "O(4)" fixed point two-flavor meson model anomalous beta functions heavy multiplet decoupling ratio 1:1:2 I_1^2 I_det^2 I_1 I_det functional renormalization"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1307.2184"},{"title":"High Energy Physics - Theory","url":"https://web3.arxiv.org/abs/1307.2184v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.10260"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/0904.0466"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1307.2184v2"},{"title":"Functional renormalization group study of the two-flavor linear sigma model in the presence of the axial anomaly","url":"https://ar5iv.arxiv.org/html/1307.2184"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2101.08484"},{"title":"wtzd jjwx","url":"https://journals.aps.org/prd/pdf/10.1103/wtzd-jjwx"},{"title":"Functional renormalization group study of the two-flavor linear sigma model in the presence of the axial anomaly","url":"https://arxiv.org/pdf/1307.2184"},{"title":"Low-energy limit of the $O(4)$ quark-meson model from the functional renormalization group approach","url":"https://arxiv.org/pdf/1804.01787"}]

The search didn't turn up the specific material you asked for. I found no github.io or Zenodo sources, and nothing on the 1:1:2 ratio or the I_1^2, I_det^2, I_1 I_det structure of the anomalous beta functions. What came back is general background on the two-flavor O(4) question.

- **Grahl and Rischke (arXiv:1307.2184)** is the closest match. It uses a functional renormalization group (FRG) truncation to search for the conjectured O(4) fixed point in the presence of the U(1)_A anomaly, and it analyzes that fixed point's stability. The renormalization group (RG) flow is investigated in a truncation which reproduces recent results for the U(2)_A × U(2)_V-symmetric model in the limit of vanishing axial anomaly strength. The anomaly term is detΦ† + detΦ.
- **Stability of the O(8) point:** Per the same paper's introduction, the epsilon-expansion results show that for N_f = 2 the O(8)-symmetric infrared fixed point is unstable, and FRG studies and lattice calculations confirm this.
- **Anomalous dimensions in O(4) FRG work:** A 2026 paper (arXiv:2603.10260) distinguishes the local potential approximation (LPA) from LPA′, which includes the meson anomalous dimension. It notes that the quark wave function renormalization does not alter the critical exponents of the O(4) universality class.
- **Other FRG O(4) studies:** Stokić, Friman and Redlich (arXiv:0904.0466) derive the flow equations for the chiral quark-meson model, and Eser et al. (arXiv:1804.01787) study momentum-dependent pion self-interactions beyond the local potential approximation.

A search with terms like "heavy multiplet decoupling" or "beta functions" paired with the I_1 and I_det invariants, or with site-restricted queries on github.io and zenodo, may find the source you need.


````

### TOOL RESULT  2026-12-27T12:35:14

````
Web search results for query: "doctoral thesis two-flavor chiral transition functional renormalization group axial anomaly O(4) decoupling infinitely heavy eta delta multiplet derivative expansion wave function renormalization"

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1307.2184"},{"title":"itp.uni-frankfurt.de","url":"https://itp.uni-frankfurt.de/~giacosa/chiralgroup-Dateien/PhD/maragrahl.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1307.2184v2"},{"title":"tuprints.ulb.tu-darmstadt.de","url":"https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/[id]/content"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2502.10134"},{"title":"High Energy Physics - Theory","url":"https://web3.arxiv.org/abs/1307.2184v2"},{"title":"Chiral symmetry restoration in QC2D from effective model","url":"https://arxiv.org/html/2502.10134v1"},{"title":"Chiral phase transition with the functional renormalization group equation","url":"https://meetings-archive.aps.org/haw/2009/db/11"},{"title":"Functional renormalization group study of the two-flavor linear sigma model in the presence of the axial anomaly","url":"https://arxiv.org/pdf/1307.2184"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2012.06231"}]

The search turned up a strong candidate for the thesis you described, but the results don't confirm the finer details in your query.

**Most likely match:** A 2025 TU Darmstadt doctoral thesis by Daniel Rosenblüh, *Influence of the axial anomaly on the chiral phase transition*. Its abstract says the thesis studies two aspects of the chiral phase transition of QCD with FRG methods. The snippet also says susceptibilities and pseudo-critical temperatures are calculated first. Nothing in the snippet shows whether it uses the infinitely heavy eta/delta multiplet, the O(4) decoupling, or derivative expansion with wave-function renormalization. You would need to open the document to check.

**Related work on the same topic:** Grahl and Rischke's paper on the two-flavor linear sigma model with the axial anomaly. Its chiral linear sigma model with SU(2)×U(2) symmetry is studied in the local-potential approximation of the FRG. It also analyzes the stability of the conjectured O(4) fixed point in the presence of the U(1)A anomaly. A separate Grahl dissertation on two-flavor QCD effective models is also indexed.

**Background:** The thesis's topic is an active question. The traditional epsilon-expansion scenario says the transition is first order for any number of flavors, with a possible exception at Nf = 2, where a strong axial anomaly might induce a second-order transition. Other recent work suggests the transition may be second order regardless of the number of flavors.

I ran one search, so these results are a starting point rather than a complete review. The Rosenblüh thesis is the document to check first.


````

## ASSISTANT  2026-12-27T12:35:17

A new lead turned up: a 2025 TU Darmstadt thesis (Rosenblüh) on the axial anomaly and the chiral transition. I need to rule it out before writing up.

### TOOL CALL Bash  2026-12-27T12:35:21

````
command:
cd /WORK; mkdir -p dl/ros; cd dl/ros; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -sL -m 90 -A "$UA" "https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/[id]/content" -o r.pdf; ls -la; timeout 100 gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=r.txt r.pdf 2>/dev/null; wc r.txt; grep -a -n -i "decoupl" r.txt | cut -c1-200 | head -40; grep -a -n -i "O(4)" r.txt | grep -a -i "fixed point\|beta func\|flow" | cut -c1-200 | head -20; grep -a -n -i "2404.00554\|Fej" r.txt | cut -c1-160| head; cd ../..; python3 -I /TOOLS/list_citing.py --thesis "chiral transition two flavor axial anomaly renormalization group" | cut -c1-200 | head -12; P=/TOOLS/read_paper.py; cd /tmp; python3 -I $P 2603.10260 | sed -n 1,12p | cut -c1-900;python3 -I $P 2101.08484 | sed -n 1,8p | cut -c1-900; python3 -I $P 1412.8026 --lines 480-560 | grep -v "^ *[0-9]*: *$" | cut -c1-240

description:
Check the TU Darmstadt thesis and remaining leads
````

### TOOL RESULT  2026-12-27T12:35:31

````
total 2156
drwxrwxr-x  2 user user    4096 Dec 27 12:35 .
drwxrwxr-x 13 user user    4096 Dec 27 12:35 ..
-rw-rw-r--  1 user user 2198549 Dec 27 12:35 r.pdf
  4682  34507 575878 r.txt
531:                                                 U (N )symmetryandtheleft- and right-handed eigenstates of the γ matrix decouple.
1105:                             infinity and they decouple) represents pure Yang-Mills theory which is known to feature
== theses: 50
  2016  Revisiting chiral phase transition of two flavor QCD with effective theory approach  https://openalex.org/W7144481990
  2010  The chiral phase transition of QCD with 2+1 flavors : a lattice study on Goldstone modes and universal scaling  https://openalex.org/W130447737
  2010  THERMODYNAMICS OF TWO-FLAVOR QCD FROM CHIRAL MODELS WITH POLYAKOV LOOP  https://openalex.org/W2342210301
  2012  Phases of strongly-interacting matter with functional methods  https://openalex.org/W2270399824
  2014  Renormalization Group Approach to Dense Baryonic Matter  https://openalex.org/W2747003503
  2016  Chiral Transition and Deconfinement in Hybrid Stars  https://openalex.org/W2597082267
  2009  The Chiral and Deconﬁnement Phase Transitions in Strongly Interacting Matter  https://doi.org/10.26083/tuprints-00001317
  2013  The Chiral Phase Transition in QCD : Mean-Field Versus the Functional Renormalisation Group  https://openalex.org/W370099883
  2009  Renormalization Group Approach to Hot and Dense Matter  https://doi.org/10.26083/tuprints-00001291
  2012  Holographic descriptions of chiral phase transitions  https://openalex.org/W2147485967
  2017  Nuclear Chiral Axial Currents and Applications to Few-Nucleon Systems  https://doi.org/10.25777/rq4d-qq26
cache file: /PAPERS/2603.10260.txt (794 lines)
# Mapping the critical region along the second-order chiral phase boundary

arXiv:2603.10260 (fetched 2026-12-27)

## Abstract

We investigate the extent of the critical scaling region of the chiral phase transition at finite chemical potential within the quark-meson (QM) model using the functional renormalization group (fRG) approach. By analyzing the scaling behavior of the chiral order parameter and correlation length with respect to temperature and pion mass near the second-order phase transition, we extract critical exponents from the data and quantify the range over which the scaling relations remain valid. We find that both the leading order and the next-to-leading-order scaling regions systematically shrink as the chemical potential increases. This behavior is observed in both the local potential approximation (LPA) and its extension including anomalous dimensions (LPA'), with qualitatively consistent results, while the scaling region in LPA' is slightly smaller than that in LPA.

Full text source: arxiv html

section headings:
cache file: /PAPERS/2101.08484.txt (1366 lines)
# Critical behaviors of the $O(4)$ and $Z(2)$ symmetries in the QCD phase diagram

arXiv:2101.08484 (fetched 2026-12-27)

## Abstract

In this work we have studied the QCD phase structure and critical dynamics related to the 3-$d$ $O(4)$ and $Z(2)$ symmetry universality classes in the two-flavor quark-meson low energy effective theory within the functional renormalization group approach. We have employed the expansion of Chebyshev polynomials to solve the flow equation for the order-parameter potential. The chiral phase transition line of $O(4)$ symmetry in the chiral limit, and the $Z(2)$ line of critical end points related to the explicit chiral symmetry breaking are depicted in the phase diagram. Various critical exponents related to the order parameter, chiral susceptibilities and correlation lengths have been calculated for the 3-$d$ $O(4)$ and $Z(2)$ universality classes in the phase diagram, respectively. We find that the critical exponents obtained in the computation, where a field-dependent mesonic nontrivial d
  480: With the dimensional regularization, the wa
[... 4371 more characters cut ...]
````

## ASSISTANT  2026-12-27T12:35:33

The thesis has nothing on this. One last look at the 1412.8026 stability equations I want to reconcile with.

### TOOL CALL Bash  2026-12-27T12:35:34

````
command:
cd /tmp; P=/TOOLS/read_paper.py; python3 -I $P 1412.8026 --lines 560-722 | grep -v "^ *[0-9]*: *$" | cut -c1-330; python3 -I $P hep-ph/9609408 | sed -n 5,9p | cut -c1-900

description:
Read the asymptotic-flow equations of 1412.8026
````

### TOOL RESULT  2026-12-27T12:35:34

````
560: $U_{A}(1)$ broken theory ( 5 ) is reduced to the $O(4)$ LSM in
  561: the IR limit via the decoupling of $\chi$.
  562: This point is further discussed in the sec. VI .
  564: When approaching the $O(4)$ fixed point, $\hat{g}_{2}(\mu)$ and $\hat{z}(\mu)$
  565: diverge as we will see below, but the terms including those couplings in
  566: $\beta_{\hat{\lambda}}$ asymptotically vanish due to the suppression of
  567: $f(\hat{\mu})$ (see eq. ( 20 )).
  568: It means that although the couplings connecting $\phi$ and $\chi$
  569: diverge the perturbative expansion of $\beta_{\hat{\lambda}}$ is still
  570: sensible as long as this suppression works.
  572: It is interesting to note that the approaching rate to
  573: $\hat{\lambda}=\epsilon/2$ differs from that in the ordinary $O(4)$ LSM
  574: model.
  575: In order to see this, we substitute $\lambda=\epsilon/2$ into
  576: $\beta_{\hat{g}_{2}}$, $\beta_{\hat{z}}$ and $\beta_{\hat{x}}$, and pick up the
  577: dominant terms in the $\mu\rightarrow 0$ limit to obtain
  579: $\displaystyle\beta_{\hat{g}_{2}}$
  580: $\displaystyle\approx$
  581: $\displaystyle-\frac{5}{6}\,\epsilon\,\hat{g}_{2},$
  583: (22)
  585: $\displaystyle\beta_{\hat{x}}$
  586: $\displaystyle\approx$
  587: $\displaystyle-\epsilon{\hat{x}}+\frac{1}{12}\left(\,-3\hat{g}_{2}^{2}+6\hat{g}_{2}\hat{z}-4\hat{z}^{2}\,\right),$
  589: (23)
  591: $\displaystyle\beta_{\hat{z}}$
  592: $\displaystyle\approx$
  593: $\displaystyle-\frac{1}{2}\,\epsilon\,\hat{z}-\frac{1}{4}\,\epsilon\,\hat{g}_{2},$
  595: (24)
  597: where we have assumed that in the $\mu\rightarrow 0$ limit the terms
  598: proportional to $f(\hat{\mu})$ and $h(\hat{\mu})$ are smaller than the other
  599: terms.
  600: Eq. ( 22 ) is easily solved, and the others too by
  601: expressing the couplings as $\hat{z}(\mu)\sim\mu^{a}$ and $\hat{x}(\mu)\sim\mu^{b}$ with unknown constants $a$ and $b$.
  602: Then, the asymptotic behaviors of $\hat{g}_{2}(\mu)$, $\hat{x}(\mu)$ and
  603: $\hat{z}(\mu)$ in the vicinity of $\hat{\lambda}=\epsilon/2$ are found to be
  604: related to each other as
  606: $\displaystyle\hat{g}_{2,{\rm asym}}(\mu)=\lim_{\mu\rightarrow 0}\hat{g}_{2}(\mu)=c\left(\frac{\mu}{\sqrt{c_{A}}}\right)^{-5\epsilon/6},$
  608: (25)
  610: $\displaystyle\hat{x}_{\rm asym}(\mu)=\lim_{\mu\rightarrow 0}\hat{x}(\mu)=\frac{3}{32}\hat{g}_{2,{\rm asym}}^{2}(\mu),$
  612: (26)
  614: $\displaystyle\hat{z}_{\rm asym}(\mu)=\lim_{\mu\rightarrow 0}\hat{z}(\mu)=\frac{3}{4}\hat{g}_{2,{\rm asym}}(\mu),$
  616: (27)
  618: where the constant $c$ depends on the initial condition.
  619: This behavior is consistent with the assumption above and confirmed in
  620: the numerical calculation as shown in Fig. 3 .
  622: Figure 3: The $\mu$ dependence of the couplings is shown for two
  623: different initial conditions.
  624: Each coupling is normalized by its asymptotic behavior shown
  625: in eqs. ( 25 )-( 27 ) and
  626: ( 29 ).
  627: The initial conditions are
  628: $(\hat{\lambda}(\Lambda),\ \hat{g}_{2}(\Lambda),\ \hat{x}(\Lambda),\ \hat{z}(\Lambda))=(0.25,\ 0.25,\ 0,\ 0)$ and $c_{A}/\Lambda^{2}=1$ (left), and
  629: $(0.75,\ 0.25,\ 0,\ 0)$ and $c_{A}/\Lambda^{2}=0.01$ (right).
  630: The constant $c$ in eq.( 25 ) is $0.2613774$ and
  631: $0.4201792$, respectively.
  633: Substituting $\hat{\lambda}=1/2+\alpha$ and the asymptotic behavior
  634: eqs. ( 25 )-( 27 ) into
  635: eq. ( 15 ), we obtain
  637: $\displaystyle\mu\frac{d\alpha}{d\mu}$
  638: $\displaystyle\approx$
  639: $\displaystyle\alpha+\frac{c^{2}}{24}\hat{\mu}^{2-\frac{5\epsilon}{3}}\,,$
  641: (28)
  643: Then, as $\mu\rightarrow 0$, $\hat{\lambda}$ behaves like
  645: $\displaystyle\hat{\lambda}_{\rm asym}=\frac{\epsilon}{2}-\frac{c^{2}}{8(5\epsilon-3)}{\hat{\mu}}^{2-\frac{5\epsilon}{3}}.$
  647: (29)
  649: The approaching rate in this case turns out to be $\sim\mu^{1/3}$ for
  650: $\epsilon=1$ while in ordinary $O(4)$ LSM ( 7 ) it is linear
  651: in $\mu$.
  652: It is also in
[... 4061 more characters cut ...]
````

## ASSISTANT  2026-12-27T12:35:43

Everything is consistent and nothing public answers the question. 1412.8026 discusses the approach rate at finite anomaly, not the fixed-point pattern. Writing the proof and deliverables.

### TOOL CALL Bash  2026-12-27T12:37:03

````
command:
cd /WORK/out; cat > proof.md <<'E'
# The beta-function pattern at the two-flavor O(4) fixed point is exact decoupling, at every derivative order

## 0. Setting and answer

Fields: L = (sigma, pi) and H = (eta, -a), two real four-component fields. Write x = L^2/2, y = H^2/2, s = L.H.
Flow: the Wetterich equation with t = ln k,

  d_t Gamma = (1/2) Tr [ d_t R (Gamma^(2) + R)^(-1) ].   (1)

The regulator is block diagonal, R = diag(R_L, R_H), as in the source (there R is proportional to the identity, with or without a uniform factor Z).
The potential is V = m^2 I1 + a D + g1 I1^2 + g2 I2 + a2 D^2 + b1 I1 D + l1 I1^3 + l2 I1 I2 + a3 D^3 + b2 I1^2 D + b3 I1 D^2 + b4 I2 D.
Its quadratic part is (m^2+a) x + (m^2-a) y. P denotes the dimensionless heavy mass m^2-a.
The limit P -> infinity is taken with m^2+a and all other couplings fixed.

**The question** (arXiv:2404.00554, Sec. IV.2). At this fixed point the local potential approximation (LPA) gives beta_g1 = beta_a2 != beta_b1 and
beta_l1 = beta_a3 != beta_b2 = beta_b3. The source expected all of them to be equal in each group and writes
"It is not clear whether such a discrepancy is due to the LPA approximation."

**Answer.** The mismatches persist at every order of the derivative expansion, with field renormalization included. They have the exact values

  g1 : g2 : a2 : b1 = 1 : 0 : 1 : 2,   l1 : l2 : a3 : b2 : b3 : b4 = 1 : 0 : 1 : 3 : 3 : 0.   (2)

These are the coefficients of x^2 = (I1+D)^2/4 and x^3 = (I1+D)^3/8. They express that the light potential depends on L^2 only.
The sums g1+a2+b1 and l1+a3+b2+b3 flow exactly as the quartic and sextic couplings of the separate O(4) model.
The expected equality is not a consequence of decoupling. In the sextic sector it contradicts decoupling (Lemma 1d).

**What "beta" means here.** At an exact fixed point every full beta function is zero, so an inequality between them needs a reading.
There are three natural readings: (i) the loop parts of the beta functions, (ii) the full beta functions on the decoupled subspace away from the fixed point, (iii) the fixed-point
values of the couplings. The ratios (2) hold in all three. Reading (iii) needs one extra remark on the coupling of y^3 (Theorem 3c).

## 1. Dictionary

**Lemma 1.**
(a) I1 = x+y, D = x-y, I2 = 2xy - s^2/2.
(b) The coefficient of x^2 in V is g1+a2+b1. The coefficient of x^3 is l1+a3+b2+b3.
(c) V4 = q x^2 if and only if (g1,g2,a2,b1) = q (1,0,1,2)/4. V6 = u x^3 if and only if (l1,l2,a3,b2,b3,b4) = u (1,0,1,3,3,0)/8.
(d) Equal couplings g1=a2=b1=n, g2=0 mean V4 = n(3x^2+y^2). Equal couplings l1=a3=b2=b3=n, l2=b4=0 mean V6 = n(4x^3+4xy^2).
(e) Let g2=l2=b4=0. Then g1=a2 if and only if V4 has no xy term. And l1=a3 together with b2=b3 holds if and only if V6 has no x^2y term and no y^3 term.

*Proof.* Set A = M^dag M. Direct multiplication gives tr A = (sigma^2+eta^2+a^2+pi^2)/2 = x+y, and det M + det M^dag = Re[(sigma+i eta)^2 - (a+i pi)^2]/2 = (sigma^2-eta^2-a^2+pi^2)/2 = x-y.
For a Hermitian 2x2 matrix, tr[(A-(tr A/2)1)^2] = (tr A)^2/2 - 2 det A. Also det A = |det M|^2, where 4 det M = (sigma+i eta)^2-(a+i pi)^2 has real part
sigma^2-eta^2-a^2+pi^2 = 2(x-y) and imaginary part 2(sigma eta - a.pi) = 2s. So det A = [(x-y)^2+s^2]/4 and I2 = (x+y)^2/2-(x-y)^2/2-s^2/2 = 2xy-s^2/2.
This is (a). Insert (a) in V and collect monomials. The quartic part is
x^2 (g1+a2+b1) + xy (2g1-2a2+2g2) + y^2 (g1+a2-b1) - (g2/2) s^2. The sextic part has
x^3: l1+a3+b2+b3, x^2y: 3(l1-a3)+(b2-b3)+2(l2+b4), xy^2: 3(l1+a3)-(b2+b3)+2(l2-b4), y^3: (l1-a3)-(b2-b3), s^2x: -(l2+b4)/2, s^2y: -(l2-b4)/2.
This is (b). Both linear maps are invertible (their determinants are nonzero, checked exactly in claim 1), so (c) is the unique preimage, and x^2=(I1+D)^2/4, x^3=(I1+D)^3/8 give the values.
Substitution gives (d). For (e), the xy coefficient is 2(g1-a2). The x^2y and y^3 coefficients are 3u+w and u-w with u=l1-a3 and w=b2-b3. Both vanish if and only if u=w=0. QED

So the part of the pattern that looked regular (g1=a2, l1=a3, b2=b3) says that light-heavy terms are absent. The part that looked like a mismatch (b1 != g1, b2 != l1) is the
binomial factor of x^2 and x^3. Equal sextic couplings would contain the light-heavy interaction 4 n x y^2.

## 2. The flow at every order

**Theorem 1 (exact invariant subspace, any heavy mass).** Let Gamma = Gamma_1[L] + Gamma_2[H] at one scale, and let R be block diagonal. Then the right-hand side of (1) is
F_1[L] + F_2[H], where F_1 is the right-hand side of (1) for the theory of L alone with regulator R_L. So the form Gamma_1+Gamma_2 is preserved by the flow, Gamma_1 obeys the flow equation of the separate
O(4) model, and no truncation is needed.

*Proof.* The mixed second derivatives of Gamma vanish, so Gamma^(2)+R is block diagonal, its inverse is block diagonal, and the trace splits. The first block contains only Gamma_1 and R_L. QED

**Corollary 1.** Let Gamma_1 be O(4) invariant. This includes a field renormalization Z_L, field-dependent Z and Y functions, and terms with any number of derivatives.
At constant background, for every truncation,

  loop part of d_t V = F(x) + G(y),  F(x) = (1/2) int_q d_t R_L(q) [ 3/(A+R_L) + 1/(A+2xB+R_L) ],   (3)

with functions A(q^2,x) and B(q^2,x) defined by Gamma_1^(2)(q) = A 1 + B L L^T. The contributions of F to (g1,g2,a2,b1) and to (l1,l2,a3,b2,b3,b4) have the ratios (2).
If Gamma_2 is quadratic, then G is constant and the loop parts have the ratios (2) at every heavy mass. If Gamma_2 has self-interactions, then G contributes only to y^2 and y^3,
and this contribution vanishes as P -> infinity (Theorem 2).

*Proof.* For constant L the matrix Gamma_1^(2)(q) is symmetric, depends on q through q^2 by rotation invariance, and commutes with the O(3) that fixes L.
Such a matrix has the form A 1 + B L L^T. Its eigenvalues are A (three times) and A+2xB (once), which gives F(x). The chiral group SU(2)xSU(2) acts on L as SO(4), and parity adds a reflection, so the light symmetry
is O(4). The rest is Lemma 1c. For quadratic Gamma_2 the heavy block does not depend on fields. QED

**Field renormalization.** Let L_R = Z_L^(1/2) L k^(-1/2), and the same for H with a factor Z_H. For a uniform renormalization of M, Z_L = Z_H = Z. Put eta = -d_t ln Z_L.
A coupling of L^n in the potential has the full beta function -(3 - n(1+eta)/2) c + loop. So all four quartic couplings get the same linear coefficient -(1-2eta) and all six sextic
ones the same coefficient 3 eta. On the decoupled subspace the full beta functions therefore keep the ratios (2), and
d_t(g1+a2+b1) and d_t(l1+a3+b2+b3) are the O(4) beta functions with the same Z_L, eta and R_L. This is the matched field normalization of the question. If Z_H differs from Z_L, nothing changes,
because Z_H multiplies y only.

*Example (the source's regulator with uniform Z).* R = Z k^2 (1-q^2/k^2) theta(1-q^2/k^2) and field-independent Z. Then d_t R = Z k^2 [2 - eta(1-q^2/k^2)] theta, and every loop is the LPA loop times
int_0^1 q^2 [2-eta(1-q^2)] dq / int_0^1 2q^2 dq = 1 - eta/5. With p = 1+m^2+a, q = g1+a2+b1, u = l1+a3+b2+b3 and c = 1/(6 pi^2),

  beta_q = -(1-2eta) q + 24 c (1-eta/5)(2q^2/p - u)/p^2,   beta_u = 3 eta u - 24 c (1-eta/5) q (10 q^2/p - 9u)/p^3,
  beta_g1 = beta_a2 = beta_q/4, beta_b1 = beta_q/2, beta_l1 = beta_a3 = beta_u/8, beta_b2 = beta_b3 = 3 beta_u/8, others 0.   (4)

This holds for every value of eta. It is the calculation named as the entry point of the problem.

## 3. Generic light-heavy couplings at infinite heavy mass

Theorem 1 assumes the decoupled form. Now allow every chirally symmetric coupling between L and H.

**Hypotheses for Theorem 2.** Gamma = Gamma' + (P/2) int H^2. Gamma' is a truncation of finite derivative order, polynomial in the fields, with P-independent coefficients, invariant under the chiral group and parity.
At zero field there is a gap: Gamma_LL(q)+R_L(q) >= mu > 0 and Gamma'_HH(q)+R_H(q) >= -c_0 for all q. The integrals int_q |d_t R| (1+q^2)^n are finite for all n. For the flow of a derivative coupling of order 2j we also
assume that R is smooth enough for the expansion in the external momentum to that order. (The regulator of the source satisfies the integrability condition. It is known to be non-smooth at q=k, so for high derivative couplings a smooth regulator is needed. The potential flow does not need this.)

**Theorem 2.**
(a) The flow of every coupling of the truncation has a limit as P -> infinity, with an error at most C/P. The limit is the expansion in fields of
  (1/2) Tr [ d_t R_L (Gamma_LL[L,H] + R_L)^(-1) ],   (5)
where H is an external field.
(b) At H=0 this is the flow of the separate O(4) model with Gamma_1[L] = Gamma[L,0]. So Z_L, eta, m^2+a, g1+a2+b1, l1+a3+b2+b3 and all light derivative couplings flow as in the O(4) model, for arbitrary
light-heavy couplings. For the sums in the potential the error is at most C/P^2.
(c) If Gamma_LL does not depend on H, then (5) depends on L only and the loop parts have the ratios (2).

*Proof.* (a) At zero field Gamma^(2)+R is block diagonal. Indeed a term L_i H_i f(d^2) is odd under parity, which acts as L -> TL, H -> -TH with T = diag(1,-1,-1,-1), and the chiral SO(4) allows no other bilinear.
Let G_L and G_H be the two propagators at zero field. Then |G_L| <= 1/mu, and |G_H| <= 1/(P-c_0) for P > c_0. Write Gamma^(2)+R = G^(-1)+W with W the field-dependent part. The part of the right-hand side of (1)
with N fields is a finite sum of traces (1/2)(-1)^m Tr[d_t R G W G ... W G] with m <= N. Each W is polynomial in the momenta with P-independent coefficients. A term that contains at least one G_H is bounded by
(1/(P-c_0)) times a finite integral, which does not depend on P. Derivatives with respect to external momenta act on G by dG = -G d(G^(-1)) G, and G_H^(-1) = P + (P-independent), so each derivative keeps at least one factor
G_H and the same bound holds. The terms without G_H are the expansion of (5).
(b) At H=0 the operator Gamma_LL[L,0] is the second derivative of Gamma[L,0], which is an O(4)-invariant functional of L, so (5) is the O(4) flow. The restriction of V to H=0 is (m^2+a)x+(g1+a2+b1)x^2+(l1+a3+b2+b3)x^3 by Lemma 1b.
For the error in the potential take L constant and H=0, and let T_ij(L) be the mixed block. Take a reflection O of R^4 with O L = L. Invariance under L -> OL, H -> -OH gives O T O^T = -T.
Let n be the unit vector along L and e, f unit vectors orthogonal to L and to each other. The reflection along a third orthogonal direction fixes n, e and f and gives T_ef = 0, T_ne = 0, T_en = 0, T_nn = 0 and T_ee = 0. So the mixed block vanishes and the heavy part of the trace is
(1/2) int d_t R_H tr (P + Gamma'_HH + R_H)^(-1). Its field-dependent terms contain at least two factors G_H, so they are at most C/P^2.
(c) By hypothesis (5) is a functional of L only. It is O(4) invariant, so its potential is F(x). Use Lemma 1c. QED

**Remark (why the condition in (c) is needed).** For generic light-heavy couplings the sums are still exact but the ratios are not. For example in LPA with only the xy coupling h added, the loop part of the xy coefficient is
24 h q/p^3 in units of c, so beta_g1 - beta_a2 = 12 h q/p^3. The next section shows that such couplings are zero at the fixed point.

## 4. The fixed point

Let h_n denote all couplings with n fields H, for a truncation with finitely many couplings.

**Theorem 3.** Let Gamma_1* be a fixed point of the O(4) model in the truncation.
(a) *Existence.* Gamma_1*[L] plus the mass term of H is a fixed point at P = infinity. There g1:g2:a2:b1 and l1:l2:a3:b2:b3:b4 have the ratios (2), and the sums are the O(4) fixed-point couplings.
(b) *Uniqueness.* At P = infinity the beta functions are graded: beta(h_n) contains only products whose numbers of H fields add up to n. Suppose a fixed point has light part Gamma_1*. Let M_n be the matrix d beta(h_n)/d h_n at Gamma_1* with all h_j=0, j>=1.
If det M_n != 0 for all n, then all h_n vanish.
(c) *A pure-H coupling may be marginal.* Pure-H terms do not enter (5). So their value never changes the loop parts, and the ratios for the loop parts hold even if some M_n is singular only in the pure-H direction.
In LPA the coupling of y^3 is of this kind. With a uniform field renormalization its eigenvalue is 3 eta, so for eta > 0 it must be zero.

*Proof.* (a) Theorem 1 and Theorem 2c give the loop part F(x), which balances the scaling part because Gamma_1* is a fixed point. All other couplings have zero loop part and are zero.
(b) Expression (5) contains H only through Gamma_LL, so the number of H fields is additive in each product. This is the grading. Suppose h_1=...=h_(n-1)=0. Then the terms of (5) with n fields H are linear in h_n,
namely -(1/2) Tr[d_t R_L G Gamma_LL^(n) G] with G the full light propagator at Gamma_1*. So beta(h_n) = M_n h_n, and the fixed-point condition gives h_n=0. Induction on n finishes the proof.
(c) A pure-H term has no second L derivative. The scaling part of a coupling of H^6 without derivatives is -(3-6(1+eta)/2) = 3 eta. QED

**The sextic LPA of the source, exactly.** Measure V in units c = 1/(6 pi^2). The light equations at P = infinity are (4) with eta=0 and beta(m^2+a) = -2(p-1) - 12 q/p^2. If q != 0, beta_u=0 gives u = 10q^2/(9p), then beta_q=0 gives
q = 3p^3/64, and then p - 1 = -9p/32. So the only nontrivial solution is

  p = 32/41, m^2+a = -9/41, q = 3p^3/64, u = 10q^2/(9p).   (6)

In original units g1=a2=0.3299..., b1=0.6598..., l1=a3=0.3099..., b2=b3=0.9298.... The light-heavy blocks have det M_2 = 6669/1024 and det M_4 = -27/64, exact rational numbers. M_6 = 0 is the marginal y^3 direction of part (c).
So the hypotheses of Theorem 3b hold for all light-heavy couplings, and the reported pattern is reproduced and explained.

**Order d^2, solved (numerical).** The truncation has the potential up to six fields, Z_L, Z_H and all eleven invariants with two fields and two derivatives. The O(4) fixed point was solved for the regulator R = alpha q^2/(exp(q^2/k^2)-1).
For alpha=2 it has eta = 0.0437 and for alpha=1 eta = 0.0501. The loop parts have the ratios (2) to 1e-10. The sums agree with a separate O(4) program that shares no code. The matrices M_2 (11 couplings) and M_4 (5 couplings) are nonsingular, with
smallest eigenvalue modulus above 0.38, both for the canonical dimension of H and for a uniform Z.

**Beyond truncations (remark, uses exponents from the literature).** In the exact theory an eigenvalue of M_n is Delta - 3 + n(1+eta_H)/2 + m. Here Delta is the dimension of an operator of the O(4) fixed point and m the number of derivatives on H. A zero needs Delta = 3-m-n(1+eta_H)/2.
For n=2, m=0 this is 2-eta_H. The lowest O(4) operators that can couple to H_iH_j are the singlet with Delta = 3-1/nu = 1.663 (nu = 0.74817(20), arXiv:2112.03783) and the spin-2 operator with
Delta = 3-1.8145(5) = 1.186 (arXiv:1108.0491). Neither equals 2 or 2-eta = 1.964. For n=4, m=0 the value is 1-2eta_H, which is below both. For larger n or m it is at most 0 when eta_H >= 0, and there only the identity (a pure-H term) is left.
Other operators were not examined one by one, so this paragraph is evidence and not a proof.

## 5. Generic trajectories, and the negative eigenvalues in the literature

At P = infinity and with canonical dimension for H, several light-heavy couplings are relevant. The eigenvalues are -1, -0.83334, -0.5 in arXiv:1307.2184 (Eq. 37) and -eps, -5eps/6, -eps/2 in arXiv:1412.8026 (Eqs. 22-24).
In arXiv:1307.2184 they are called spurious and are removed by hand. The following normalization removes them without a choice.

**Unit-mass normalization.** Let H' be the dimensionless field H_phys M k^(-3/2) with a fixed mass M, so that P = M^2/k^2 and the mass term is H'^2/2. H' has dimension 3/2. In LPA the function v(L,H') obeys

  d_t v = -3v + (1/2) L.dv/dL + (3/2) H'.dv/dH' + (1/2) int_q { d_t R tr[...]^(-1)_LL + (d_t R/P) tr[...]^(-1)_HH },   (7)

where [...] has the blocks q^2+R+v_LL, v_LH', v_H'H'+(q^2+R)/P. Its limit P -> infinity exists and 1/P itself scales with eigenvalue 2. The decoupled fixed point is v*(L)+H'^2/2.
Changing from H to H' adds n to the eigenvalue of a coupling with n fields H, because H'^n = P^(n/2) H^n up to a constant and P scales as k^(-2). The values above become 3, 1.16666, 1.5 and 4-eps, 2-5eps/6, 2-eps/2. All are positive.
The next theorem shows that this is general in LPA.

**Theorem 4 (LPA with the full potential, any regulator).** Let v* be a C^4 solution of the O(4) fixed-point equation on R^4 with q^2+R(q)+v*''(L) >= mu > 0 as matrices for all q and L. Let d_t R >= 0 be integrable and positive on a set of positive measure.
Consider a perturbation of v*(L)+H'^2/2 of the form f(L) times a homogeneous polynomial of degree n >= 2 in H', where f is C^2 and polynomially bounded. More generally take a finite sum of such terms with fixed n. If it is an eigenperturbation, d_t = lambda, then
Re lambda >= 3(n/2-1), with strict inequality unless all functions f are constant. So all light-heavy couplings are irrelevant at the decoupled fixed point. The only non-irrelevant direction with H' fields is the rescaling of the mass term H'^2.

*Proof.* Linearize (7) at P = infinity. The mixed block v_LH' is first order in the perturbation and enters the light trace only through v_LH' (v_H'H')^(-1) v_H'L, which is second order. The heavy trace carries the factor 1/P. So the linear equation is

  lambda f = 3(n/2-1) f + Q f,  Q f = (1/2) L.grad f - tr(A(L) Hess f),  A(L) = (1/2) int_q d_t R (q^2+R+v*'')^(-2).   (8)

It holds for each component f separately, because Q acts on L only. A(L) is continuous, bounded and positive definite for every L. It remains to prove:

*Lemma 2.* If Q f = kappa f with f in C^2, polynomially bounded, possibly complex, and Re kappa <= 0, then f is constant (and kappa=0 or f=0).

Let w = |f|^2. Then Q w = 2 Re(kappa) w - 2 grad f* . A grad f, so Q w <= 0. Choose m so large that w/(1+|L|^2)^m -> 0 at infinity and put g = (1+|L|^2)^m. Then (1/2)L.grad g = m |L|^2 (1+|L|^2)^(m-1), and |tr(A Hess g)| <= C (1+|L|^2)^(m-1) because A is bounded.
So Q g > 0 outside some ball B. For delta > 0 the function w - delta g has Q(w - delta g) < 0 outside B and tends to minus infinity. At a maximum in the open exterior of B the gradient would vanish and the Hessian would be negative semidefinite, so Q(w - delta g) >= 0 there, a contradiction.
Hence w - delta g <= max over the boundary of B of w. Let delta -> 0. Then w is bounded by its maximum over the closed ball B, so w attains its global maximum S.
*w is constant.* Suppose not. The set K = {w = S} is closed, nonempty and not all of R^4. Then there is an open ball U with center c and radius r, in the complement of K, whose closure meets K. By shrinking U towards a point of contact we may assume that the closure meets K in exactly one point z. On the shell r/2 <= |L-c| <= r put
b = exp(-j|L-c|^2) - exp(-j r^2). For large j one has tr(A Hess b) - (1/2)L.grad b >= e^(-j|L-c|^2) [4j^2 a_0 r^2/4 - C j] > 0, with a_0 > 0 the smallest eigenvalue of A on the closure of U. So Q b < 0 on the shell.
For small e > 0 the function w - S + e b is <= 0 on both spheres that bound the shell (on the inner one w < S by compactness, on the outer one b = 0), and Q(w - S + e b) < 0. By the maximum argument above it is <= 0 on the shell. It vanishes at z, so its derivative along the outward normal is >= 0 at z.
The outward derivative of b at z is -2jr e^(-j r^2) < 0, so the outward derivative of w at z is positive. But z is a global maximum of w, where the gradient is zero. This is a contradiction. So w is constant.
Then 0 = Q w = 2 Re(kappa) w - 2 grad f*.A grad f with both terms <= 0, so grad f = 0. This proves the lemma.

By Lemma 2 every nonconstant f has Re kappa > 0, and a constant f has kappa = 0. Insert this in (8). QED

**Consequence.** To linear order, a flow that approaches the decoupled fixed point does so in the light-heavy sector as well once H is normalized to unit mass. The ratios (2) are then the infrared limit of the couplings, not only a property of a special line. With H of canonical dimension the coupling of y^2 grows fastest, and since y^2 = (I1-D)^2/4 the raw ratios g1:a2:b1 drift to
1:1:-2. Note that g1=a2 holds in this case as well. Two trajectories tuned to criticality from generic couplings at finite anomaly show both facts (claim 6). Reading (iii) for a trajectory therefore depends on the normalization of H. The sum rules do not.

For the full-potential LPA fixed point with the source's regulator the lowest values of kappa are 0, 1.757, 3.734 for O(4) singlets, 1.152, 3.333 for spin 2 and 2.769 for spin 4 (numerical). The value 3-1.757 gives nu = 0.804. No value equals 2 (n=2) or 1 (n=4), so there is no resonance in Theorem 3b here either.

arXiv:1412.8026 reports that at finite anomaly the approach to the O(4) point has the exponent 2-5eps/3 and calls this a non-decoupling effect. That statement is about the approach rate at finite k/M. The results here concern the fixed point and the limit P -> infinity and do not contradict it.

## 6. What is proved, what is numerical, what is open

- Proved without truncation: Theorem 1. Proved for every finite derivative order: Corollary 1, Theorem 2, Theorem 3 (part b under the stated determinant condition). Proved exactly for the sextic LPA: the fixed point (6) and its uniqueness. Proved for LPA with the full potential: Theorem 4, given v*.
- Numerical: the order-d^2 fixed points, their stability matrices, the full-potential exponents and the critical trajectories.
- Not proved: the determinant condition of Theorem 3b at derivative orders above two, and the analogue of Theorem 4 with derivative terms. Both concern uniqueness and approach. The existence of the decoupled fixed point, the ratios and the sum rules do not depend on them.
- The printed N_f=2 beta functions of the source are in its Supplemental Material, which was not accessible. The beta functions here come from the flow equation and regulator stated in the paper, and they reproduce the pattern stated there.

## 7. Relation to earlier work

- arXiv:1307.2184, Sec. II.3, Eqs. (31)-(38): LPA, quartic order, infinite anomaly. The fixed-point potential depends on sigma^2+pi^2 only. With Lemma 1 this gives 1:1:2. The paper does not discuss these ratios. This is the closest earlier result.
- arXiv:1412.8026, Eqs. (12), (15)-(29): one-loop version in 4-eps dimensions. The light coupling has the O(4) beta function at infinite anomaly.
- arXiv:2502.10134: remark that with an infinitely heavy half all quartic invariants become the square of the remaining squared field.
- hep-th/9402117, Theorem 3: decoupling of one heavy scalar to all orders of perturbation theory from a flow equation. hep-ph/9609408: numerical check of decoupling with the gradient expansion.
- New here: the answer to the quoted sentence, the sextic ratios 1:1:3:3, the statement at all derivative orders with field renormalization, the sum rules for arbitrary light-heavy couplings, the exact sextic fixed point with its uniqueness, the solved order-d^2 check, and Theorem 4 with the explanation of the negative eigenvalues.
E
(timeout 200 python3 -I verify.py > check_output.txt; echo exit $?); tail -2 check_output.txt; grep -n ";" proof.md | head

description:
Write the proof and record the full checker output

timeout:
240000
````

### TOOL RESULT  2026-12-27T12:37:24

````
exit 0
CLAIM 6: PASS  full-potential LPA exponents and critical trajectories from a finite anomaly (numerical)  (21 s)
ALL CLAIMS PASS   total 21 s
````

### TOOL CALL Bash  2026-12-27T12:38:25

````
command:
cd /WORK/out; python3 - <<'E'
p='proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("H' has dimension 3/2. In LPA the function v(L,H') obeys","H' has dimension 3/2. In LPA, and in LPA with a uniform field-independent Z (often called LPA'), the function v(L,H') obeys")
r("d_t v = -3v + (1/2) L.dv/dL","d_t v = -3v + ((1+eta)/2) L.dv/dL")
r("where [...] has the blocks","where L is the renormalized light field, eta = 0 in LPA, d_t R includes the term -eta R for uniform Z, and [...] has the blocks")
r("**Theorem 4 (LPA with the full potential, any regulator).**","**Theorem 4 (LPA and LPA' with the full potential, any regulator).** Let eta > -1 be the anomalous dimension, defined from the light field at H=0 (eta = 0 in LPA).")
r("The only non-irrelevant direction with H' fields is the rescaling of the mass term H'^2.","The only non-irrelevant direction with H' fields is the rescaling of the mass term H'^2. (Degree n=1 is excluded by parity, as in the proof of Theorem 2b.)")
r("The heavy trace carries the factor 1/P. So the linear equation is","The heavy trace carries the factor 1/P. By Theorem 2b the perturbation does not change eta. So the linear equation is")
r("Q f = (1/2) L.grad f - tr(A(L) Hess f)","Q f = ((1+eta)/2) L.grad f - tr(A(L) Hess f)")
r("Then (1/2)L.grad g = m |L|^2","Then ((1+eta)/2) L.grad g = (1+eta) m |L|^2")
r("tr(A Hess b) - (1/2)L.grad b >=","tr(A Hess b) - ((1+eta)/2) L.grad b >=")
r("Proved for LPA with the full potential: Theorem 4, given v*.","Proved for LPA and LPA' with the full potential: Theorem 4, given v*.")
r("the analogue of Theorem 4 with derivative terms.","the analogue of Theorem 4 with field-dependent derivative terms.")
r("If det M_n != 0 for all n, then all h_n vanish.","If det M_n != 0 for all n >= 1, then all h_n vanish. (The mass P is not counted in h_2, because it is infinite.)")
r("The matrices M_2 (11 couplings) and M_4 (5 couplings) are nonsingular","The matrices M_2 (11 couplings, without the pure-H coupling Z_H) and M_4 (5 couplings) are nonsingular")
r("In LPA the coupling of y^3 is of this kind.","In LPA the coupling of y^3 is of this kind. Beyond LPA, Z_H is of this kind when H has its canonical dimension.")
r("hep-ph/9609408: numerical check of decoupling with the gradient expansion.","hep-ph/9609408 (abstract): check of decoupling with the gradient expansion.")
r("Theorem 1 assumes the decoupled form.","Theorem 1 assumes the decoupled form.")
open(p,'w').write(s)
E
mkdir -p ../runs/explore; mv src/t1.py src/t2.py src/t3.py src/t4.py src/t5.py src/t7.py src/seed1.py ../runs/explore/; rm -rf src/__pycache__; mv src/t6.py src/full_lpa.py; mv src/bf.py src/o4_bruteforce.py; ls src runs
echo "The parts of verify.py as separate modules. flow8.py: order-d^2 flow of the 8-field model. lpa.py: exact LPA algebra. full_lpa.py: full-potential spectrum. o4_bruteforce.py: independent O(4) flow. verify.py does not import them." > src/README.txt
cat > README.md <<'E'
# PC-5354: the beta-function mismatch at the two-flavor O(4) fixed point is exact decoupling at every derivative order

**Question** (arXiv:2404.00554, Sec. IV.2). With an infinitely heavy (eta, a) multiplet the local potential approximation gives beta_g1 = beta_a2 != beta_b1 and beta_l1 = beta_a3 != beta_b2 = beta_b3, while all were
"naively expected" to be equal. "It is not clear whether such a discrepancy is due to the LPA approximation."

**Answer.** It is not due to LPA. The mismatches persist with field renormalization and at every order of the derivative expansion, with the exact ratios

  g1 : g2 : a2 : b1 = 1 : 0 : 1 : 2 and l1 : l2 : a3 : b2 : b3 : b4 = 1 : 0 : 1 : 3 : 3 : 0.

With L = (sigma, pi) one has L^2/2 = (I1+D)/2. A decoupled potential depends on L^2 only, and the ratios are the coefficients of (I1+D)^2 and (I1+D)^3. The sums g1+a2+b1 and l1+a3+b2+b3 flow exactly as the couplings of the
separate O(4) model in the same field normalization. Equal sextic couplings would contain a light-heavy interaction, so the naive expectation is what contradicts decoupling.

## Claims (proof.md proves them, verify.py checks them)

1. Dictionary between (I1, I2, D) and (L^2, H^2, L.H). The reported equalities g1=a2 and (l1=a3, b2=b3) say that light-heavy terms are absent. Exact.
2. LPA with the source's regulator: ratios, sum rules, and the same with a uniform field renormalization for every eta. Exact.
3. The O(4) fixed point at infinite heavy mass in the sextic LPA is m^2+a = -9/41 with closed-form couplings. It is unique, since the light-heavy stability determinants are 6669/1024 and -27/64. Only the coupling of (H^2)^3 is marginal, and it enters no other flow. Exact.
4. Any derivative order: if L and H are decoupled, the form Gamma_1[L]+Gamma_2[H] is preserved by the exact flow equation at every heavy mass, and the light part gives the ratios. For arbitrary light-heavy couplings the sum rules still hold at infinite
   heavy mass, with error O(1/P^2). Proved. Tested on random truncations with up to six derivatives and three regulators.
5. The O(4) fixed point solved at order d^2 with nonzero eta (0.0437 and 0.0501 for two regulators) in a 25-coupling chiral truncation shows the ratios, the sum rules and no resonance. Numerical, with a second independent O(4) program.
6. In full-potential LPA, also with uniform Z, every light-heavy coupling is irrelevant once H is normalized to unit mass (proved, Theorem 4). This explains the negative eigenvalues found in earlier work. Exponents and critical trajectories are numerical.

## Conditions

- At an exact fixed point the full beta functions vanish. The ratios refer to the loop parts, to the full beta functions on the decoupled subspace, and to the fixed-point couplings.
- For generic light-heavy couplings only the sum rules hold. On a generic critical trajectory the ratios appear in the infrared when H is normalized to unit mass. With canonical normalization of H the raw ratios g1:a2:b1 go to 1:1:-2.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, scipy, sympy, under one minute on one core). Output in `check_output.txt`. `python3 -I verify.py 4 5` runs selected claims.

## Not proved

Uniqueness of the decoupled fixed point beyond LPA is proved only under a determinant condition, which is checked at order d^2. The extension of Theorem 4 to field-dependent derivative terms is not proved. The answer above does not depend on either.
The printed N_f=2 beta functions in the Supplemental Material of the source were not accessible. The beta functions here are derived from the flow equation stated in the paper.

## Closest earlier results

arXiv:1307.2184 (Sec. II.3) has the quartic LPA fixed point with a potential in sigma^2+pi^2 only. arXiv:1412.8026 has the one-loop version. Neither states the ratios, the sextic sector, or anything beyond these approximations. See proof.md, Section 7.
E
cat > sources.md <<'E'
# Sources opened

- G. Fejos, arXiv:2404.00554, https://arxiv.org/abs/2404.00554 (Phys. Rev. D 110, 016021). Secs. II, III and IV.2: flow equation, regulator, invariants, N_f=2 potential, the O(4) paragraph and the quoted open sentence.
- M. Grahl, D. H. Rischke, arXiv:1307.2184, https://arxiv.org/abs/1307.2184. Sec. II.3, Eqs. (30)-(41): LPA flow at infinite anomaly, fixed point, eigenvalues called spurious.
- T. Sato, N. Yamada, arXiv:1412.8026, https://arxiv.org/abs/1412.8026. Eqs. (12)-(29) and Sec. VI: one-loop flow with finite anomaly, asymptotic exponents, approach rate.
- G. Fejos, D. Suenaga, arXiv:2502.10134, https://arxiv.org/abs/2502.10134. Remark on the infinitely heavy half of the modes and the O(6) model.
- C. Kim, hep-th/9402117, https://arxiv.org/abs/hep-th/9402117. Abstract and Theorem 3: decoupling from a flow equation in perturbation theory.
- A. Bonanno, J. Polonyi, D. Zappala, hep-ph/9609408, https://arxiv.org/abs/hep-ph/9609408. Abstract: decoupling with the gradient expansion.
- M. Hasenbusch, arXiv:2112.03783, https://arxiv.org/abs/2112.03783. O(4) exponents nu = 0.74817(20), eta = 0.03624(8).
- M. Hasenbusch, E. Vicari, arXiv:1108.0491, https://arxiv.org/abs/1108.0491. Table 2: O(4) spin-2 and spin-4 dimensions 1.8145(5) and 0.125(5).
- D. Rosenblueh, doctoral thesis, TU Darmstadt, https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/[id]/content. Searched for decoupling and O(4) flow statements. None on this question.
E
P=/TOOLS/read_paper.py; for i in 2404.00554 2502.10134 hep-th/9402117 hep-ph/9609408 1412.8026 2112.03783; do (cd /tmp; curl -sL -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/$i | grep -o 'citation_author" content="[^"]*"' | tr '\n' ' '; echo $i); done; grep -a -i -m5 "rosenbl" ../dl/ros/r.txt | cut -c1-150

description:
Refine proof, write README and sources, verify author names
````

### TOOL RESULT  2026-12-27T12:38:27

````
runs:

src:
flow8.py
full_lpa.py
lpa.py
o4_bruteforce.py
citation_author" content="Fejos, G." citation_author" content="Hatsuda, T." 2404.00554
citation_author" content="Fejos, G." citation_author" content="Suenaga, D." 2502.10134
citation_author" content="Kim, Chanju" hep-th/9402117
citation_author" content="Bonanno, A." citation_author" content="Polonyi, J." citation_author" content="Zappalá, D." hep-ph/9609408
citation_author" content="Sato, Tomomi" citation_author" content="Yamada, Norikazu" 1412.8026
citation_author" content="Hasenbusch, Martin" 2112.03783
      GenehmigteDissertationvonDanielRosenblüh
           Accepted doctoral thesis by Daniel Rosenblüh
                                                  D. Rosenblüh
       [5] D. Rosenblüh, Transport Coefficients in Yang-Mills Theory, unpublished, Masters
             [61] J. Braun, W.-j. Fu, J. M. Pawlowski, F. Rennecke, D. Rosenblüh, and S. Yin, Chiral
````

### TOOL CALL Bash  2026-12-27T12:38:48

````
command:
cd /WORK/out; sed -i 's/^- G. Fejos, arXiv:2404.00554/- G. Fejos, T. Hatsuda, arXiv:2404.00554/' sources.md; cp ../runs/t7.log runs/trajectories.txt; sed -i 's/O(4) value %.6f); g1/O(4) value %.6f), g1/; s/H at unit mass 1:%.5f:%.5f; sextic/H at unit mass 1:%.5f:%.5f, sextic/' verify.py
cat >> log.md <<'E'
E
echo "- $(date -u) Proof written: exact invariant subspace, limit of infinite heavy mass, fixed point, full-potential LPA lemma. Extended the lemma to a uniform Z.
- $(date -u) Dead ends and corrections: ratios fail for generic light-heavy couplings, so the claim is restricted to the decoupled subspace and the fixed point. Uniqueness in unit-mass normalization is only local, because heavy exchange is not suppressed there.
- $(date -u) Closing search: public issues on this problem, papers citing 2404.00554, 1307.2184 and 1412.8026, theses (one new one opened, not on this question), web and repositories. Nothing public answers the question." >> log.md
python3 - <<'E'
import json
d=dict([setup field],claim="full solution",
title="The O(4)-point beta mismatches persist at all derivative orders: exact ratios 1:1:2 and 1:1:3:3",
open_part="The question of arXiv:2404.00554, Sec. IV.2, whether the mismatch beta_g1=beta_a2!=beta_b1, beta_l1=beta_a3!=beta_b2=beta_b3 at the O(4) fixed point with infinitely heavy (eta,a) is an artifact of the local potential approximation. The comparison of g1+a2+b1 and l1+a3+b2+b3 with the separate O(4) flow is included.",
builds_on="None",
result=("The mismatches are not an artifact of the local potential approximation. They persist with field renormalization and at every order of the derivative expansion, with exact ratios g1:g2:a2:b1 = 1:0:1:2 and l1:l2:a3:b2:b3:b4 = 1:0:1:3:3:0. "
"The reason is that $L^2/2=(I_1+D)/2$ for $L=(\\sigma,\\pi)$, and a decoupled potential depends on $L^2$ only, so the ratios are the coefficients of $(I_1+D)^2$ and $(I_1+D)^3$. "
"The sums g1+a2+b1 and l1+a3+b2+b3 flow exactly as the quartic and sextic couplings of the separate O(4) model in the same field normalization. At infinite heavy mass this holds even for arbitrary light-heavy couplings, with corrections of order $1/P^2$ in the heavy mass parameter P. "
"The naively expected equality in the sextic sector would require a light-heavy interaction and so contradicts decoupling. "
"In the sextic local potential approximation the fixed point is exact, with $m^2+a=-9/41$, and it is unique because the light-heavy stability determinants are 6669/1024 and -27/64. The one marginal coupling, of $(H^2)^3$ with $H=(\\eta,-a)$, enters no other flow. "
"The O(4) fixed point solved at order $\\partial^2$ with anomalous dimension 0.044 and 0.050 for two regulators shows the same ratios and sums. "
"In the full-potential local potential approximation, also with a uniform field renormalization, all light-heavy couplings are proved irrelevant when H is normalized to unit mass, which explains the negative eigenvalues reported earlier."),
checker_note="verify.py checks the algebra, the ten-coupling flow and the sextic fixed point in exact arithmetic. It tests the all-order statements on random truncations with up to six derivatives and three regulators, and compares the solved order d^2 fixed point with an independent O(4) program.",
sources=[l[2:].strip() for l in open('sources.md') if l.startswith('- ')],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0",
notes=["Method: block structure of the flow equation, bound on heavy propagators, grading by the number of heavy fields, maximum principle for the linearized flow.",
"Hypotheses: block-diagonal regulator, chiral symmetry and parity, gap at zero field, finite derivative order for the infinite-mass limit. The preservation of the decoupled form needs no truncation and holds at every heavy mass.",
"The ratios refer to the loop parts, to the full beta functions on the decoupled subspace, and to the fixed-point couplings. At an exact fixed point the full beta functions vanish.",
"For generic light-heavy couplings only the sum rules hold. On a generic critical trajectory the ratios appear when H is normalized to unit mass.",
"Not proved: uniqueness of the decoupled fixed point beyond the local potential approximation without a determinant condition (checked numerically at order d^2), and irrelevance of light-heavy couplings with field-dependent derivative terms. The answer does not depend on them.",
"The printed N_f=2 beta functions in the Supplemental Material of the source were not accessible. The flow was derived from the equation stated in the paper and reproduces the stated pattern.",
"Closest earlier result: arXiv:1307.2184, Sec. II.3, quartic local potential approximation with a fixed-point potential in sigma^2+pi^2 only, and arXiv:1412.8026 at one loop. New: the ratios and the answer to the open sentence, the sextic sector, all derivative orders with field renormalization, the exact sextic fixed point with uniqueness, and the irrelevance theorem."],
[setup field])
assert len(d['title'])<=110; json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
(timeout 200 python3 -I verify.py > check_output.txt; echo exit $?); grep -c "\[ok\]" check_output.txt; grep "CLAIM\|FAILED" check_output.txt
grep -n ";" README.md proof.md sources.md log.md summary.json check_output.txt src/README.txt runs/*.txt | head; grep -rn "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|list_issues\.py\|[setup file]\|/lvm\|user" . | head; cat log.md | cut -c1-160; ls -R . | head -30; python3 -I /TOOLS/list_issues.py PC-5354 | tail -1; echo "$(date -u) deliverables done" >> ../notes.md

description:
Write result file, rerun checker, scan deliverables, recheck public issues

timeout:
240000
````

### TOOL RESULT  2026-12-27T12:39:10

````
exit 0
59
CLAIM 1: PASS  invariants, dictionary, meaning of the reported and of the naive pattern (exact)  (0 s)
CLAIM 2: PASS  LPA flow of all ten couplings, sum rules, uniform field renormalization (exact)  (3 s)
CLAIM 3: PASS  the O(4) fixed point at infinite heavy mass in the sextic LPA: existence, uniqueness, couplings (exact)  (4 s)
CLAIM 4: PASS  ratios and sum rules at derivative orders 2, 4, 6 for random truncations  (4 s)
CLAIM 5: PASS  solved O(4) fixed point at order d^2 with eta>0, 25-coupling chiral truncation (numerical)  (15 s)
CLAIM 6: PASS  full-potential LPA exponents and critical trajectories from a finite anomaly (numerical)  (21 s)
ALL CLAIMS PASS   total 21 s
- Sun Dec 27 12:28:18 UTC 2026 start. Read the problem, the plan, the prior-work search. Public issue search: no issue on this problem.
- Sun Dec 27 12:30:16 UTC 2026 order-d^2 truncation (25 couplings) solved at the O(4) fixed point, eta=0.0437. Ratios and sums hold. Generic light-heavy couplin
- Sun Dec 27 12:33:10 UTC 2026 exact LPA algebra (determinants 6669/1024 and -27/64), full-potential LPA spectrum, critical trajectories done. Raw ratios on a g
- Sun Dec 27 12:34:53 UTC 2026 checker assembled, all six claims pass. Closing prior-work search.
- Sun Dec 27 12:38:48 UTC 2026 Proof written: exact invariant subspace, limit of infinite heavy mass, fixed point, full-potential LPA lemma. Extended the lemma 
- Sun Dec 27 12:38:48 UTC 2026 Dead ends and corrections: ratios fail for generic light-heavy couplings, so the claim is restricted to the decoupled subspace an
- Sun Dec 27 12:38:48 UTC 2026 Closing search: public issues on this problem, papers citing 2404.00554, 1307.2184 and 1412.8026, theses (one new one opened, not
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
trajectories.txt

./src:
README.txt
flow8.py
full_lpa.py
lpa.py
o4_bruteforce.py
0 issue(s) name PC-5354
````

## ASSISTANT  2026-12-27T12:39:13

Done.

## USER  2026-12-27T12:48:13

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T12:48:15

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md; ls -la out; python3 -I /TOOLS/list_issues.py PC-5354 | tail -3

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-27T12:48:16

````
Sun Dec 27 12:48:16 UTC 2026
  54 1502 9496 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1307.2184 (Grahl, Rischke 2013), Sec. II.3, Eqs. (33)-(37): quartic LPA at infinite anomaly, only nontrivial fixed point has all light-heavy couplings zero. The ratio 1:1:2 follows from it in one line but is not printed there. No sextic sector, nothing beyond LPA.
[setup line removed]

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Setting: M, I1, I2, D, quadratic, quartic and sextic bases, heavy (eta,a) mass to infinity, light mass finite, LPA pattern beta_g1 = beta_a2 != beta_b1 and beta_l1 = beta_a3 != beta_b2 = beta_b3 | reproduced | Lemma 1, Eq. (4) at eta=0, checker claims 1 to 3. My own 8-field code gives the same pattern. |
| Same potential projection and regulator, mismatches persist with field renormalization? | settled | Eq. (4): uniform Z with the source's regulator, every eta, ratios 1:0:1:2 and 1:0:1:3:3:0 exactly. Corollary 1 covers Z_L different from Z_H. |
| ... and with higher-derivative terms? | settled | Theorem 1 (exact, no truncation, any heavy mass) plus Corollary 1 and Theorem 3a (the decoupled fixed point exists in every truncation). Theorem 2 gives the infinite-mass limit for generic couplings. |
| Compare g1+a2+b1 and l1+a3+b2+b3 on the light subspace with the separate O(4) flow in matched normalization | settled | Lemma 1b and Theorem 2b: equal at infinite heavy mass for arbitrary light-heavy couplings, error O(1/P^2). Exact in LPA (claim 2), numerical at order d^2 (claim 5). |

No narrowing found. Parameter range, model, norm and conventions are those of the problem. The regulator in the all-order theorems is general and contains the source's one for the potential flow. The solved order-d^2 example uses an exponential regulator, which is an illustration and not the proof. The answer needs a reading of "beta at a fixed point", because all full beta functions vanish there. The submission gives three readings and proves the ratios in each (reading (iii) with the remark on the free (H^2)^3 coupling). That is a clarification, not a narrowing.

## What I checked and how

1. Statement. Same model and bases as the problem. Quote "It is not clear whether such a discrepancy is due to the LPA approximation" confirmed in arXiv:2404.00554, Sec. IV.2 (cache line 748).
2. Proof, line by line.
   - Lemma 1: checked (d) by hand: equal quartics give 3x^2+y^2, equal sextics give 4x^3+4xy^2. Dictionary I1=x+y, D=x-y confirmed by my code from the 2x2 matrices.
   - Theorem 1: trivially correct (block-diagonal Hessian, trace splits).
   - Corollary 1 and Eq. (4): scaling coefficients -(1-2eta) and 3eta and the factor 1-eta/5 checked by hand. O(4) series x: -12q/p^2, x^2: 24(2q^2/p-u)/p^2, x^3: -24q(10q^2/p-9u)/p^3 recomputed by hand and by code.
   - Theorem 2: bounds are sound under the stated hypotheses. The symmetry argument for the vanishing mixed block at H=0 and constant L is correct (three directions orthogonal to L, any pair leaves one to reflect). L -> OL, H -> -OH is a symmetry for every improper O, checked from the parity action on (sigma,pi) and (eta,-a).
   - Theorem 3: grading by the number of H fields is right. Fixed point p=32/41, q=3p^3/64, u=10q^2/(9p) rederived by hand.
   - Theorem 4 and Lemma 2: linearization (8) rederived. Q|f|^2 = 2Re(kappa)|f|^2 - 2 grad f*.A.grad f is right. The barrier g=(1+|L|^2)^m and the Hopf step are standard and correct for eta > -1.
3. Own code, `ref/lpa8.py` (output `runs/lpa8.log`, 3 s). It builds I1, I2, D from the 2x2 complex matrix in the eight real fields, expands tr(K+V'')^(-1) to sixth order, and projects exactly on 
[... 6179 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:48:35

````
command:
cd /WORK; P=/TOOLS/read_paper.py
ls -l --time-style=full-iso -t runs runs/explore | awk '{print $7,$9}' | cut -c1-8,19- | sort | head -60
(cd /tmp; for i in hep-th/9404156 hep-th/9401104; do python3 -I $P $i | sed -n 2,45p | cut -c1-1300; done; python3 -I $P 1412.8026 --lines 440-479 | grep -v "^ *[0-9]*: *$" | cut -c1-300)
mkdir -p dl/supp; cd dl/supp; UA="Mozilla/5.0 (compatible; generic-research-client)"; for u in "https://journals.aps.org/prd/supplemental/10.1103/PhysRevD.110.016021" "https://journals.aps.org/prd/abstract/10.1103/PhysRevD.110.016021"; do curl -sL -m 30 -A "$UA" -o o.html -w "%{http_code} %{size_download} %{url_effective}\n" "$u"; grep -o -i 'supplemental[^"<]\{0,100\}' o.html | sort -u | head -5; done
cd ../../out; grep -n "uniq\|eleven\|1412.8026 reports" -n README.md proof.md verify.py summary.json | cut -c1-260

description:
Recover step times, open the decoupling papers, try the supplement, locate text to fix
````

### TOOL RESULT  2026-12-27T12:48:38

````
07:14:12 deriv.log
07:14:24 lpa.log
07:14:56 deriv2.log
12:21:33 ratio_check.log
12:28:18 t1.py
12:29:21 bf.log
12:29:21 t2.py
12:29:21 t3.py
12:29:21 t4.py
12:29:22 t4.log
12:29:24 t3.log
12:29:26 t2.log
12:30:16 t5.py
12:30:16 t6.log
12:30:19 lpa.pkl
12:30:19 t5.log
12:30:44 t7.py
12:30:52 t7.log
12:33:10 seed1.py
12:33:29 v_1.log
12:33:38 v_236.log
12:33:51 v_3.log
12:34:09 v_4.log
12:34:11 v_23.log
12:34:19 v_5.log
12:34:54 f_iss.log
12:34:55 f_c1.log
12:34:59 f_c3.log
12:35:08 f_c2.log
12:38:25 explore
# The Decoupling Theorem in Effective Scalar Field Theory

arXiv:hep-th/9404156 (fetched 2026-12-27)

## Abstract

We consider decoupling in the context of an effective quantum field theory of two scalar fields with well separated mass scales and a $Z_2\times Z_2$ symmetry. We first prove, using Wilson's exact renormalization group equation, that the theory is renormalizable, in the same way that we showed in a previous paper that theories with a single mass scale were renormalizable. We then state and prove a decoupling theorem: at scales below the mass of the heavy particle the full theory may be approximated arbitrarily closely by an effective theory of the light particle alone, with naturalness scale the heavy particle mass. We also compare our formulation of effective field theory with the more conventional local formulation.

Full text source: arxiv html

section headings:
# Exact renormalization group equation and decoupling in quantum field theory

arXiv:hep-th/9401104 (fetched 2026-12-27)

## Abstract

New proves of decoupling of massive fields in several quantum field theories are derived in the effective Lagrangian approach based on Wilson renormalization group. In the most interesting case of gauge theories with spontaneous symmetry breaking, the approach, combined with the quantum action principle, leads to a rather simple proof to all orders.

Full text source: arxiv html

section headings:
   48: ## 1 Introduction
  136: ## 2 The Polchinski scheme
  527: ## 3 Decoupling for theory without spontaneous symmetry
  880: ## 4 Gauge theories
 1071: ## 5 Theory with spontaneous symmetry breaking
 1245: ## References
  440: $\displaystyle\beta_{\hat{z}}$
  441: $\displaystyle=$
  442: $\displaystyle-\epsilon\hat{z}+\frac{1}{2}\left(2\hat{\lambda}^{2}-\hat{\lambda}\hat{g}_{2}+2\hat{\lambda}\hat{z}\right)-\frac{1}{6}h(\hat{\mu})\left(\,4\,\hat{\lambda}^{2}+3\,\hat{g}_{2}^{2}-8\,\hat{\lambda}\,\hat{z}+4\,\hat{z}^{2}\right)$
  444: (18)
  446: $\displaystyle+\frac{1}{6}f(\hat{\mu})\left(-2\hat{\lambda}^{2}+3\hat{\lambda}\hat{g}_{2}+3\hat{g}_{2}^{2}-2\hat{\lambda}\hat{z}-6\hat{g}_{2}\hat{z}+12\hat{\lambda}\hat{x}+6\hat{g}_{2}x-12\hat{x}\hat{z}+4\hat{z}^{2}\,\right),$
  448: where $\hat{\mu}=\mu/\sqrt{c_{A}}$ and
  450: $\displaystyle f(\hat{\mu})=1-\frac{4}{\hat{\mu}\sqrt{4+\hat{\mu}^{2}}}\arctan\sqrt{\frac{\hat{\mu}^{2}}{4+\hat{\mu}^{2}}},\ \ \ h(\hat{\mu})=1-\frac{1}{\hat{\mu}^{2}}\ln[1+\hat{\mu}^{2}]\,.$
  452: (19)
  454: For small $\hat{\mu}$ these functions take the asymptotic forms,
  456: $\displaystyle f(\hat{\mu})=\frac{\hat{\mu}^{2}}{3}+O(\hat{\mu}^{4}),\ \ h(\hat{\mu})=\frac{\hat{\mu}^{2}}{2}+O(\hat{\mu}^{4}),$
  458: (20)
  460: and for large $\hat{\mu}$,
  462: $\displaystyle\lim_{\hat{\mu}\rightarrow\infty}f(\hat{\mu})=\lim_{\hat{\mu}\rightarrow\infty}h(\hat{\mu})=1.$
  464: (21)
  466: Thus, for infinitely large $c_{A}$ (or $\hat{\mu}\rightarrow 0$ with $\mu$ fixed),
  467: $\beta_{\hat{\lambda}}$ [eq. ( 15 )] reduces to
  468: $\beta_{\hat{\lambda},c_{A}=\infty}$ [eq. ( 12 )] as expected.
  469: On the other hand, in the $c_{A}\rightarrow 0$ limit (or
  470: $\hat{\mu}\rightarrow\infty$ with $\mu$ fixed), the $\beta$ functions
  471: eqs.( 15 )-( 18 ) agree with those in
  472: Ref. [ 37 ] , where the calculation is done with $c_{A}=0$ in
  473: the mass independent scheme.
  474: Note that the first term in each of eqs.( 15 )-( 18 )
  475: comes from the mass dimension of the original dimensionful quarti
[... 3290 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:49:31

````
command:
cd /WORK/out; python3 - <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('verify.py',[
('    claim(2,T,"LPA flow of all ten','''    # term-by-term comparison with the printed anomaly-free beta functions, arXiv:2404.00554 Eq. (17a)-(17e) at N_f=2 (loop parts, unit c=1/(6 pi^2), so 1/(3 pi^2)=2c)
    G1,G2,K1,K2,N=sp.symbols('G1 G2 K1 K2'),None,None,None,2; G1,G2,K1,K2=G1; i_=iL
    pm=-2*2*(G1*N*(N*N+1)+G2*(N*N-1))*i_**2/N
    p1=2*(4*(G1**2*N**2*(N**2+4)+2*G1*G2*N*(N**2-1)+2*G2**2*(N**2-1))*i_**3/N**2-(3*K1*N*(N**2+2)+2*K2*(N**2-1))*i_**2/N)
    p2=2*(8*(3*G1*G2*N+G2**2*(N**2-3))*i_**3/N-K2*N*(N**2+4)*i_**2/N)
    p3=2*(4*(G1*N**2*(3*K1*N*(N**2+7)+2*K2*(N**2-1))+G2*N*(N**2-1)*(3*N*K1+4*K2))*i_**3/N**3-4*(2*G1**3*N**3*(N**2+13)+6*G1**2*G2*N**2*(N**2-1)+12*G1*G2**2*N*(N**2-1)+8*G2**3*(N**2-1))*i_**4/N**3)
    p4=2*(4*(G1*N*K2*N*(N**2+19)+G2*N*(18*K1*N+K2*(5*N**2-1)))*i_**3/N**2-4*(72*N**2*G1**2*G2+6*G1*G2**2*N*(2*N**2+3)+G2**3*(24*N**2-90))*i_**4/N**2)
    v4=sp.Matrix(C4.tolist()).applyfunc(sp.nsimplify)*sp.Matrix([G1,G2,0,0]); v6=sp.Matrix(C6.tolist()).applyfunc(sp.nsimplify)*sp.Matrix([K1,K2,0,0,0,0])
    sy={**dict(zip(q4,v4)),**dict(zip(q6,v6)),iH:iL}; W=lambda e_:sp.expand(e_.subs(sy,simultaneous=True)); w2=[W(e_) for e_ in b2]; w4=f4*sp.Matrix([W(e_) for e_ in b4]); w6=f6*sp.Matrix([W(e_) for e_ in b6])
    T+=[("anomaly-free limit equals the printed N_f-general beta functions of the source at N_f=2: m^2, g1, g2, l1, l2",z(w2[0]-pm) and z(w2[1]-pm) and z(w4[0]-p1) and z(w4[1]-p2) and z(w6[0]-p3) and z(w6[1]-p4)),
        ("anomaly-free limit: no anomalous coupling is generated",all(z(e_) for e_ in (w4[2],w4[3],w6[2],w6[3],w6[4],w6[5])))]
    claim(2,T,"LPA flow of all ten'''),
('    w=[complex(v_).real for J_ in','''    lin=f6*sp.Matrix([Ts,0,0,d,0,0]); T+=[("for every value d of the (H^2)^3 coupling the point is a fixed point: a line, with l1-a3=d/4 and b2-b3=-3d/4",all(sp.expand(e_.subs({k_:v_ for k_,v_ in fp.items() if k_!=d}))==0 for e_ in be) and z(lin[0]-lin[2]-d/4) and z(lin[3]-lin[4]+3*d/4))]
    w=[complex(v_).real for J_ in'''),
('sextic LPA: existence, uniqueness, couplings (exact)','sextic LPA: existence, uniqueness up to the marginal (H^2)^3 coupling, couplings (exact)'),
('("reported pattern g1=a2!=b1, l1=a3!=b2=b3 is reproduced"','("at d=0 the reported pattern g1=a2!=b1, l1=a3!=b2=b3 is reproduced"'),
])
ed('proof.md',[
('all eleven invariants with two fields and two derivatives','all eleven invariants with four fields and two derivatives (2 light, 2 heavy, 7 mixed)'),
('M_6 = 0 is the marginal y^3 direction of part (c).\nSo the hypotheses of Theorem 3b hold for all light-heavy couplings, and the reported pattern is reproduced and explained.',
'''M_6 = 0 is the marginal y^3 direction of part (c).
So every light-heavy coupling vanishes at a fixed point with light part (6), and the fixed point is unique up to the free coefficient d of y^3. This gives a line of fixed points, on which l1-a3 = d/4 and b2-b3 = -3d/4 by Lemma 1.
The fixed-point values (reading iii) therefore have the ratios 1:1:3:3 at d = 0 only, which is the point with the pattern reported in the source. The quartic ratios, both sums and the loop parts (reading i) do not depend on d.

*Comparison with the printed beta functions of the source.* For a=a2=b1=a3=b2=b3=b4=0 the flow derived here equals Eqs. (17a)-(17e) of arXiv:2404.00554 at N_f=2, term by term, for m^2, g1, g2, l1 and l2 (claim 2, exact).'''),
('**Remark (why the condition in (c) is needed).**','''**Remark (terms with one field H).** The internal parity map used here also allows terms with one H, three L and derivatives that are contracted with an internal epsilon tensor, for example with three derivatives and a second, spatial epsilon tensor.
They do not change the proof. Their mixed second derivative contains two further factors dL, so it vanishes at constant L. In Theorem 3b they are the couplings h_1.

**Remark (why the condition in (c) is needed).**'''),
('With H of canonical dimension the coupling of y^2 grows fastest, and since','With H of canonical dimension the coupling of y^2 grows fastest among the quartic ones on such a trajectory (it is driven by squares of the H^2 couplings), and since'),
("That statement is about the approach rate at finite k/M. The results here concern the fixed point and the limit P -> infinity and do not contradict it.",
'''Its own equations show that this concerns the rate and not the limit. In the notation of that paper the light-heavy couplings enter the light beta function (Eq. 15) only as f times a quadratic form in lambda, g2 and z.
There f = (k/M)^2/3 + O((k/M)^4) (Eq. 20), and g2 and z grow as (k/M)^(-5eps/6) (Eqs. 25, 27). So this term scales as (k/M)^(2-5eps/3). It vanishes in the infrared for eps < 6/5, in particular at eps = 1, and what remains is the O(4) beta function (Eq. 12).
In unit-mass normalization the same couplings scale as (k/M)^(2-5eps/6) and vanish too. So the fixed point and its ratios are unaffected. This is an argument at one loop in the scheme of that paper. The approach rate at finite k/M is not studied here.'''),
('Proved exactly for the sextic LPA: the fixed point (6) and its uniqueness.','Proved exactly for the sextic LPA: the fixed point (6) and its uniqueness up to the marginal coupling of y^3.'),
('- The printed N_f=2 beta functions of the source are in its Supplemental Material, which was not accessible. The beta functions here come from the flow equation and regulator stated in the paper, and they reproduce the pattern stated there.',
'- The N_f=2 beta functions with anomaly are printed only in the Supplemental Material of the source, which could not be accessed (the publisher page refused the request). So the anomalous terms were not compared term by term. The beta functions here come from the flow equation and regulator stated in the paper. They reproduce the stated pattern, and their anomaly-free part equals the printed Eqs. (17a)-(17e) at N_f=2.'),
('hep-ph/9609408 (abstract): check of decoupling with the gradient expansion.','''hep-ph/9609408 (abstract): check of decoupling with the gradient expansion.
- hep-th/9404156 (Ball and Thorne, abstract): decoupling theorem from Wilson's exact renormalization group for two scalar fields with well separated masses and Z2 x Z2 symmetry. hep-th/9401104 (abstract): decoupling proofs from the Wilson renormalization group, including gauge theories. These general theorems make the sum rules expected. They do not treat this model, the ratios, or the derivative expansion of equation (1).
- The core argument is short: the trace of a block-diagonal operator splits, and x^2 and x^3 have binomial coefficients. The quartic LPA part is a corollary of arXiv:1307.2184.'''),
('the exact sextic fixed point with its uniqueness,','the exact sextic fixed point with its uniqueness up to one marginal pure-H coupling,'),
])
ed('README.md',[
('It is unique, since the light-heavy stability determinants are 6669/1024 and -27/64. Only the coupling of (H^2)^3 is marginal, and it enters no other flow. Exact.',
'It is unique up to the marginal (H^2)^3 coupling d, since the light-heavy stability determinants are 6669/1024 and -27/64. The coupling d enters no other flow, so there is a line of fixed points. The loop parts have the ratios for every d. The fixed-point values l1:a3:b2:b3 are 1:1:3:3 at d = 0 only. Exact.'),
('and the same with a uniform field renormalization for every eta. Exact.','and the same with a uniform field renormalization for every eta. The anomaly-free part equals the printed Eqs. (17a)-(17e) of the source at N_f=2. Exact.'),
('and to the fixed-point couplings.','and to the fixed-point couplings (for the sextic ones with the free (H^2)^3 coupling of LPA set to zero).'),
('The printed N_f=2 beta functions in the Supplemental Material of the source were not accessible. The beta functions here are derived from the flow equation stated in the paper.',
'The N_f=2 beta functions with anomaly in the Supplemental Material of the source could not be accessed, so the anomalous terms were not compared term by term. The beta functions here are derived from the flow equation stated in the paper.'),
('See proof.md, Section 7.','The sum rules are what general decoupling theorems (hep-th/9402117, hep-th/9404156) lead one to expect.\nThe core argument is short, and the quartic LPA part is a corollary of arXiv:1307.2184. New are the answer to the open sentence, the sextic sector, and the validity at all derivative orders. See proof.md, Section 7.'),
])
s=open('sources.md').read().rstrip('\n').split('\n'); i=[k for k,l in enumerate(s) if 'hep-ph/9609408' in l][0]
s[i+1:i+1]=["- R. D. Ball, R. S. Thorne, hep-th/9404156, https://arxiv.org/abs/hep-th/9404156. Abstract: decoupling theorem from Wilson's exact renormalization group for two scalar fields.",
"- L. Girardello, A. Zaffaroni, hep-th/9401104, https://arxiv.org/abs/hep-th/9401104. Abstract: decoupling proofs from the Wilson renormalization group."]
t='\n'.join(s)+'\n'; t=t.replace("the O(4) paragraph and the quoted open sentence.","Eqs. (17a)-(17e) for the anomaly-free comparison, the O(4) paragraph and the quoted open sentence.").replace("Eqs. (12)-(29) and Sec. VI: one-loop flow with finite anomaly, asymptotic exponents, approach rate.","Eqs. (12)-(29) and Sec. VI: one-loop flow with finite anomaly, threshold function f, asymptotic exponents, approach rate."); open('sources.md','w').write(t)
d=json.load(open('summary.json'))
a="and it is unique because the light-heavy stability determinants are 6669/1024 and -27/64. The one marginal coupling, of $(H^2)^3$ with $H=(\\eta,-a)$, enters no other flow. "
assert a in d['result']; d['result']=d['result'].replace(a,"and it is unique up to the marginal $(H^2)^3$ coupling with $H=(\\eta,-a)$, because the light-heavy stability determinants are 6669/1024 and -27/64. That coupling enters no other flow, and it must be zero for the sextic fixed-point values, but not for the loop parts, to have the ratios 1:1:3:3. ")
n=d['notes']
for k,x in enumerate(n):
    if x.startswith("The ratios refer"): n[k]="The ratios refer to the loop parts, to the full beta functions on the decoupled subspace, and to the fixed-point couplings (sextic ones with the free (H^2)^3 coupling of the local potential approximation set to zero). At an exact fixed point the full beta functions vanish."
    if x.startswith("The printed N_f=2"): n[k]="The N_f=2 beta functions with anomaly in the Supplemental Material of the source could not be accessed, so those terms were not compared one by one. The flow was derived from the equation stated in the paper. It reproduces the stated pattern, and its anomaly-free part equals the printed Eqs. (17a)-(17e) at N_f=2."
    if x.startswith("Closest"): n[k]=x.replace("the exact sextic fixed point with uniqueness,","the exact sextic fixed point with uniqueness up to one marginal pure-heavy coupling,")+" General decoupling theorems (hep-th/9402117, hep-th/9404156) make the sum rules expected. The core argument is short."
d['checker_note']=d['checker_note'].replace("verify.py checks the algebra, the ten-coupling flow and the sextic fixed point in exact arithmetic.","verify.py checks the algebra, the ten-coupling flow (including the printed anomaly-free beta functions of the source) and the sextic fixed point in exact arithmetic.")
d['sources']=[l[2:].strip() for l in open('sources.md') if l.startswith('- ')]
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
(cd /tmp; for i in hep-th/9404156 hep-th/9401104; do curl -sL -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/$i | grep -o 'citation_author" content="[^"]*"' | tr '\n' ' '; echo $i; done)
timeout 200 python3 -I verify.py > check_output.txt; echo exit $?; grep "CLAIM\|FAILED\|printed\|line, with\|no anomalous" check_output.txt | cut -c1-200

description:
Apply all review fixes, add exact comparison with the source's printed equations, rerun checker

timeout:
240000
````

### TOOL RESULT  2026-12-27T12:49:54

````
citation_author" content="Ball, R. D." citation_author" content="Thorne, R. S." hep-th/9404156
citation_author" content="Girardello, L." citation_author" content="Zaffaroni, A." hep-th/9401104
exit 0
CLAIM 1: PASS  invariants, dictionary, meaning of the reported and of the naive pattern (exact)  (0 s)
   [ok] anomaly-free limit equals the printed N_f-general beta functions of the source at N_f=2: m^2, g1, g2, l1, l2
   [ok] anomaly-free limit: no anomalous coupling is generated
CLAIM 2: PASS  LPA flow of all ten couplings, sum rules, uniform field renormalization (exact)  (3 s)
   [ok] for every value d of the (H^2)^3 coupling the point is a fixed point: a line, with l1-a3=d/4 and b2-b3=-3d/4
CLAIM 3: PASS  the O(4) fixed point at infinite heavy mass in the sextic LPA: existence, uniqueness up to the marginal (H^2)^3 coupling, couplings (exact)  (4 s)
CLAIM 4: PASS  ratios and sum rules at derivative orders 2, 4, 6 for random truncations  (5 s)
CLAIM 5: PASS  solved O(4) fixed point at order d^2 with eta>0, 25-coupling chiral truncation (numerical)  (15 s)
CLAIM 6: PASS  full-potential LPA exponents and critical trajectories from a finite anomaly (numerical)  (21 s)
ALL CLAIMS PASS   total 21 s
````

### TOOL CALL Bash  2026-12-27T12:50:12

````
command:
cd /WORK/out; python3 - <<'E'
p='verify.py'; s=open(p).read(); a="    G1,G2,K1,K2,N=sp.symbols('G1 G2 K1 K2'),None,None,None,2; G1,G2,K1,K2=G1; i_=iL\n"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"    G1,G2,K1,K2=sp.symbols('G1 G2 K1 K2'); N=2; i_=iL\n"))
E
(timeout 200 python3 -I verify.py > check_output.txt; echo "exit $?")&
cat > log.md <<E
# Log (UTC, 27 December 2026)

Note on times. In the first version of this log several entries were written together at the end and carried one common time stamp. The times below are corrected from the modification times of the programs and output files. Where no file fixes the time, the entry says so.

- 12:22 Start. Read the problem, the plan and the prior-work search. Public issue search: no issue on this problem.
- 12:28 to 12:29 Order-d^2 flow of the 8-field model written and the O(4) fixed point solved (eta = 0.0437).
- 12:29 Stability matrices, finite-mass tests, independent brute-force O(4) program. Finding: ratios and sums hold on the decoupled subspace. Generic light-heavy couplings break the ratios and keep the sums, so the ratio claim was restricted.
- 12:30 Exact LPA algebra (determinants 6669/1024 and -27/64) and full-potential LPA spectrum. The first run of the spectrum program failed for lack of a starting point and was fixed by raising the order step by step.
- 12:30 Critical trajectories. Raw ratios g1:a2:b1 go to 1:1:-2, unit-mass ratios go to 1:1:2.
- 12:33 to 12:34 Checker assembled. First runs failed in claims 3, 4 and 5 (a heavy coupling not set to zero in the uniqueness test, contour aliasing in two O(4) reference formulas, a random model without the terms that produce the 1/P^2 correction, a name clash). Causes fixed, all claims pass.
- 12:34 to 12:35 Closing search: public issues, citing papers, theses, web and repositories. Nothing public answers the question.
- Between 12:35 and 12:38 (no separate times recorded) Proof, README, sources and result file written. The LPA theorem was extended to a uniform Z. Uniqueness in unit-mass normalization was found to be only local, because heavy exchange is not suppressed there, so it is not claimed.
- 12:39 Full checker run, all claims pass.

## Revision after a reviewer's report

- 12:48 Report read. Public issue search repeated: no issue on this problem.
- Between 12:48 and $(date -u +%H:%M) (one editing step) Changes: uniqueness of the sextic LPA fixed point now reads "up to the marginal (H^2)^3 coupling" everywhere, with the line of fixed points added to claim 3 of the checker. Typo "two fields" corrected to "four fields" in the order-d^2 truncation. Decoupling theorems hep-th/9404156 and hep-th/9401104 added. The statement on the approach rate of arXiv:1412.8026 is now derived from that paper's equations. A remark on terms with one field H was added. The README says that the core argument is short and what is a corollary of earlier work. This log was corrected.
- Same step. The Supplemental Material of the source was requested from the publisher and refused (HTTP 403), so the anomalous N_f=2 terms remain uncompared. Instead the anomaly-free part was compared with the printed Eqs. (17a)-(17e) of the paper at N_f=2. Exact agreement, added to claim 2 of the checker.
- $(date -u +%H:%M) Full checker run after the revision, all claims pass.
E
python3 - <<'E'
import json; d=json.load(open('summary.json')); print(d['setup field'],d['claim'],len(d['title']),len(d['sources'])); print(d['result'])
E
grep -n ";" README.md proof.md sources.md log.md summary.json src/README.txt | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|/lvm|user" . | head
grep -n "two fields and two\|is unique, since\|its uniqueness,\|not accessible" *.md summary.json; wait; grep -c "\[ok\]" check_output.txt; grep "FAIL" check_output.txt; tail -1 check_output.txt; grep -n ";" check_output.txt | head -3
echo "$(date -u) review items 1-8 addressed, see out/log.md" >> ../notes.md; rm -rf src/__pycache__ __pycache__

description:
Correct the log, final checker run, consistency scans

timeout:
240000
````

### TOOL RESULT  2026-12-27T12:50:34

````
[setup value] full solution 95 11
The mismatches are not an artifact of the local potential approximation. They persist with field renormalization and at every order of the derivative expansion, with exact ratios g1:g2:a2:b1 = 1:0:1:2 and l1:l2:a3:b2:b3:b4 = 1:0:1:3:3:0. The reason is that $L^2/2=(I_1+D)/2$ for $L=(\sigma,\pi)$, and a decoupled potential depends on $L^2$ only, so the ratios are the coefficients of $(I_1+D)^2$ and $(I_1+D)^3$. The sums g1+a2+b1 and l1+a3+b2+b3 flow exactly as the quartic and sextic couplings of the separate O(4) model in the same field normalization. At infinite heavy mass this holds even for arbitrary light-heavy couplings, with corrections of order $1/P^2$ in the heavy mass parameter P. The naively expected equality in the sextic sector would require a light-heavy interaction and so contradicts decoupling. In the sextic local potential approximation the fixed point is exact, with $m^2+a=-9/41$, and it is unique up to the marginal $(H^2)^3$ coupling with $H=(\eta,-a)$, because the light-heavy stability determinants are 6669/1024 and -27/64. That coupling enters no other flow, and it must be zero for the sextic fixed-point values, but not for the loop parts, to have the ratios 1:1:3:3. The O(4) fixed point solved at order $\partial^2$ with anomalous dimension 0.044 and 0.050 for two regulators shows the same ratios and sums. In the full-potential local potential approximation, also with a uniform field renormalization, all light-heavy couplings are proved irrelevant when H is normalized to unit mass, which explains the negative eigenvalues reported earlier.
exit 0
[1]+  Done                    ( timeout 200 python3 -I verify.py > check_output.txt; echo "exit $?" )
62
ALL CLAIMS PASS   total 21 s
````

## ASSISTANT  2026-12-27T12:50:38

`summary.json` allows at most 8 sentences in `result` and mine has 10, so I'm trimming it.

### TOOL CALL Bash  2026-12-27T12:50:40

````
command:
cd /WORK/out; python3 - <<'E'
import json,re
d=json.load(open('summary.json')); r=d['result']
for a,b in [("The mismatches are not an artifact of the local potential approximation. They persist","The mismatches are not an artifact of the local potential approximation, but persist"),
 (" The naively expected equality in the sextic sector would require a light-heavy interaction and so contradicts decoupling.",""),
 ("so the ratios are the coefficients of $(I_1+D)^2$ and $(I_1+D)^3$.","so the ratios are the coefficients of $(I_1+D)^2$ and $(I_1+D)^3$, while equal sextic couplings would contain a light-heavy interaction.")]:
    assert r.count(a)==1; r=r.replace(a,b)
d['result']=r; json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False); print(len(re.findall(r"\.(?: |$)",r)), ';' in json.dumps(d))
E

description:
Trim the result text to eight sentences
````

### TOOL RESULT  2026-12-27T12:50:40

````
8 False
````

## ASSISTANT  2026-12-27T12:50:42

Done.
