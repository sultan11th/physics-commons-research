# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91561. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T09:16:19 to 2026-12-31T09:31:05.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T09:16:19

[Instruction text removed. It starts the work on PC-91561 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T09:16:22

````
command:
cd /WORK; date -u; ls -la . input out; python3 -I /TOOLS/list_issues.py PC-91561 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md

description:
List folder, public issues, and plan
````

### TOOL RESULT  2026-12-31T09:16:23

````
Thu Dec 31 09:16:22 UTC 2026
.:
total 164
drwxrwxr-x    6 user user  4096 Dec 31 09:16 .
drwxrwxr-x 1791 user user 69632 Dec 31 09:15 ..
-rw-rw-r--    1 user user  4819 Dec 31 08:54 notes_statement.md
-rw-rw-r--    1 user user 10432 Dec 31 09:12 code_search.md
drwxrwxr-x    4 user user  4096 Dec 31 09:14 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:48 input
drwxrwxr-x    2 user user  4096 Dec 31 08:54 out
-rw-rw-r--    1 user user  3039 Dec 31 08:54 notes_plan.md
-rw-rw-r--    1 user user  5822 Dec 31 09:16 notes_literature.md
-rw-rw-r--    1 user user  2004 Dec 31 08:49 probe.py
-rw-rw-r--    1 user user  3393 Dec 31 08:53 probe2.py
drwxrwxr-x    2 user user  4096 Dec 31 09:14 runs

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 31 08:48 .
drwxrwxr-x 6 user user 4096 Dec 31 09:16 ..
-rw-rw-r-- 1 user user    2 Dec 31 08:48 accepted_results.json
-rw-rw-r-- 1 user user 3252 Dec 31 08:48 problem.json
-rw-rw-r-- 1 user user 1195 Dec 31 08:48 proposal_comments.md
-rw-rw-r-- 1 user user 4859 Dec 31 08:48 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 31 08:48 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 08:48 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 08:54 .
drwxrwxr-x 6 user user 4096 Dec 31 09:16 ..
-rw-rw-r-- 1 user user 1077 Dec 31 09:16 log.md
-rw-rw-r-- 1 user user 2220 Dec 31 09:16 sources.md
0 issue(s) name PC-91561
   37   498  3039 notes_plan.md
   55   835  4819 notes_statement.md
   39   886  5822 notes_literature.md
  131  2219 13680 total
[setup line removed]

## Main target
Theorem (answer NO). There is a pure state on A=C^4, B=C^2, E=C^4 such that every finite measurement on E is simulated by a measurement on A, but no positive trace-preserving Q: L(A)->L(E) satisfies (Q x id)(rho_AB)=rho_EB. A one-parameter family, p in [3/4,1), does it. Full proof is in notes_statement.md.

## What counts as settled
Explicit unit vector, explicit simulator for EVERY POVM on E with proof, proof that no PTP map exists (not only no CPTP map).

## Routes
1. Cloner branch plus null/identity branch (chosen, complete):
   - isometry and the two adjoint channels: routine, checked
   - no PTP map, because rank-one constraints force Q^*(n) prop. to |nn><nn|, which is not linear in |n><n|: proved
   - simulator S = sum of |nn><nn| terms <= I, correction term D = kappa S: proved for kappa <= 1/2, that is p >= 3/4
2. Flagged embedding of Matsumoto's two-state example with swapped complementary outputs: DEAD (see Probe).
3. Spin-j generalisation of route 1 (Sym^k in place of Sym^2): plausible, not needed, not worked out.

## Probe
- probe.py (route 2) ran clean but the candidate is wrong. A's branch states were pure superpositions, so |2> was not in their support and the no-map argument was void. The script never tested that. Repair fails: M_E^c >= M_A^c by a CPTP map is equivalent to M_A >= M_E by a CPTP map, so the swap cannot give a gap. Do not reuse probe.log.
- probe2.py (route 1), built from the state vector: 4000 random POVMs on E for each p, 4 to 16 outcomes, generic and block-separated. For p=0.75, 0.8, 0.95 the errors are below 1e-12 and the least eigenvalue of the simulator is -2e-16 or better. Control p=0.70: this simulator loses positivity (-0.07), as the bound kappa <= 1/2 predicts. That does not show that simulation is impossible there.
- Exact sympy check: kernel of N_A(|-n><-n|) on Sym^2 is C|nn> for n=+-z,+-x,
[... 1091 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:23

````
command:
cd /WORK; cat notes_statement.md notes_literature.md; ls [agent-state path redacted] 2>/dev/null; cat notes.md 2>/dev/null | head -50

description:
Read brief and prior work notes
````

### TOOL RESULT  2026-12-31T09:16:23

````
# Brief: PC-91561, answer NO by explicit counterexample (dims A,B,E = 4,2,4)

## Exact statement
|Psi> unit vector on finite-dimensional A,B,E, with marginals rho_AB, rho_EB. Hypothesis: for every finite POVM (F_x) on E there is a POVM (M_x) on A with Tr_E[(F_x x I)rho_EB] = Tr_A[(M_x x I)rho_AB] for each x (M may depend on the whole F). Question: "Must there exist a single complex-linear, positive, trace-preserving map Q:L(A)->L(E) such that (Q x id_B)(rho_AB)=rho_EB?" Positivity on all positive inputs, CP optional, both marginals from the same pure state.
Success = one valid state, proof of simulation for ALL POVMs, proof that no PTP map exists.

## Construction
|Psi> = 2^{-1/2} sum_t |t>_B V|t>, V = sqrt(p) V1 (+) sqrt(1-p) V2, 3/4 <= p < 1.
A = Sym^2(C^2) (+) C|3>, E = E1 (+) E2 with E1=E2=C^2. psi+ = (|01>+|10>)/sqrt2.
- V1: C^2 -> Sym^2 x E1 (spin 1/2 inside 1 x 1/2, the 1->2 cloner)
  V1|0> = sqrt(2/3)|00>|1> - sqrt(1/3)|psi+>|0>,  V1|1> = sqrt(1/3)|psi+>|1> - sqrt(2/3)|11>|0>
- V2: |phi> -> |3>_A |phi>_{E2}
Block labels are orthogonal on both sides, so both marginals are block diagonal.
rho_B = I/2 is full rank, so (Q x id)(rho_AB)=rho_EB iff Q o N_A = N_E, and simulation iff N_A^*(M_x)=N_E^*(F_x), with N_A = Tr_E V.V^*, N_E = Tr_A V.V^*.
At p=3/4 the amplitudes of Psi are 1/2 and 1/sqrt8 in modulus.

## Adjoint maps (n a unit Bloch vector, |n> its qubit state, J spin-1 operators, m.J)
- Sym^2 block, V1 only: N1A^*(I)=I, N1A^*(J)=(2/3)sigma, N1A^*(|nn><nn|)=(2/3)|n><n|
- E1 block, V1 only: for F=(t/2)(I+m.sigma), N1E^*(F)=(t/2)(I-(1/3)m.sigma)
- N_A^*(X (+) y) = p N1A^*(X) + (1-p) y I
- N_E^*(F) = p N1E^*(F1) + (1-p) F2, where F1, F2 are the diagonal blocks of F

## Proof of simulation
kappa = 3(1-p)/(2p), so kappa <= 1/2 iff p >= 3/4. Given (F_x), write each F2_x = sum_j l_xj |v_xj><v_xj| (unit v, l>0), t_x = tr F1_x, m_x from F1_x = (t_x I + (t m)_x.sigma)/2.
  S_x = sum_j l_xj |vv><vv|,  S = sum_x S_x.
S <= I on Sym^2, because |vv><vv| <= |v><v| x I and sum_x F2_x = I.
N1A^*(S) = (2/3) I.
  X_x = kappa S_x + (t_x/2)(I - kappa S) - (1/4)(t m)_x.J,   y_x = t_x/2,   M_x = X_x (+) y_x
- Sum: sum t_x = 2 and sum (t m)_x = 0, so sum X_x = kappa S + I - kappa S = I and sum y_x = 1.
- Positivity: |m|<=1 gives (t/2)(I - m.J/2) >= (t/4) I, and (t/2) kappa S <= (t/2) kappa I <= (t/4) I.
- Match: p N1A^*(X_x) + (1-p)(t_x/2) I = p kappa (2/3) F2_x + p (t_x/2) I - p (t_x/2) kappa (2/3) I - (p/6)(t m)_x.sigma + (1-p)(t_x/2) I.
  Since p kappa (2/3) = 1-p, this is (1-p) F2_x + p[(t_x/2) I - (1/6)(t m)_x.sigma] = N_E^*(F_x).

## Proof that no PTP map exists (any 0<p<1)
Suppose Q is PTP with Q o N_A = N_E. Q^* is positive, unital, and N_A^* o Q^* = N_E^*. For unit n let the diagonal blocks of Q^*(0 (+) |n><n|) be X_n >= 0 and y_n >= 0. Then
  p N1A^*(X_n) + (1-p) y_n I = (1-p)|n><n|.
Take the expectation in |-n>: y_n = 0 and tr[X_n N1A(|-n><-n|)] = 0. The support of N1A(|-n><-n|) is span{|-n,-n>, psi+_n}, so X_n = c|nn><nn|, and c = kappa > 0.
By linearity X_n + X_{-n} is the Sym^2 block of Q^*(0 (+) I), the same for all n. For n=z it is kappa(|00><00|+|11><11|), with kernel psi+. For n=x it is kappa(|++><++|+|--><--|), and <psi+|.|psi+> = kappa. Contradiction.

## The bar
- arXiv:2611.25504 Theorem 3 (main text), Theorem 4 (App. G): simulation iff statistical morphism. End Matter II: (8,4,4) example, PTP but no CPTP. Open sentence (cache lines about 779-782): "For unrestricted statistical models, an even larger separation—statistical simulation without any PTP map—is known [ 35 ] ; whether it can occur between complementary marginals remains open."
- arXiv:1409.5658 (Matsumoto): two commuting states against two pure qubit states, simulation without PTP. No complementarity.
- arXiv:1511.08893 Def. 5, Remark 1, Prop. 1: definition of statistical morphism, says they need not extend to PTP maps.

## Source notes
Paper cache: /PAPERS/<id>.txt. For 2611.25504 I read Theorem 3, End Matter II and App. G. App. H (their example) on
[... 6636 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:26

````
command:
cd /WORK; cat input/problem.json; sed -n 1,80p input/proposal_issue.md; cat input/proposal_comments.md; cat out/log.md out/sources.md; sed -n 1,40p code_search.md | cut -c1-200

description:
Read problem statement and existing logs
````

### TOOL RESULT  2026-12-31T09:16:26

````
{
 "id": "PC-091561",
 "no": 91561,
 "title": "For complementary marginals, does exact simulation of remote ensembles force a positive trace-preserving map?",
 "summary": "Let $|\\Psi\\rangle$ be a unit vector on finite-dimensional complex systems $A,B,E$ and let $\\rho_{AB}$ and $\\rho_{EB}$ be its reduced density operators in the indicated tensor orders. Suppose that for every finite measurement",
 "statement": "Let $|\\Psi\\rangle$ be a unit vector on finite-dimensional complex systems $A,B,E$ and let $\\rho_{AB}$ and $\\rho_{EB}$ be its reduced density operators in the indicated tensor orders. Suppose that for every finite measurement $(F_x)$ on $E$ there is a measurement $(M_x)$ on $A$ satisfying\n$$\n\\operatorname{Tr}_E[(F_x\\otimes I_B)\\rho_{EB}]\n=\\operatorname{Tr}_A[(M_x\\otimes I_B)\\rho_{AB}]\n\\quad\\text{for each }x .\n$$\nEach measurement is a family of positive semidefinite operators summing to the identity. The simulating measurement may depend on the entire target measurement. The equations match both outcome probabilities and conditional states.\n\n**Must there exist a single complex-linear, positive, trace-preserving map $Q:\\mathcal L(A)\\to\\mathcal L(E)$ such that**\n$$\n(Q\\otimes\\mathrm{id}_B)(\\rho_{AB})=\\rho_{EB} \\,?\n$$\nHere $\\mathcal L(A)$ denotes all linear operators on $A$. Positivity is required on every positive input on $A$. Complete positivity is optional. The two marginals must come from the same pure state. This is the reverse direction of the second implication in [1, Eq. (21)] under the complementary-marginal restriction identified in [1, End Matter, Section II].",
 "best_known": "Alimuddin, Zambrano and Acín [1, November 2026, Theorem 3] characterize exact simulation by a statistical morphism, a linear map whose measurement predictions are reproducible on the operator model probed by $\\rho_{AB}$. Such a requirement only tests that model. Their example with dimensions $(\\dim A,\\dim B,\\dim E)=(8,4,4)$ allows a positive trace-preserving map even though no completely positive trace-preserving conversion exists. The authors explicitly leave open whether the stronger separation known for unrestricted statistical models can occur for complementary marginals [1, p. 9].",
 "field": "quantum_information",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "open_problem",
 "evidence": "E3",
 "checked": "2026-12-31",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2611.25504",
   "title": "Remote Use of Quantum Machines in the Adversarial Scenario",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1409.5658",
   "title": "An example of a quantum statistical model which cannot be mapped to a less informative one by any trace preserving positive map",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1511.08893",
   "title": "Degradable channels, less noisy channels, and quantum statistical morphisms: an equivalence relation",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xiaotian Li",
   "affiliation": "Peking University"
  }
 ],
 "community_issue": 15715,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/15715"
}# [New problem] For complementary marginals, does exact simulation of remote ensembles force a positive trace-preserving map?

### Field

Quantum information, steering and comparison of quantum experiments

### Statement

Let $|\Psi\rangle$ be a unit vector on finite-dimensional complex systems $A,B,E$ and let $\rho_{AB}$ and $\rho_{EB}$ be its reduced density operators in the indicated tensor orders. Suppose that for every finite measurement $(F_x)$ on $E$ there is a measurement $(M_x)$ on $A$ satisfying
$$
\operatorname{Tr}_E[(F_x\otimes I_B)\rho_{EB}]
=\operatorname{Tr}_A[(M_x\otimes I_B)\rho_{AB}]
\quad\text{for each }x .
$$
Each measurement is a family of positive semidefinite operators summing to the identity. The simulating measurem
[... 14154 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:28

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2611.25504 | head -40; $P 2611.25504 --lines 740-785 | cut -c1-1500; $P 2611.25504 --grep "Theorem 3" | head -20; $P 2611.25504 --lines 2070-2102 | cut -c1-600; python3 -c "import numpy,sympy,mpmath,sys;print(sys.version,numpy.__version__,sympy.__version__,mpmath.__version__)"

description:
Check open statement in source paper and python versions
````

### TOOL RESULT  2026-12-31T09:16:29

````
cache file: /PAPERS/2611.25504.txt (2683 lines)
# Remote Use of Quantum Machines in the Adversarial Scenario

arXiv:2611.25504 (fetched 2026-12-31)

## Abstract

Networked quantum technologies allow users to operate quantum machines hosted by remote servers, but classical commands alone cannot ensure that only the intended user can prepare the useful inputs that activate them. We formulate the problem of adversarial remote use of quantum machines in the framework of quantum resource theories. A device controlled by Bob is correlated to a remote user, Alice, through a bipartite state, and also to an adversary Eve holding its purification. Alice and Eve compete to programme Bob's machine by remotely preparing its inputs: the conditional state carries the quantum resource, while the measurement outcome selects the machine operation. Remote use is truly advantageous when Alice is guaranteed to unlock a larger average task value than the adversary Eve, given the same marginal state of Bob. We show that for tasks with a convex figure of merit, the competition is governed by complementary upper roofs and, for spectral tasks, where the figure of merit is invariant under unitary operations, by a corresponding entanglement imbalance. Purification, work extraction, quantum batteries, and coherence distillation show that the same noisy state may secure exclusivity one machine but not another. Finally, we order Alice's and Eve's complete programming powers through a task-independent simulation preorder, based on the ensembles each party can prepare on Bob's side. Shared quantum correlations thereby become a key resource for controlling access to remote quantum machines.

Full text source: arxiv html

section headings:
   11: # Remote Use of Quantum Machines in the Adversarial Scenario
   31: ###### Abstract
  216: ###### Theorem 1 .
  244: ###### Theorem 2 .
  411: ###### Theorem 3 .
  489: ## References
  798: ###### Lemma 1 (Rank-two dichotomy) .
  814: ###### Proof.
  894: ## I A. Complementary-roof representation
  926: ###### Proposition 1 (Complementary roofs) .
  948: ###### Proof.
 1052: ## II B. Robustness under weak noise
 1059: ###### Proof of Theorem 1 .
 1138: ## III D. Spectral resources and entanglement roofs
 1211: ## IV E. Work extraction and machine dependence
 1218: ### IV.1 Work extraction in a bath
 1274: ### IV.2 Ergotropic work
 1335: ### IV.3 The two-qubit reduction
 1414: ### IV.4 An exact cross-task reversal
 1488: ## V F. Depolarized Bell states and coherence
 1495: ### V.1 Spectral roofs and the task-independent obstruction
 1612: ### V.2 Coherence: exact value and analytic bound
 1883: ## VI G. Ensemble simulation and statistical morphisms
 1947: ###### Theorem 4 (Exact ensemble-simulation order) .
 1980: ###### Proof.
 2074: ### VI.1 Positive degradability
 2079: ###### Proposition 2 .
 2091: ###### Proof.
  740: 
  741: For the two-qubit Werner family, bath-assisted work extraction and
  742: quantum-battery ergotropy have the same exclusive-advantage region, but
  743: this common ordering does not persist in general scenario or higher dimensions.
  744: Appendix IV.4 constructs a flagged tripartite state
  745: for which Eve outperforms Alice in purification and bath-assisted work,
  746: whereas Alice outperforms Eve in battery ergotropy. Thus, the same
  747: correlation can favor different remote users for different machines,
  748: proving that their remotely preparable ensemble sets are incomparable.
  749: 
  750: II. Task-independent order.–
  751: CPTP degradability is a sufficient mechanism for
  752: ensemble simulation,
  753: but its failure does not determine the
  754: operational order. Appendix VII constructs
  755: complementary marginals of a pure state on
  756: $A\simeq\mathbb{C}^{8}$ and $B\simeq E\simeq\mathbb{C}^{4}$ for which a PTP
  757: map $\mathcal{Q}_{A\to E}$ satisfies
  758: 
  759: $\displaystyle\rho_{EB}$
  760: $\displaystyle=(\mathcal{Q}_{A\to E}\otimes\op
[... 2547 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:18:01

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes PC-91561
2026-12-31 session 1.
- Brief proof re-derived by hand line by line: correct.
- New, stronger: (a) threshold: family simulates iff p>=3/4. POVM {0+|n>,0+|-n>,|n>+0,|-n>+0} forces w-u=1/2, w<=1-kappa.
- (b) for all PTP Q, omega=(QxId)rho_AB: <Phi|omega|Phi> <= 3/4 tr(omega P_E2). Exact identity: difference = avg over n=+-x,+-y,+-z of
  tr[(0+|n><n|) Q(p|-n-n><-n-n| + (1-p)|3><3|)]. rho_EB has both sides 1-p. Gap => trace distance >= (1-p)/4, all p.
- (c) tight for p>=2/3: Q*(F)=[a(t2 I+(tm)_2.J)+(1/2-a)t1 I-(1/4)(tm)_1.J]+(t1/2), a=(1-p)/(2p).
- Exact checks: Sym^2 inside C2xC2, V1=(1/sqrt6)(2|00>|1>-(|01>+|10>)|0>), ... all rational. LDL gives rational rank-one pieces.
E
T=/TOOLS; P="python3 -I $T/read_paper.py"
for i in 2611.25504 1409.5658; do python3 -I $T/list_citing.py $i --grep positive,morphism,complementary,simulation,steering 2>&1 | cut -c1-200 | head -15; done
python3 -I $T/list_issues.py PC-91561 --comments 15715 | tail -5 | cut -c1-300
$P 1409.5658 | sed -n 5,14p | cut -c1-900
$P 0909.3297 | sed -n 5,14p | cut -c1-1200
$P 2603.23628 | sed -n 5,14p | cut -c1-1200
$P 2611.25504 --lines 405-450 | cut -c1-500
$P 2204.08819 --grep "Theorem 3.2" | head -8 | cut -c1-500

description:
Write notes, check citations, issue thread and key sources
````

### TOOL CALL WebSearch  2026-12-31T09:18:02

````
query:
statistical morphism complementary channels counterexample no positive trace-preserving map simulation of all measurements pure tripartite state

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:18:02

````
query:
thesis comparison of quantum channels "statistical morphism" positive extension complementary channel degradable less noisy github.io OR zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:18:03

````
query:
remotely preparable ensembles complementary marginals "positive trace-preserving" open question ensemble simulation Alimuddin Zambrano Acín December 2026

mode:
extended
````

### TOOL RESULT  2026-12-31T09:18:44

````
== public issues that name 2611.25504: 0
== papers that cite 2611.25504: 0, 0 with positive/morphism/complementary/simulation/steering
== public issues that name 1409.5658: 0
== papers that cite 1409.5658: 20, 3 with positive/morphism/complementary/simulation/steering
  2026-11-24  From outcome exclusion to measurement simulation  2611.31832
  2026  Projective simulation of qubit instruments and the limits of classical readout  10.5281/zenodo.25530655
  2015-11-28  Degradable channels, less noisy channels, and quantum statistical morphisms: An equivalence relation  1511.08893
0 issue(s) name PC-91561

## Abstract

Comparison of statistical models (experiments) is an important branch of mathematical statistics, which gives deep insights in many aspects of foundation of statistics. So far, there are two quantum versions of the concept: Comparison with respect to classical tasks and full quantum tasks. In the latter version, a quantum statistical model is more informative than another if and only if a trace preserving positive map sends the former to the latter. On the other hand, in the former version, the existence of a trace preserving positive map sending the former to the latter is a useful sufficient condition. A natural question is whether this is necessary or not. We resolve this question negatively by giving a counter example.

Full text source: arxiv html

section headings:
   11: # An example of a quantum statistical model which cannot be mapped to a less
  104: ###### Lemma 1

## Abstract

A quantum channel is conjugate degradable if the channel's environment can be simulated up to complex conjugation using the channel's output. For all such channels, the quantum capacity can be evaluated using a single-letter formula. In this article we introduce conjugate degradability and establish a number of its basic properties. We then use it to calculate the quantum capacity of N to N+1 and 1 to M universal quantum cloning machines as well as the quantum capacity of a channel that arises naturally when data is being transmitted to an accelerating receiver. All the channels considered turn out to have strictly positive quantum capacity, meaning they could be used as part of a communication system to send quantum states reliably.

Full text source: arxiv html

section headings:
   14: # Conjugate Degradability and the Quantum Capacity of Cloning Channels
   59: ## Abstract

## Abstract

State cloning and state transposition are fundamental transformations that, despite being desirable, cannot be perfectly realised as a consequence of two distinct requirements of quantum theory: cloning is forbidden by linearity, while transposition is ruled out by complete positivity. In this work, we show that, in spite of these disparate conceptual restrictions, the best physically allowed realisation of both transformations arises from a single physical process described by an isometry, which simultaneously implements their best possible approximations. This complementary relation allows us to determine the exact quantum and private classical capacities of the universal symmetric $N\to N+K$ cloning channel in the fully general multicopy qudit setting, thereby closing the remaining gap in the quantum capacity problem for universal cloning. We provide an explicit circuit that simultaneously implements optimal pure-state $N\to K$ transposition and optimal $N\to N+K$ symmetric cloning, both attaining the same fidelity. Additionally, we prove that the optimal $N\to K$ pure-state transposition channel is unique and realised by an estimation strategy. We also obtain the optimal mixed-

Full text source: arxiv html

section headings:
   11: # Optimal physical approximations of pure-state cloning and transposition are complementary channels
   32: ###### Abstract
  405: for which there exists $\rho_{ABE}$ such that $\operatorname{Tr}_{A}\rho_{ABE}=\rho_{AB}$. Crucially, physical degradability
  406: is not the exact condition, but rather a comparison 
[... 2739 more characters cut ...]
````

### TOOL RESULT  2026-12-31T09:18:51

````
Web search results for query: "thesis comparison of quantum channels "statistical morphism" positive extension complementary channel degradable less noisy github.io OR zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1511.08893v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1511.08893v2"},{"title":"Degradable channels, less noisy channels,","url":"https://ar5iv.labs.arxiv.org/html/1511.08893"},{"title":"Buscemi2016 Article DegradableChannelsLessNoisyCha","url":"https://www.math.mi.i.nagoya-u.ac.jp/~buscemi/papers/Buscemi2016_Article_DegradableChannelsLessNoisyCha.pdf"},{"title":"Degradable channels, less noisy channels, and quantum statistical morphisms: an equivalence relation","url":"https://arxiv.org/pdf/1511.08893"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1803.02945"},{"title":"Comparison of Noisy Channels and Reverse Data-Processing Theorems","url":"https://arxiv.org/pdf/1803.02945"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1601.06370v1"},{"title":"Principles of Quantum Communication Theory: A Modern Approach","url":"https://arxiv.org/pdf/2011.04672"},{"title":"Comparison of quantum channels and statistical experiments","url":"https://ar5iv.arxiv.org/html/1512.07016"}]

The search turned up a cluster of papers on this topic, centered on Francesco Buscemi's work. I ran one search without the site and OR operators, so no github.io or Zenodo results appeared.

- **Main thesis paper:** Buscemi's "Degradable channels, less noisy channels, and quantum statistical morphisms: an equivalence relation" (arXiv:1511.08893) argues that a small change to the definition of "less noisy" makes it equivalent to "degradable." The proof uses quantum statistical morphisms, which generalize post-processing in a statistical sense. The result is proved for channels modeled as CPTP maps between operator algebras, covering quantum, classical, and hybrid channels. The paper's abstract and arXiv listing are at arxiv.org/abs/1511.08893, and a PDF copy is hosted on Buscemi's Nagoya University page.
- **Follow-up on noisy channels:** "Comparison of Noisy Channels and Reverse Data-Processing Theorems" (arXiv:1803.02945) states the main result is an equivalence relation proved for classical channels, quantum channels with classical encoding, and quantum channels with quantum encoding. It uses "less ambiguous" in place of "less noisy."
- **Background on the definitions:** The degradability definition for quantum channels is in Principles of Quantum Communication Theory (arXiv:2011.04672), which describes a degradable channel as one where a degrading channel recovers the complementary channel's output.
- **Related statistical-comparison work:** Jenčová's "Comparison of quantum channels and statistical experiments" (arXiv:1512.07016) connects the "less noisy" ordering to degradability and to a randomization criterion. It notes that Ψ is less noisy in this stronger sense if and only if Φ is a post-processing of Ψ. This is the approximate-version context.

If you need a thesis or repository (github.io or Zenodo) specifically, a follow-up search would be needed, since none appeared here.


````

### TOOL RESULT  2026-12-31T09:18:51

````
Web search results for query: "statistical morphism complementary channels counterexample no positive trace-preserving map simulation of all measurements pure tripartite state"

Links: [{"title":"Conditions for degradability of tripartite quantum states","url":"https://ar5iv.arxiv.org/html/1308.6359"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1006.4859v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.15439v1"},{"title":"Entropic Uncertainty Relations and their Applications","url":"https://arxiv.org/pdf/1511.04857"},{"title":"Remote Use of Quantum Machines in the Adversarial Scenario","url":"https://arxiv.org/pdf/2611.25504"},{"title":"# Conditions for degradability of tripartite quantum states","url":"https://repository.hku.hk/bitstream/10722/195692/1/Content.pdf"},{"title":"This is the accepted manuscript made available via CHORUS. The article has been published as:","url":"https://link.aps.org/accepted/10.1103/PhysRevA.83.062338"},{"title":"Selfcomplementary quantum channels","url":"https://arxiv.org/pdf/1602.02140"},{"title":"The Failure of Simultaneous Quantum Typicality","url":"https://arxiv.org/pdf/2609.25726"},{"title":"Information theoretic treatment of tripartite systems and quantum channels","url":"https://arxiv.org/pdf/1006.4859"}]

The search didn't turn up a direct counterexample showing that no positive trace-preserving map can simulate all measurements for a pure tripartite state. It did surface related material on statistical morphisms and complementary channels.

- **Statistical morphisms in quantum comparison:** A 2026 arXiv paper defines a statistical morphism of a channel as a linear map under which every measurement on the environment can be matched by a measurement on the input side, with identical statistics for every input. It also treats the trace-preserving version as the one used in quantum comparison of experiments. A linear map is a statistical morphism of a channel if, for every POVM on E, there is a POVM on A giving the same statistics for every input state. This trace-preserving notion is used in quantum comparison of experiments. The same paper states a theorem that a Hermiticity-preserving, trace-preserving statistical morphism exists with N_E = L ∘ N_A. This is the closest match to your question, though the snippet doesn't say whether the result is a positive counterexample or a positive existence result.

- **Tripartite pure states and complementary channels:** Coles et al. work with a Holevo-type measure on pure tripartite states and draw consequences for complementary channels. For a pure tripartite state, the difference between the w-type information in b and c is independent of w. They also note that the adjoint maps of the complementary channels are generally not trace-preserving, so they are not quantum channels in general. The adjoints are not in general trace preserving, and so are not quantum channels.

- **Related degradability work:** Fung and Li give necessary and sufficient conditions for state degradability in tripartite pure states, which is a related but different property. State degradability is different from channel degradability, although the notion is similar.

To pin down the counterexample, I'd search for the specific arXiv paper behind the statistical-morphism theorem, or for "positive trace-preserving" with "measurement simulation" and "complementary channel."


````

### TOOL RESULT  2026-12-31T09:18:51

````
Web search results for query: "remotely preparable ensembles complementary marginals "positive trace-preserving" open question ensemble simulation Alimuddin Zambrano Acín December 2026"

Links: [{"title":"Remote Use of Quantum Machines in the Adversarial Scenario","url":"https://arxiv.org/pdf/2611.25504"},{"title":"[New problem] For complementary marginals, does exact simulation of remote ensembles force a positive trace-preserving map? · Issue #15715 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/15715"},{"title":"Remote Use of Quantum Machines in the Adversarial Scenario","url":"https://arxiv.org/html/2611.25504"},{"title":"Measurement Geometry and the Identifiability of Quantum Entanglement","url":"https://arxiv.org/pdf/2612.40278"},{"title":"Remote preparation of quantum states","url":"https://arxiv.org/html/quant-ph/0307100.pdf"},{"title":"Causal Consistency and Cost of Quantum Control","url":"https://arxiv.org/pdf/2611.28478"},{"title":"Rank and Range Criteria for Mixed-State Determination from Local Marginals","url":"https://arxiv.org/pdf/2608.24061"},{"title":"Entanglement witnesses from mutually unbiased measurements","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8626499/"},{"title":"arXiv:quant-ph/0307100v3 2 Jun 2004 Remote preparation of quantum states","url":"https://arxiv.org/pdf/quant-ph/0307100"}]

The search turned up one main source, and it leaves the question open.

- **The open question:** In arXiv 2611.25504 ("Remote Use of Quantum Machines in the Adversarial Scenario"), the authors note that a stronger separation is known for unrestricted statistical models, namely simulation with no positive trace-preserving (PTP) map at all. Whether that separation can occur between complementary marginals remains open.
- **Known partial result:** The paper's appendix builds complementary marginals of a pure state with dimensions 8, 4 and 4. For these, a PTP map exists, but no completely positive trace-preserving conversion does. Their example with dimensions (8,4,4) allows a positive trace-preserving map even though no completely positive trace-preserving conversion exists.
- **Formal statement:** A GitHub issue in the Physics Commons repository (#15715) poses the question as a formal open problem. It asks whether exact simulation of remote ensembles must come from a single positive trace-preserving map Q, such that applying Q to one marginal reproduces the other. It must certify all finite measurements and rule out every positive trace-preserving conversion. The issue is marked as an accepted proposal, which means it is posed but not answered.
- **Status:** I found no resolution of the question in these results. The arXiv paper is the primary reference, and the GitHub issue is the best place to check whether anyone has since answered it.


````

### TOOL CALL Bash  2026-12-31T09:18:55

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2605.15439 | cut -c1-1300 | head -50; $P 2605.15439 --grep "morphism" | cut -c1-400 | head -40

description:
Inspect a close 2026 paper on morphisms
````

### TOOL CALL Bash  2026-12-31T09:18:56

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 2612.40278 | cut -c1-900 | sed -n 1,12p; $P 2612.40278 --grep "positive map|morphism|complementary" | cut -c1-300 | head -12

description:
Inspect a December 2026 paper for overlap
````

### TOOL RESULT  2026-12-31T09:18:56

````
cache file: /PAPERS/2605.15439.txt (3309 lines)
# Additivity Results for the R\'enyi-2 Entanglement of Purification

arXiv:2605.15439 (fetched 2026-12-31)

## Abstract

We reformulate the Rényi entanglement of purification as a constrained minimum output Rényi entropy problem. Equivalently, for $p>1$, this formulation can be expressed in terms of a constrained maximal output Schatten $p$-norm. More precisely, for a completely positive map $\Omega:L(B')\to L(A)$, we consider the quantity $\upsilon_p(\Omega)$ defined by optimizing $\|(\Omega\otimes \mathrm{id}_E)(\sigma^{B'E})\|_p$ over all bipartite states $\sigma^{B'E}$ whose $B'$-marginal is maximally mixed. We focus on the case $p=2$. First, we compute $\upsilon_2$ for the transpose-depolarizing channel and prove that it is multiplicative under tensor powers. We then establish a general multiplicativity criterion: whenever a completely positive map $N:L(B')\to L(A)$ satisfies $N^{\dagger} \mathbin{\circ} N=a\,\mathrm{id}_A+b\,\mathrm{Tr}[\cdot]\,I_d$ for some constants $a,b\ge 0$, where $N^{\dagger}$ denotes the Hilbert-Schmidt adjoint of $N$, the quantity $\upsilon_2(N)$ is multiplicative under tensor powers. Examples of channels satisfying this criterion include the transpose-depolarizing channel, the depolarizing channel, and their respective complementary channels. Furthermore, we show that, for every completely positive map $\Omega$, multiplicativity of $\upsilon_p(\Omega)$ implies mult

Full text source: arxiv html

section headings:
   11: # Additivity Results for the Rényi-2 Entanglement of Purification
   29: ###### Abstract
   50: ## I Introduction and Problem Statement
  190: ## II Norm of $\upsilon_{2}(\Gamma_{t})$
  235: ###### Proposition 1 (Finite output reduction) .
  251: ###### Proof.
  349: ### II.1 Stating the norm in terms of Choi states
  359: ###### Proposition 2 .
  373: ###### Proof.
  419: ###### Remark 3 .
  437: ### II.2 Commuting the local maps and introducing a fixed seed operator
  464: #### II.2.1 Spectral decomposition of the seed operator $\tau_{AA^{\prime}}$
  486: ###### Definition 4 (Two invariant subspaces of $A\otimes A^{\prime}$) .
  500: ###### Lemma 5 (Orthogonal decomposition and dimensions) .
  514: ###### Proof.
  532: ###### Lemma 6 (Spectrum of $\Pi_{AA^{\prime}}$) .
  540: ###### Proof.
  546: ###### Proposition 7 (Spectral decomposition of $\tau_{AA^{\prime}}$) .
  560: ###### Proof.
  582: ### II.3 Explicit lower bounds
  592: ###### Lemma 8 (Closed form for $\|\tau_{AA^{\prime}}\|_{p}$) .
  608: ###### Proof.
  613: ###### Lemma 9 (Pure state constant output channel) .
  627: ###### Proof.
  653: ###### Proposition 10 (Two explicit lower bounds) .
  663: ###### Proof.
  710: ### II.4 Explicit upper bound
  714: ###### Lemma 11 (A purity identity for $\|(\Gamma_{t}\otimes{\operatorname{id}}_{B})(\sigma_{AB})\|_{2}^{2}$) .
  722: ###### Proof.
  773: ###### Lemma 12 (A two party purity inequality) .
  781: ###### Proof.
  831: ###### Corollary 13 (A purity tradeoff on $\mathcal{F}_{d}$) .
  839: ###### Proof.
  859: ###### Theorem 14 (Closed form for $\upsilon_{2}(\Gamma_{t})$) .
  873: ###### Proof.
  976: ###### Remark 15 (A simplification for $d\geq 3$) .
  984: ###### Proof.
 1037: ## III Multiplicativity of $\upsilon_{2}(\Gamma)$
  139: Equivalently, using the Choi-Jamiołkowski isomorphism, this quantity can be expressed as
  231: Then $\Lambda_{\sigma}$ is CPTP and satisfies $({\operatorname{id}}\otimes\Lambda_{\sigma})(\Phi_{d})=\sigma_{AB}$. This is the Choi isomorphism in the normalization convention.
````

### TOOL CALL Bash  2026-12-31T09:18:57

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1409.5658 --lines 60-240 | cut -c1-400 | head -120

description:
Read Matsumoto's example
````

### TOOL RESULT  2026-12-31T09:18:57

````
cache file: /PAPERS/2612.40278.txt (2573 lines)
# Measurement Geometry and the Identifiability of Quantum Entanglement

arXiv:2612.40278 (fetched 2026-12-31)

## Abstract

Entanglement is encoded in correlations whose accessibility depends on the geometry of the measurement, while their relevance depends on the target bipartition. We establish a geometric obstruction to entanglement identification: distinct states can have different entanglement across a fixed cut yet identical reduced states on every straight line, even when arbitrary joint measurements are allowed along each line. This obstruction extends to any fixed number of lines per copy. For specified dynamics, connected local coherences yield a controlled short-time prediction of entanglement growth, while overlapping boundary interactions generate correlations that limit its validity at longer times. For a known input acted on by an otherwise unknown local quantum channel, we derive a necessary and sufficient condition for identifying regional purity in terms of accessible and target-relevant cor

Full text source: arxiv html

section headings:
````

### TOOL RESULT  2026-12-31T09:18:57

````
60: mesurement $\left\{M_{d}^{\prime}\right\}_{d\in\mathcal{D}}$ such that
   61: 
   62: $\sum_{d\in\mathcal{D}}l_{\theta}\left(d\right)\mathrm{tr}\,M_{d}^{\prime}\,\rho_{\theta}\leq\sum_{d\in\mathcal{D}}l_{\theta}\left(d\right)\mathrm{tr}\,M_{d}\,\sigma_{\theta},,\,\forall\theta\in\Theta.$
   63: 
   64: Another version is to consider the full quantum task. Consider a Hilbert space
   65: $\mathcal{H}_{D}$ as an quantum analogue of decision space, and an operator
   66: $L_{\theta}$ in $\mathcal{H}_{D}$ defining the loss. A decision rule is a
   67: completely positive trace preserving (CPTP) map $\Lambda$ to operators on
   68: $\mathcal{H}_{D}$ . Then we write
   69: 
   70: $\left\{\rho_{\theta}\right\}_{\theta\in\Theta}\geq^{q}\left\{\sigma_{\theta}\right\}_{\theta\in\Theta}\,$
   71: 
   72: if and only if the following is true for all $\mathcal{H}_{D}$ and $\left\{L_{\theta}\right\}_{\theta\in\Theta}$: for any CPTP map $\Lambda$ there is a
   73: CPTP map $\Lambda^{\prime}$ such that
   74: 
   75: $\mathrm{tr}\,L_{\theta}\Lambda^{\prime}\left(\rho_{\theta}\right)\leq\mathrm{tr}\,L_{\theta}\Lambda\left(\sigma_{\theta}\right),\,\forall\theta\in\Theta.$
   76: 
   77: (Here, the loss measure is linear in the state. But, use of bounded and
   78: continuous functionals of the state over $\mathcal{H}_{D}$ does not change the
   79: definition of $\geq^{q}$ at all [ 4 ] .)
   80: 
   81: ”$\geq^{q}$” holds if and only if there is a CPTP map $\Gamma$ such
   82: that  [ 3 ] [ 4 ]
   83: 
   84: $\Gamma\left(\rho_{\theta}\right)=\sigma_{\theta},\,\theta\in\Theta.$
   85: 
   86: (1)
   87: 
   88: Meantime, if there is positive trace preserving $\Gamma$ with above relation
   89: exists, then ”$\geq^{c}$” holds obviously. A natural question is whether this
   90: is necessary. In this paper, we answer the question negatively by giving a
   91: couter example.
   92: 
   93: Let $\Theta=\left\{0,1\right\}$, and consider the following condition,
   94: 
   95: $\left\|\rho_{0}-t\rho_{1}\right\|_{1}\geq\left\|\sigma_{0}-t\,\sigma_{1}\right\|_{1},\,\forall t\geq 0,$
   96: 
   97: (2)
   98: 
   99: where $\left\|A\right\|_{1}:=\mathrm{tr}\,\sqrt{A^{\dagger}A}$. If
  100: $g\left(x\right)$ is a real valued function, $\left\|g\right\|_{1}:=\sum_{x}\left|g\left(x\right)\right|$.
  101: 
  102: We use the following lemma. This is not new [ 2 ] [ 4 ] , but the proof is stated for completeness.
  103: 
  104: ###### Lemma 1
  105: 
  106: [ 2 ] [ 4 ] Suppose $\left[\rho_{0},\rho_{1}\right]=0$. Then, $\left\{\rho_{\theta}\right\}_{\theta\in\Theta}\mathcal{\geq}^{c}\left\{\sigma_{\theta}\right\}_{\theta\in\Theta}$ if
  107: and only if ( 2 ) holds.
  108: 
  109: Proof. Let $q_{\theta}^{M}\left(x\right):=\mathrm{tr}\,\sigma_{\theta}M_{x}$,
  110: where $M=\left\{M_{x}\right\}$ is a POVM, $M_{x}\geq 0$, $\sum_{x}M_{x}=\mathbf{1}$. Then, by definition, $\left\{\rho_{\theta}\right\}_{\theta\in\Theta}\mathcal{\geq}^{c}\left\{\sigma_{\theta}\right\}_{\theta\in\Theta}$ if and only if
  111: 
  112: $\,\,\left\{\rho_{\theta}\right\}_{\theta\in\Theta}\geq\left\{q_{\theta}^{M}\right\}_{\theta\in\Theta},\forall M.\,$
  113: 
  114: This is equivalent to [ 6 ]
  115: 
  116: $\,\left\|\rho_{0}-t\rho_{1}\right\|_{1}\geq\left\|q_{0}^{M}-tq_{1}^{M}\right\|_{1},\,\forall M\,,\,\forall t\geq 0.\,$
  117: 
  118: Therefore, since
  119: 
  120: $\,\max_{M}\left\|q_{0}^{M}-tq_{1}^{M}\right\|_{1}=\left\|\sigma_{0}-t\sigma_{1}\right\|_{1},$
  121: 
  122: we have the assertion.
  123: 
  124: Below, we give an example such that $\left\{\rho_{\theta}\right\}_{\theta\in\Theta}\mathcal{\geq}^{c}\left\{\sigma_{\theta}\right\}_{\theta\in\Theta}$ but there is no trace preserving positive map $\Gamma$
  125: with ( 1 ). The example is given as follows. Let
  126: 
  127: $\displaystyle\rho_{0}$
  128: $\displaystyle=\left[\begin{array}[c]{ccc}\alpha&&\\
  129: &0&\\
  130: &&1-\alpha\end{array}\right],\rho_{1}=\left[\begin{array}[c]{ccc}0&&\\
  131: &\alpha&\\
  
[... 2215 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:20:53

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact checks for the counterexample family Psi_p on A=C^4, B=C^2, E=C^4.

Run: python3 -I verify.py      (needs sympy, about half a minute)

All arithmetic is exact. Part of it runs in the field Q(sqrt2, i) (class Z below),
the identities with free parameters run in sympy. No floating point is used.

Bases. A: e0=|00>, e1=psi+=(|01>+|10>)/sqrt2, e2=|11>, e3=flag.
       E: g0,g1 = basis of E1,  g2,g3 = basis of E2.   B: |0>,|1>.
"""
import random
import sys
from fractions import Fraction as Fr
import sympy as sp

# ---------------------------------------------------------------- field Q(sqrt2,i)


class Z:
    """(a + b sqrt2) + i (c + d sqrt2) with rational a,b,c,d."""
    __slots__ = ("a", "b", "c", "d")

    def __init__(s, a=0, b=0, c=0, d=0):
        s.a, s.b, s.c, s.d = a, b, c, d

    def __add__(s, o):
        return Z(s.a + o.a, s.b + o.b, s.c + o.c, s.d + o.d)

    def __sub__(s, o):
        return Z(s.a - o.a, s.b - o.b, s.c - o.c, s.d - o.d)

    def __mul__(s, o):
        def m(x, y, u, v):
            return x * u + 2 * y * v, x * v + y * u
        r1, r2 = m(s.a, s.b, o.a, o.b)
        t1, t2 = m(s.c, s.d, o.c, o.d)
        i1, i2 = m(s.a, s.b, o.c, o.d)
        j1, j2 = m(s.c, s.d, o.a, o.b)
        return Z(r1 - t1, r2 - t2, i1 + j1, i2 + j2)

    def conj(s):
        return Z(s.a, s.b, -s.c, -s.d)

    def zero(s):
        return s.a == 0 and s.b == 0 and s.c == 0 and s.d == 0

    def real(s):
        return s.c == 0 and s.d == 0

    def sign(s):
        """exact sign of a real element a + b sqrt2"""
        assert s.real()
        a, b = s.a, s.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        big = a * a - 2 * b * b          # never 0 here, sqrt2 is irrational
        return (1 if big > 0 else -1) if a > 0 else (1 if big < 0 else -1)

    def inv(s):
        """inverse of a nonzero real element"""
        assert s.real() and not s.zero()
        n = Fr(s.a * s.a - 2 * s.b * s.b)
        return Z(s.a / n, -s.b / n)


O, ONE = Z(), Z(Fr(1))
R2 = Z(0, Fr(1, 2))                      # 1/sqrt2


def q(x):
    return Z(Fr(x))


def zeros(n, m=None):
    return [[O] * (m or n) for _ in range(n)]


def eye(n):
    return [[ONE if i == j else O for j in range(n)] for i in range(n)]


def add(*Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = [[x + y for x, y in zip(r, s)] for r, s in zip(out, M)]
    return out


def sc(c, M):
    c = c if isinstance(c, Z) else q(c)
    return [[c * x for x in r] for r in M]


def sub(M, N):
    return add(M, sc(-1, N))


def mul(M, N):
    out = zeros(len(M), len(N[0]))
    for i, r in enumerate(M):
        for k, x in enumerate(r):
            if not x.zero():
                for j, y in enumerate(N[k]):
                    if not y.zero():
                        out[i][j] = out[i][j] + x * y
    return out


def tr(M):
    t = O
    for i in range(len(M)):
        t = t + M[i][i]
    return t


def trmul(M, N):
    t = O
    for i, r in enumerate(M):
        for k, x in enumerate(r):
            if not x.zero() and not N[k][i].zero():
                t = t + x * N[k][i]
    return t


def outer(v, w=None):
    w = v if w is None else w
    return [[x * y.conj() for y in w] for x in v]


def kron(M, N):
    return [[x * y for x in r for y in s] for r in M for s in N]


def dsum(M, N):
    n, m = len(M), len(N)
    out = zeros(n + m)
    for i in range(n):
        for j in range(n):
            out[i][j] = M[i][j]
    for i in range(m):
        for j in range(m):
            out[n + i][n + j] = N[i][j]
    return out


def is0(M):
    return all(x.zero() for r in M for x in r)


def eq(M, N):
    return is0(sub(M, N))


def psd(M):
    """exact test of positive semidefiniteness by symmetric elimination"""
    n = len(M)
    M = [list(r) for r in M]
    for i in range(n):
        for j in range(n):
            if not (M[i][j] - M[j][i].conj()).zero():
                return False
    for k in range(n):
        s = M[k][k].sign()
        if s < 0:
            return False
        if s == 0:
            if any(not M[k][j].zero() for j in range(k, n)):
                return False
            continue
        iv = M[k][k].inv()
        for i in range(k + 1, n):
            if M[i][k].zero():
                continue
            f = M[i][k] * iv
            for j in range(k + 1, n):
                M[i][j] = M[i][j] - f * M[k][j]
    return True


def rank_one_pieces(F):
    """2x2 psd F = sum of |w><w|/d with w over the field: list of (1/d, w)"""
    out = []
    a, b, c, d = F[0][0], F[0][1], F[1][0], F[1][1]
    if a.sign() > 0:
        out.append((a.inv(), [a, c]))
        d = d - c * b * a.inv()
    if d.sign() > 0:
        out.append((d.inv(), [O, d]))
    return out


# ---------------------------------------------------------------- the model

def state34():
    """the vector Psi_{3/4}, indexed [a][e][b]. Entries in Q(sqrt2)."""
    P = [[[O, O] for _ in range(4)] for _ in range(4)]
    h, s = q(Fr(1, 2)), Z(0, Fr(1, 4))   # 1/2 and 1/sqrt8 = sqrt2/4
    m = q(-1)
    P[0][1][0] = h                       # |00>|1>|0>
    P[1][0][0] = m * s                   # psi+ |0>|0>
    P[1][1][1] = s                       # psi+ |1>|1>
    P[2][0][1] = m * h                   # |11>|0>|1>
    P[3][2][0] = s                       # flag, E2 copy of B
    P[3][3][1] = s
    return P


def marginals(P):
    """rho_AB (order A,B) and rho_EB (order E,B) of a real or complex array P[a][e][b]"""
    rab, reb = zeros(8), zeros(8)
    for a in range(4):
        for b in range(2):
            for a2 in range(4):
                for b2 in range(2):
                    t = O
                    for e in range(4):
                        t = t + P[a][e][b] * P[a2][e][b2].conj()
                    rab[2 * a + b][2 * a2 + b2] = t
    for e in range(4):
        for b in range(2):
            for e2 in range(4):
                for b2 in range(2):
                    t = O
                    for a in range(4):
                        t = t + P[a][e][b] * P[a][e2][b2].conj()
                    reb[2 * e + b][2 * e2 + b2] = t
    return rab, reb


def branch_marginals():
    """marginals of the two unit branch vectors, so that rho(p) = p rho1 + (1-p) rho2"""
    P = state34()
    P1 = [[[x if a < 3 else O for x in P[a][e]] for e in range(4)] for a in range(4)]
    P2 = [[[x if a == 3 else O for x in P[a][e]] for e in range(4)] for a in range(4)]
    a1, e1 = marginals(P1)
    a2, e2 = marginals(P2)
    return (sc(Fr(4, 3), a1), sc(4, a2)), (sc(Fr(4, 3), e1), sc(4, e2))


BR_A, BR_E = branch_marginals()


def rho(p):
    p = Fr(p)
    return (add(sc(p, BR_A[0]), sc(1 - p, BR_A[1])),
            add(sc(p, BR_E[0]), sc(1 - p, BR_E[1])))


def cond(M, r):
    """Tr_X[(M x I_B) r_XB], a 2x2 matrix on B"""
    out = zeros(2)
    for b in range(2):
        for b2 in range(2):
            t = O
            for x in range(4):
                for y in range(4):
                    if not M[x][y].zero():
                        t = t + M[x][y] * r[2 * y + b][2 * x + b2]
            out[b][b2] = t
    return out


SIG = [[[O, ONE], [ONE, O]],
       [[O, Z(0, 0, Fr(-1))], [Z(0, 0, Fr(1)), O]],
       [[ONE, O], [O, q(-1)]]]
JJ = [[[O, R2, O], [R2, O, R2], [O, R2, O]],
      [[O, Z(0, 0, 0, Fr(-1, 2)), O], [Z(0, 0, 0, Fr(1, 2)), O, Z(0, 0, 0, Fr(-1, 2))],
       [O, Z(0, 0, 0, Fr(1, 2)), O]],
      [[ONE, O, O], [O, O, O], [O, O, q(-1)]]]


def sq(w):
    """w x w in the basis |00>, psi+, |11> (unnormalised w allowed)"""
    return [w[0] * w[0], Z(0, Fr(1)) * w[0] * w[1], w[1] * w[1]]


def norm2(w):
    return w[0] * w[0].conj() + w[1] * w[1].conj()


def simulator(F, p, kappa=None):
    """the simulator of the proof, applied to a list F of 4x4 psd matrices"""
    p = Fr(p)
    k = 3 * (1 - p) / (2 * p) if kappa is None else kappa
    Sx = []
    for f in F:
        S = zeros(3)
        for c, w in rank_one_pieces([r[2:] for r in f[2:]]):
            S = add(S, sc(c * norm2(w).inv(), outer(sq(w))))
        Sx.append(S)
    S = add(*Sx)
    out = []
    for f, s in zip(F, Sx):
        f1 = [r[:2] for r in f[:2]]
        half = tr(f1) * q(Fr(1, 2))
        X = add(sc(k, s), sc(half, sub(eye(3), sc(k, S))))
        for sg, j in zip(SIG, JJ):
            X = add(X, sc(trmul(f1, sg) * q(Fr(-1, 4)), j))
        out.append(dsum(X, [[half]]))
    return out, S


def rnd_psd(rng, n, rank):
    M = zeros(n)
    for _ in range(rank):
        v = [Z(Fr(rng.randint(-4, 4)), 0, Fr(rng.randint(-4, 4))) for _ in range(n)]
        M = add(M, outer(v))
    return M


def rnd_povm(rng, m, kind):
    """exact rational POVM on C^4 with m outcomes, sum exactly the identity"""
    G = []
    for x in range(m - 1):
        if kind == "block":
            z = zeros(2)
            r = rnd_psd(rng, 2, 1)
            G.append(dsum(r, z) if x % 2 else dsum(z, r))
        else:
            G.append(rnd_psd(rng, 4, rng.randint(1, 2)))
    t = tr(add(*G)).a + 1                 # trace bounds the largest eigenvalue
    G = [sc(1 / Fr(t), g) for g in G]
    return G + [sub(eye(4), add(*G))]


def good_simulation(F, M, p):
    ra, re = rho(p)
    return (eq(add(*M), eye(4)), all(psd(m) for m in M),
            all(eq(cond(m, ra), cond(f, re)) for f, m in zip(F, M)))


def six():
    """the six axis states as (n, -n), each a unit vector over Q(sqrt2,i)"""
    i2 = Z(0, 0, 0, Fr(1, 2))
    mi2 = Z(0, 0, 0, Fr(-1, 2))
    mr = Z(0, Fr(-1, 2))
    pairs = [([ONE, O], [O, ONE]), ([R2, R2], [R2, mr]), ([R2, i2], [R2, mi2])]
    return pairs + [(b, a) for a, b in pairs]


# ---------------------------------------------------------------- symbolic model
p, a = sp.symbols("p a", positive=True)
HALF = sp.Rational(1, 2)
sJ = [sp.Matrix(3, 3, lambda i, j: sp.sympify(0))] * 3
sJ = [sp.Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / sp.sqrt(2),
      sp.Matrix([[0, -sp.I, 0], [sp.I, 0, -sp.I], [0, sp.I, 0]]) / sp.sqrt(2),
      sp.diag(1, 0, -1)]
sS = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]


def Kraus():
    """V|t> as 4x4 arrays V[t][a,e]"""
    V = [sp.zeros(4, 4), sp.zeros(4, 4)]
    V[0][0, 1] = sp.sqrt(p * sp.Rational(2, 3))
    V[0][1, 0] = -sp.sqrt(p / 3)
    V[0][3, 2] = sp.sqrt(1 - p)
    V[1][1, 1] = sp.sqrt(p / 3)
    V[1][2, 0] = -sp.sqrt(p * sp.Rational(2, 3))
    V[1][3, 3] = sp.sqrt(1 - p)
    return V


SV = Kraus()


def NAs(X):
    """adjoint of N_A: entries <s| V^*(X x I_E) V |t>"""
    return sp.Matrix(2, 2, lambda s, t: sp.expand((SV[s].H * X * SV[t]).trace()))


def NEs(F):
    return sp.Matrix(2, 2, lambda s, t: sp.expand((SV[s].conjugate() * F * SV[t].T).trace()))


def ds(X, y):
    return sp.diag(X, y)


def z0(M):
    return all(sp.simplify(sp.expand(x)) == 0 for x in M)


# ---------------------------------------------------------------- the claims

def claim1():
    P = state34()
    ra, re = rho(Fr(3, 4))
    ra2, re2 = marginals(P)
    ok = eq(ra, ra2) and eq(re, re2) and tr(ra).a == 1 and tr(ra).b == 0
    rb = cond(eye(4), ra)
    ok &= eq(rb, sc(Fr(1, 2), eye(2)))
    # the symbolic isometry gives the same marginals for every p (as identities in p)
    for (r, N) in ((0, "A"), (1, "E")):
        for x in range(4):
            for y in range(4):
                U = sp.zeros(4, 4)
                U[y, x] = 1              # tr[U .] picks the entry (x,y)
                L = NAs(U) if N == "A" else NEs(U)
                for s in range(2):
                    for t in range(2):
                        br = (BR_A, BR_E)[r]
                        c = [br[k][2 * x + t][2 * y + s] for k in (0, 1)]
                        val = sum(w * (sp.Rational(u.a) + sp.sqrt(2) * sp.Rational(u.b)
                                       + sp.I * (sp.Rational(u.c) + sp.sqrt(2) * sp.Rational(u.d)))
                                  for w, u in zip((p, 1 - p), c))
                        ok &= sp.simplify(sp.expand(L[s, t] / 2 - val)) == 0
    # adjoint formulas for all p
    ok &= z0(NAs(ds(sp.eye(3), 0)) - p * sp.eye(2))
    ok &= z0(NAs(ds(sp.zeros(3), 1)) - (1 - p) * sp.eye(2))
    for j, s in zip(sJ, sS):
        ok &= z0(NAs(ds(j, 0)) - p * sp.Rational(2, 3) * s)
    f = sp.Matrix(4, 4, sp.symbols("f:16"))
    f1, f2 = f[:2, :2], f[2:, 2:]
    want = p * (f1.trace() * HALF * sp.eye(2)
                - sum(((f1 * s).trace() * s for s in sS), sp.zeros(2)) / 6) + (1 - p) * f2
    ok &= z0(NEs(f) - want)
    return bool(ok), "Psi_p has the stated marginals, rho_B=I/2, adjoint maps N_A*, N_E* as in Lemma 1"


def claim2():
    ok = True
    # identities used by the proof, free parameters symbolic (c = conjugate of w)
    w0, w1, c0, c1 = sp.symbols("w0 w1 c0 c1")
    ww = sp.Matrix([w0**2, sp.sqrt(2) * w0 * w1, w1**2])
    cc = sp.Matrix([[c0**2, sp.sqrt(2) * c0 * c1, c1**2]])
    n2 = w0 * c0 + w1 * c1
    P1 = sp.Matrix([w0, w1]) * sp.Matrix([[c0, c1]])
    ok &= z0(NAs(ds(ww * cc, 0)) - sp.Rational(2, 3) * p * n2 * P1)
    J2 = sp.Matrix([[1, 0, 0], [0, 1 / sp.sqrt(2), 0], [0, 1 / sp.sqrt(2), 0], [0, 0, 1]])
    perp = sp.Matrix([-c1, c0]) * sp.Matrix([[-w1, w0]])
    kr = sp.kronecker_product
    ok &= z0(n2 * kr(P1, sp.eye(2)) - J2 * ww * cc * J2.T - kr(P1, perp))
    m = sp.symbols("m1:4", real=True)
    lam = sp.symbols("lam")
    mj = sum((mi * j for mi, j in zip(m, sJ)), sp.zeros(3))
    ok &= sp.simplify(sp.expand((lam * sp.eye(3) - mj).det()
                                - lam * (lam**2 - sum(x * x for x in m)))) == 0
    # matching identity, F1 = (t + tm.sigma)/2, F2 = |w><w| (linear in the pieces)
    t = sp.symbols("t")
    kap = 3 * (1 - p) / (2 * p)
    F1 = (t * sp.eye(2) + sum((mi * s for mi, s in zip(m, sS)), sp.zeros(2))) / 2
    left = (NAs(ds(kap * ww * cc / n2 + t / 2 * sp.eye(3) - mj / 4, t / 2))
            - t / 2 * kap * p * sp.Rational(2, 3) * sp.eye(2))
    ok &= z0(left - NEs(sp.diag(F1, P1)))
    ok_sym = bool(ok)
    # exact random POVMs, tested on the marginals themselves
    rng = random.Random(91561)
    cnt = 0
    for pv in (Fr(3, 4), Fr(4, 5), Fr(9, 10), Fr(99, 100)):
        for kind in ("generic", "block"):
            for m_ in (2, 4, 7, 16):
                F = rnd_povm(rng, m_, kind)
                assert all(psd(x) for x in F) and eq(add(*F), eye(4))
                M, S = simulator(F, pv)
                ok &= all(good_simulation(F, M, pv)) and psd(sub(eye(3), S))
                cnt += 1
    F = four()
    M, S = simulator(F, Fr(3, 4))
    ok &= all(good_simulation(F, M, Fr(3, 4)))
    return bool(ok), ("the identities behind the simulator hold for all p and F (symbolic: %s), and it is "
                      "exact on %d rational POVMs with p>=3/4 (all POVMs: proof.md, Theorem 1)"
                      % (ok_sym, cnt + 1))


def four():
    """the POVM |0><0| and |1><1| on E2, |0><0| and |1><1| on E1"""
    u = [outer([ONE, O]), outer([O, ONE])]
    z = zeros(2)
    return [dsum(z, u[0]), dsum(z, u[1]), dsum(u[0], z), dsum(u[1], z)]


def claim3():
    """identities that force kappa <= 1/2 for the four-outcome POVM"""
    kap = 3 * (1 - p) / (2 * p)
    x = sp.Matrix(4, 4, sp.symbols("x:16"))
    N = NAs(x)
    ok = sp.simplify(sp.expand(N[1, 1] - p * (2 * x[2, 2] + x[1, 1]) / 3 - (1 - p) * x[3, 3])) == 0
    ok &= sp.simplify(sp.expand(N[0, 0] - p * (2 * x[0, 0] + x[1, 1]) / 3 - (1 - p) * x[3, 3])) == 0
    E = lambda i: sp.diag(*[1 if j == i else 0 for j in range(4)])
    ok &= z0(NEs(E(2)) - (1 - p) * sp.diag(1, 0)) and z0(NEs(E(3)) - (1 - p) * sp.diag(0, 1))
    D = NEs(E(0))
    ok &= sp.simplify(D[0, 0] - D[1, 1] + p / 3) == 0
    # M1 = kappa e0, M2 = kappa e2, so M3 has (e2,e2) entry minus (e0,e0) entry = 1/2
    ok &= sp.simplify(p * sp.Rational(2, 3) * kap - (1 - p)) == 0
    ok &= sp.simplify(kap - HALF - (3 - 4 * p) / (2 * p)) == 0
    return bool(ok), ("the entries of M1, M2, M3 forced by the four-outcome POVM give kappa<=1/2, "
                      "that is p>=3/4 (deduction: proof.md, Theorem 2)")


def phi_parts():
    f = [O] * 8
    f[4] = R2                            # E2 index 2, B 0
    f[7] = R2                            # E2 index 3, B 1
    P2 = zeros(8)
    for i in range(4, 8):
        P2[i][i] = ONE
    return outer(f), P2


def claim4():
    Phi, P2 = phi_parts()
    K = sub(sc(Fr(3, 4), P2), Phi)
    ok = True
    z = zeros(2)
    # both sides are affine in p, so p=0 and p=1 prove the identity for every p.
    # Q = X -> tr[|u><v| X] |e><f| runs over a basis of all linear maps L(A)->L(E).
    for pv in (Fr(0), Fr(1)):
        ra, _ = rho(pv)
        dirs = []
        for n, nm in six():
            s = add(sc(pv, dsum(outer(sq(nm)), [[O]])),
                    sc(1 - pv, dsum(zeros(3), [[ONE]])))
            dirs.append((s, dsum(z, outer(n))))
        for u in range(4):
            for v in range(4):
                U = zeros(4)
                U[u][v] = ONE
                cB = cond(U, ra)
                val = [trmul(U, s) for s, _ in dirs]
                for e in range(4):
                    for f in range(4):
                        W = zeros(4)
                        W[e][f] = ONE
                        lhs = trmul(kron(W, cB), K)
                        rhs = O
                        for c, (_, n) in zip(val, dirs):
                            rhs = rhs + c * n[f][e]
                        ok &= (lhs - rhs * q(Fr(1, 6))).zero()
    # rho_EB violates the inequality by (1-p)/4, checked at two p (affine in p)
    for pv in (Fr(0), Fr(1)):
        _, re = rho(pv)
        ok &= (trmul(re, K) - q(-(1 - pv) / 4)).zero()
    # spectrum: 0 <= Phi - (3/4)P2 + 3/4 <= 1
    T = sub(sc(Fr(3, 4), eye(8)), K)
    ok &= psd(T) and psd(sub(eye(8), T))
    return bool(ok), ("exact identity 3/4 tr(omega P)-<Phi|omega|Phi> = average of six terms tr[n Q(s_n)] for every "
                      "linear Q, and rho_EB gives -(1-p)/4 (so no PTP map, distance >= (1-p)/4: proof.md, Theorem 3)")


def claim5():
    a0 = (1 - p) / (2 * p)
    f = sp.Matrix(4, 4, sp.symbols("f:16"))

    def Qs(F, a_):
        F1, F2 = F[:2, :2], F[2:, 2:]
        X = (a_ * F2.trace() + (HALF - a_) * F1.trace()) * sp.eye(3)
        for s, j in zip(sS, sJ):
            X += (a_ * (F2 * s).trace() - (F1 * s).trace() / 4) * j
        return ds(X, F1.trace() / 2)

    ok = z0(Qs(sp.eye(4), a) - sp.eye(4))
    F1, F2 = f[:2, :2], f[2:, 2:]
    # output: exact on E1, shrunk Bloch vector (factor 2/3) on E2
    sh = (F2.trace() * sp.eye(2)
          + sp.Rational(2, 3) * sum(((F2 * s).trace() * s for s in sS), sp.zeros(2))) / 2
    ok &= z0(NAs(Qs(f, a0)) - NEs(sp.diag(F1, sp.zeros(2))) - (1 - p) * sh)
    # difference on E2 x B at weight one: (P2-Phi)/12 - Phi/4, orthogonal positive parts
    Phi, P2 = phi_parts()
    om = zeros(8)
    for e in range(2):
        for g in range(2):
            W = sp.zeros(2)
            W[g, e] = 1
            H = (W.trace() * sp.eye(2)
                 + sp.Rational(2, 3) * sum(((W * s).trace() * s for s in sS), sp.zeros(2))) / 2
            H = H.applyfunc(sp.expand)
            for b in range(2):
                for b2 in range(2):      # <s|H|t> = tr[W N(|t><s|)], factor 1/2 from rho_B
                    x = H[b2, b] / 2
                    re_, im_ = x.as_real_imag()
                    om[4 + 2 * e + b][4 + 2 * g + b2] = Z(Fr(int(re_.p), int(re_.q)), 0,
                                                         Fr(int(im_.p), int(im_.q)))
    dlt = sub(om, Phi)
    pos, neg = sc(Fr(1, 12), sub(P2, Phi)), sc(Fr(1, 4), Phi)
    ok &= eq(dlt, sub(pos, neg)) and is0(mul(pos, neg)) and psd(pos) and psd(neg)
    ok &= (tr(pos) - q(Fr(1, 4))).zero() and (tr(neg) - q(Fr(1, 4))).zero()
    # positivity margin (1/2-a0)-1/4 is nonnegative exactly for p >= 2/3
    ok &= sp.simplify(HALF - a0 - sp.Rational(1, 4) - (3 * p - 2) / (4 * p)) == 0
    return bool(ok), ("the explicit map Q0 is unital in the adjoint and misses rho_EB by trace distance exactly "
                      "(1-p)/4 (positivity for p>=2/3: proof.md, Theorem 4)")


def controls():
    """wrong inputs that must fail"""
    res = []
    F = four()
    M, _ = simulator(F, Fr(7, 10))
    g = good_simulation(F, M, Fr(7, 10))
    res.append(("simulator at p=7/10 loses positivity", g[0] and g[2] and not g[1]))
    M, _ = simulator(F, Fr(4, 5), kappa=Fr(1, 3))     # right value is 3/8
    res.append(("wrong kappa breaks the matching", not good_simulation(F, M, Fr(4, 5))[2]))
    M, _ = simulator(F, Fr(4, 5))
    M[0], M[1] = M[1], M[0]
    res.append(("swapped outcomes break the matching", not good_simulation(F, M, Fr(4, 5))[2]))
    res.append(("psd test rejects an indefinite matrix",
                not psd([[ONE, Z(0, Fr(1))], [Z(0, Fr(1)), ONE]])))
    return res


def main():
    good = True
    for i, c in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        ok, text = c()
        good &= ok
        print("CLAIM %d: %s  %s" % (i, "PASS" if ok else "FAIL", text), flush=True)
    for text, ok in controls():
        good &= ok
        print("CONTROL: %s  %s" % ("PASS" if ok else "FAIL", text))
    print("ALL PASS" if good else "SOME CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
E
sed -i '/^sJ = \[sp.Matrix(3, 3, lambda/d' out/verify.py
cat > out/src/random_test.py <<'E'
"""Floating point test, shares no code with verify.py or the proof.

python3 -I random_test.py
1. builds Psi_p from Clebsch-Gordan data in C^2 x C^2 (not in the Sym basis),
2. least-squares + alternating projection search for ANY simulating POVM of random POVMs on E at p=0.75,
   and of the four-outcome POVM at p=0.75 and p=0.70 (no simulator formula used),
3. random positive trace-preserving maps: checks <Phi|w|Phi> <= 3/4 tr(w P2).
"""
import numpy as np
rng = np.random.default_rng(5)
k = np.eye(2)


def model(p):
    s = np.zeros((5, 4, 2))              # A inside C^2xC^2 + C
    c = np.sqrt(p / 6)
    kk = lambda i, j: np.kron(k[i], k[j])
    v0 = 2 * np.outer(kk(0, 0), k[1]) - np.outer(kk(0, 1) + kk(1, 0), k[0])
    v1 = np.outer(kk(0, 1) + kk(1, 0), k[1]) - 2 * np.outer(kk(1, 1), k[0])
    s[:4, :2, 0], s[:4, :2, 1] = c * v0, c * v1
    s[4, 2, 0] = s[4, 3, 1] = np.sqrt(1 - p)
    s /= np.sqrt(2)
    B = np.zeros((5, 4))
    B[0, 0] = B[3, 2] = B[4, 3] = 1
    B[1, 1] = B[2, 1] = np.sqrt(.5)
    s = np.einsum('xa,xeb->aeb', B, s)
    assert abs((s**2).sum() - 1) < 1e-12
    return np.einsum('aeb,ced->abcd', s, s), np.einsum('aeb,afd->ebfd', s, s)


def povm(m, d=4):
    G = [rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r)) for r in rng.integers(1, 3, m)]
    G = [g @ g.conj().T for g in G]
    w, U = np.linalg.eigh(sum(G))
    R = (U / np.sqrt(w)) @ U.conj().T
    return np.array([R @ g @ R for g in G])


def search(F, p, it):
    """Dykstra between {matching, sum = I} and the psd cone. Returns the final least eigenvalue."""
    ra, re = model(p)
    m = len(F)
    T = np.einsum('xyz,zbyd->xbd', F, re).reshape(m, 4)
    L = np.einsum('zbyd->bdyz', ra).reshape(4, 16)       # M (y,z) -> cond
    A = np.vstack([np.kron(np.eye(m), L), np.kron(np.ones((1, m)), np.eye(16))])
    b = np.concatenate([T.ravel(), np.eye(4).ravel()])
    Ai = np.linalg.pinv(A)
    x = Ai @ b
    P = Ai @ A
    x0 = x.copy()
    q = np.zeros_like(x)
    for _ in range(it):
        y = (x + q).reshape(m, 4, 4)
        y = (y + y.conj().transpose(0, 2, 1)) / 2
        w, U = np.linalg.eigh(y)
        z = np.einsum('xij,xj,xkj->xik', U, np.clip(w, 0, None), U.conj()).ravel()
        q = x + q - z
        x = z - P @ z + x0
    y = x.reshape(m, 4, 4)
    return np.linalg.norm(A @ x - b), np.linalg.eigvalsh((y + y.conj().transpose(0, 2, 1)) / 2).min()


def rand_ptp():
    """mixture of a channel and a channel after transposition, both random, biased to pure outputs"""
    out = []
    for _ in range(2):
        r = rng.integers(1, 5)
        K = rng.normal(size=(r, 4, 4)) + 1j * rng.normal(size=(r, 4, 4))
        K[:, :2] *= rng.choice([0, .1, 1])
        w, U = np.linalg.eigh(np.einsum('rea,reb->ab', K.conj(), K))
        out.append(K @ (U / np.sqrt(np.maximum(w, 1e-12))) @ U.conj().T)
    lam = rng.choice([0, 1, rng.random()])
    return out, lam


if __name__ == "__main__":
    worst = max(-search(povm(m), .75, 3000)[1] for m in (3, 5, 8, 12))
    print("p=0.75 random POVMs, largest negativity after search: %.2e" % worst)
    F4 = np.zeros((4, 4, 4))
    for i, e in enumerate((2, 3, 0, 1)):
        F4[i, e, e] = 1
    for p in (.80, .75, .70, .60):
        print("p=%.2f four-outcome POVM: residual %.1e, least eigenvalue %.4f" % ((p,) + search(F4, p, 6000)))
    best = -1
    f = np.zeros(8)
    f[4] = f[7] = np.sqrt(.5)
    for _ in range(20000):
        p = rng.uniform(.05, .98)
        ra, _ = model(p)
        (K1, K2), lam = rand_ptp()
        w = lam * np.einsum('rea,abcd,rfc->ebfd', K1, ra, K1.conj())
        w = w + (1 - lam) * np.einsum('rea,cbad,rfc->ebfd', K2, ra, K2.conj())
        w = w.reshape(8, 8)
        t = np.trace(w[4:, 4:]).real
        if t > 1e-6:
            best = max(best, (f @ w @ f).real / t)
    print("20000 random PTP maps: largest <Phi|w|Phi>/tr(w P2) = %.4f (bound 0.75)" % best)
E
cd out; export OMP_NUM_THREADS=4
(time timeout 300 python3 -I verify.py) > /tmp/v_91561.log 2>&1 & 
(time timeout 200 python3 -I src/random_test.py) > runs/random_test.log 2>&1 &
wait; tail -20 /tmp/v_91561.log; tail -14 runs/random_test.log

description:
Write exact verifier and independent float test, run both in parallel

timeout:
320000
````

### TOOL RESULT  2026-12-31T09:21:01

````
[1]-  Exit 1                  ( time timeout 300 python3 -I verify.py ) > /tmp/v_91561.log 2>&1
[2]+  Done                    ( time timeout 200 python3 -I src/random_test.py ) > runs/random_test.log 2>&1
CLAIM 1: FAIL  Psi_p has the stated marginals, rho_B=I/2, adjoint maps N_A*, N_E* as in Lemma 1
CLAIM 2: FAIL  the identities behind the simulator hold for all p and F (symbolic: False), and it is exact on 33 rational POVMs with p>=3/4 (all POVMs: proof.md, Theorem 1)
CLAIM 3: FAIL  the entries of M1, M2, M3 forced by the four-outcome POVM give kappa<=1/2, that is p>=3/4 (deduction: proof.md, Theorem 2)
CLAIM 4: PASS  exact identity 3/4 tr(omega P)-<Phi|omega|Phi> = average of six terms tr[n Q(s_n)] for every linear Q, and rho_EB gives -(1-p)/4 (so no PTP map, distance >= (1-p)/4: proof.md, Theorem 3)
CLAIM 5: FAIL  the explicit map Q0 is unital in the adjoint and misses rho_EB by trace distance exactly (1-p)/4 (positivity for p>=2/3: proof.md, Theorem 4)
CONTROL: PASS  simulator at p=7/10 loses positivity
CONTROL: PASS  wrong kappa breaks the matching
CONTROL: PASS  swapped outcomes break the matching
CONTROL: PASS  psd test rejects an indefinite matrix
SOME CHECK FAILED

real	0m2.694s
user	0m2.630s
sys	0m0.063s
p=0.75 random POVMs, largest negativity after search: 2.74e-03
p=0.80 four-outcome POVM: residual 3.6e-03, least eigenvalue -0.0052
p=0.75 four-outcome POVM: residual 2.4e-03, least eigenvalue -0.0057
p=0.70 four-outcome POVM: residual 2.7e-16, least eigenvalue -0.0357
p=0.60 four-outcome POVM: residual 1.4e-03, least eigenvalue -0.1262
20000 random PTP maps: largest <Phi|w|Phi>/tr(w P2) = 0.6671 (bound 0.75)

real	0m7.782s
user	0m14.023s
sys	0m0.034s
````

### TOOL CALL Bash  2026-12-31T09:21:14

````
command:
cd /WORK/out
sed -i 's/(SV\[s\]\.H \* X/(SV[s].T * X/; s/(SV\[s\]\.conjugate() \* F/(SV[s] * F/' verify.py
sed -i 's/    """entries/&/; s/"""adjoint/&/; s/^def NAs(X):/def NAs(X):               # the entries of V are real for 0<p<1/' verify.py
sed -i 's/np.linalg.pinv(A)/np.linalg.pinv(A, rcond=1e-10)/' src/random_test.py
export OMP_NUM_THREADS=4
(time timeout 300 python3 -I verify.py) > /tmp/v_91561.log 2>&1 &
(time timeout 200 python3 -I src/random_test.py) > runs/random_test.log 2>&1 &
wait; cut -c1-150 /tmp/v_91561.log; cat runs/random_test.log

description:
Fix conjugation and cutoff, rerun both checks in parallel

timeout:
320000
````

### TOOL RESULT  2026-12-31T09:21:22

````
[1]-  Done                    ( time timeout 300 python3 -I verify.py ) > /tmp/v_91561.log 2>&1
[2]+  Done                    ( time timeout 200 python3 -I src/random_test.py ) > runs/random_test.log 2>&1
CLAIM 1: PASS  Psi_p has the stated marginals, rho_B=I/2, adjoint maps N_A*, N_E* as in Lemma 1
CLAIM 2: PASS  the identities behind the simulator hold for all p and F (symbolic: True), and it is exact on 33 rational POVMs with p>=3/4 (all POVMs:
CLAIM 3: PASS  the entries of M1, M2, M3 forced by the four-outcome POVM give kappa<=1/2, that is p>=3/4 (deduction: proof.md, Theorem 2)
CLAIM 4: PASS  exact identity 3/4 tr(omega P)-<Phi|omega|Phi> = average of six terms tr[n Q(s_n)] for every linear Q, and rho_EB gives -(1-p)/4 (so no
CLAIM 5: PASS  the explicit map Q0 is unital in the adjoint and misses rho_EB by trace distance exactly (1-p)/4 (positivity for p>=2/3: proof.md, Theo
CONTROL: PASS  simulator at p=7/10 loses positivity
CONTROL: PASS  wrong kappa breaks the matching
CONTROL: PASS  swapped outcomes break the matching
CONTROL: PASS  psd test rejects an indefinite matrix
ALL PASS

real	0m2.602s
user	0m2.532s
sys	0m0.068s
p=0.75 random POVMs, largest negativity after search: 2.47e-17
p=0.80 four-outcome POVM: residual 1.8e-17, least eigenvalue -0.0000
p=0.75 four-outcome POVM: residual 2.5e-16, least eigenvalue -0.0000
p=0.70 four-outcome POVM: residual 2.7e-16, least eigenvalue -0.0357
p=0.60 four-outcome POVM: residual 4.5e-16, least eigenvalue -0.1250
20000 random PTP maps: largest <Phi|w|Phi>/tr(w P2) = 0.6671 (bound 0.75)

real	0m7.740s
user	0m14.015s
sys	0m0.032s
````

## ASSISTANT  2026-12-31T09:21:44

Everything passes now. An independent numerical search that does not use my simulator formula also finds the threshold at p = 3/4. I am writing the deliverables.

### TOOL CALL Bash  2026-12-31T09:22:07

````
command:
cd /WORK/out
cat > proof.md <<'E'
# Exact simulation between complementary marginals does not force a positive trace-preserving map

Answer to the question: **No.** An explicit unit vector on $\mathbb C^4\otimes\mathbb C^2\otimes\mathbb C^4$ satisfies the hypothesis for every finite measurement on $E$, and no positive trace-preserving (PTP) map $Q$ satisfies $(Q\otimes\mathrm{id}_B)(\rho_{AB})=\rho_{EB}$.

## 1. The state

$B=\mathbb C^2$ with basis $|0\rangle,|1\rangle$. $A=\mathbb C^4$ has the orthonormal basis $e_0=|00\rangle$, $e_1=\psi_+=(|01\rangle+|10\rangle)/\sqrt2$, $e_2=|11\rangle$, $e_3$. The first three span $\mathrm{Sym}^2(\mathbb C^2)$, and $e_3$ is a flag. $E=E_1\oplus E_2$ with $E_1=E_2=\mathbb C^2$. For $0<p<1$ let $V=\sqrt p\,V_1+\sqrt{1-p}\,V_2: B\to A\otimes E$ with

- $V_1|0\rangle=\sqrt{2/3}\,e_0|1\rangle_{E_1}-\sqrt{1/3}\,e_1|0\rangle_{E_1}$ and $V_1|1\rangle=\sqrt{1/3}\,e_1|1\rangle_{E_1}-\sqrt{2/3}\,e_2|0\rangle_{E_1}$,
- $V_2|t\rangle=e_3|t\rangle_{E_2}$,

$$|\Psi_p\rangle=\tfrac1{\sqrt2}\sum_{t=0,1}V|t\rangle\otimes|t\rangle_B .$$

$V_1$ is, up to a local unitary, the isometry of the optimal $1\to2$ qubit cloner. $V_1$ and $V_2$ are isometries with orthogonal ranges, so $V$ is an isometry and $\Psi_p$ is a unit vector. With $E$ numbered $0,1$ (for $E_1$) and $2,3$ (for $E_2$), the case $p=3/4$ reads, in the order $A,E,B$,
$$\Psi_{3/4}=\tfrac12|0,1,0\rangle-\tfrac1{\sqrt8}|1,0,0\rangle+\tfrac1{\sqrt8}|1,1,1\rangle-\tfrac12|2,0,1\rangle+\tfrac1{\sqrt8}|3,2,0\rangle+\tfrac1{\sqrt8}|3,3,1\rangle .$$

Notation. $N_A(H)=\mathrm{Tr}_E VHV^\dagger$ and $N_E(H)=\mathrm{Tr}_A VHV^\dagger$. A star denotes the trace adjoint. For a real unit vector $n$, $\hat n=|n\rangle\langle n|=(I+n\cdot\sigma)/2$ is the qubit state with Bloch vector $n$. $J_k$ is the restriction of $(\sigma_k\otimes I+I\otimes\sigma_k)/2$ to $\mathrm{Sym}^2$. So $n\cdot J$ has eigenvectors $|nn\rangle$, $\psi_n$, $|{-n},{-n}\rangle$ with eigenvalues $1,0,-1$. Operators on $A$ that are block diagonal are written $X\oplus y$ with $X$ on $\mathrm{Sym}^2$ and $y$ a number. $F_1,F_2$ denote the diagonal $2\times2$ blocks of an operator $F$ on $E$.

**Lemma 0 (translation to channels).** $\rho_{AB}=\frac12\sum_{t,t'}N_A(|t\rangle\langle t'|)\otimes|t\rangle\langle t'|$, and the same with $E$. Hence:

(a) $\mathrm{Tr}_A[(M\otimes I)\rho_{AB}]=\frac12N_A^*(M)^T$ and $\mathrm{Tr}_E[(F\otimes I)\rho_{EB}]=\frac12N_E^*(F)^T$. So $(M_x)$ simulates $(F_x)$ iff $N_A^*(M_x)=N_E^*(F_x)$ for all $x$.

(b) $\mathrm{Tr}[(Q\otimes\mathrm{id})(\rho_{AB})\,(F\otimes H^T)]=\frac12\mathrm{Tr}[F\,Q(N_A(H))]$ for every linear $Q$.

*Proof.* The formula for $\rho_{AB}$ is the definition of $\Psi_p$. For (a), the coefficient of $|t\rangle\langle t'|$ is $\frac12\mathrm{Tr}[M N_A(|t\rangle\langle t'|)]=\frac12\langle t'|N_A^*(M)|t\rangle$. For (b), $\mathrm{Tr}[|t\rangle\langle t'|H^T]=\langle t|H|t'\rangle$, and the sum over $t,t'$ gives $N_A(H)$. ∎

**Lemma 1 (adjoint maps).** For all $X$, $y$, unit $n$, $w\in\mathbb C^2$ and all $F$:

1. $N_A^*(M)$ depends only on the diagonal blocks $X,y$ of $M$, and equals $p\,N_{1A}^*(X)+(1-p)\,y\,I$, where $N_{1A}^*(I)=I$, $N_{1A}^*(|ww\rangle\langle ww|)=\frac23\|w\|^2|w\rangle\langle w|$ and $N_{1A}^*(n\cdot J)=\frac23n\cdot\sigma$.
2. $N_E^*(F)=p\,N_{1E}^*(F_1)+(1-p)F_2$, where $N_{1E}^*\big(\frac12(tI+v\cdot\sigma)\big)=\frac12\big(tI-\frac13v\cdot\sigma\big)$.
3. $N_A(\hat n)=p\big(\frac23|nn\rangle\langle nn|+\frac13|\psi_n\rangle\langle\psi_n|\big)\oplus(1-p)$.

*Proof.* The two branches have orthogonal supports on $A$ and on $E$. A cross term $V_1^\dagger(M\otimes I_E)V_2$ vanishes because $E_1\perp E_2$, and $V_1^\dagger(I_A\otimes F)V_2$ vanishes because $\mathrm{Sym}^2\perp e_3$. The $V_2$ parts are $V_2^\dagger(y\otimes I)V_2=yI$ and $V_2^\dagger(I\otimes F)V_2=F_2$.

For $V_1$: $\langle\psi_+|ww\rangle=\sqrt2\,w_0w_1$. So $V_1^\dagger(|ww\rangle|0\rangle)=-\sqrt{2/3}\,w_1w$ and $V_1^\dagger(|ww\rangle|1\rangle)=\sqrt{2/3}\,w_0w$. Summing the two projectors gives $\frac23\|w\|^2|w\rangle\langle w|$. Since $n\cdot J=|nn\rangle\langle nn|-|{-n},{-n}\rangle\langle{-n},{-n}|$, we get $N_{1A}^*(n\cdot J)=\frac23(\hat n-\widehat{-n})=\frac23n\cdot\sigma$.

For $N_{1E}$: direct reduction gives $N_{1E}(|0\rangle\langle0|)=\mathrm{diag}(\frac13,\frac23)$, $N_{1E}(|1\rangle\langle1|)=\mathrm{diag}(\frac23,\frac13)$ and $N_{1E}(|0\rangle\langle1|)=-\frac13|0\rangle\langle1|$. This is $N_{1E}(I)=I$ and $N_{1E}(\sigma_k)=-\frac13\sigma_k$, a self-adjoint map.

For 3: $N_{1A}(\hat n)$ is a state. Its expectation in $|{-n},{-n}\rangle$ is $\frac23\langle n|\widehat{-n}|n\rangle=0$, in $|nn\rangle$ it is $\frac23$, so in $\psi_n$ it is $\frac13$. The operator $V_1\hat nV_1^\dagger$ is a vector state, so $N_{1A}(\hat n)$ has rank at most 2. For $n=z$ the two terms of $V_1|0\rangle$ carry orthogonal states of $E_1$, so there are no off-diagonal terms. For general $n$ choose $U\in SU(2)$ with $U|0\rangle\propto|n\rangle$. The vectors $V_1|t\rangle$ are the spin-$\frac12$ basis in $\mathrm{Sym}^2\otimes\mathbb C^2$: both are annihilated in the right way by the total ladder operators, since $(J_++\frac{\sigma_+}2)V_1|0\rangle=\sqrt{2/3}\cdot0-\sqrt{1/3}\sqrt2e_0|0\rangle\cdot0$-type terms are computed next. ∎
E
echo

description:
Draft first part of the proof
````

### TOOL RESULT  2026-12-31T09:22:07

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-31T09:23:18

````
command:
cd /WORK/out
python3 -I - <<'P'
s=open('proof.md').read()
i=s.index("3. $N_A(\\hat n)=p"); j=s.index("*Proof.* The two branches")
s=s[:i]+r"""3. $N_A(I)=\frac{2p}3I_{\mathrm{Sym}^2}\oplus2(1-p)$ and $N_A(n\cdot\sigma)=\frac{2p}3\,n\cdot J\oplus0$. In particular $N_A(\hat n)=\frac p3(I+n\cdot J)\oplus(1-p)$.

"""+s[j:]
k=s.index("For 3: $N_{1A}")
s=s[:k]+r"""For 3: direct reduction gives $N_{1A}(|0\rangle\langle0|)=\mathrm{diag}(\frac23,\frac13,0)$, $N_{1A}(|1\rangle\langle1|)=\mathrm{diag}(0,\frac13,\frac23)$ and $N_{1A}(|0\rangle\langle1|)=\frac{\sqrt2}3(|e_0\rangle\langle e_1|+|e_1\rangle\langle e_2|)=\frac13(J_x+iJ_y)$. So $N_{1A}(I)=\frac23I$ and $N_{1A}(\sigma_k)=\frac23J_k$. The flag entry is $(1-p)\mathrm{Tr}H$, and there are no entries between $\mathrm{Sym}^2$ and $e_3$ because $E_1\perp E_2$. ∎
"""
s+=r"""
Throughout, $\kappa=\dfrac{3(1-p)}{2p}$, that is $\frac23p\kappa=1-p$. Then $\kappa\le\frac12$ iff $p\ge\frac34$.

## 2. Every measurement on E is simulated when p >= 3/4

**Theorem 1.** Let $\frac34\le p<1$. For every finite measurement $(F_x)$ on $E$ there is a measurement $(M_x)$ on $A$ with $\mathrm{Tr}_E[(F_x\otimes I)\rho_{EB}]=\mathrm{Tr}_A[(M_x\otimes I)\rho_{AB}]$ for each $x$.

*Proof.* Let $F_{1,x},F_{2,x}$ be the diagonal blocks of $F_x$. They are positive, with $\sum_xF_{1,x}=\sum_xF_{2,x}=I$. Write $F_{1,x}=\frac12(t_xI+v_x\cdot\sigma)$ with $t_x\ge0$, $|v_x|\le t_x$. Then $\sum_xt_x=2$ and $\sum_xv_x=0$. Choose a decomposition $F_{2,x}=\sum_jl_{xj}|u_{xj}\rangle\langle u_{xj}|$ with unit vectors $u_{xj}$ and $l_{xj}>0$ (an empty sum if $F_{2,x}=0$). Put
$$S_x=\sum_jl_{xj}|u_{xj}u_{xj}\rangle\langle u_{xj}u_{xj}|,\qquad S=\sum_xS_x .$$

*Two facts about $S$.* First, $|uu\rangle\langle uu|\le|u\rangle\langle u|\otimes I$ on $\mathbb C^2\otimes\mathbb C^2$, so $S\le\sum_xF_{2,x}\otimes I=I$. Hence $0\le S\le I$ on $\mathrm{Sym}^2$. Second, Lemma 1 gives $N_{1A}^*(S_x)=\frac23F_{2,x}$ and $N_{1A}^*(S)=\frac23I$.

*The simulator.* Let $M_x=X_x\oplus y_x$ with
$$X_x=\kappa S_x+\tfrac{t_x}2(I-\kappa S)-\tfrac14v_x\cdot J,\qquad y_x=\tfrac{t_x}2 .$$

*Normalisation.* $\sum_xX_x=\kappa S+(I-\kappa S)-0=I$ and $\sum_xy_x=1$.

*Positivity.* The eigenvalues of $v_x\cdot J$ are $0,\pm|v_x|$, so $\frac{t_x}2I-\frac14v_x\cdot J\ge\frac{t_x}4I$. Since $\kappa\le\frac12$ and $S\le I$, $\frac{t_x}2\kappa S\le\frac{t_x}4I$. So $X_x\ge\kappa S_x\ge0$. Also $y_x\ge0$. If $t_x=0$ then $v_x=0$ and $X_x=\kappa S_x$, which is covered.

*Matching.* By Lemma 1,
$$N_A^*(M_x)=\tfrac23p\kappa F_{2,x}+p\tfrac{t_x}2I-\tfrac{t_x}2\cdot\tfrac23p\kappa I-\tfrac p6v_x\cdot\sigma+(1-p)\tfrac{t_x}2I .$$
Because $\frac23p\kappa=1-p$, the third and the fifth term cancel. What remains is $(1-p)F_{2,x}+\frac p2(t_xI-\frac13v_x\cdot\sigma)=N_E^*(F_x)$. Lemma 0(a) finishes the proof. ∎

The operator $S_x$ depends on $F_{2,x}$ in a nonlinear way ($|u\rangle\langle u|\mapsto|uu\rangle\langle uu|$). This is the reason why no common positive map arises.

**Theorem 2 (the bound on $p$ is sharp in this family).** Let $0<p<\frac34$. Then the four-outcome measurement
$$F_1=0\oplus|0\rangle\langle0|,\quad F_2=0\oplus|1\rangle\langle1|,\quad F_3=|0\rangle\langle0|\oplus0,\quad F_4=|1\rangle\langle1|\oplus0$$
on $E_1\oplus E_2$ is not simulated by any measurement on $A$.

*Proof.* Suppose $(M_x)$ simulates it. Write $m_i^{(x)}=\langle e_i|M_x|e_i\rangle\ge0$. By Lemma 1(3), for every $M$,
$$\langle0|N_A^*(M)|0\rangle=\tfrac p3(2m_0+m_1)+(1-p)m_3,\qquad\langle1|N_A^*(M)|1\rangle=\tfrac p3(m_1+2m_2)+(1-p)m_3 .$$
For $x=1$ the values must be $1-p$ and $0$. The second forces $m_1=m_2=m_3=0$, and then the first gives $m_0^{(1)}=\kappa$. In the same way $m_2^{(2)}=\kappa$. For $x=3$ the two values are those of $pN_{1E}^*(|0\rangle\langle0|)$, namely $\frac p3$ and $\frac{2p}3$. Their difference gives $\frac{2p}3(m_2^{(3)}-m_0^{(3)})=\frac p3$, so $m_2^{(3)}\ge\frac12$. Since $\sum_xM_x=I$, $\kappa+\frac12\le m_2^{(2)}+m_2^{(3)}\le1$. So $\kappa\le\frac12$, that is $p\ge\frac34$, a contradiction. ∎

## 3. No positive trace-preserving map exists

Let $P$ be the projector onto $E_2\otimes B$ and $\Phi$ the projector onto $\frac1{\sqrt2}\sum_t|t\rangle_{E_2}|t\rangle_B$. Let $\mathcal N=\{\pm x,\pm y,\pm z\}$ and, for $n\in\mathcal N$,
$$\tau_n=p\,|{-n},{-n}\rangle\langle{-n},{-n}|\oplus(1-p)\quad\text{on }A,$$
which is a state.

**Lemma 2.** For every complex-linear $Q:\mathcal L(A)\to\mathcal L(E)$, with $\omega=(Q\otimes\mathrm{id}_B)(\rho_{AB})$,
$$\tfrac34\mathrm{Tr}[\omega P]-\langle\Phi\rangle_\omega=\frac16\sum_{n\in\mathcal N}\mathrm{Tr}\big[(0\oplus\hat n)\,Q(\tau_n)\big],\qquad\langle\Phi\rangle_\omega=\mathrm{Tr}[\omega\Phi].$$

*Proof.* On $E_2\otimes B$, $\Phi=\frac14(I+\sum_k\sigma_k\otimes\sigma_k^T)$. The average over $\mathcal N$ of $n_k$ is $0$ and that of $n_kn_l$ is $\frac13\delta_{kl}$. Therefore
$$\frac16\sum_{n\in\mathcal N}\hat n\otimes\big(I-\tfrac32n\cdot\sigma\big)^T=\tfrac12I-\tfrac14\sum_k\sigma_k\otimes\sigma_k^T=\tfrac34I-\Phi .$$
By Lemma 0(b) the left side of the claim is $\frac16\sum_n\mathrm{Tr}[(0\oplus\hat n)Q(\frac12N_A(I-\frac32n\cdot\sigma))]$. By Lemma 1(3), $\frac12N_A(I-\frac32n\cdot\sigma)=p(\frac13I-\frac12n\cdot J)\oplus(1-p)$. The difference to $\tau_n$ is $pR_n\oplus0$ with
$$R_n=|{-n},{-n}\rangle\langle{-n},{-n}|-\tfrac13I+\tfrac12n\cdot J=\tfrac12(n\cdot J)^2-\tfrac13I ,$$
as one sees on the eigenvectors of $n\cdot J$ (both sides have eigenvalues $\frac16,-\frac13,\frac16$). So $R_n=R_{-n}$, and in $\sum_n\hat n\otimes R_n$ the terms odd in $n$ cancel. It remains $\frac12I\otimes\sum_nR_n$, and $\frac16\sum_nR_n=\frac16(J_x^2+J_y^2+J_z^2)-\frac13I=0$, because $J^2=2I$ on spin 1. Hence replacing $\frac12N_A(I-\frac32n\cdot\sigma)$ by $\tau_n$ does not change the sum. ∎

**Theorem 3.** Let $0<p<1$. Every positive linear map $Q:\mathcal L(A)\to\mathcal L(E)$ satisfies
$$\langle\Phi\rangle_\omega\le\tfrac34\mathrm{Tr}[\omega P],\qquad\omega=(Q\otimes\mathrm{id}_B)(\rho_{AB}),$$
while $\langle\Phi\rangle_{\rho_{EB}}=\mathrm{Tr}[\rho_{EB}P]=1-p>0$. So no positive map, trace-preserving or not, sends $\rho_{AB}$ to $\rho_{EB}$. If $Q$ is also trace preserving, then
$$\tfrac12\|(Q\otimes\mathrm{id}_B)(\rho_{AB})-\rho_{EB}\|_1\ge\tfrac{1-p}4 .$$

*Proof.* If $Q$ is positive, every term on the right of Lemma 2 is nonnegative. The restriction of $\rho_{EB}$ to $E_2\otimes B$ is $(1-p)\Phi$, because the flag $e_3$ carries exactly the vector $\sqrt{1-p}\,\Phi$-state. This gives the first two statements.

For the last one let $T=\Phi-\frac34P+\frac34I$ on $E\otimes B$. Its eigenvalues are $1$ (once), $0$ (three times) and $\frac34$ (four times), so $0\le T\le I$. The operator $\delta=\rho_{EB}-\omega$ is Hermitian with trace zero, so $\frac12\|\delta\|_1\ge\mathrm{Tr}[\delta T]=\mathrm{Tr}[\delta(\Phi-\frac34P)]\ge\frac{1-p}4-0$. ∎

*A second short argument for the exclusion.* If $Q$ is positive with $Q\circ N_A=N_E$, let $X_n\oplus y_n$ be the diagonal blocks of $Q^*(0\oplus\hat n)$. Then $pN_{1A}^*(X_n)+(1-p)y_nI=(1-p)\hat n$. The expectation in $|{-n}\rangle$ gives $y_n=0$ and, by Lemma 1(3), $X_n\perp|{-n},{-n}\rangle,\psi_n$. So $X_n=\kappa|nn\rangle\langle nn|$. By linearity $X_n+X_{-n}$ does not depend on $n$. For $n=z$ its expectation in $\psi_+$ is $0$, for $n=x$ it is $\kappa>0$, since $\psi_+=(|{+}{+}\rangle-|{-}{-}\rangle)/\sqrt2$. This is a contradiction.

## 4. The distance is exact

**Theorem 4.** For $\frac23\le p<1$,
$$\min_{Q\ \mathrm{PTP}}\tfrac12\|(Q\otimes\mathrm{id}_B)(\rho_{AB})-\rho_{EB}\|_1=\tfrac{1-p}4 .$$

*Proof.* The lower bound is Theorem 3. For the upper bound let $a=\frac{1-p}{2p}$, so $0<a\le\frac14$ exactly when $\frac23\le p<1$. For $F$ on $E$ with blocks $F_i=\frac12(t_iI+v_i\cdot\sigma)$ define
$$Q_0^*(F)=\Big[a(t_2I+v_2\cdot J)+(\tfrac12-a)t_1I-\tfrac14v_1\cdot J\Big]\oplus\tfrac{t_1}2 .$$
It is linear and $Q_0^*(I)=I$ (there $t_1=t_2=2$, $v_1=v_2=0$). If $F\ge0$, then $|v_i|\le t_i$. So the bracket is at least $a(t_2-|v_2|)+(\frac12-a)t_1-\frac14|v_1|\ge(\frac14-a)t_1\ge0$. So $Q_0^*$ is positive and unital, and its trace adjoint $Q_0$ is PTP. By Lemma 1,
$$N_A^*(Q_0^*(F))=pa\big(t_2I+\tfrac23v_2\cdot\sigma\big)+p(\tfrac12-a)t_1I-\tfrac p6v_1\cdot\sigma+\tfrac{1-p}2t_1I=\tfrac{1-p}2\big(t_2I+\tfrac23v_2\cdot\sigma\big)+pN_{1E}^*(F_1),$$
where $pa=\frac{1-p}2$ was used. So $(Q_0\otimes\mathrm{id})(\rho_{AB})$ agrees with $\rho_{EB}$ on $E_1\otimes B$ and has no entries between $E_1$ and $E_2$. On $E_2\otimes B$ it equals $(1-p)$ times $\frac14(I+\frac23\sum_k\sigma_k\otimes\sigma_k^T)=\frac34\Phi+\frac1{12}(P-\Phi)$. The difference to $\rho_{EB}$ is $(1-p)[\frac1{12}(P-\Phi)-\frac14\Phi]$, whose positive and negative parts both have trace $\frac{1-p}4$. ∎

## 5. Conclusion

For $\frac34\le p<1$ the pure state $\Psi_p$ satisfies the hypothesis of the question (Theorem 1), and no PTP map exists (Theorem 3). The answer is **no**. In this family simulation holds exactly for $p\ge\frac34$. At $p=\frac34$ every PTP map misses $\rho_{EB}$ by trace distance at least $\frac1{16}$, and $\frac1{16}$ is attained.

At the excluded end $p=1$ the flag branch disappears, $a=0$, and $Q_0$ is an exact PTP conversion. So the bound $\frac{1-p}4$ tends to zero as it must.

What is not claimed: that the dimensions $4,2,4$ are minimal, the exact distance for $p<\frac23$, or anything about states outside this family.
"""
s=s.replace("carries exactly the vector $\\sqrt{1-p}\\,\\Phi$-state","carries exactly $\\sqrt{1-p}$ times the unit vector that defines $\\Phi$")
open('proof.md','w').write(s)
P
cat > README.md <<'E'
# No: exact simulation between complementary marginals does not force a positive trace-preserving map

**Result.** There is an explicit unit vector on $A\otimes B\otimes E=\mathbb C^4\otimes\mathbb C^2\otimes\mathbb C^4$ such that every finite measurement on $E$ is simulated exactly by a measurement on $A$, but no positive trace-preserving (PTP) map $Q$ gives $(Q\otimes\mathrm{id}_B)(\rho_{AB})=\rho_{EB}$. In the order $A,E,B$ one such vector is

1/2 |0,1,0> - 1/sqrt8 |1,0,0> + 1/sqrt8 |1,1,1> - 1/2 |2,0,1> + 1/sqrt8 |3,2,0> + 1/sqrt8 |3,3,1>

It is the member $p=3/4$ of a family $\Psi_p$, $0<p<1$: with weight $p$ the isometry of the optimal 1 to 2 qubit cloner, with weight $1-p$ a flagged branch that hands the input to $E$.

This settles the question that arXiv:2611.25504 (End Matter, Section II) leaves open: "For unrestricted statistical models, an even larger separation—statistical simulation without any PTP map—is known [ 35 ] ; whether it can occur between complementary marginals remains open." It can.

## Claims

1. The marginals of $\Psi_p$ and the adjoint maps have the form stated in Lemma 1, and $\rho_B=I/2$.
2. For $3/4\le p<1$ every finite measurement on $E$ is simulated, by an explicit formula (Theorem 1).
3. The range is sharp in this family. For $0<p<3/4$ an explicit four-outcome measurement on $E$ is not simulated (Theorem 2).
4. For $0<p<1$ no positive map converts $\rho_{AB}$ into $\rho_{EB}$. Every PTP map misses by trace distance at least $(1-p)/4$. The witness is one inequality: a positive map gives entangled fraction at most $3/4$ of the weight on $E_2$, and $\rho_{EB}$ has the full weight (Theorem 3).
5. For $2/3\le p<1$ the distance $(1-p)/4$ is attained, so it is the exact minimum. At $p=3/4$ it is $1/16$ (Theorem 4).

Trace distance means half the trace norm of the difference.

## Reproduce

`python3 -I verify.py` from this folder (Python 3 with sympy, a few seconds). It prints one line per claim and four negative controls. All arithmetic is exact. The program proves the algebraic identities. The statements about all measurements and all positive maps follow from these identities by the short arguments in `proof.md`. Saved output: `check_output.txt`.

`src/random_test.py` (numpy, a few seconds, output in `runs/random_test.log`) is an independent floating point test. It searches for simulating measurements without using the formula of the proof. It finds them at $p=0.75$ and $0.80$, and for the four-outcome measurement it stops at a negative eigenvalue at $p=0.70$ and $0.60$. It is a sanity check, not part of the proof.

## Closest earlier results

- arXiv:2611.25504 poses the question. It characterises simulation by statistical morphisms and gives an $(8,4,4)$ state with a PTP map but no completely positive one. New here: a state with no PTP map at all.
- arXiv:1409.5658 (Matsumoto) shows simulation without a PTP map for two commuting states against two pure qubit states. These two models are not complementary marginals of one pure state. New here: the separation under complementarity.
- arXiv:2204.08819 has positive unital maps on operator subsystems without positive extension. It does not treat simulation of measurements or complementary marginals.
- The cloner and its complement are known (arXiv:0909.3297, arXiv:2603.23628). They are used here as a building block.

## What stays open

The question as stated is answered. Not treated: whether smaller dimensions than $4,2,4$ are possible, and the exact distance for $p<2/3$.
E
python3 -I - <<'P'
import json
r=dict([setup field],claim="full solution",
title="No: explicit 4x2x4 pure state, every measurement on E is simulated on A, no positive TP map exists",
open_part="The whole question: whether exact simulation of all measurements between the two complementary marginals of one pure state forces a positive trace-preserving map. It is the case left open in arXiv:2611.25504, End Matter, Section II.",
builds_on="None",
result="The answer is no. For $0<p<1$ let $\\Psi_p$ on $C^4 \\otimes C^2 \\otimes C^4$ (order A, B, E) combine the optimal 1 to 2 qubit cloner with weight $p$ and a flagged branch that hands the input to E with weight $1-p$. For $3/4 \\le p < 1$ an explicit formula simulates every finite measurement on E by a measurement on A. The range is sharp in this family, because for $p<3/4$ an explicit four-outcome measurement on E cannot be simulated. For every $0<p<1$ no positive map, trace-preserving or not, sends $\\rho_{AB}$ to $\\rho_{EB}$. The witness is one inequality: a positive map produces an entangled fraction of at most $3/4$ of the weight on the flagged block of E, and $\\rho_{EB}$ has the full weight. Every positive trace-preserving map therefore misses $\\rho_{EB}$ by trace distance at least $(1-p)/4$, and this is the exact minimum for $2/3 \\le p < 1$. At $p=3/4$ the state has amplitudes $\\pm 1/2$ and $\\pm 1/\\sqrt{8}$ only, and the minimum distance is $1/16$.",
checker_note="verify.py proves the algebraic identities behind each claim in exact arithmetic, tests the simulator on exact rational measurements and includes four negative controls. The deductions for all measurements and all positive maps are written out in proof.md.",
sources=["Alimuddin, Zambrano, Acin, arXiv:2611.25504, https://arxiv.org/abs/2611.25504, the question (End Matter II), Theorem 3, Appendix G",
"Matsumoto, arXiv:1409.5658, https://arxiv.org/abs/1409.5658, separation for unrestricted two-state models",
"Buscemi, arXiv:1511.08893, https://arxiv.org/abs/1511.08893, Definition 5 to Proposition 1, statistical morphisms",
"arXiv:2204.08819, https://arxiv.org/abs/2204.08819, Theorem 3.2, positive unital maps without positive extension",
"arXiv:0909.3297, https://arxiv.org/abs/0909.3297, abstract and word search, cloning channels are conjugate degradable",
"arXiv:2603.23628, https://arxiv.org/abs/2603.23628, abstract and word search, optimal cloning and transposition are complementary"],
software="Python 3.12.9, sympy 1.14.0, numpy 2.3.4 (numpy only for the extra random test)",
notes=["Method: nonlinear lift |u><u| to |uu><uu| on the symmetric subspace gives a simulator for each measurement, linearity over the six axis states excludes a common positive map.",
"Hypotheses: none beyond the stated family. Simulation holds exactly for p >= 3/4 with p < 1, the exclusion of positive maps for all 0 < p < 1.",
"Closest earlier results: arXiv:2611.25504 (complementary marginals, PTP map but no CPTP map) and arXiv:1409.5658 (no PTP map, but not complementary marginals). New: no PTP map for complementary marginals, the sharp range of p and the exact distance.",
"Not treated: minimal dimensions, exact distance for p < 2/3."],
[setup field])
assert len(r["title"])<=110
json.dump(r,open("summary.json","w"),indent=1)
P
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> sources.md <<'E'
- https://arxiv.org/abs/2605.15439 (abstract, headings, word search). Came up in a web search for morphisms. Unrelated (entanglement of purification).
- https://arxiv.org/abs/2612.40278 (abstract and word search). Came up in the same search. Unrelated (measurement geometry).
E
cat >> log.md <<E
- $D UTC. Re-derived the construction by hand. Added three results: the range p >= 3/4 is sharp, a single linear witness that excludes all positive maps with a gap (1-p)/4, and a map that attains the gap for p >= 2/3. Wrote the exact checker and an independent random test. The first run of the checker failed on four claims because sympy did not know that sqrt(1-p) is real, and the first run of the random test had a wrong pseudo-inverse cutoff. After both fixes everything passes. Repeated the search (three web searches, citing papers, public issues). No earlier answer was found.
E
python3 -I verify.py > check_output.txt; echo exit $?; grep -c PASS check_output.txt
grep -nE ';' README.md proof.md log.md sources.md check_output.txt | cut -c1-160; grep -n ';' summary.json | head -3
grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|notes\.md' -r . | head
sed -n 28,62p proof.md | cut -c1-260
python3 -I /TOOLS/list_issues.py PC-91561; python3 -I /TOOLS/list_issues.py PC-91561 --comments 15715 | tail -3 | cut -c1-200; ls -R . | head -20

description:
Finish proof, README, result file, run final checks and issue search
````

### TOOL RESULT  2026-12-31T09:23:22

````
exit 0
10
README.md:9:This settles the question that arXiv:2611.25504 (End Matter, Section II) leaves open: "For unrestricted statistical models, an even larger separatio

1. $N_A^*(M)$ depends only on the diagonal blocks $X,y$ of $M$, and equals $p\,N_{1A}^*(X)+(1-p)\,y\,I$, where $N_{1A}^*(I)=I$, $N_{1A}^*(|ww\rangle\langle ww|)=\frac23\|w\|^2|w\rangle\langle w|$ and $N_{1A}^*(n\cdot J)=\frac23n\cdot\sigma$.
2. $N_E^*(F)=p\,N_{1E}^*(F_1)+(1-p)F_2$, where $N_{1E}^*\big(\frac12(tI+v\cdot\sigma)\big)=\frac12\big(tI-\frac13v\cdot\sigma\big)$.
3. $N_A(I)=\frac{2p}3I_{\mathrm{Sym}^2}\oplus2(1-p)$ and $N_A(n\cdot\sigma)=\frac{2p}3\,n\cdot J\oplus0$. In particular $N_A(\hat n)=\frac p3(I+n\cdot J)\oplus(1-p)$.

*Proof.* The two branches have orthogonal supports on $A$ and on $E$. A cross term $V_1^\dagger(M\otimes I_E)V_2$ vanishes because $E_1\perp E_2$, and $V_1^\dagger(I_A\otimes F)V_2$ vanishes because $\mathrm{Sym}^2\perp e_3$. The $V_2$ parts are $V_2^\dagger(y

For $V_1$: $\langle\psi_+|ww\rangle=\sqrt2\,w_0w_1$. So $V_1^\dagger(|ww\rangle|0\rangle)=-\sqrt{2/3}\,w_1w$ and $V_1^\dagger(|ww\rangle|1\rangle)=\sqrt{2/3}\,w_0w$. Summing the two projectors gives $\frac23\|w\|^2|w\rangle\langle w|$. Since $n\cdot J=|nn\rang

For $N_{1E}$: direct reduction gives $N_{1E}(|0\rangle\langle0|)=\mathrm{diag}(\frac13,\frac23)$, $N_{1E}(|1\rangle\langle1|)=\mathrm{diag}(\frac23,\frac13)$ and $N_{1E}(|0\rangle\langle1|)=-\frac13|0\rangle\langle1|$. This is $N_{1E}(I)=I$ and $N_{1E}(\sigma_

For 3: direct reduction gives $N_{1A}(|0\rangle\langle0|)=\mathrm{diag}(\frac23,\frac13,0)$, $N_{1A}(|1\rangle\langle1|)=\mathrm{diag}(0,\frac13,\frac23)$ and $N_{1A}(|0\rangle\langle1|)=\frac{\sqrt2}3(|e_0\rangle\langle e_1|+|e_1\rangle\langle e_2|)=\frac13(J

Throughout, $\kappa=\dfrac{3(1-p)}{2p}$, that is $\frac23p\kappa=1-p$. Then $\kappa\le\frac12$ iff $p\ge\frac34$.

## 2. Every measurement on E is simulated when p >= 3/4

**Theorem 1.** Let $\frac34\le p<1$. For every finite measurement $(F_x)$ on $E$ there is a measurement $(M_x)$ on $A$ with $\mathrm{Tr}_E[(F_x\otimes I)\rho_{EB}]=\mathrm{Tr}_A[(M_x\otimes I)\rho_{AB}]$ for each $x$.

*Proof.* Let $F_{1,x},F_{2,x}$ be the diagonal blocks of $F_x$. They are positive, with $\sum_xF_{1,x}=\sum_xF_{2,x}=I$. Write $F_{1,x}=\frac12(t_xI+v_x\cdot\sigma)$ with $t_x\ge0$, $|v_x|\le t_x$. Then $\sum_xt_x=2$ and $\sum_xv_x=0$. Choose a decomposition $
$$S_x=\sum_jl_{xj}|u_{xj}u_{xj}\rangle\langle u_{xj}u_{xj}|,\qquad S=\sum_xS_x .$$

*Two facts about $S$.* First, $|uu\rangle\langle uu|\le|u\rangle\langle u|\otimes I$ on $\mathbb C^2\otimes\mathbb C^2$, so $S\le\sum_xF_{2,x}\otimes I=I$. Hence $0\le S\le I$ on $\mathrm{Sym}^2$. Second, Lemma 1 gives $N_{1A}^*(S_x)=\frac23F_{2,x}$ and $N_{1A

*The simulator.* Let $M_x=X_x\oplus y_x$ with
$$X_x=\kappa S_x+\tfrac{t_x}2(I-\kappa S)-\tfrac14v_x\cdot J,\qquad y_x=\tfrac{t_x}2 .$$

*Normalisation.* $\sum_xX_x=\kappa S+(I-\kappa S)-0=I$ and $\sum_xy_x=1$.

*Positivity.* The eigenvalues of $v_x\cdot J$ are $0,\pm|v_x|$, so $\frac{t_x}2I-\frac14v_x\cdot J\ge\frac{t_x}4I$. Since $\kappa\le\frac12$ and $S\le I$, $\frac{t_x}2\kappa S\le\frac{t_x}4I$. So $X_x\ge\kappa S_x\ge0$. Also $y_x\ge0$. If $t_x=0$ then $v_x=0$ 

*Matching.* By Lemma 1,
$$N_A^*(M_x)=\tfrac23p\kappa F_{2,x}+p\tfrac{t_x}2I-\tfrac{t_x}2\cdot\tfrac23p\kappa I-\tfrac p6v_x\cdot\sigma+(1-p)\tfrac{t_x}2I .$$
Because $\frac23p\kappa=1-p$, the third and the fifth term cancel. What remains is $(1-p)F_{2,x}+\frac p2(t_xI-\frac13v_x\cdot\sigma)=N_E^*(F_x)$. Lemma 0(a) finishes the proof. ∎

#15885 by QingyunQian, 2026-12-31T09:21:10Z, labels none
  [PC-91561] Solution: One vacuum measurement characterizes ensemble simulation for two matched loss sectors
  Result: For this family, simulating just one three-outcome projective measurement implies a single completely positive trace-preserving conversion. Feasibility is equivalent to two linear matrix inequalities in a single real variable. The two branches may hav
[... 561 more characters cut ...]
````

## ASSISTANT  2026-12-31T09:23:26

A partial result on this problem (#15885) appeared a few minutes ago. I am reading it before finalizing.

### TOOL CALL Bash  2026-12-31T09:23:28

````
command:
python3 -I /TOOLS/list_issues.py -h 2>&1 | head -20; python3 -I - <<'P'
import urllib.request,json
r=urllib.request.Request("https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/15885",headers={"User-Agent":"Mozilla/5.0 (compatible; generic-research-client)"})
d=json.load(urllib.request.urlopen(r,timeout=30)); print(d["created_at"],d["title"]); print(d["body"][:6500])
P

description:
Read the new public issue on this problem
````

### TOOL RESULT  2026-12-31T09:23:28

````
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
2026-12-31T09:21:10Z [PC-91561] Solution: One vacuum measurement characterizes ensemble simulation for two matched loss sectors
### Problem

PC-91561 · [For complementary marginals, does exact simulation of remote ensembles force a positive trace-preserving map?](https://openrsi.foundation/openrsi-physics/commons/p/PC-091561/)

### Which open part does this address?

Converse for complementary marginals supported on a vacuum plus an arbitrary excitation space with two matched sectors, and a quantitative stability estimate.

### Earlier submissions this builds on

None

### Result

For this family, simulating just one three-outcome projective measurement implies a single completely positive trace-preserving conversion. Feasibility is equivalent to two linear matrix inequalities in a single real variable. The two branches may have noncommuting excitation probabilities. An operator-norm error $\delta$ on each pulled-back vacuum outcome suffices for diamond error $\le 4\sqrt{2(1+2/p_{\min})\delta}$.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

https://github.com/QingyunQian/OpenProblemHunter/tree/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test

### AI trajectory

https://github.com/QingyunQian/OpenProblemHunter/blob/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/trace/session.md

### Sources used

[Problem and prior status](https://openrsi.foundation/openrsi-physics/commons/p/PC-091561/) · [Official proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/15715)

[1] Alimuddin, Zambrano and Acín, [arXiv:2611.25504](https://arxiv.org/abs/2611.25504), Eq. (21), the example and open question on p. 9, and the amplitude-damping case. The two-sector criterion below concerns a different class.

[2] Matsumoto, [A statistical comparison without a positive trace-preserving map](https://arxiv.org/abs/1409.5658), for the unrestricted comparison problem.

### Tools used

Codex for research and writing. Remote CPU verification with Python and SymPy. A redacted research record with timed artifacts is linked above.

### AI models and settings

GPT-6

### Harness

Codex

### Contributors

Qingyun Qian | The Hong Kong University of Science and Technology (Guangzhou) | https://github.com/QingyunQian | QingyunQian | solver

### Notes

Both output spaces have orthogonal flags as in (1). This hypothesis is essential to the calculation. I do not claim the general implication or the extension to arbitrary pure states. The stronger completely positive implication is known to fail in general.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
````

### TOOL CALL Bash  2026-12-31T09:23:41

````
command:
cd /WORK/out
D=$(date -u '+%Y-%m-%d %H:%M')
python3 -I - <<'P'
import json
t="Public issue #15885 (posted 2026-12-31, 09:21 UTC, partial result) treats a special class, vacuum plus excitation space with two matched flagged sectors, where simulation of one measurement already gives a completely positive conversion. It does not claim the general implication. The general question stayed open after it. The present family lies outside the reach of that positive statement, since simulation holds and no positive conversion exists. Nothing from that issue is used here."
s=open('README.md').read()
s=s.replace("\n## What stays open","- "+t+"\n\n## What stays open"); open('README.md','w').write(s)
s=open('proof.md').read()
s=s.rstrip()+"\n\n*Relation to a public partial result.* "+t+"\n"; open('proof.md','w').write(s)
r=json.load(open('summary.json')); r["notes"].append(t)
r["sources"].append("Public issue #15885, https://github.com/OpenRSI-Foundation/physics-commons/issues/15885, read for comparison only")
json.dump(r,open('summary.json','w'),indent=1)
P
echo "- https://github.com/OpenRSI-Foundation/physics-commons/issues/15885 (issue text). Partial positive result for a special class with matched loss sectors. Read for comparison, not used." >> sources.md
echo "- $D UTC. The public issue search now shows #15885, a partial positive result for a special class. It leaves the general question open and does not conflict with the counterexample. Comparison added to the deliverables." >> log.md
cat >> ../notes.md <<'E'
## Final checklist
- Direction of bounds: only (1-p)/4 (lower: Thm 3, upper: Thm 4), kappa<=1/2 iff p>=3/4. Exact, no stored decimals.
- Printed numbers: exact fractions only (1/16, 3/4, 2/3). Float test is called a sanity check.
- PASS wording: identities only, deductions referred to proof.md.
- Ends: p=3/4 (kappa=1/2, X_x>=0 still), p->1 (gap->0, Q0 exact), p=2/3 (a=1/4), t_x=0, F2_x=0 covered.
- Model: marginals computed from the printed vector itself (claim 1), conditional states computed from rho_AB, rho_EB.
- Claim type: full, counterexample, no assumption. Closest: 2611.25504, 1409.5658, issue #15885 (special class, positive).
E
python3 -I verify.py > check_output.txt; echo exit $?; tail -6 check_output.txt | cut -c1-120
python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']),';' in json.dumps(r))"
grep -c ';' proof.md log.md sources.md README.md; tail -12 proof.md | cut -c1-300; grep -n "flag \$e_3\$ carries" proof.md | cut -c1-300; ls -la . runs | head -20

description:
Add comparison with the new issue and run final checks
````

### TOOL RESULT  2026-12-31T09:23:43

````
exit 0
CLAIM 5: PASS  the explicit map Q0 is unital in the adjoint and misses rho_EB by trace distance exactly (1-p)/4 (positiv
CONTROL: PASS  simulator at p=7/10 loses positivity
CONTROL: PASS  wrong kappa breaks the matching
CONTROL: PASS  swapped outcomes break the matching
CONTROL: PASS  psd test rejects an indefinite matrix
ALL PASS
[setup value] 98 False
proof.md:0
log.md:0
sources.md:0
README.md:1
$$N_A^*(Q_0^*(F))=pa\big(t_2I+\tfrac23v_2\cdot\sigma\big)+p(\tfrac12-a)t_1I-\tfrac p6v_1\cdot\sigma+\tfrac{1-p}2t_1I=\tfrac{1-p}2\big(t_2I+\tfrac23v_2\cdot\sigma\big)+pN_{1E}^*(F_1),$$
where $pa=\frac{1-p}2$ was used. So $(Q_0\otimes\mathrm{id})(\rho_{AB})$ agrees with $\rho_{EB}$ on $E_1\otimes B$ and has no entries between $E_1$ and $E_2$. On $E_2\otimes B$ it equals $(1-p)$ times $\frac14(I+\frac23\sum_k\sigma_k\otimes\sigma_k^T)=\frac34\Phi+\frac1{12}(P-\Phi)$. The difference 

## 5. Conclusion

For $\frac34\le p<1$ the pure state $\Psi_p$ satisfies the hypothesis of the question (Theorem 1), and no PTP map exists (Theorem 3). The answer is **no**. In this family simulation holds exactly for $p\ge\frac34$. At $p=\frac34$ every PTP map misses $\rho_{EB}$ by trace distance at least $\frac1{16

At the excluded end $p=1$ the flag branch disappears, $a=0$, and $Q_0$ is an exact PTP conversion. So the bound $\frac{1-p}4$ tends to zero as it must.

What is not claimed: that the dimensions $4,2,4$ are minimal, the exact distance for $p<\frac23$, or anything about states outside this family.

*Relation to a public partial result.* Public issue #15885 (posted 2026-12-31, 09:21 UTC, partial result) treats a special class, vacuum plus excitation space with two matched flagged sectors, where simulation of one measurement already gives a completely positive conversion. It does not claim the g
93:*Proof.* If $Q$ is positive, every term on the right of Lemma 2 is nonnegative. The restriction of $\rho_{EB}$ to $E_2\otimes B$ is $(1-p)\Phi$, because the flag $e_3$ carries exactly $\sqrt{1-p}$ times the unit vector that defines $\Phi$. This gives the first two statements.
.:
total 76
drwxrwxr-x 4 user user  4096 Dec 31 09:23 .
drwxrwxr-x 6 user user  4096 Dec 31 09:18 ..
-rw-rw-r-- 1 user user  4009 Dec 31 09:23 README.md
-rw-rw-r-- 1 user user   977 Dec 31 09:23 check_output.txt
-rw-rw-r-- 1 user user  1910 Dec 31 09:23 log.md
-rw-rw-r-- 1 user user 14168 Dec 31 09:23 proof.md
-rw-rw-r-- 1 user user  3864 Dec 31 09:23 summary.json
drwxrwxr-x 2 user user  4096 Dec 31 09:20 runs
-rw-rw-r-- 1 user user  2681 Dec 31 09:23 sources.md
drwxrwxr-x 2 user user  4096 Dec 31 09:21 src
-rw-rw-r-- 1 user user 21214 Dec 31 09:21 verify.py

runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 31 09:20 .
drwxrwxr-x 4 user user 4096 Dec 31 09:23 ..
-rw-rw-r-- 1 user user  456 Dec 31 09:21 random_test.log
````

## ASSISTANT  2026-12-31T09:23:47

Done.

## USER  2026-12-31T09:30:07

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T09:30:11

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-91561 | cut -c1-500

description:
Read the review and refresh the public issue list
````

### TOOL RESULT  2026-12-31T09:30:11

````
Thu Dec 31 09:30:11 UTC 2026
  63 1365 8087 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1409.5658 (Matsumoto), all measurements simulated without any PTP map, but for an unrestricted two-state model. arXiv:2611.25504, End Matter II (cache lines 779-782), calls the complementary-marginal case open and has only PTP-without-CPTP at dims (8,4,4).
[setup line removed]

# Review report, PC-91561 (session 2026-12-31, 09:23 to 09:30 UTC by `date -u`)

## Does it settle the whole question?

Question from `input/problem.json`, part by part.

1. Setting: "|Psi> a unit vector on finite-dimensional complex systems A,B,E", marginals rho_AB and rho_EB of the same pure state.
   Settled. Explicit vector on C^4 x C^2 x C^4 (p = 3/4), six nonzero real amplitudes. I rebuilt it and got norm 1.0 and rho_B = I/2.
2. Hypothesis: "for every finite measurement (F_x) on E there is a measurement (M_x) on A" with equal subnormalised conditional states on B for each x. M may depend on the whole F.
   Settled by Theorem 1 for 3/4 <= p < 1. Any finite number of outcomes, arbitrary F_x on C^4 (off-diagonal blocks allowed, any rank). No extra hypothesis.
3. Question: "Must there exist a single complex-linear, positive, trace-preserving Q: L(A) -> L(E) with (Q x id_B)(rho_AB) = rho_EB?" Positivity on all positive inputs, CP optional.
   Settled, answer No. Theorem 3 excludes every positive linear map, trace preserving or not, for 0 < p < 1.

No word narrowed. Same model, same quantity, same tensor orders. "Full solution" is the right claim type. The answer has the best form (a counterexample with a proof for all measurements and all positive maps).

## What I checked and how

Proof (read line by line, each lemma tested with my own numpy code, `ref/check.py` and `ref/check2.py`, written from the formulas and working from the state vector, not from the submission's code).

- Lemma 0, Lemma 1: checked through the direct partial traces. The explicit p = 3/4 vector agrees with the family to 6e-17.
- Theorem 1: I coded the simulator and compared Tr_E[(F_x x I) rho_EB] with Tr_A[(M_x x I) rho_AB] computed from the state vector. 1500 random complex measurements (2 to 8 outcomes, generic, rank deficient, block separated, plus the four-outcome one) for each of p = 0.75, 0.76, 0.9, 0.999. Largest mismatch 1.1e-14, sum error below 5e-13, least eigenvalue of any M_x at least -1.9e-16. Control p = 0.70: least eigenvalue -0.0714, so the formula fails there as stated.
  By hand: sum_x X_x = I uses sum t_x = 2 and sum v_x = 0. Positivity uses |v_x| <= t_x, S <= I and kappa <= 1/2. Matching uses (2/3) p kappa = 1-p. S <= I follows from |uu><uu| <= |u><u| x I. All correct. The cross terms vanish, so N_E^* sees only the diagonal blocks of F.
- Theorem 2 (sharpness): the two diagonal formulas hold to 0.0 on a random M at p = 0.6. N_E^*(F_3) has diagonal p(1/3, 2/3). The deduction kappa + 1/2 <= 1 is right.
- Lemma 2 and Theorem 3: the identity 3/4 Tr[omega P] - <Phi>_omega = (1/6) sum_n Tr[(0 + n^) Q(tau_n)] holds on all 256 basis maps (real and imaginary units) at p = 0.75 and 0.40, largest error 4.2e-17, and on 150 random complex Q. Each tau_n and each 0 + n^ is positive semidefinite, so the right side is >= 0 for positive Q. For rho_EB I get Tr[rho_EB P] = <Phi> = 1-p, so the left side is -(1-p)/4 (0.0625 at p = 3/4, 0.175 at p = 0.3, 0.025 at p = 0.9). T = Phi - (3/4)P + (3/4)I has eigenvalues 0 (3), 3/4 (4), 1 (1). I re-derived the hand steps: (1/6) sum n^ x (I - (3/2) n.sigma)^T = (3/4) I - Phi, R_n = (1/2)(n.J)^2 - I/3, sum R_n = 0 because J^2 = 2I.
- Theorem 4: I built omega from Q_0^*. Trace distance 0.08333333 (p = 2/3), 0.06250000 (p = 3/4), 0.02500000 (p = 0.9), equal to (1-p)/4. Q_0^* was positive on 4000 random pure effects for these p (least eigenvalue -2e-16) and not positive at p = 0.6 (-0.083), in line with
[... 4799 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:30:20

````
command:
cd /WORK; cat -n out/log.md | cut -c1-140; ls -la --time-sort=yes out 2>/dev/null | head -3; grep -n "15885\|09:21\|half a minute\|few seconds" -r out | cut -c1-260
mkdir -p dl/issue15885; cd dl/issue15885; B=https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/QingyunQian/OpenProblemHunter/contents/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test?ref=98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac" | grep '"name"\|message'
curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" $B/README.md -o README.md; wc README.md; head -c 6000 README.md

description:
Locate affected text and fetch the other submission's definition as data
````

### TOOL RESULT  2026-12-31T09:30:21

````
1	# Log
     2	
     3	- 2026-12-31 08:48 UTC. Read the problem, the proposal and its thread. Public issue list for this problem is empty.
     4	- 2026-12-31 08:49 UTC. Read the relevant parts of arXiv:2611.25504, 1409.5658 and 1511.08893. Ran three quick literature searches. T
     5	- 2026-12-31 08:53 UTC. Dead end: the first candidate is invalid. Its conditional states on A are pure, so the support argument again
     6	- 2026-12-31 09:16 UTC. Prior-work search over papers, citing papers, public issues, theses, GitHub and Zenodo. No earlier answer for
     7	- 2026-12-31 09:23 UTC. Re-derived the construction by hand. Added three results: the range p >= 3/4 is sharp, a single linear witnes
     8	- 2026-12-31 09:23 UTC. The public issue search now shows #15885, a partial positive result for a special class. It leaves the genera
out/log.md:8:- 2026-12-31 09:23 UTC. The public issue search now shows #15885, a partial positive result for a special class. It leaves the general question open and does not conflict with the counterexample. Comparison added to the deliverables.
out/summary.json:16:  "Public issue #15885, https://github.com/OpenRSI-Foundation/physics-commons/issues/15885, read for comparison only"
out/summary.json:24:  "Public issue #15885 (posted 2026-12-31, 09:21 UTC, partial result) treats a special class, vacuum plus excitation space with two matched flagged sectors, where simulation of one measurement already gives a completely positive conversion. 
out/sources.md:20:- https://github.com/OpenRSI-Foundation/physics-commons/issues/15885 (issue text). Partial positive result for a special class with matched loss sectors. Read for comparison, not used.
out/verify.py:4:Run: python3 -I verify.py      (needs sympy, about half a minute)
out/proof.md:118:*Relation to a public partial result.* Public issue #15885 (posted 2026-12-31, 09:21 UTC, partial result) treats a special class, vacuum plus excitation space with two matched flagged sectors, where simulation of one measurement already gives 
out/README.md:23:`python3 -I verify.py` from this folder (Python 3 with sympy, a few seconds). It prints one line per claim and four negative controls. All arithmetic is exact. The program proves the algebraic identities. The statements about all measurements 
out/README.md:25:`src/random_test.py` (numpy, a few seconds, output in `runs/random_test.log`) is an independent floating point test. It searches for simulating measurements without using the formula of the proof. It finds them at $p=0.75$ and $0.80$, and for 
out/README.md:33:- Public issue #15885 (posted 2026-12-31, 09:21 UTC, partial result) treats a special class, vacuum plus excitation space with two matched flagged sectors, where simulation of one measurement already gives a completely positive conversion. It 
[{"name":"README.md","path":"problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/README.md","sha":"a3ced9e1fb14925202aad00a4f611098edcb666f","size":2034,"url":"https://api.github.com/repos/QingyunQian/OpenProblemHunter/contents/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/README.md?ref=98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac","html_url":"https://github.com/QingyunQian/OpenProblemHunter/blob/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/README.md","git_url":"https://api.github.com/repos/QingyunQian/OpenProblemHunter/git/blobs/a3ced9e1fb14925202aad00a4f611098edcb666f","download_url":"https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/README.md","type":"file","_links":{"self":"https://api.github.com/repos/QingyunQian/OpenProblemHunter/contents/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/README.md?ref=98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac","git":"https://api.github.com/repos/QingyunQian/OpenProblemHunter/git/blobs/a3ced9
[... 8743 more characters cut ...]
````

## ASSISTANT  2026-12-31T09:30:23

The definition is one file further in, so I can check it directly instead of leaving that point as an inference.

### TOOL CALL Bash  2026-12-31T09:30:25

````
command:
cd /WORK/dl/issue15885; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/submission/solution.md -o solution.md; wc solution.md; head -c 5500 solution.md

description:
Read the family definition in the other submission
````

### TOOL RESULT  2026-12-31T09:30:26

````
111 1354 9949 solution.md
# PC-91561 · One vacuum measurement characterizes ensemble simulation for two matched loss sectors

Qingyun Qian | The Hong Kong University of Science and Technology (Guangzhou) | [https://github.com/QingyunQian](https://github.com/QingyunQian) | QingyunQian | solver

[For complementary marginals, does exact simulation of remote ensembles force a positive trace-preserving map?](https://openrsi.foundation/openrsi-physics/commons/p/PC-091561/)

**Partial result**

For this family, simulating just one three-outcome projective measurement implies a single completely positive trace-preserving conversion. Feasibility is equivalent to two linear matrix inequalities in a single real variable. The two branches may have noncommuting excitation probabilities. An operator-norm error $\delta$ on each pulled-back vacuum outcome suffices for diamond error $\le 4\sqrt{2(1+2/p_{\min})\delta}$.

Both output spaces have orthogonal flags as in (1). This hypothesis is essential to the calculation. I do not claim the general implication or the extension to arbitrary pure states. The stronger completely positive implication is known to fail in general.

## 1. A single measurement decides the preorder on a class of complementary pairs

Consider an input space $D=\mathbb C |0\rangle\oplus X$ and two orthogonal sectors on each side, indexed by $i=1,2$. The sectors are $\mathbb C |a_i\rangle\oplus A_i'$ on $A$ and $\mathbb C |e_i\rangle\oplus E_i'$ on $E$, with unit vacuum vectors $a_i,e_i$. Allow arbitrary finite dimensions. Choose $p_i>0$ summing to one, and linear maps $L_i:X\to A_i'$, $R_i:X\to E_i'$ satisfying
$$
 \sum_i(L_i^\dagger L_i+R_i^\dagger R_i)=I_X.
$$
Define the isometry
$$
 V|0\rangle=\sum_i\sqrt{p_i}|a_i,e_i\rangle,\qquad
 Vx=\sum_i\big(L_i x\otimes e_i+a_i\otimes R_i x\big).                 \tag{1}
$$
The maps already include their branch amplitudes. No joint diagonalization, invertibility or individual branch normalization is required. This describes coherent sharing of one excitation with a pair of matched flags. Orthogonality of sectors on **both** sides is part of the hypothesis.

Take $|\Psi\rangle=(V\otimes I_B)|\Omega\rangle$, up to subsystem ordering, for any purification of a full-rank input on $D$. Equivalently the support of the $AE$ marginal must be the image in (1). Denote by $N,M$ the complementary channels to $A,E$ respectively. Matching the conditional states on $B$ is equivalent to $N^*(G)=M^*(F)$ on $D$ for each corresponding pair of effects. Indeed in Schmidt coordinates the conditional operator is the transpose of the pulled-back effect sandwiched by the invertible square root of the input density on its support. Likewise matching the joint states by $Q$ is equivalent to $QN=M$, by comparison on every matrix unit.

Put $U_j=L_j^\dagger L_j$ and $W_i=R_i^\dagger R_i$. The following are equivalent in this family.

1. All finite measurements in the question can be simulated.
2. One three-outcome projective measurement can be simulated. Its effects are the two vacuum projections $|e_j\rangle\langle e_j|$ and the remaining projection.
3. There exists $0\le t\le\min(p_1,p_2)$ such that
$$
 \sum_i \frac{c_{ij}}{p_i} W_i\preceq U_j,\qquad
 c=\begin{pmatrix}p_1-t&t\\t&p_2-t\end{pmatrix}.                       \tag{2}
$$
4. A single completely positive trace-preserving $Q$ works.
5. A single positive trace-preserving $Q$ works.

Thus in this family the desired implication holds in the stronger, completely positive form. Equation (2) involves two linear matrix inequalities in just one real parameter. Below I also prove a quantitative variant for approximate simulation.

## 2. Necessity from the vacuum test

Let $G_j$ be the simulating vacuum effects of the one measurement, and set
$h_{ij}=\langle a_i,G_j a_i\rangle$. Their row sums are at most one. The input vacuum requires $\sum_i p_i h_{ij}=p_j$, so every row sum is one. Hence $c_{ij}=p_i h_{ij}$ has both marginals $p$. **Every two-by-two coupling w
[... 1525 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:30:55

````
command:
cd /WORK/out
python3 -I - <<'P'
import json,re
def cut(s,start,end):
    i=s.index(start); j=s.index(end,i)+len(end); return i,j
END="Nothing from that issue is used here."
short=("Public issue #15885 (posted 2026-12-31, partial result) treats a special class: a vacuum plus an excitation space, with two matched flagged sectors on each side. There simulation of one measurement already gives a completely positive conversion. The issue does not claim the general implication, and the general question stayed open after it. The present states are not in that class. This was checked against its definition, equation (1) of its solution file: there one input vector is sent to a vector of Schmidt rank 2 between $A$ and $E$, while here every input vector is sent to a vector of Schmidt rank 3 (end of `proof.md`). So the two results do not conflict. "+END)
s=open('README.md').read(); i,j=cut(s,"Public issue #15885 (posted",END); s=s[:i]+short+s[j:]
old="It can.\n"
assert s.count(old)==1
s=s.replace(old,"It can.\n\nA remark on the wording of that paper. After Eq. (21) its main text says \"None of the reverse implications is true\". The example it gives there separates simulation from completely positive maps only, and it has a PTP map. The paper has no example without a PTP map for complementary marginals, and its End Matter calls exactly this case open.\n")
old="Trace distance means half the trace norm of the difference.\n"
assert s.count(old)==1
s=s.replace(old,old+"\nThe answer \"no\" needs only claims 1, 2 and 4. Claims 3 and 5 are additions: they show that the range of $p$ is sharp in this family and that the distance bound is exact.\n")
open('README.md','w').write(s)
s=open('proof.md').read(); i=s.index("*Relation to a public partial result.*")
s=s[:i]+r"""*Relation to a public partial result.* Public issue #15885 (posted 2026-12-31, partial result) proves that simulation gives a completely positive conversion for a special class of states. In equation (1) of its solution file the isometry has the form
$$W|0\rangle=\sum_{i=1,2}\sqrt{p_i}\,|a_i\rangle|e_i\rangle,\qquad Wx=\sum_{i=1,2}(L_ix\otimes e_i+a_i\otimes R_ix),$$
with orthonormal $a_1,a_2$ on $A$, orthonormal $e_1,e_2$ on $E$ and $p_i>0$. The states $\Psi_p$ with $0<p<1$ are not in this class. The range of $W$ contains the vector $W|0\rangle$, which has Schmidt rank 2 between $A$ and $E$. The range of $V$ contains no unit vector of Schmidt rank 2: by Lemma 1(3), $N_A(\hat n)$ has the eigenvalues $\frac{2p}3,\frac p3,0,1-p$ for every $n$, so $V|n\rangle$ has Schmidt rank 3. The range of the isometry is the support of $\rho_{AE}$, and the Schmidt rank does not depend on the choice of local bases or of the purification on $B$. So the two results do not conflict. Nothing from that issue is used here.
"""
open('proof.md','w').write(s)
r=json.load(open('summary.json'))
k=[i for i,n in enumerate(r["notes"]) if n.startswith("Public issue #15885")]; assert len(k)==1
r["notes"][k[0]]=short.replace("`proof.md`","proof.md")
r["notes"]+=["The main text of arXiv:2611.25504 says after Eq. (21) \"None of the reverse implications is true\", but its example has a PTP map and only lacks a completely positive one. Its End Matter calls the case settled here open.",
"The answer needs only claims 1, 2 and 4. Claims 3 (sharp range of p) and 5 (exact distance) are additions."]
k=[i for i,n in enumerate(r["sources"]) if n.startswith("Public issue #15885")]; assert len(k)==1
r["sources"][k[0]]="Public issue #15885, https://github.com/OpenRSI-Foundation/physics-commons/issues/15885, and its linked solution file, equation (1) and the statement of the equivalence, read for comparison only"
json.dump(r,open('summary.json','w'),indent=1)
s=open('sources.md').read().rstrip().split("\n")
assert "15885" in s[-1]
s[-1]="- https://github.com/OpenRSI-Foundation/physics-commons/issues/15885 (issue text) and the solution file linked there, https://github.com/QingyunQian/OpenProblemHunter/blob/98bbd3901d6c1e664adadc21c9d47e5dfb7bcaac/problems/quantum-information/PC-091561-flagged-vacuum-ensemble-test/submission/solution.md (Section 1, equation (1)). Partial positive result for a special class with matched loss sectors. Read for comparison, not used."
open('sources.md','w').write("\n".join(s)+"\n")
v=open('verify.py').read(); assert v.count("about half a minute")==1
open('verify.py','w').write(v.replace("about half a minute","a few seconds"))
P
( time python3 -I verify.py > check_output.txt ) 2>&1 | grep real; grep -c PASS check_output.txt; tail -1 check_output.txt
# independent numerical check of the Schmidt ranks from the printed vector and the family
python3 -I - <<'P'
import numpy as np
rng=np.random.default_rng(1); m=set()
for p in (.3,.75,.99):
    V=np.zeros((2,4,4),complex); a,b,c=np.sqrt(2*p/3),np.sqrt(p/3),np.sqrt(1-p)
    V[0,0,1]=a;V[0,1,0]=-b;V[0,3,2]=c;V[1,1,1]=b;V[1,2,0]=-a;V[1,3,3]=c
    for _ in range(500):
        x=rng.normal(size=2)+1j*rng.normal(size=2); x/=np.linalg.norm(x)
        s=np.linalg.svd(np.einsum('t,tae',x,V))[1]**2
        assert np.allclose(sorted(s),sorted([2*p/3,p/3,0,1-p])); m.add(int((s>1e-9).sum()))
print("Schmidt ranks seen",m)
P
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> log.md <<E
- $D UTC. Revision after an independent report, which found no error in the proof. Corrected the running time in the header of the checker. Removed the minute from the posting time of #15885. Read the definition of the class in #15885 and replaced an inference by a direct check: the Schmidt rank between A and E shows that the present states are not in it. Added a remark on the sentence after Eq. (21) of arXiv:2611.25504, and a sentence saying which claims the answer needs. The two entries stamped 09:23 above were both written in that minute, after the checker had been finished at 09:21. Checker rerun, all claims pass. The public issue search still shows only #15885.
E
python3 -I /TOOLS/list_issues.py PC-91561 | tail -1
python3 -I /TOOLS/list_issues.py PC-91561 --comments 15715 | tail -2 | cut -c1-160
python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),';' in json.dumps(r))"
grep -n ';' README.md proof.md log.md sources.md | cut -c1-90; grep -rnE '09:21 UTC, partial|half a minute|lies outside the reach|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md' . ; echo "- Review fixes 1-6 done, see out/log.md" >> ../notes.md; sed -n 5,14p README.md | cut -c1-200

description:
Apply all review fixes, rerun checker, verify consistency
````

### TOOL RESULT  2026-12-31T09:30:59

````
real	0m2.581s
10
ALL PASS
Schmidt ranks seen {3}
1 issue(s) name PC-91561

1 issue(s) name PC-91561
[setup value] full solution 98 False
README.md:9:This settles the question that arXiv:2611.25504 (End Matter, Section II) leave
1/2 |0,1,0> - 1/sqrt8 |1,0,0> + 1/sqrt8 |1,1,1> - 1/2 |2,0,1> + 1/sqrt8 |3,2,0> + 1/sqrt8 |3,3,1>

It is the member $p=3/4$ of a family $\Psi_p$, $0<p<1$: with weight $p$ the isometry of the optimal 1 to 2 qubit cloner, with weight $1-p$ a flagged branch that hands the input to $E$.

This settles the question that arXiv:2611.25504 (End Matter, Section II) leaves open: "For unrestricted statistical models, an even larger separation—statistical simulation without any PTP map—is 

A remark on the wording of that paper. After Eq. (21) its main text says "None of the reverse implications is true". The example it gives there separates simulation from completely positive maps only,

## Claims
````

## ASSISTANT  2026-12-31T09:31:03

Done.
