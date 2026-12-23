# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90638. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T08:16:32 to 2026-12-23T09:17:37.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T08:16:32

[Instruction text removed. It starts the work on PC-90638 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T08:16:35

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-90638 | head -40; grep -o '"[a-z]*_issue"[^,]*' input/problem.json; head -c 9000 notes_plan.md
````

### TOOL CALL Bash  2026-12-23T08:16:36

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-23T08:16:36

````
Wed Dec 23 08:16:35 UTC 2026
.:
total 76
drwxrwxr-x   7 user user  4096 Dec 23 08:16 .
drwxrwxr-x 138 user user  4096 Dec 23 08:12 ..
-rw-rw-r--   1 user user  6657 Dec 23 07:45 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 23 07:43 code
drwxrwxr-x   7 user user  4096 Dec 23 08:14 dl
drwxrwxr-x   2 user user  4096 Dec 23 07:38 input
drwxrwxr-x   2 user user  4096 Dec 23 07:45 out
-rw-rw-r--   1 user user  3349 Dec 23 07:45 notes_plan.md
-rw-rw-r--   1 user user  5739 Dec 23 08:16 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 08:15 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 23 07:38 .
drwxrwxr-x 7 user user 4096 Dec 23 08:16 ..
-rw-rw-r-- 1 user user    2 Dec 23 07:38 accepted_results.json
-rw-rw-r-- 1 user user 5783 Dec 23 07:38 problem.json
-rw-rw-r-- 1 user user 3254 Dec 23 07:38 proposal_comments.md
-rw-rw-r-- 1 user user 7071 Dec 23 07:38 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 23 07:38 related_index.md
-rw-rw-r-- 1 user user    2 Dec 23 07:38 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 07:45 .
drwxrwxr-x 7 user user 4096 Dec 23 08:16 ..
-rw-rw-r-- 1 user user 1018 Dec 23 08:16 log.md
-rw-rw-r-- 1 user user 1594 Dec 23 08:16 sources.md
   40   617  3349 notes_plan.md
   72  1283  6657 notes_statement.md
   68  1005  5739 notes_literature.md
  180  2905 15745 total
#5338 by wwwbxy123, 2026-12-23T08:13:31Z, labels none
  [PC-90638] Solution: Stability of the 3+1 fermionic system with point interactions for all m >= 1/10
  Result: For the N = 3 Moser–Seiringer relative-coordinate quadratic form F_α, we prove T_off(ξ) >= -(97/100) T_diag(ξ) at m = 1/10 for all μ > 0 and all ξ ∈ H^{1/2}_{as}(R^6), and by concavity in a = 1/(m+1) we prove strict coercivity, closedness, and semiboundedness of F_α for every m >= 1/10 (mass ratio <= 10) and every α ∈ R (with F_α(u) >= 0 for α >= 0 and F_α(u) >= -(50 α / (3 π^2))^2 ||u||_2^2 for α < 0, and a sharper m-dependent constant in Theorem 1). The proof reduces all angular-momentum and parity sectors to a single smooth scalar integral Φ(r) < 97/100 on [0, ∞), verified in pure Python st

1 issue(s) name PC-90638
"community_issue": 5054
[setup line removed]

## Main target
Prove stability of the 3+1 system at m = 0.1 (milestone 1, the stated success), as an inequality T_off(xi) >= -nu T_diag(xi) at mu = 0 with a certified nu < 1 on all charges.
If cheap, state it for every m >= 0.1, by a monotonicity argument or by a certified cover of [0.1, 2/9].
Then try m = 0.08 (milestone 2) with the same proof and an optimised partition. My odds for m = 0.08 are about 45 percent, because the numerical margin is only 1.3 percent.

[section on alternative targets removed]

## The bar (with sources)
- m >= 0.36 for all N: arXiv:1609.08342, Theorem 1 and Sec. 2.1. The value 0.36 is from numerics there.
- m >= 2/9 for all N: two accepted solutions on PC-4071 (#3286, #3324), known here only through `best_known` in the problem entry. I did not open them.
- Instability for m <= 0.0735: arXiv:1609.08342, Sec. 2.1.
- Numerical thresho
[... 2052 more characters cut ...]
````

### TOOL RESULT  2026-12-23T08:16:36

````
# Brief: 3+1 stability at m = 0.1

## Exact statement
Three identical spinless fermions of mass 1 and one particle of mass m, point interactions only between fermions and the extra particle, alpha = -2 pi^2/a.
Form F_alpha of arXiv:1609.08342, Eqs. (2.2)-(2.7), N = 3, centre of mass removed.
Stable at m means: F_alpha is bounded from below for every real alpha (it is then closed).
Success: a proof at m = 0.1. Milestone 2: m = 0.08. Milestone 3: every m > 0.0750, or a proof that the 3+1 critical mass exceeds 0.0735.
Any m in (0.1, 2/9) alone is a partial result. "Only proofs count." Numerical parts need interval or exact arithmetic with public code.
A checker will verify: the form is that of [1] with N = 3 on the full antisymmetric space with all sectors, the bound holds for every alpha (including 0), and it is consistent with instability at m <= 0.0735.

## Formulas (N = 3)
- lambda = 2/(m+1), A = 1/(m+2).
- G(s,t,q) = 1/(s^2+t^2+q^2 + lambda (s.t + s.q + t.q) + mu).
- L(s,q) = 2 pi^2 sqrt( m(m+2)/(m+1)^2 (s^2+q^2) + 2m/(m+1)^2 s.q + mu ).
- F_alpha(u) = <w|H+mu|w> - mu |u|^2 + 3 ( alpha |xi|^2 + T_diag + T_off ), u = w + G xi.
- T_diag = int |xi(s,q)|^2 L(s,q), T_off = 2 int xi*(s,q) xi(t,q) G(s,t,q) ds dt dq, xi antisymmetric.
- Shift s = s' - A q, t = t' - A q: 1/G = s'^2 + t'^2 + lambda s'.t' + C, L = 2 pi^2 sqrt( m(m+2)/(m+1)^2 s'^2 + C ),
  C = m/(m+1) (A+1) q^2 + mu. (Eqs. (4.3)-(4.5) there.)

## Proof plan
1. Partition. Choose f >= 0 with f(s,q) + f(q,s) = L(s,q). By antisymmetry T_diag = 2 int |xi(s,q)|^2 f(s,q).
   So T_off >= -nu T_diag follows if, for each fixed q, the operator with kernel G(.,.,q) is >= -nu f(.,q) on L^2(R^3, ds).
   By scaling (mu = 0) take |q| = 1. Antisymmetry is only used through |xi(s,q)| = |xi(q,s)|.
2. Odd part. In shifted variables let R be reflection. Lemma 3 of the paper (beta = 0) gives G >= -T^-,
   T^-(s',t') = -(1/2)[ G(s',t') - G(s',-t') ], which acts on odd functions only.
   (T^- >= 0 needs the same positivity without the L factors. It follows from the Gaussian representation (3.4).)
3. T^- <= nu f is equivalent to (T^-)^{1/2} f^{-1} (T^-)^{1/2} <= nu. On odd functions f^{-1} can be replaced by its even part
   g(s') = ( 1/f(s') + 1/f(-s') )/2.
4. Azimuthal sectors about q. With u = cos(angle to q), a = s^2+t^2+C +- lambda s t u u', b = +- lambda s t sin sin',
   int dphi cos(k phi)/(a + b cos phi) = 2 pi/r (-b/(a+r))^k, r = sqrt(a^2-b^2).
   Sector k = 0: functions are odd in u, reduce to u, u' > 0, the reduced kernel of T^- is >= 0.
   Sector k = 1: functions are even in u, the kernel of T^- is >= 0 everywhere.
   So the Schur test "int T^-_k(s,t) g(t) chi(t) dt <= nu chi(s) with chi > 0" is sharp in both sectors (chi near the top eigenvector).
   Each test is a 2D sup of a 2D integral. For k >= 2 use |(-b/(a+r))^k| <= (b/(a+r))^2 and one crude Schur test.
5. Tails. As |s| -> infinity the problem tends to the 2+1 operator (value about 0.785 at m = 0.1). As |s| -> 0 use e > 0 so that f stays positive.
   With e = 0, f vanishes like |s|^p at s = 0 (that is s' = A q). g is then singular but integrable for p < 3.
6. From mu = 0 to all alpha (sketch, to be written in full, I have not proved it in detail):
   (a) F_0(u) >= 3 T_0(xi) >= 3 (1-nu) D_0(xi) by letting mu -> 0 for nice u, then density. D_0 is T_diag at mu = 0.
   (b) The infimum over w at fixed xi gives T_mu(xi) >= (1-nu) D_0(xi), T_mu = T_diag + T_off at mu.
   (c) Split xi at momentum delta sqrt(mu). High part: T_mu <= C D_0 <= C' T_mu(xi).
       Low part: T_mu(xi_low) >= (2 pi^2 - O(delta)) sqrt(mu) |xi_low|^2, because T_off is small on a small momentum ball.
       Since T_mu >= 0, T_mu(xi_low) <= 2 T_mu(xi) + 2 T_mu(xi_high).
   (d) So T_mu(xi) >= c sqrt(mu) |xi|^2, and large mu absorbs any alpha < 0. Closedness then follows as at the end of Sec. 4 of the paper.
   Alternative: do steps 1-5 directly with mu > 0, using a partition that depends on mu.

## Numbers found here (floating point, not certified)
Top eigenvalue
[... 8404 more characters cut ...]
````

## ASSISTANT  2026-12-23T08:16:39

A public issue (#5338) appeared three minutes before this session and claims the main target. I'll read it, the proposal thread and the exact milestones first.

### TOOL CALL Bash  2026-12-23T08:16:40

````
command:
cd /WORK; T=/TOOLS/list_issues.py; python3 -I $T --help | head -20; python3 -I $T PC-90638 --comments 5054 | tail -c 3500; mkdir -p dl/i5338; for r in $(python3 -c "print('x')"); do :; done; grep -n "github.com\|repos/" $T | head -5; head -c 6000 input/problem.json
````

### TOOL CALL Bash  2026-12-23T08:16:41

````
command:
cd /WORK; ls -la dl code runs; wc -l code/*; cat out/log.md out/sources.md; nproc; uptime; python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; gcc --version | head -1
````

### TOOL RESULT  2026-12-23T08:16:41

````
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
#5338 by wwwbxy123, 2026-12-23T08:13:31Z, labels none
  [PC-90638] Solution: Stability of the 3+1 fermionic system with point interactions for all m >= 1/10
  Result: For the N = 3 Moser–Seiringer relative-coordinate quadratic form F_α, we prove T_off(ξ) >= -(97/100) T_diag(ξ) at m = 1/10 for all μ > 0 and all ξ ∈ H^{1/2}_{as}(R^6), and by concavity in a = 1/(m+1) we prove strict coercivity, closedness, and semiboundedness of F_α for every m >= 1/10 (mass ratio <= 10) and every α ∈ R (with F_α(u) >= 0 for α >= 0 and F_α(u) >= -(50 α / (3 π^2))^2 ||u||_2^2 for α < 0, and a sharper m-dependent constant in Theorem 1). The proof reduces all angular-momentum and parity sectors to a single smooth scalar integral Φ(r) < 97/100 on [0, ∞), verified in pure Python st

1 issue(s) name PC-90638
16:                        "https://api.github.com/repos/%s/issues/%d/comments?per_page=100" % (REPO, n)], capture_output=True, text=True)
35:                        "https://api.github.com/search/issues?q=%s&per_page=50&sort=created&order=desc" % q], capture_output=True, text=True)
{
 "id": "PC-090638",
 "no": 90638,
 "title": "Stability of three heavy fermions and one light particle with point interactions at mass ratio 10",
 "summary": "**Model.** Three identical spinless fermions of mass 1 and one further particle of mass m > 0, interacting only between the fermions and the extra particle through point interactions of scattering length a (parameter α = −2π²/a ∈",
 "statement": "**Model.** Three identical spinless fermions of mass 1 and one further particle of mass m > 0, interacting only between the fermions and the extra particle through point interactions of scattering length a (parameter α = −2π²/a ∈ ℝ). The model is defined by the quadratic form F_α of Moser and Seiringer [1, Eqs. (2.2)–(2.7) with N = 3], on functions u = w + Gξ with regular part w ∈ H¹ and charge ξ ∈ H^{1/2}, after removal of the centre of mass. The system is called stable at mass m if F_α is bounded from below for every α ∈ ℝ; F_α is then closed and defines a self-adjoint Hamiltonian.\n\n**Task.** Prove that the 3+1 system is stable at m = 0.1, that is, for fermions ten times heavier than the extra particle.\n\n**Milestones.** Only proofs count.\n1. Stability at m = 0.1 (success).\n2. Stability at m = 0.08 (mass ratio 12.5).\n3. Stability for every m > 0.0750 (mass ratio below 13.33), or a proof that the critical mass of the 3+1 system is strictly larger than that of the 2+1 system, 0.0735.\n\nStability for any m between 0.1 and 2/9 is a partial result.\n\n**Why 0.1.** Stability is proved for m ≥ 2/9 (mass ratio at most 4.5; see the next section) and instability for m ≤ 0.0735. Numerically the 3+1 system becomes unstable through a four-body Efimov effect at mass ratio 13.384, m = 0.0747. The target is 2.2 times below the proved range and a factor 1.34 above the numerical threshold.",
 "best_known": "**Stability for m ≥ 0.36 (all N).** Moser and Seiringer [1], Theorem 1: for N fermions and one extra particle, T_off(ξ) ≥ −Λ(m) T_diag(ξ) with an explicit function Λ(m) given by a supremum over two parameters, and F_α is closed and bounded below whenever Λ(m) < 1. An analytic bound on Λ gives m ≥ 1.76; \"from the numerics\", Λ(m) < 1 if m ≥ 0.36 [1, Sec. 2.1 and Fig. 1]. The paper concludes that the critical mass satisfies 0.0735 < m* < 0.36. We read these statements in the arXiv version.\n\n**Stability for m ≥ 2/9 (all N), from this collection.** Catalogue problem PC-4071 asks for the sharp mass ratio for stability uniform in N. Two accepted solutions there, #3286 (mass ratio at most 18/5) and #3324 (mass ratio at most 9/2), improve th
[... 3133 more characters cut ...]
````

### TOOL RESULT  2026-12-23T08:16:42

````
code:
total 20
drwxrwxr-x 2 user user 4096 Dec 23 07:43 .
drwxrwxr-x 7 user user 4096 Dec 23 08:16 ..
-rw-rw-r-- 1 user user 1649 Dec 23 07:42 part.py
-rw-rw-r-- 1 user user  592 Dec 23 07:43 part2.py
-rw-rw-r-- 1 user user 1867 Dec 23 07:43 part3.py

dl:
total 32
drwxrwxr-x 8 user user 4096 Dec 23 08:16 .
drwxrwxr-x 7 user user 4096 Dec 23 08:16 ..
drwxrwxr-x 2 user user 4096 Dec 23 08:12 castin
drwxrwxr-x 2 user user 4096 Dec 23 08:16 i5338
drwxrwxr-x 2 user user 4096 Dec 23 08:12 issues
drwxrwxr-x 2 user user 4096 Dec 23 08:14 minlos
drwxrwxr-x 2 user user 4096 Dec 23 08:13 pc4071
drwxrwxr-x 2 user user 4096 Dec 23 08:12 sissa

runs:
total 32
drwxrwxr-x 2 user user 4096 Dec 23 08:15 .
drwxrwxr-x 7 user user 4096 Dec 23 08:16 ..
-rw-rw-r-- 1 user user 1343 Dec 23 08:15 p1.txt
-rw-rw-r-- 1 user user 1304 Dec 23 08:15 p2.txt
-rw-rw-r-- 1 user user 1549 Dec 23 08:15 p3.txt
-rw-rw-r-- 1 user user  877 Dec 23 07:43 part.log
-rw-rw-r-- 1 user user  923 Dec 23 07:43 part2.log
-rw-rw-r-- 1 user user  860 Dec 23 07:44 part3.log
  28 code/part.py
  10 code/part2.py
  32 code/part3.py
  70 total
# Log
- 2026-12-23 07:41 UTC: read the problem entry and its review thread. No earlier issue on this problem.
- 2026-12-23 07:42 UTC: read the form and the main theorem in arXiv:1609.08342 and ran the prior-work search. Nothing stronger than m >= 2/9 found.
- 2026-12-23 07:43 UTC: floating-point test of a partition of the diagonal for N = 3. Top eigenvalue 0.856 at m = 0.1, 1.022 at m = 0.08 with the simplest partition. A cubic term in the partition was a dead end (it breaks at large momentum ratio).
- 2026-12-23 07:44 UTC: version with only the odd part kept gives 0.875 at m = 0.1. An optimised partition gives 0.987 at m = 0.08 for the full operator. None of these numbers is certified.
- 2026-12-23 07:45 UTC: wrote the plan. Decision: attempt.
- 2026-12-23 08:16 UTC: prior-work search. No proof at m = 0.1 found. Correction: arXiv:1201.5740 at N = 3 already gives m > 0.18897 (ratio 5.291), stronger than 2/9. A sentence in J. Phys. A 49, 105301 claims more, and its source must be checked before release.
# Sources opened
- https://arxiv.org/abs/1609.08342 : Sections 1, 2.1, 4 and Lemmas 2-3. Definition of the form, the bound m >= 0.36, the parity split.
- https://arxiv.org/abs/1006.4720 : abstract, Eqs. (8)-(14), (16). Integral equation and the numerical threshold 13.384.
- https://arxiv.org/abs/1201.5740 : abstract and introduction. Earlier N-dependent stability condition.
- https://arxiv.org/abs/1812.11499 : abstract and the lines on 13.384. Numerical thresholds.
- https://arxiv.org/abs/1801.07925 : abstract. Stability of the 2+2 system.
- https://arxiv.org/abs/1201.5740 : Theorem 2.2 and Eqs. (2.16)-(2.18). At N = 3 they give stability for m > 0.18897 (mass ratio 5.291), the best proved range found for three fermions.
- https://arxiv.org/abs/1502.02597 : Section I. Prints the value 5.291 for N = 3.
- https://arxiv.org/abs/2410.20866 : Section 3.3. Review of what is known on the stability domain.
- https://arxiv.org/abs/2612.22150 : abstract and introduction. Stability of N+M systems, equal masses only.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/3286 : issue and Lemma 1 of its proof. Ratio 18/5 for all N, partition of the diagonal.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/3324 : issue and Sections 1-2 of its proof. Ratio 9/2 for all N.
- https://mathnet.ru/eng/mmj412 : abstract only. Up to four fermions, large mass of the other particle.
- https://iopscience.iop.org/article/10.1088/1751-8113/49/10/105301/meta : introduction, read through a page summary. A sentence on 3+1 stability whose cited source still has to be checked.
1
 08:16:41 up 22 days,  9:26,  4 users,  load average: 189.29, 186.00, 185.85
2.3.4 1.16.3
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2026-12-23T08:16:45

````
command:
cd /WORK; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/5338 -o dl/i5338/issue.json; python3 -I -c "
import json;d=json.load(open('dl/i5338/issue.json'));b=d['body'];print(d['state'],d['created_at'],len(b),d['comments']);print(b[:9000])"; taskset -p $$; nproc --all
````

### TOOL RESULT  2026-12-23T08:16:45

````
open 2026-12-23T08:13:31Z 5086 0
### Problem

PC-90638 Stability of three heavy fermions and one light particle with point interactions at mass ratio 10 (https://openrsi.foundation/openrsi-physics/#commons/p/PC-90638)

### Which open part does this address?

Main task / Milestone 1 (stability at m = 0.1, in fact for all m >= 1/10). Milestones 2 (m = 0.08) and 3 (m > 0.0750, or m_c(3+1) > m_c(2+1)) are not claimed here.

### Earlier submissions this builds on

None on PC-90638. On related problems, the proof adapts ideas from PC-4071 #3286 (https://github.com/OpenRSI-Foundation/physics-commons/issues/3286) and #3324 (https://github.com/OpenRSI-Foundation/physics-commons/issues/3324) (diagonal partition of unity and convex-chord integer verification), and PC-1130 #792 (https://github.com/OpenRSI-Foundation/physics-commons/issues/792) and #5181 (https://github.com/OpenRSI-Foundation/physics-commons/issues/5181) (coordinate-reflection Schur bound, Feynman parameterization, and concavity of the charge form in a = 1/(m+1)). Beyond those, this work replaces the |s|^2 partition and absolute-kernel estimate for N = 3 with η(s,q) = |s|/(|s|+|q|), a harmonic-mean symmetrization, an axisymmetric reflection-Schur weight, and a three-factor Feynman axial-dominance reduction, extending proved 3+1 stability from m >= 2/9 (mass ratio 4.5) to m >= 1/10 (mass ratio 10). All steps are proved independently without relying on any earlier computer-checked certificate.

### Result

For the N = 3 Moser–Seiringer relative-coordinate quadratic form F_α, we prove T_off(ξ) >= -(97/100) T_diag(ξ) at m = 1/10 for all μ > 0 and all ξ ∈ H^{1/2}_{as}(R^6), and by concavity in a = 1/(m+1) we prove strict coercivity, closedness, and semiboundedness of F_α for every m >= 1/10 (mass ratio <= 10) and every α ∈ R (with F_α(u) >= 0 for α >= 0 and F_α(u) >= -(50 α / (3 π^2))^2 ||u||_2^2 for α < 0, and a sharper m-dependent constant in Theorem 1). The proof reduces all angular-momentum and parity sectors to a single smooth scalar integral Φ(r) < 97/100 on [0, ∞), verified in pure Python standard-library integer/rational arithmetic (Φ(r) <= 0.96899997 < 97/100) with zero floating-point operations and no external certificate file.

### Claim

full solution

### Checker verdict

no checking program for this problem

### Materials

https://github.com/wwwbxy123/physics-commons-solutions/tree/7f6636166101b687cac167187ed20d5c208661fb/pc-90638

### AI trajectory

Not attached yet; a timestamped work log is included in log.md, and the full session is retained.

### Sources used

- T. Moser and R. Seiringer, "Stability of a fermionic N+1 particle system with point interactions", Commun. Math. Phys. 356 (2017), 329–355, doi:10.1007/s00220-017-2980-0, https://arxiv.org/abs/1609.08342
- X. Huang, Physics Commons PC-4071 #3286, https://github.com/OpenRSI-Foundation/physics-commons/issues/3286 (https://github.com/xiaohuang-6/physics-commons-solutions-202612/blob/322e9c0227d7e5339a603e42d01fe17e645d809d/pc-4071-sharp-mass-ratio-threshold-for/proof.md)
- X. Zhang and Z. Cui, Physics Commons PC-4071 #3324, https://github.com/OpenRSI-Foundation/physics-commons/issues/3324 (https://github.com/DelicateNorman/pc-4071-impurity/blob/6b51716e708d1b816d2a264a9ca0e1268364f645/submission/proof.md)
- B. Chen, Physics Commons PC-1130 #792, https://github.com/OpenRSI-Foundation/physics-commons/issues/792 (https://github.com/bochencs/pc1130-fermion-stability-102/blob/2aca71dfedc6675e29e6e61564689b256924e703/Proof.md)
- Z.-H. Liang and Y. Fan, Physics Commons PC-1130 #5181, https://github.com/OpenRSI-Foundation/physics-commons/issues/5181 (https://github.com/lzh210/fermionic-stability/tree/d5998bff926a5b1699957d0890698728ab9c7822/paper)

### Tools used

Gemini; Python 3 (standard library only for verify.py; SciPy, SymPy, python-flint, and C++ used for exploration and independent cross-checks).

### AI models and settings

Gemini

### Contributors

Xinyi Bai |  |  | wwwbxy123 | solver

### Notes

Self-
[... 1208 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:18:24

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > out/src/explore.py <<'E'
import numpy as np, sys
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh
P2=2*np.pi**2
def kern(m,k,x,u,y,v):
    a_=1/(m+1); lam=2*a_
    s=np.exp(x);t=np.exp(y)
    A=s*s+t*t+1+lam*(s*u+t*v+s*t*u*v); B=lam*s*t*np.sqrt((1-u*u)*(1-v*v))
    r=np.sqrt(A*A-B*B)
    return -2*np.pi/r*(-B/(A+r))**k
def ell(m,x,u):
    a=1/(m+1); return P2*np.sqrt((1-a*a)*2*np.cosh(x)+2*a*(1-a)*u)   # L=(sq)^{1/2} ell
def grid(W,h,nu):
    n=int(round(W/h)); x=h*np.arange(-n,n+1); u,w=np.polynomial.legendre.leggauss(nu)
    X,U=np.meshgrid(x,u,indexing='ij'); Wt=np.broadcast_to(h*w,X.shape)
    return x,u,X.ravel(),U.ravel(),Wt.ravel(),len(x),nu
def nu21(m):
    a=1/(m+1); # 2+1, l=1: kernel int u/(s^2+t^2+lam s t u), critical power
    y=np.linspace(-40,40,8001);u,w=np.polynomial.legendre.leggauss(60)
    I=sum(wi*ui/(2*np.cosh(y)+2*a*ui) for ui,wi in zip(u,w)).sum()*(y[1]-y[0])*2*np.pi
    return -I/(P2*np.sqrt(1-a*a))
def oneplus(m,W=24,h=.15,nu=16,it=400):
    x,u,X,U,Wt,nx,n=grid(W,h,nu)
    K=kern(m,1,X[:,None],U[:,None],X[None],U[None])*np.exp(1.25*(X[:,None]+X[None]))*Wt[None]
    l=ell(m,X,U); H=np.exp(-.25*abs(X))*np.sqrt(1-U*U)
    for i in range(it):
        g=K@H; N=(g.reshape(nx,n)+g.reshape(nx,n)[::-1]).ravel()/l
        nuv=(N@H)/(H@H); H=N/np.linalg.norm(N)
    return nuv,x,u,H.reshape(nx,n),(g/(l*H*np.linalg.norm(N))).reshape(nx,n)
if __name__=="__main__":
    for m in (.0735,.0747,.075,.077,.08,.1):
        r=oneplus(m,h=.2,it=300); print(m,nu21(m),r[0],flush=True)
E
export OMP_NUM_THREADS=4; time python3 -I out/src/explore.py
````

### TOOL RESULT  2026-12-23T08:18:29

````
0.0735 0.999920793733279 1.0124274245484377
0.0747 0.9885230522925751 1.0001911680200315
0.075 0.9857199293695956 0.9971853189683128
0.077 0.9674873172456968 0.9776685461207559
0.08 0.9415367688280412 0.9499966583427626
0.1 0.801955983082184 0.8035427094660033

real	0m4.743s
user	0m9.868s
sys	0m1.380s
````

### TOOL CALL Bash  2026-12-23T08:18:49

````
command:
cd /WORK
cat > out/src/explore2.py <<'E'
import numpy as np, sys
sys.path.insert(0,sys.argv[1])
from explore import *
from scipy.sparse.linalg import eigsh
m=float(sys.argv[2]); W=float(sys.argv[3]); h=float(sys.argv[4]); nu=int(sys.argv[5]); J=int(sys.argv[6])
x,u,X,U,Wt,nx,n=grid(W,h,nu)
sq=np.sqrt(Wt)
# operator at fixed q=1: -2*G_k vs 2 f ; symmetrised with e^{1.5x}; f=L eta, L=e^{x/2} ell
def mat(k):
    return kern(m,k,X[:,None],U[:,None],X[None],U[None])*np.exp(1.5*(X[:,None]+X[None]))*sq[:,None]*sq[None]*(1 if k else 1)
L=np.exp(.5*X)*ell(m,X,U)
Ks=[mat(k)/np.sqrt(L)[:,None]/np.sqrt(L)[None] for k in (0,1,2,3)]
def top(k,eta,v0=None):
    d=1/np.sqrt(eta); M=Ks[k]
    from scipy.sparse.linalg import LinearOperator
    op=LinearOperator(M.shape,matvec=lambda v:d*(M@(d*v.ravel())))
    w,V=eigsh(op,k=1,which='LA',tol=1e-7,v0=v0); return w[0],V[:,0]
nuv,_,_,H,f1=oneplus(m,W,h,nu,400)
eta1=(f1.ravel()/nuv*1.0); 
eta1=eta1/(eta1+eta1.reshape(nx,n)[::-1].ravel())
print("1+:",nuv,"f1 partition:",[round(top(k,eta1)[0],5) for k in range(4)],flush=True)
# optimise
T=np.tanh
B=[X*0+T(X/2)*U**j for j in range(J)]+[T(X/2)**3*U**j for j in range(J)]+[T(X/2)/np.cosh(X/2)**2*0+T(X/6)*U**j for j in range(J)]+[X/(1+abs(X)/8.)]
B=np.array(B)
y1=np.log(eta1/(1-eta1)); w=Wt*np.exp(-abs(X)/3)
c=np.linalg.lstsq((B*np.sqrt(w)).T,y1*np.sqrt(w),rcond=None)[0]
best=[9,None]; vs={}
P=60.
def obj(c):
    y=c@B; eta=1/(1+np.exp(-y)); l=[];g=[]
    for k in (0,1):
        a,v=top(k,eta,vs.get(k)); vs[k]=v; l.append(a); g.append(-a*(B@(v*v*(1-eta))))
    l=np.array(l); mx=l.max(); e=np.exp(P*20*(l-mx)); s=e.sum(); val=mx+np.log(s)/(P*20)
    if mx<best[0]: best[0]=mx;best[1]=c.copy();best.append(l)
    return val,(e/s)@np.array(g)
r=minimize(obj,c,jac=True,method='BFGS',options=dict(maxiter=60))
y=best[1]@B;eta=1/(1+np.exp(-y))
print("opt:",best[0],[round(top(k,eta)[0],5) for k in range(4)],r.nit); print(np.round(best[1],4).tolist())
E
export OMP_NUM_THREADS=5; for m in 0.08 0.075; do timeout 280 python3 -I out/src/explore2.py $PWD/out/src $m 12 .25 10 3; done
````

### TOOL RESULT  2026-12-23T08:18:51

````
1+: 0.9496292469342056 f1 partition: [np.float64(1.27571), np.float64(0.94963), np.float64(0.19047), np.float64(0.19039)]
opt: 0.9822359186321072 [np.float64(0.98224), np.float64(0.98081), np.float64(0.19537), np.float64(0.19755)] 60
[-9.7169, -1.8775, 2.8917, 1.1982, 3.0543, -2.672, -39.1562, -0.1621, -0.0218, 13.6047]
1+: 0.9969516299194338 f1 partition: [np.float64(1.33499), np.float64(0.99695), np.float64(0.20446), np.float64(0.20435)]
opt: 1.0314914361163356 [np.float64(1.03149), np.float64(1.03087), np.float64(0.21032), np.float64(0.21283)] 60
[-9.0589, -1.6063, 3.5074, 2.3598, 2.5508, -3.9961, -39.2078, -0.5061, -0.2687, 13.0377]
````

### TOOL CALL Bash  2026-12-23T08:20:26

````
command:
cd /WORK
echo "- $(date -u '+%F %H:%M') UTC: public issue #5338 (posted 08:13 UTC) claims stability for all m >= 1/10. Milestone 1 is therefore taken. New aim: stability at m = 0.08 (milestone 2) and a proof that the 3+1 critical mass exceeds the 2+1 one (milestone 3, second alternative).
- $(date -u '+%F %H:%M') UTC: floating-point sector 1+ with a sharp positive kernel: value 0.9500 at m = 0.08, 0.9972 at 0.075, 1.0124 at 0.0735. One shared partition for all sectors: 0.982 at 0.08, 1.031 at 0.075 (fails there)." >> out/log.md
cat > out/src/opt_eta.py <<'E'
# optimise a rational partition eta = A(s,q)/(A(s,q)+A(q,s)) ; k=0 odd part (shifted frame), k=1 full (unshifted frame)
import numpy as np, sys, json
sys.path.insert(0,sys.argv[1])
from explore import kern
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, LinearOperator
m=float(sys.argv[2]); W=float(sys.argv[3]); h=float(sys.argv[4]); nu=int(sys.argv[5]); n=int(sys.argv[6]); J=int(sys.argv[7]); out=sys.argv[8]
a=1/(m+1); Ash=1/(m+2); lam=2*a; C=(1-a)*(1+Ash)
P2=2*np.pi**2
nx=int(round(W/h)); x=h*np.arange(-nx,nx+1)
def gr(u,w):
    X,U=np.meshgrid(x,u,indexing='ij'); return X.ravel(),U.ravel(),np.broadcast_to(h*w,X.shape).ravel()
gu,gw=np.polynomial.legendre.leggauss(nu)
X1,U1,W1=gr(gu,gw); X0,U0,W0=gr((gu+1)/2,gw/2)
def basis(s,u): # A(s,1) features & swapped, normalised by (1+s)^n
    f=[];g=[]
    for i in range(n+1):
        for j in range(J):
            f.append((s/(1+s))**i*(1/(1+s))**(n-i)*u**j); g.append((s/(1+s))**(n-i)*(1/(1+s))**i*u**j)
    return np.array(f),np.array(g)
def L(s,u): return P2*np.sqrt((1-a*a)*(s*s+1)+2*a*(1-a)*s*u)
s1=np.exp(X1); F1=basis(s1,U1); L1=L(s1,U1)
def k1mat():
    e=np.exp(1.5*X1)*np.sqrt(W1/L1); return kern(m,1,X1[:,None],U1[:,None],X1[None],U1[None])*e[:,None]*e[None]
s0=np.exp(X0); L0=P2*np.sqrt((1-a*a)*s0**2+C)
def uns(sign):
    z=sign*s0*U0-Ash; r=np.sqrt(np.maximum(s0**2*(1-U0**2)+z*z,1e-300)); return basis(r,z/r)
Fp,Fm=uns(1),uns(-1)
def k0mat():
    s=s0[:,None];t=s0[None];D=s*s+t*t+C;c=lam*s*t*U0[:,None]*U0[None];B=lam*s*t*np.sqrt((1-U0[:,None]**2)*(1-U0[None]**2))
    K=2*np.pi*(1/np.sqrt((D-c)**2-B*B)-1/np.sqrt((D+c)**2-B*B)); e=np.exp(1.5*X0)*np.sqrt(W0/L0); return K*e[:,None]*e[None]
K1=k1mat();K0=k0mat()
def eta(c,F):
    A=c@F[0];B=c@F[1]; A=np.maximum(A,1e-9);B=np.maximum(B,1e-9); E=A/(A+B)
    return E,(F[0]*B-F[1]*A)/(A+B)**2
def top(M,d,v0):
    w,V=eigsh(LinearOperator(M.shape,matvec=lambda v:d*(M@(d*v.ravel()))),k=1,which='LA',tol=1e-8,v0=v0); return w[0],V[:,0]
st={};best=[9,None,None]
def obj(c):
    E,dE=eta(c,F1); l1,v1=top(K1,1/np.sqrt(E),st.get(1)); st[1]=v1; g1=-l1*(dE@(v1*v1/E))
    Ep,dp=eta(c,Fp);Em,dm=eta(c,Fm); ih=.5*(1/Ep+1/Em)
    l0,v0=top(K0,np.sqrt(ih),st.get(0)); st[0]=v0; g0=l0*(-.5*(dp/Ep**2+dm/Em**2)@(v0*v0/ih))
    l=np.array([l0,l1]); mx=l.max(); Pn=1500; e=np.exp(Pn*(l-mx)); 
    if mx<best[0]: best[:]=[mx,c.copy(),l]
    return mx+np.log(e.sum())/Pn,(e[0]*g0+e[1]*g1)/e.sum()
c=np.zeros((n+1,J)); 
e0=.03
from math import comb
for i in range(n+1): c[i,0]=comb(n,i)*(e0+(i/n)**2)
if J>1:
    c[1:n,1]=0
c=c.ravel(); print("start",obj(c)[0],best[2])
r=minimize(obj,c,jac=True,method='BFGS',options=dict(maxiter=150))
print("opt",best[0],best[2],r.nit,r.message); cc=best[1]/best[1].reshape(n+1,J)[n,0]; print(np.round(cc.reshape(n+1,J),4).tolist())
json.dump(dict(m=m,n=n,J=J,c=cc.tolist(),l=best[2].tolist()),open(out,'w'))
E
for a in "4 3" "6 3" "4 2"; do set -- $a; timeout 170 python3 -I out/src/opt_eta.py $PWD/out/src 0.08 9 .25 10 $1 $2 out/runs/eta_$1_$2.json; done; date -u
````

### TOOL CALL Bash  2026-12-23T08:20:26

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1609.08342 --lines 128-240 | cut -c1-600
````

### TOOL RESULT  2026-12-23T08:20:28

````
start 1.044825765363128 [1.04482577 0.99107784]
opt 1.0361648679486346 [1.03616487 1.03461764] 6 Desired error not necessarily achieved due to precision loss.
[[0.0778, 0.0452, -0.0527], [0.3778, 0.0181, -0.0087], [1.6477, 0.0058, -0.0028], [2.319, -0.0022, 0.0011], [1.0, -0.0114, 0.0071]]
start 1.0509815589196139 [1.05098156 0.9840805 ]
opt 1.0372261573255175 [1.03722616 1.03184758] 5 Desired error not necessarily achieved due to precision loss.
[[0.101, 0.0223, -0.1013], [0.3831, 0.0304, -0.012], [2.1021, 0.0131, -0.0046], [5.5353, 0.0044, -0.0017], [7.0302, -0.0014, 0.0005], [4.2878, -0.0082, 0.0031], [1.0, -0.019, 0.0146]]
start 1.0448257653631279 [1.04482577 0.99107784]
opt 1.0389112882301736 [1.03891129 1.03772606] 13 Desired error not necessarily achieved due to precision loss.
[[0.0421, 0.0589], [0.4074, 0.0835], [1.6553, 0.0325], [2.3236, -0.0094], [1.0, -0.032]]
Wed Dec 23 08:20:28 UTC 2026
````

### TOOL RESULT  2026-12-23T08:20:28

````
128: 
  129: Note that ( 2.10 ) implies, in particular, that $\lim_{m\to\infty}\Lambda(m)=0$.
  130: 
  131: Our first main result is the following:
  132: 
  133: ###### Theorem 1 .
  134: 
  135: For any $\xi\in H_{\rm as}^{1/2}(\mathbb{R}^{3(N-1)})$, $\mu>0$ and $N\geq 2$,
  136: 
  137: $T_{\rm{off}}(\xi)\geq-\Lambda(m)T_{\rm{diag}}(\xi)$
  138: 
  139: (2.11)
  140: 
  141: In particular, if $m$ is such that $\Lambda(m)<1$, then $F_{\alpha}$ is closed and bounded from below by
  142: 
  143: $\alpha\geq 0$ $\alpha<0$ $F_{\alpha}(u)\geq\left\{\begin{array}[]{ll}0&\text{for $ $}\\
  144: -\left(\frac{\alpha}{2\pi^{2}(1-\Lambda(m))}\right)^{2}\|u\|_{L^{2}(\mathbb{R}^{3N})}^{2}&\text{for $ $}\end{array}\right.$
  145: 
  146: (2.12)
  147: 
  148: for all $u\in D(F_{\alpha})$.
  149: 
  150: We note that ( 2.12 ) follows immediately from ( 2.11 ) in combination with the simple estimate $T_{\rm{diag}}(\xi)\geq 2\pi^{2}\sqrt{\mu}\|\xi\|^{2}_{L^{2}(\mathbb{R}^{3(N-1)})}$. For $\alpha<0$, one simply chooses $\mu=\alpha^{2}(2\pi^{2}(1-\Lambda(m))^{-2}$, using the independence of $F_{\alpha}(u)$ of $\mu$. As a closed and bounded from below quadratic form, $F_{\alpha}$
  151: gives rise to a unique self-adjoint operator [ 26 , Thm. VIII.15] for $\Lambda(m)<1$.
  152: We shall describe it in detail in the next subsection.
  153: 
  154: The lower bound ( 2.12 ) is sharp as $m\to\infty$. For $\alpha<0$, $-(\alpha/2\pi^{2})^{2}$ equals the binding energy of the two-particle problem with point interactions. As $m\to\infty$, only one of the fermions can be bound, hence the ground state energy becomes independent of $N$ in that limit.
  155: 
  156: We emphasize that in contrast to the previous work [ 6 , 8 ] we prove a bound on the critical mass that is independent of $N$ and, in particular, does not grow as $N$ gets large. Also the lower bound ( 2.12 ) is independent of $N$.
  157: 
  158: We shall prove Theorem 1 in Section 4 below. The right side of ( 2.10 ) turns out to be less than $1$ for $m\geq 1.76$, and hence stability holds in that region. For $m=1$, it equals about $2.47$, however, and is larger than $1$ as a result of the rather crude bounds leading to ( 2.10 ).
  159: 
  160: In Section 7 we evaluate $\Lambda(m)$ numerically and show that it satisfies $\Lambda(1)<1$. In fact, from the numerics we shall see that $\Lambda(m)<1$ if $m\geq 0.36$ (see Fig. 1 ). Recall that $F_{\alpha}$ is known to be unbounded from below [ 6 , Thm. 2.2] for any $N\geq 2$
  161: for $m\leq 0.0735$. In particular, the critical mass for stability satisfies $0.0735<m^{*}<0.36$.
  162: 
  163: Figure 1: Numerical evaluation of $\Lambda(m)$ defined in ( 2.8 ). In the region $\Lambda(m)<1$, we prove stability of the system. Asymptotically, $\Lambda(m)\approx 1/(2\sqrt{2}m)$ for large $m$ (and in fact, approximately within a few percent in the whole region $m\gtrsim 1$). For $\Lambda_{1}(m)<1$, we prove that the domain of the operator $\Gamma$ in ( 2.13 ) equals $H^{1}_{\rm as}(\mathbb{R}^{3(N-1)})$. Moreover, for $\Lambda_{2}(m)<1$ the boundary condition in ( 2.18 ) implies that for every function in the domain of $H_{\alpha}$ one has $\xi\in H^{3/2}_{\rm as}(\mathbb{R}^{3(N-1)
  164: 
  165: ### 2.2 Hamiltonian
  166: 
  167: For $\Lambda(m)<1$, Theorem 1 implies that
  168: 
  169: $T_{\rm{diag}}(\xi)+T_{\rm{off}}(\xi)=\langle\xi|\Gamma\xi\rangle$
  170: 
  171: (2.13)
  172: 
  173: defines a positive selfadjoint operator $\Gamma$ on $L^{2}_{\rm as}(\mathbb{R}^{3(N-1)})$, with domain $D(\Gamma)\subset H_{\rm as}^{1/2}(\mathbb{R}^{3(N-1)})$. In fact,
  174: 
  175: $\Gamma\geq\left(1-\Lambda(m)\right)L\geq\left(1-\Lambda(m)\right)2\pi^{2}\sqrt{\mu}$
  176: 
  177: (2.14)
  178: 
  179: where $L$ is short for the multiplication operator in momentum space defined by ( 2.7 ).
  180: 
  181: It is not difficult to see that $H^{1}_{\rm as}(\mathbb{R}^{3(N-1)})\subset D(\Gamma)$ (see Sect. 3 ), but this inclusion could possibly be strict. In fact, it was sh
[... 4870 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:20:46

````
command:
cd /WORK
cat > out/src/opt_eta2.py <<'E'
# same as opt_eta.py, eta = 1/(1+exp(-y)), y odd in x=ln(s/q); mode full or odd for k=0
import numpy as np, sys, json
sys.path.insert(0,sys.argv[1])
from explore import kern
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, LinearOperator
m=float(sys.argv[2]); W=float(sys.argv[3]); h=float(sys.argv[4]); nu=int(sys.argv[5]); J=int(sys.argv[6])
a=1/(m+1); Ash=1/(m+2); lam=2*a; C=(1-a)*(1+Ash); P2=2*np.pi**2
nx=int(round(W/h)); x=h*np.arange(-nx,nx+1)
def gr(u,w):
    X,U=np.meshgrid(x,u,indexing='ij'); return X.ravel(),U.ravel(),np.broadcast_to(h*w,X.shape).ravel()
gu,gw=np.polynomial.legendre.leggauss(nu)
X1,U1,W1=gr(gu,gw); X0,U0,W0=gr((gu+1)/2,gw/2)
def basis(s,u):
    x=np.log(s);T=np.tanh
    f=[T(x/2)*u**j for j in range(J)]+[T(x/2)**3*u**j for j in range(J)]+[T(x/2)**5*u**j for j in range(J)]+[x/(1+x*x/16)]
    return np.array(f)
s1=np.exp(X1); F1=basis(s1,U1); L1=P2*np.sqrt((1-a*a)*(s1*s1+1)+2*a*(1-a)*s1*U1)
e=np.exp(1.5*X1)*np.sqrt(W1/L1); K1=kern(m,1,X1[:,None],U1[:,None],X1[None],U1[None])*e[:,None]*e[None]
Kf=kern(m,0,X1[:,None],U1[:,None],X1[None],U1[None])*e[:,None]*e[None]
s0=np.exp(X0); L0=P2*np.sqrt((1-a*a)*s0**2+C)
def uns(sign):
    z=sign*s0*U0-Ash; r=np.sqrt(s0**2*(1-U0**2)+z*z); return basis(r,z/r)
Fp,Fm=uns(1),uns(-1)
s=s0[:,None];t=s0[None];D=s*s+t*t+C;c=lam*s*t*U0[:,None]*U0[None];B=lam*s*t*np.sqrt((1-U0[:,None]**2)*(1-U0[None]**2))
e=np.exp(1.5*X0)*np.sqrt(W0/L0)
K0=2*np.pi*(1/np.sqrt((D-c)**2-B*B)-1/np.sqrt((D+c)**2-B*B))*e[:,None]*e[None]
def top(M,d,v0):
    w,V=eigsh(LinearOperator(M.shape,matvec=lambda v:d*(M@(d*v.ravel()))),k=1,which='LA',tol=1e-9,v0=v0); return w[0],V[:,0]
sg=lambda y:1/(1+np.exp(-y))
def run(mode,c,it=80):
    st={};best=[9,None,None]
    def obj(c):
        E=sg(c@F1); l1,v1=top(K1,1/np.sqrt(E),st.get(1)); st[1]=v1; g1=-l1*(F1@(v1*v1*(1-E)))
        if mode=='full':
            l0,v0=top(Kf,1/np.sqrt(E),st.get(0)); g0=-l0*(F1@(v0*v0*(1-E)))
        else:
            Ep=sg(c@Fp);Em=sg(c@Fm);ih=.5*(1/Ep+1/Em); l0,v0=top(K0,np.sqrt(ih),st.get(0))
            w=v0*v0/ih*.5; g0=-l0*(Fp@(w*(1-Ep)/Ep)+Fm@(w*(1-Em)/Em))
        st[0]=v0
        l=np.array([l0,l1]); mx=l.max(); ee=np.exp(800*(l-mx))
        if mx<best[0]: best[:]=[mx,c.copy(),l]
        return mx+np.log(ee.sum())/800,(ee[0]*g0+ee[1]*g1)/ee.sum()+0
    r=minimize(obj,c,jac=True,method='BFGS',options=dict(maxiter=it)); print(mode,best[0],best[2],r.nit,np.round(best[1],3).tolist(),flush=True); return best[1]
c=np.zeros(3*J+1); c[-1]=1.3; c[2]=1.5; c[1]=-.8
c=run('full',c); 
c2=run('odd',c)
E
timeout 500 python3 -I out/src/opt_eta2.py $PWD/out/src 0.08 9 .25 10 3; date -u
````

### TOOL RESULT  2026-12-23T08:20:47

````
full 0.9812218911448594 [0.98122189 0.98004249] 80 [2.104, -2.199, 3.104, -3.348, 4.384, -4.092, 5.711, -1.796, 1.234, 0.516]
odd 1.003720366731274 [1.00372037 1.00239843] 80 [2.801, -2.555, 3.467, -4.85, 6.839, -6.247, 7.48, -4.064, 5.639, 0.018]
Wed Dec 23 08:20:47 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:22:00

````
command:
cd /WORK
echo "- $(date -u '+%F %H:%M') UTC: dead end: keeping only the odd part for azimuthal number 0 gives 1.004 at m = 0.08 after optimising the partition. The full operator gives 0.981. New idea: keep a rank-one lower bound of the even part." >> out/log.md
cat > out/src/stage1.py <<'E'
# shifted frame, q=1. eta=(1+Y/sqrt(1+Y^2))/2, Y=sum c_ij tau^(2i+1) u^j, tau=(s-q)/(s+q), u=cos(s,q) (unshifted)
import numpy as np, sys, json
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, LinearOperator
m=float(sys.argv[1]); W=float(sys.argv[2]); h=float(sys.argv[3]); nu=int(sys.argv[4]); I=int(sys.argv[5]); J=int(sys.argv[6]); out=sys.argv[7]
a=1/(m+1); Ash=1/(m+2); lam=2*a; C=(1-a)*(1+Ash); P2=2*np.pi**2
nx=int(round(W/h)); x=h*np.arange(-nx,nx+1)
gu,gw=np.polynomial.legendre.leggauss(nu)
gu=np.r_[-(gu+1)[::-1]/2,(gu+1)/2]; gw=np.r_[gw[::-1],gw]/2; n2=2*nu
X,U=np.meshgrid(x,gu,indexing='ij'); X=X.ravel();U=U.ravel();Wt=np.broadcast_to(h*gw,(len(x),n2)).ravel()
s=np.exp(X); L=P2*np.sqrt((1-a*a)*s*s+C)
def feats(s,U):
    z=s*U-Ash; r=np.sqrt(s*s*(1-U*U)+z*z); t=(r-1)/(r+1); u=z/r
    return np.array([t**(2*i+1)*u**j for i in range(I) for j in range(J)])
F=feats(s,U)
def G(k,sg=1):
    S=s[:,None];T=s[None];A=S*S+T*T+C+sg*lam*S*T*U[:,None]*U[None];B=lam*S*T*np.sqrt((1-U[:,None]**2)*(1-U[None]**2))
    r=np.sqrt(A*A-B*B); return 2*np.pi/r*(-B/(A+r))**k
e=np.exp(1.5*X)*np.sqrt(Wt/L); mu=np.exp(1.5*X)*np.sqrt(Wt)
E=e[:,None]*e[None]; K0=-G(0)*E; K1=-G(1)*E
def top(M,d,v0=None):
    w,V=eigsh(LinearOperator(M.shape,matvec=lambda v:d*(M@(d*v.ravel()))),k=1,which='LA',tol=1e-9,v0=v0); return w[0],V[:,0]
def eta(c): Y=c@F; R=np.sqrt(1+Y*Y); return .5*(1+Y/R), .5/R**3
if __name__=="__main__":
    st={};best=[9]
    def obj(c):
        E_,dE=eta(c); E_=np.maximum(E_,1e-12); l=[];g=[]
        for k,M in ((0,K0),(1,K1)):
            q,v=top(M,1/np.sqrt(E_),st.get(k)); st[k]=v; l.append(q); g.append(-q*(F@(v*v*dE/E_)))
        l=np.array(l);mx=l.max();w=np.exp(800*(l-mx))
        if mx<best[0]: best[:]=[mx,c.copy(),l]
        return mx+np.log(w.sum())/800,(w[0]*g[0]+w[1]*g[1])/w.sum()
    c=np.zeros(I*J); c[0]=1.5; c[1]=-.5;c[2]=1; c[J]=1
    if len(sys.argv)>8:
        o=json.load(open(sys.argv[8])); c=np.zeros((I,J)); cc=np.array(o['c']); c[:cc.shape[0],:cc.shape[1]]=cc; c=c.ravel()
    r=minimize(obj,c,jac=True,method='BFGS',options=dict(maxiter=120))
    c=best[1]; print(best[0],best[2],r.nit); print(np.round(c.reshape(I,J),3).tolist())
    E_,_=eta(c); print("min eta",E_.min(),"k2,k3",[round(top(abs(G(k))*E,1/np.sqrt(E_))[0],4) for k in (2,3)])
    json.dump(dict(m=m,c=c.reshape(I,J).tolist(),l=best[2].tolist()),open(out,'w'))
E
export OMP_NUM_THREADS=5
timeout 200 python3 -I out/src/stage1.py 0.08 8 .25 6 2 3 out/runs/s1_23.json
timeout 300 python3 -I out/src/stage1.py 0.08 8 .25 6 3 3 out/runs/s1_33.json out/runs/s1_23.json; date -u
````

### TOOL RESULT  2026-12-23T08:22:02

````
0.9818877066895152 [0.98188771 0.98088292] 39
[[1.057, -1.362, 1.694], [1.786, 1.922, 0.523]]
min eta 0.03366954823184237 k2,k3 [np.float64(0.4071), np.float64(0.1976)]
0.9785820783036994 [0.97858208 0.97777283] 113
[[1.704, -1.151, 1.758], [-2.547, 0.539, -3.3], [5.517, 2.882, 7.993]]
min eta 0.03666089317937071 k2,k3 [np.float64(0.4051), np.float64(0.1967)]
Wed Dec 23 08:22:02 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:22:22

````
command:
cd /WORK
cat > out/src/stage2.py <<'E'
# rank-one term b (radial), then LP for Schur functions in the closed-form dictionary
import sys, json, numpy as np
d=sys.argv[1]; src=sys.argv[2]; tag=sys.argv[3]; o=json.load(open(src)); c0=np.array(o['c'])
sys.argv=[sys.argv[0],str(o['m']),'9','.25','7',str(c0.shape[0]),str(c0.shape[1]),'x']
sys.path.insert(0,d)
from stage1 import *
from scipy.optimize import linprog, nnls
c=c0.ravel(); E_,_=eta(c); f=L*E_
idx=np.arange(len(X)).reshape(len(x),n2); fl=idx[:,::-1].ravel()   # reflection u->-u
q,v=top(K0,1/np.sqrt(E_)); phi=v/np.sqrt(E_*L)/mu*np.sqrt(L)/np.sqrt(L)  # phi(s): v = sqrt(f) phi mu
phi=v/np.sqrt(f)/mu
pe=.5*(phi+phi[fl]); po=.5*(phi-phi[fl]); sgn=np.sign((po*U).sum()); pe*=sgn;po*=sgn
Pe=pe.reshape(len(x),n2); print("full",q,"even part angular variation",[np.round(Pe[i][[6,9,13]]/abs(Pe).max(),3).tolist() for i in range(20,54,4)])
GG=G(0); w3=mu*mu
Tp=.5*(GG+GG[:,fl])  # even-part kernel
def J(P2_,K2,w2,which):  # closed forms, see proof
    B=P2_-K2+w2; D=np.sqrt(B*B+4*P2_*K2); r1=np.where(B>0,(B+D)/2,2*P2_*K2/(D-B+1e-300))/P2_; r2=np.where(B>0,2*K2/(B+D),(D-B)/(2*P2_)) if True else 0
    r2=np.where(B>0,2*K2/(np.abs(B)+D),(D-B)/2/P2_)
    x1=np.sqrt(r1);x2=np.sqrt(r2); at=np.arctanh(1/x1);an=np.arctan(1/x2)
    if which==0: return 4*np.pi/(P2_*(r1+r2))*(x1*at-x2*an)
    return 4*np.pi/P2_*(1-(r1-1)/(r1+r2)*x1*at-(1+r2)/(r1+r2)*x2*an)
kap2=(1-a*a)*s*s+C
# radial h fit: minimise error with weight
ws=[.2,.4,.7,1.1,1.8,3.]
rad=np.array([(s*s+w*w)**-1.5 for w in ws]); wt=np.sqrt(w3*f)
co=np.linalg.lstsq((rad*wt).T,pe*wt,rcond=None)[0]
def rank1(co):
    hh=co@rad; b=sum(ci*J(a*a*s*s,kap2,w*w,0) for ci,w in zip(co,ws)); hTh=(hh*b*w3).sum()*2*np.pi/(2*np.pi)
    return b,hTh
b,hTh=rank1(co); bn=(GG@(co@rad*w3)); print("closed form check",np.abs(b/bn-1)[(X>-3)&(X<3)].max(),"hTh",hTh)
# note: full-space functions phi=phi(s,u)/sqrt(2pi): kernels G(0) are azimuth integrated; b b^T/(hTh*2pi)*2pi
Kh=(GG[:,fl]-GG)   # half-space kernel for odd functions
hf=U>0
fp=f;fm=f[fl];fe=.5*(fp+fm);fo=.5*(fp-fm)
nu0=.99
B=b/np.sqrt(hTh)
def need(nu0):
    beta=(B*B/(nu0*fe)*w3).sum(); r=fo*B/fe/np.sqrt(1+beta)
    M=(Kh-2*np.outer(r,r))[np.ix_(hf,hf)]; hm=(fe-fo**2/fe)[hf]; ee=mu[hf]/np.sqrt(hm)
    ww,V=eigsh(M*ee[:,None]*ee[None],k=1,which='LA'); return ww[0],V[:,0]*np.sign(V[:,0].sum())/np.sqrt(hm)/mu[hf],M,hm,r,beta
t,ch,M,hm,r,beta=need(nu0); print("rank1 top",t,"beta",beta,"min chi0/max",(ch*mu[hf]).min()/(ch*mu[hf]).max(),"min kernel ratio",(M/Kh[np.ix_(hf,hf)]).min())
np.savez(d+'/../runs/st2_%s.npz'%tag,co=co,ws=ws)
E
python3 -I out/src/stage2.py $PWD/out/src out/runs/s1_33.json A; python3 -I out/src/stage2.py $PWD/out/src out/runs/s1_23.json B
````

### TOOL RESULT  2026-12-23T08:22:23

````
full 0.9806100606918474 even part angular variation [[-0.259, -0.259, -0.256], [-0.254, -0.252, -0.233], [-0.22, -0.208, -0.065], [-0.095, -0.072, 1.0], [-0.009, -0.005, 0.058], [-0.001, -0.0, 0.0], [-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0], [0.0, -0.0, -0.0]]
closed form check 0.0004316527812116 hTh 0.007939776971838161
rank1 top 0.9933239336228621 beta 2.723624120642648 min chi0/max 4.46465187430999e-11 min kernel ratio -289.6705531525025
full 0.9831238074051553 even part angular variation [[-0.306, -0.306, -0.302], [-0.299, -0.296, -0.27], [-0.251, -0.236, -0.036], [-0.094, -0.07, 1.0], [-0.009, -0.006, 0.046], [-0.001, -0.0, 0.0], [-0.0, -0.0, -0.0], [-0.0, -0.0, -0.0], [0.0, -0.0, -0.0]]
closed form check 0.0012901028835614614 hTh 0.007476507377613985
rank1 top 0.9965079063516288 beta 2.777861045296101 min chi0/max 4.502037391905717e-11 min kernel ratio -433.07951415435423
````

### TOOL CALL Bash  2026-12-23T08:23:00

````
command:
cd /WORK
cat > out/src/stage3.py <<'E'
# optimise h=sum co_j (s^2+w_j^2)^(-3/2), w_j=w0 2^j, sum co=0, sum j co=0, under |r|<=rmax
import sys, json, numpy as np
d=sys.argv[1]; src=sys.argv[2]; w0=float(sys.argv[3]); nw=int(sys.argv[4]); outp=sys.argv[5]
o=json.load(open(src)); c0=np.array(o['c'])
sys.argv=[sys.argv[0],str(o['m']),'8','.25','7',str(c0.shape[0]),str(c0.shape[1]),'x']
sys.path.insert(0,d)
from stage1 import *
c=c0.ravel(); E_,_=eta(c); f=L*E_
idx=np.arange(len(X)).reshape(len(x),n2); fl=idx[:,::-1].ravel()
GG=G(0); w3=mu*mu; hf=U>0; hidx=np.where(hf)[0]
Kh=(GG[:,fl]-GG)[np.ix_(hf,hf)]
fm=f[fl];fe=.5*(f+fm);fo=.5*(f-fm); hm=(fe-fo**2/fe)[hf]
rmax=np.sqrt(2*np.pi*lam)*C*s*abs(U)/(s*s+C)**2
nu0=.985
ww=np.array([w0*2**j for j in range(nw)]); j=np.arange(nw)
A=np.array([np.ones(nw),j]); null=np.linalg.svd(A)[2][2:]   # rows
H=[email redacted]([(s*s+w*w)**-1.5 for w in ww]); BH=(GG@(H*w3).T).T; T=(H*w3)@BH.T
S=(BH*w3/(nu0*fe))@BH.T; R=fo/fe*BH
def rvec(z): return (z@R)/np.sqrt(z@T@z+z@S@z)
print("sign agreement fo/U:",(fo*U>0).mean())
ee=mu[hf]/np.sqrt(hm); KS=Kh*ee[:,None]*ee[None]
base,V0=eigsh(KS,k=1,which='LA'); print("odd only",base[0])
def top(r):
    rr=r[hf]*ee
    w,V=eigsh(LinearOperator(KS.shape,matvec=lambda v:[email redacted]()-2*rr*([email redacted]())),k=1,which='LA'); return w[0],V[:,0]
best=[9]
def ob(z,pen):
    z=z/np.linalg.norm(z); r=rvec(z); t,_=top(r); ex=(np.abs(r)/rmax).max()
    v=t+pen*max(0,ex-1)
    if pen and v<best[0]: best[:]=[v,z.copy(),t,ex]
    return v
from scipy.optimize import minimize
rng=np.random.default_rng(1)
for tr in range(4):
    z=rng.normal(size=nw-2); z=minimize(ob,z,args=(0,),method='Nelder-Mead',options=dict(maxiter=150)).x
    print("free",ob(z,0),(np.abs(rvec(z/np.linalg.norm(z)))/rmax).max(),end=' ')
    z=minimize(ob,z,args=(.05,),method='Nelder-Mead',options=dict(maxiter=250)).x; print("constrained",best[0],best[2:],flush=True)
co=best[1]@null; print("co",co)
json.dump(dict(src=src,ww=ww.tolist(),co=co.tolist(),top=best[2],ex=best[3]),open(outp,'w'))
E
for a in "s1_33 .15 5" "s1_23 .15 5"; do set -- $a; timeout 200 python3 -I out/src/stage3.py $PWD/out/src out/runs/$1.json $2 $3 out/runs/st3_$1.json; done; date -u
````

### TOOL RESULT  2026-12-23T08:23:10

````
sign agreement fo/U: 0.36923076923076925
odd only 1.0401345311034265
free 0.994803660275311 1.6250549268600174 constrained 1.0081834785500736 [np.float64(1.0081834682027557), np.float64(1.000000206946357)]
free 0.9943855845017096 1.6734348501754848 constrained 1.0080255668555105 [np.float64(1.0080255668555105), np.float64(0.9999791109500207)]
free 0.9937467948291843 1.787424833906195 constrained 1.0080255668555105 [np.float64(1.0080255668555105), np.float64(0.9999791109500207)]
free 0.9951204487231926 1.601263526623231 constrained 1.0078741209643463 [np.float64(1.0078741192762468), np.float64(1.0000000337619892)]
co [-0.16757912  0.47913044 -0.64948159  0.53188833 -0.19395806]
sign agreement fo/U: 0.33186813186813185
odd only 1.049024528734114
free 0.9978924045363853 1.645154353791716 constrained 1.0128151267996164 [np.float64(1.0128147185063958), np.float64(1.000008165864413)]
free 0.9972903164360887 1.8485029665397636 constrained 1.0110564645505624 [np.float64(1.0110564645505624), np.float64(0.9999999683037307)]
free 0.9970895609879076 2.0317299962854403 constrained 1.0110564600997183 [np.float64(1.011056460099716), np.float64(1.0000000000000446)]
free 0.9982473452214131 1.6174395721341799 constrained 1.0110564600997183 [np.float64(1.011056460099716), np.float64(1.0000000000000446)]
co [ 0.20465409 -0.5140225   0.62007339 -0.51669566  0.20599067]
Wed Dec 23 08:23:10 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:23:48

````
command:
cd /WORK
cat > out/src/stage4.py <<'E'
# k=0: -G0 <= -G0+P_al, P_al = azimuthal mean of 1/(s^2+t^2+C+lam sp.tp+lam al(z+z')-lam al^2): sign of kernel = (z-al)(z'-al)
import sys, json, numpy as np
d=sys.argv[1]; src=sys.argv[2]; als=[float(q) for q in sys.argv[3].split(',')]; it=int(sys.argv[4]); outp=sys.argv[5]; IJ=[int(q) for q in sys.argv[6].split(',')]; mm=sys.argv[7]; WW=sys.argv[8].split(',')
o=json.load(open(src)); cc=np.array(o['c'])
sys.argv=[sys.argv[0],mm,WW[0],WW[1],WW[2],str(IJ[0]),str(IJ[1]),'x']
sys.path.insert(0,d)
from stage1 import *
c0=np.zeros(IJ); c0[:cc.shape[0],:cc.shape[1]]=cc; c0=c0.ravel()
z=s*U; B2=(lam*s[:,None]*s[None])**2*((1-U*U)[:,None]*(1-U*U)[None]); D=(s*s)[:,None]+(s*s)[None]+C
allb=[9]
for al in als:
    Q=D+lam*al*(z[:,None]+z[None])-lam*al*al
    KP=K0+2*np.pi/np.sqrt(Q*Q-B2)*E; sg=np.sign(z-al)
    assert (KP*sg[:,None]*sg[None]).min()>-1e-9
    st={};best=[9]
    def obj(c):
        E_,dE=eta(c); E_=np.maximum(E_,1e-12); l=[];g=[]
        for k,M in ((0,KP),(1,K1)):
            q,v=top(M,1/np.sqrt(E_),st.get(k)); st[k]=v; l.append(q); g.append(-q*(F@(v*v*dE/E_)))
        l=np.array(l);mx=l.max();w=np.exp(800*(l-mx))
        if mx<best[0]: best[:]=[mx,c.copy(),l]
        return mx+np.log(w.sum())/800,(w[0]*g[0]+w[1]*g[1])/w.sum()
    obj(c0); i0=best[2]
    if it: minimize(obj,c0,jac=True,method='BFGS',options=dict(maxiter=it))
    print(al,"initial",i0,"optimised",best[0],best[2],"min eta",eta(best[1])[0].min(),flush=True)
    if best[0]<allb[0]: allb=[best[0],best[1],al,best[2]]
json.dump(dict(m=float(mm),al=allb[2],c=allb[1].reshape(IJ).tolist(),l=allb[3].tolist()),open(outp,'w'))
print(np.round(allb[1].reshape(IJ),3).tolist())
E
timeout 400 python3 -I out/src/stage4.py $PWD/out/src out/runs/s1_23.json 0,.05,.1,.15 40 out/runs/s4a.json 2,3 0.08 8,.25,6; date -u
````

### TOOL RESULT  2026-12-23T08:23:49

````
0.0 initial [1.00175218 0.98088292] optimised 0.9926196417734531 [0.99261964 0.99169692] min eta 0.04052223804455746
0.05 initial [0.9879619  0.98088292] optimised 0.9855674062927243 [0.98556741 0.98522495] min eta 0.03540951774640139
0.1 initial [0.99316748 0.98088292] optimised 0.9894066950199256 [0.9894067 0.9879188] min eta 0.03465148255834505
0.15 initial [1.06978825 0.98088292] optimised 1.0230645902085043 [1.02306459 1.01946   ] min eta 0.0361113330145445
[[0.971, -1.363, 1.681], [1.754, 1.923, 0.518]]
Wed Dec 23 08:23:49 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:25:15

````
command:
cd /WORK
echo "- $(date -u '+%F %H:%M') UTC: the rank-one term was too weak under a provable sign condition (1.008). Better: add the positive-type kernel P = 1/(A(s)+A(t)+lambda s_perp.t_perp). Then -G_0+P has the sign of (z-alpha)(z'-alpha). Value 0.9856 at m = 0.08 with a 6-parameter partition, alpha = 0.05." >> out/log.md
export OMP_NUM_THREADS=3
(timeout 300 python3 -I out/src/stage4.py $PWD/out/src out/runs/s1_33.json .05,.065 60 out/runs/s4b.json 3,3 0.08 8,.25,6 > out/runs/s4b.log 2>&1 &)
timeout 300 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4a.json .035,.06,.07 40 out/runs/s4c.json 2,3 0.08 8,.25,8
cat > out/src/lp.py <<'E'
# LP: nonnegative dictionary coefficients for the two Schur functions, closed-form integrals
import sys, json, numpy as np
from scipy.optimize import linprog
o=json.load(open(sys.argv[1])); m=o['m']; al=o['al']; cc=np.array(o['c']); a=1/(m+1);A=1/(m+2);C=(1-a)*(1+A);lam=2*a;P2=2*np.pi**2
def f(z,r):
    Z=z-A; s=np.hypot(Z,r); t=(s-1)/(s+1); u=np.where(s>0,Z/np.maximum(s,1e-300),0)
    Y=sum(cc[i,j]*t**(2*i+1)*u**j for i in range(cc.shape[0]) for j in range(cc.shape[1]))
    return P2*np.sqrt((1-a*a)*(z*z+r*r)+C)*.5*(1+Y/np.sqrt(1+Y*Y))
def J(p2,k2,w2):
    B=p2-k2+w2; D=np.sqrt(B*B+4*p2*k2)
    r1=np.where(B<0,(D-B)/2,2*p2*k2/(D+np.abs(B)))/k2; r2=np.where(B>0,(D+B)/2,2*p2*k2/(D+np.abs(B)))/k2
    r1=np.maximum(r1,1e-14);r2=np.maximum(r2,1e-14)
    A1=np.arctanh(np.sqrt(r1))/np.sqrt(r1);A2=np.arctan(np.sqrt(r2))/np.sqrt(r2)
    J0=4*np.pi/D*(A1-A2)
    # int b^4/M: M=k2+B b^2-p2 b^4 -> partial fractions with x=rho1,y=-rho2: b^2/M = (A(x)-A(y))/(x-y)/k2, b^4: (A(x)-1)/x etc
    J4=4*np.pi/D*((A1-1)/r1+(A2-1)/r2)   # y=-r2: (A2-1)/(-r2)
    return J0,J0-J4
def G1(z,r,c,w): return J(a*a*r*r+(a*z+c)**2,(1-a*a)*(z*z+r*r)+C,w*w)
def GP(z,r,c,w): return J(a*a*r*r+(a*al+c)**2,(1-a*a)*r*r+z*z+C+lam*al*z-lam*al*al-a*a*al*al,w*w)
def ph(z,r,c,w): return ((z-c)**2+r*r+w*w)**-1.5
def pts(n,mth):
    x=np.linspace(-7,8,n); th=np.linspace(0,np.pi,mth); th=np.clip(th,1e-4,np.pi-1e-4)
    X,T=np.meshgrid(np.exp(x),th); z=np.r_[(X*np.cos(T)).ravel(),(A+X*np.cos(T)).ravel()]; r=np.r_[(X*np.sin(T)).ravel()]*1.; r=np.r_[r,r]
    k=abs(z-al)>1e-6*(1+r); return z[k],r[k]
if __name__=="__main__":
    cs=[float(q) for q in sys.argv[2].split(',')]; ws=[float(q) for q in sys.argv[3].split(',')]
    z,r=pts(70,31); F=f(z,r); res={}
    for k in (1,0):
        if k==1: dic=[(c,w) for c in cs for w in ws]
        else: dic=[(c,w) for c in cs+[al] for w in ws]
        if k: N=np.array([a*G1(z,r,c,w)[1] for c,w in dic]).T
        else:
            N=[]
            for c,w in dic:
                g0,g1=G1(z,r,c,w);p0,p1=GP(z,r,c,w); N.append((-(c-al)*g0+(a*z+c)*g1+(c-al)*p0-(a*al+c)*p1)/(z-al))
            N=np.array(N).T
        V=F[:,None]*np.array([ph(z,r,c,w) for c,w in dic]).T
        sc=V.max(0); lo,hi=.95,1.3; sol=None
        rw=1/(V/sc).max(1)
        for it in range(11):
            nu=(lo+hi)/2; Mx=(N-nu*V)/sc*rw[:,None]
            q=linprog(np.zeros(len(dic)),A_ub=Mx,b_ub=np.zeros(len(z)),A_eq=np.ones((1,len(dic))),b_eq=[1],bounds=(0,None),method='highs')
            if q.status==0: hi=nu;sol=q.x/sc
            else: lo=nu
        print("k",k,"nu",hi,flush=True)
        if sol is not None:
            sol/=sol.max(); print([(dic[i],float('%.4g'%sol[i])) for i in range(len(dic)) if sol[i]>1e-7]); res[k]=[(dic[i][0],dic[i][1],sol[i]) for i in range(len(dic)) if sol[i]>1e-7]
            rat=(N@sol)/(V@sol); i=rat.argmax(); print("max ratio",rat[i],z[i],r[i])
    json.dump(res,open(sys.argv[4],'w'))
E
cat out/runs/s4b.log
python3 -I out/src/lp.py out/runs/s4a.json -.6,-.3,0,.2,.3,.4,.4808,.55,.7 .05,.1,.17,.25,.35,.5,.7,1,1.4,2,3,4.5,7 out/runs/lp_a.json; date -u
````

### TOOL RESULT  2026-12-23T08:25:22

````
0.035 initial [0.98907926 0.98517244] optimised 0.98788552873574 [0.98788553 0.986942  ] min eta 0.034082249688556665
0.06 initial [0.98683554 0.98517244] optimised 0.9865503569202024 [0.98655036 0.98568547] min eta 0.03145109286766984
0.07 initial [0.98699873 0.98517244] optimised 0.9867053970305915 [0.9867054 0.9857112] min eta 0.03125151347312827
[[0.997, -1.331, 1.68], [1.657, 1.911, 0.452]]
0.05 initial [0.9841568  0.97777283] optimised 0.9819394740925227 [0.98193947 0.98143533] min eta 0.03867717228128548
0.065 initial [0.98397598 0.97777283] optimised 0.9819333264230847 [0.98193333 0.98133341] min eta 0.03860264941542929
[[1.628, -1.157, 1.749], [-2.574, 0.539, -3.304], [5.505, 2.882, 7.991]]
k 1 nu 1.0776611328125
[((-0.6, 0.7), 0.1135), ((-0.6, 1.0), 0.01091), ((0.0, 0.17), 0.2848), ((0.0, 0.25), 0.3474), ((0.2, 0.05), 0.03449), ((0.2, 0.17), 0.2273), ((0.2, 0.25), 0.06439), ((0.3, 0.05), 0.05108), ((0.3, 0.5), 1.0), ((0.4, 0.05), 0.005982), ((0.4808, 0.05), 0.02371), ((0.55, 0.05), 0.0238), ((0.7, 0.05), 0.01008)]
max ratio 1.0776611328125003 0.08343517206925234 0.3925316227065201
k 0 nu 1.145849609375
[((-0.6, 0.35), 0.00931), ((-0.3, 0.17), 0.00477), ((0.2, 0.1), 0.014), ((0.2, 0.17), 0.2093), ((0.2, 0.7), 0.09565), ((0.3, 0.05), 0.009272), ((0.3, 0.1), 0.08092), ((0.3, 0.7), 0.2489), ((0.4, 0.05), 0.006778), ((0.4808, 0.05), 0.02295), ((0.55, 0.05), 0.009914), ((0.55, 0.1), 0.02783), ((0.7, 0.05), 0.007302), ((0.05, 0.25), 1.0)]
max ratio 1.1458496093750004 -0.5895223421891638 0.19154742034661462
Wed Dec 23 08:25:22 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:25:34

````
command:
cd /WORK
cat > out/src/lp2.py <<'E'
import sys, json, numpy as np
src=sys.argv[1]; sys.path.insert(0,sys.argv[5])
from lp import *
cs=[float(q) for q in sys.argv[2].split(',')]; ws=[float(q) for q in sys.argv[3].split(',')]
z,r=pts(60,31); F=f(z,r); res={}
for k in (1,0):
    dic=[(c,w) for c in cs+([al] if k==0 else []) for w in ws]
    if k: N=np.array([a*G1(z,r,c,w)[1] for c,w in dic]).T
    else:
        N=[]
        for c,w in dic:
            g0,g1=G1(z,r,c,w);p0,p1=GP(z,r,c,w); N.append((-(c-al)*g0+(a*z+c)*g1+(c-al)*p0-(a*al+c)*p1)/(z-al))
        N=np.array(N).T
    Ph=np.array([ph(z,r,c,w) for c,w in dic]).T; V=F[:,None]*Ph
    sc=V.max(0); rw=(1+z*z+r*r)**1.5/F   # row scale: chi~(1+s^2)^-1.5
    lo,hi=.97,1.3; sol=None; n=len(dic); BIG=float(sys.argv[6])
    for it in range(9):
        nu=(lo+hi)/2; M=(N-nu*V)*rw[:,None]; Pm=-(V*rw[:,None])
        A_=np.vstack([np.hstack([M,-M]),np.hstack([Pm,-Pm])]); b=np.r_[np.zeros(len(z)),-np.full(len(z),1e-3)]
        q=linprog(np.ones(2*n),A_ub=A_,b_ub=b,bounds=(0,BIG),method='highs')
        if q.status==0: hi=nu;sol=q.x[:n]-q.x[n:]
        else: lo=nu
    print("k",k,"nu",hi,flush=True)
    if sol is not None:
        res[k]=[(dic[i][0],dic[i][1],sol[i]) for i in range(n) if abs(sol[i])>1e-9]; print([(p,q,float('%.3g'%v)) for p,q,v in res[k]])
json.dump(dict(eta=o,chi=res),open(sys.argv[4],'w'))
E
for e in s4a s4b; do timeout 250 python3 -I out/src/lp2.py out/runs/$e.json -.6,-.3,0,.2,.35,.4808,.65 .05,.1,.2,.4,.7,1,1.5,2.5,5 out/runs/lp2_$e.json $PWD/out/src 50; done; date -u
````

### TOOL RESULT  2026-12-23T08:26:02

````
k 1 nu 1.0009375
[(-0.6, 0.05, -2.53e-06), (-0.6, 0.1, 1.6e-05), (-0.6, 0.2, -4.44e-05), (-0.6, 0.4, 0.000147), (-0.6, 0.7, -0.000638), (-0.6, 1.0, 0.0017), (-0.6, 1.5, -0.00854), (-0.6, 2.5, 0.0213), (-0.6, 5.0, 0.135), (-0.3, 0.05, 9.72e-07), (-0.3, 0.1, -6.39e-06), (-0.3, 0.2, 3.65e-05), (-0.3, 0.4, -0.000231), (-0.3, 0.7, 0.00196), (-0.3, 1.0, -0.0061), (-0.3, 1.5, 0.031), (-0.3, 2.5, -0.0632), (-0.3, 5.0, -0.498), (0.0, 0.05, -1.83e-06), (0.0, 0.1, 2.14e-05), (0.0, 0.2, -0.000121), (0.0, 0.4, 0.0012), (0.0, 0.7, -0.00762), (0.0, 1.0, 0.01), (0.0, 1.5, 0.0319), (0.0, 5.0, 0.592), (0.2, 0.05, 3.38e-05), (0.2, 0.1, -0.000142), (0.2, 0.2, 0.000588), (0.2, 0.4, 0.00165), (0.2, 0.7, 0.01), (0.2, 1.0, -0.00281), (0.2, 1.5, -0.347), (0.2, 2.5, 0.149), (0.35, 0.05, -7.41e-08), (0.35, 0.1, 5.73e-05), (0.35, 0.2, 0.000192), (0.35, 0.4, -0.00297), (0.35, 0.7, -0.0142), (0.35, 1.0, 0.0225), (0.35, 1.5, 0.545), (0.4808, 0.05, 7.58e-05), (0.4808, 0.1, -0.000187), (0.4808, 0.2, 0.000222), (0.4808, 0.4, 0.000265), (0.4808, 0.7, 0.0124), (0.4808, 1.0, -0.0344), (0.4808, 1.5, -0.285), (0.4808, 2.5, -0.195), (0.4808, 5.0, -0.476), (0.65, 0.05, -1.76e-05), (0.65, 0.1, 0.000178), (0.65, 0.2, -0.000299), (0.65, 0.4, 0.000617), (0.65, 0.7, -0.00437), (0.65, 1.0, 0.0138), (0.65, 1.5, 0.0302), (0.65, 2.5, 0.0886), (0.65, 5.0, 0.247)]
k 0 nu 1.01125
[(-0.6, 0.05, -7.31e-09), (-0.6, 0.1, 7.45e-08), (-0.6, 0.2, -3.78e-07), (-0.6, 0.4, -2.7e-07), (-0.6, 0.7, -0.000143), (-0.6, 1.0, 0.00202), (-0.6, 1.5, 0.0105), (-0.6, 2.5, -0.0265), (-0.6, 5.0, 0.197), (-0.3, 0.05, 9.04e-08), (-0.3, 0.1, -1.17e-06), (-0.3, 0.2, 8.36e-06), (-0.3, 0.4, 5.05e-05), (-0.3, 0.7, 0.00432), (-0.3, 1.0, -0.0257), (-0.3, 1.5, -0.213), (-0.3, 2.5, 0.187), (-0.3, 5.0, -0.626), (0.0, 0.05, -3.64e-06), (0.0, 0.1, 5.27e-05), (0.0, 0.2, -4.15e-06), (0.0, 0.4, 0.0036), (0.0, 0.7, -0.124), (0.0, 1.0, 0.803), (0.0, 1.5, 8.1), (0.0, 2.5, -0.526), (0.2, 0.05, 4.31e-05), (0.2, 0.1, -0.000352), (0.2, 0.2, 0.00265), (0.2, 0.4, 0.000313), (0.2, 0.7, -0.0603), (0.2, 1.0, 0.662), (0.2, 1.5, 6.0), (0.2, 5.0, 0.619), (0.35, 0.05, -6.68e-06), (0.35, 0.1, 0.000153), (0.35, 0.2, -0.000418), (0.35, 0.4, -0.005), (0.35, 0.7, 0.028), (0.35, 1.0, -0.392), (0.35, 1.5, -2.97), (0.35, 2.5, 1.54), (0.4808, 0.05, 8.01e-06), (0.4808, 0.1, 0.000327), (0.4808, 0.2, -0.000675), (0.4808, 0.4, 0.00361), (0.4808, 0.7, -0.0133), (0.4808, 1.0, 0.145), (0.4808, 1.5, 0.836), (0.4808, 2.5, -1.56), (0.4808, 5.0, -1.22), (0.65, 0.05, 3.37e-07), (0.65, 0.1, 3.52e-05), (0.65, 0.2, 8.48e-05), (0.65, 0.4, -0.000404), (0.65, 0.7, 0.00192), (0.65, 1.0, -0.0165), (0.65, 1.5, -0.0603), (0.65, 2.5, 0.387), (0.65, 5.0, 0.57), (0.05, 0.05, 2.22e-05), (0.05, 0.1, -0.00012), (0.05, 0.2, -0.00024), (0.05, 0.4, -0.00087), (0.05, 0.7, 0.158), (0.05, 1.0, -1.17), (0.05, 1.5, -11.7), (0.05, 5.0, 0.459)]
k 1 nu 0.9970703125
[(-0.6, 0.05, -4.08e-07), (-0.6, 0.1, 3.24e-06), (-0.6, 0.2, -1.68e-05), (-0.6, 0.4, 0.000127), (-0.6, 0.7, -0.000882), (-0.6, 1.0, 0.00252), (-0.6, 1.5, -0.00799), (-0.6, 2.5, -0.00488), (-0.6, 5.0, 0.305), (-0.3, 0.05, 7.24e-06), (-0.3, 0.1, -2.96e-05), (-0.3, 0.2, 0.000103), (-0.3, 0.4, -0.0006), (-0.3, 0.7, 0.00451), (-0.3, 1.0, -0.0127), (-0.3, 1.5, 0.0368), (-0.3, 2.5, 0.0607), (-0.3, 5.0, -1.15), (0.0, 0.05, -7.07e-06), (0.0, 0.1, 8.78e-05), (0.0, 0.2, -0.000406), (0.0, 0.4, 0.00297), (0.0, 0.7, -0.0208), (0.0, 1.0, 0.053), (0.0, 1.5, -0.0812), (0.0, 2.5, -0.229), (0.0, 5.0, 1.41), (0.2, 0.05, -3.16e-06), (0.2, 0.1, 2.96e-05), (0.2, 0.2, -1.37e-05), (0.2, 0.4, 0.00344), (0.2, 0.7, 0.0202), (0.2, 1.0, -0.075), (0.2, 2.5, 0.268), (0.35, 0.05, 6.74e-06), (0.35, 0.1, 1.52e-05), (0.35, 0.2, 0.000424), (0.35, 0.4, -0.00565), (0.35, 0.7, -0.00561), (0.35, 1.0, 0.0413), (0.35, 1.5, 0.179), (0.4808, 0.05, 0.000234), (0.4808, 0.1, -0.000366), (0.4808, 0.2, 0.000114), (0.4808, 0.4, 0.00169), (0.4808, 0.7, 0.000474), (0.4808, 1.0, -0.00661), (0.4808, 1.5, -0.161), (0.4808, 2.5, -0.134), (0.4808, 5.0, -1.2), (0.65, 0.05, 4.28
[... 1688 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:30:12

````
command:
cd /WORK; date -u
echo "- $(date -u '+%F %H:%M') UTC: Schur functions from a closed-form dictionary reach only 0.997 (k=1) and 1.011 (k=0): dead end. New certificate: divide out the signs, kernels lambda/(Q Q') are smooth and positive, use piecewise polynomials and Gauss quadrature with proven error bounds." >> out/log.md
cat > out/src/core.py <<'E'
# float prototype: cells, kernels, Nystrom iteration in the shifted frame, polar (r,theta), q=1
import numpy as np, json, sys, time
def params(o):
    m=o['m'];a=1/(m+1);A=1/(m+2);return dict(m=m,a=a,A=A,C=(1-a)*(1+A),lam=2*a,al=o['al'],c=np.array(o['c']))
def Yf(p,r,th):
    z=r*np.cos(th)-p['A'];R=r*np.sin(th);s=np.hypot(z,R);t=(s-1)/(s+1);u=z/np.maximum(s,1e-300);c=p['c']
    return sum(c[i,j]*t**(2*i+1)*u**j for i in range(c.shape[0]) for j in range(c.shape[1]))
def f(p,r,th):
    Y=Yf(p,r,th);eta=np.where(Y>0,.5*(1+Y/np.sqrt(1+Y*Y)),.5/(1+Y*Y+np.abs(Y)*np.sqrt(1+Y*Y)))
    return 2*np.pi**2*np.sqrt((1-p['a']**2)*r*r+p['C'])*eta
def kern(p,zs,Rs,zt,Rt,q=1.):
    lam=p['lam'];al=p['al']*q
    D=zs*zs+Rs*Rs+zt*zt+Rt*Rt+p['C']*q*q; X=D+lam*zs*zt; Y=X-lam*(zs-al)*(zt-al); B2=(lam*Rs*Rt)**2
    rG=np.sqrt(X*X-B2); rP=np.sqrt(Y*Y-B2)
    return 2*np.pi*lam*(X+Y)/(rP*rG*(rP+rG)), 2*np.pi*lam/(rG*(X+rG))
def cheb(n): return np.cos(np.pi*(np.arange(n)+.5)/n)[::-1]
def lagr(n,x):  # Lagrange matrix from Chebyshev nodes to points x
    k=np.arange(n);N=cheb(n); T=np.cos(k[:,None]*np.arccos(N)[None]); Tx=np.cos(k[:,None]*np.arccos(np.clip(x,-1,1))[None])
    d=np.full(n,2./n);d[0]=1./n
    return (Tx.T*d)@T
def edges(p,kap,R):
    A=p['A'];w=lambda r:np.sqrt(.09+(1-p['a']**2)*r*r)
    e=[0.,A/2,A] if kap*2*w(0)>A/2*.95 else [0,A/3,2*A/3,A]
    while e[-1]<R: e.append(e[-1]+2*kap*w(e[-1]+kap*w(e[-1])))
    e[-1]=R if e[-1]-R< .5*(e[-1]-e[-2]) else e[-1]
    cells=[]
    for r0,r1 in zip(e[:-1],e[1:]):
        rm=r1; n=int(np.ceil(np.pi*rm/(2*kap*w((r0+r1)/2)))); n=max(n,2)
        cells+= [(r0,r1,np.pi*i/n,np.pi*(i+1)/n) for i in range(n)]
    return np.array(e),np.array(cells)
def refine(p,cells,nt,tol,maxlev=7):
    x=cheb(nt);xf=np.linspace(-1,1,9);La=lagr(nt,xf);out=[];par=[]
    st=[(tuple(c),i,0) for i,c in enumerate(cells)]
    while st:
        (r0,r1,a0,a1),i,l=st.pop()
        rr=lambda x:(r0+r1)/2+(r1-r0)/2*x; aa=lambda x:(a0+a1)/2+(a1-a0)/2*x
        V=1/f(p,rr(x)[:,None],aa(x)[None]);W=1/f(p,rr(xf)[:,None],aa(xf)[None]); err=np.abs(La@V@La.T/W-1).max()
        if err<tol or l>=maxlev: out.append((r0,r1,a0,a1));par.append(i)
        else:
            rm=(r0+r1)/2;am=(a0+a1)/2; dr=r1-r0; da=(a1-a0)*max(rm,.05)
            if da>1.5*dr: sub=[(r0,r1,a0,am),(r0,r1,am,a1)]
            elif dr>1.5*da: sub=[(r0,rm,a0,a1),(rm,r1,a0,a1)]
            else: sub=[(r0,rm,a0,am),(r0,rm,am,a1),(rm,r1,a0,am),(rm,r1,am,a1)]
            st+=[(q,i,l+1) for q in sub]
    return np.array(out),np.array(par)
def nodes(cells,x):
    r=(cells[:,0]+cells[:,1])[:,None]/2+(cells[:,1]-cells[:,0])[:,None]/2*x[None]; t=(cells[:,2]+cells[:,3])[:,None]/2+(cells[:,3]-cells[:,2])[:,None]/2*x[None]
    n=len(x); return np.repeat(r,n,axis=1),np.tile(t,(1,n))
E
cat > out/src/proto.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from core import *
o=json.load(open(sys.argv[2]));p=params(o);kap=float(sys.argv[3]);R=np.exp(float(sys.argv[4]));ns=int(sys.argv[5]);nt=int(sys.argv[6]);b=[float(q) for q in sys.argv[7].split(',')]
e,sc=edges(p,kap,R); R=e[-1]; e2,all_=edges(p,kap,R*np.exp(3.5)); tc0=np.vstack([sc,all_[all_[:,0]>=R*.999]])
tc,par=refine(p,tc0,nt,5e-4); print("s cells",len(sc),"t cells",len(tc),"from",len(tc0),"R",R)
gx,gw=np.polynomial.legendre.leggauss(nt)
rs,ts=nodes(sc,cheb(ns)); rt,tt=nodes(tc,gx); jac=(np.outer(gw,gw).ravel()[None]*((tc[:,1]-tc[:,0])*(tc[:,3]-tc[:,2])/4)[:,None])*rt**2*np.sin(tt)
F=1/f(p,rt,tt); zt=rt*np.cos(tt);Rt=rt*np.sin(tt);zs=(rs*np.cos(ts)).ravel();Rs=(rs*np.sin(ts)).ravel()
W=[jac*F*(zt-p['al'])**2,jac*F*Rt**2]
inn=par<len(sc); last=np.where(sc[:,1]>=R*.999)[0]
# interpolation g(s nodes)->g(t nodes)
import scipy.sparse as sp
rows=[];cols=[];vals=[]; n2=ns*ns; m2=nt*nt
for j,(c,i) in enumerate(zip(tc,par)):
    if i<len(sc): P=sc[i]; rr=rt[j].reshape(nt,nt)[:,0]
    else:
        th=(tc0[i][2]+tc0[i][3])/2; i=last[np.where((sc[last,2]<=th)&(sc[last,3]>=th))[0][0]]; P=sc[i]; rr=np.full(nt,R)
    X=lagr(ns,(2*rr-P[0]-P[1])/(P[1]-P[0])); aa=tt[j].reshape(nt,nt)[0]; Yy=lagr(ns,(2*aa-P[2]-P[3])/(P[3]-P[2]))
    M=np.kron(X,Yy); rows.append(np.repeat(np.arange(m2)+j*m2,n2));cols.append(np.tile(np.arange(n2)+i*n2,m2));vals.append(M.ravel())
Im=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(len(tc)*m2,len(sc)*n2))
t0=time.time(); N=len(zs); K=[np.empty((N,len(tc)*m2),np.float32) for _ in (0,1)]
for i in range(0,N,64):
    k0,k1=kern(p,zs[i:i+64,None],Rs[i:i+64,None],zt.ravel()[None],Rt.ravel()[None]); K[0][i:i+64]=k0*W[0].ravel();K[1][i:i+64]=k1*W[1].ravel()
print("kernels",K[0].shape,time.time()-t0,flush=True)
G={}
for k in (0,1):
    for bb in b:
        dec=np.where(np.repeat(inn,m2),1.,(rt.ravel()/R)**-bb); g=(1+rs.ravel())**-bb
        for it in range(60): h=K[k]@(dec*(Im@g)).astype(np.float32); nu=(h@h)/(h@g)*1.; g=h/np.linalg.norm(h)*1.
        h=K[k]@(dec*(Im@g)).astype(np.float32); q=h/g; lr=g.reshape(-1,ns,ns)[last]
        sl=-np.log(lr[:,-1,ns//2]/lr[:,0,ns//2])/np.log(rs.reshape(-1,ns,ns)[last[0],-1,0]/rs.reshape(-1,ns,ns)[last[0],0,0])
        print("k",k,"b",bb,"nu range",q.min(),q.max(),"local decay exponent",sl.min(),sl.max(),flush=True); G[k]=g
E
OMP_NUM_THREADS=5 timeout 170 python3 -I out/src/proto.py $PWD/out/src out/runs/s4b.json .4 4 5 5 2,2.3,2.6; date -u
````

### TOOL RESULT  2026-12-23T08:30:14

````
Wed Dec 23 08:30:12 UTC 2026
s cells 184 t cells 465 from 328 R 54.598150033144236
kernels (4600, 11625) 1.0154838562011719
k 0 b 2.0 nu range 0.9909718 0.9910104 local decay exponent 2.3539798118938187 2.358181253273731
k 0 b 2.3 nu range 0.98941076 0.9894195 local decay exponent 2.5759676193262417 2.5802410500636075
k 0 b 2.6 nu range 0.9885637 0.988566 local decay exponent 2.7398159593068527 2.744146006674299
k 1 b 2.0 nu range 0.9799835 0.98000056 local decay exponent 2.3251351386460968 2.327925101191983
k 1 b 2.3 nu range 0.97710526 0.9771088 local decay exponent 2.549273253187868 2.5521890096370123
k 1 b 2.6 nu range 0.97555524 0.97555584 local decay exponent 2.7154286271081154 2.7184499304537346
Wed Dec 23 08:30:14 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:30:22

````
command:
cd /WORK
export OMP_NUM_THREADS=1
for al in .05 .06 .07; do timeout 100 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4b.json $al 45 out/runs/s5_$al.json 3,3 0.08 7,.25,12 > out/runs/s5_$al.log 2>&1 & done
timeout 100 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4a.json .06 45 out/runs/s5_6par.json 2,3 0.08 7,.25,12 > out/runs/s5_6par.log 2>&1 &
wait; tail -n 3 out/runs/s5_*.log
for al in .05 .06 .07 6par; do [ -f out/runs/s5_$al.json ] && (python3 -I out/src/proto.py $PWD/out/src out/runs/s5_$al.json .4 4.5 5 5 2.7 > out/runs/p5_$al.log 2>&1 &) ; done; sleep 12; grep -H "k " out/runs/p5_*.log; date -u
````

### TOOL RESULT  2026-12-23T08:30:35

````
[1]   Done                    timeout 100 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4b.json $al 45 out/runs/s5_$al.json 3,3 0.08 7,.25,12 > out/runs/s5_$al.log 2>&1
[3]-  Done                    timeout 100 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4b.json $al 45 out/runs/s5_$al.json 3,3 0.08 7,.25,12 > out/runs/s5_$al.log 2>&1
[4]+  Done                    timeout 100 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4a.json .06 45 out/runs/s5_6par.json 2,3 0.08 7,.25,12 > out/runs/s5_6par.log 2>&1
[2]+  Done                    timeout 100 python3 -I out/src/stage4.py $PWD/out/src out/runs/s4b.json $al 45 out/runs/s5_$al.json 3,3 0.08 7,.25,12 > out/runs/s5_$al.log 2>&1
==> out/runs/s5_.05.log <==
0.05 initial [0.98745434 0.98076422] optimised 0.9847075173048104 [0.98470752 0.98352659] min eta 0.026911004372504488
[[1.594, -0.998, 2.076], [-2.346, 0.058, -4.412], [4.977, 2.274, 7.025]]

==> out/runs/s5_.06.log <==
0.06 initial [0.98716391 0.98076422] optimised 0.9846582230948969 [0.98465822 0.98343037] min eta 0.025738252642905968
[[1.616, -0.993, 2.002], [-2.406, -0.012, -4.176], [4.941, 2.313, 7.156]]

==> out/runs/s5_.07.log <==
0.07 initial [0.98756356 0.98076422] optimised 0.9850563746075157 [0.98505637 0.98375409] min eta 0.024843944114886274
[[1.631, -0.988, 1.938], [-2.469, -0.069, -3.958], [4.91, 2.35, 7.28]]

==> out/runs/s5_6par.log <==
0.06 initial [0.98728267 0.98437155] optimised 0.9864532169414678 [0.98645322 0.98513173] min eta 0.029179339377113145
[[0.982, -1.312, 1.871], [1.749, 1.746, -0.486]]
out/runs/p5_.05.log:k 0 b 2.7 nu range 0.98646593 0.9864686 local decay exponent 2.543560608573308 2.545030532209523
out/runs/p5_.05.log:k 1 b 2.7 nu range 0.9826762 0.9826867 local decay exponent 2.529153423934191 2.5301106812364487
out/runs/p5_.06.log:k 0 b 2.7 nu range 0.98650295 0.9865061 local decay exponent 2.5437566404133007 2.5454032658474084
out/runs/p5_.06.log:k 1 b 2.7 nu range 0.9825693 0.98258 local decay exponent 2.5286607179697937 2.5296620981942364
out/runs/p5_.07.log:k 0 b 2.7 nu range 0.98699117 0.986995 local decay exponent 2.5446132554311465 2.5464439364835108
out/runs/p5_.07.log:k 1 b 2.7 nu range 0.9828907 0.9829014 local decay exponent 2.5287689241837232 2.5298240923514004
out/runs/p5_6par.log:k 0 b 2.7 nu range 0.98625666 0.98626 local decay exponent 2.5204830596157164 2.5217342596233867
out/runs/p5_6par.log:k 1 b 2.7 nu range 0.98373896 0.9837606 local decay exponent 2.5035810388907764 2.504670034632129
Wed Dec 23 08:30:35 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:32:53

````
command:
cd /WORK; date -u
cat > out/lib_draft.py <<'E'
import numpy as np, json, sys, time
from fractions import Fraction as Fr
UP=1+1e-9; DN=1-1e-9          # a-priori rounding allowance (see proof, Section 7)
PI=np.pi
RHOS=np.array([1.3,1.6,2.,2.5,3.,3.5,4.,5.,6.,8.,10.,14.])

def cheb(n): return np.cos(PI*(np.arange(n)+.5)/n)[::-1]
def dct(n):                    # node values -> Chebyshev coefficients
    k=np.arange(n); T=np.cos(k[:,None]*np.arccos(cheb(n))[None])*2/n; T[0]/=2; return T
def Tval(n,x): return np.cos(np.arange(n)[:,None]*np.arccos(np.clip(x,-1,1))[None])   # (n,len x)
def lebesgue(n):               # Lebesgue constant bound, classical: 1+(2/pi)log(n)
    return 1+2/PI*np.log(n)*UP
class Mod: pass
def model(m,al,c):
    p=Mod(); p.m=Fr(m); p.aF=1/(p.m+1); p.AF=1/(p.m+2); p.CF=(1-p.aF)*(1+p.AF); p.alF=Fr(al)
    p.a=float(p.aF);p.A=float(p.AF);p.C=float(p.CF);p.lam=2*p.a;p.al=float(p.alF);p.c=c
    p.CPF=p.CF-p.alF**2*(1+p.aF)**2; assert p.CPF>0; p.CP=float(p.CPF); p.d=float(1-p.aF**2)
    p.w=lambda r,C=None: np.sqrt(p.d*r*r+(p.CP if C is None else C))
    return p
def kern(p,zs,Rs,zt,Rt,q=1.,want=(0,1)):
    lam=p.lam; al=p.al*q; D=zs*zs+Rs*Rs+(zt*zt+Rt*Rt)+p.C*q*q
    X=D+lam*zs*zt; B2=(lam*Rs*Rt)**2; rG=np.sqrt(X*X-B2); o=[None,None]
    if 0 in want:
        Y=X-lam*(zs-al)*(zt-al); rP=np.sqrt(Y*Y-B2); o[0]=2*PI*lam*(X+Y)/(rP*rG*(rP+rG))
    if 1 in want: o[1]=2*PI*lam/(rG*(X+rG))
    return o
def Mfac(ex,ey):               # sup |K(complex)|/K(reference), inf if the bound fails
    v=np.clip(1-ex,0,None)**2-ey**2; return np.where(v>1e-3,np.maximum(v,1e-3)**-2.,np.inf)
def ell(rho): return (rho+1/rho)/2,(rho-1/rho)/2
# displacement (real, imaginary) of the point when one polar coordinate moves on the ellipse, relative to the centre
def Mr(hr,w,rho):
    # points c+hr*(X cos f + i Y sin f): scan f, with Lipschitz allowance
    return Mscan(lambda f,X,Y:(hr*X*np.abs(np.cos(f)),hr*Y*np.abs(np.sin(f))),w,rho)
def Mth(ht,r,w,rho):
    def g(f,X,Y):
        x=ht*X*np.abs(np.cos(f)); y=ht*Y*np.abs(np.sin(f)); return r*(x+np.cosh(y)-1),r*np.sinh(y)
    return Mscan(g,w,rho)
NF=24
def Mscan(g,w,rho):            # cover f in [0,pi/2] by NF intervals, both coordinates are monotone in f
    X,Y=ell(rho); fs=np.linspace(0,PI/2,NF+1); M=0
    for f0,f1 in zip(fs[:-1],fs[1:]):
        # real part largest at f0, imaginary part largest at f1; cosh term taken at f1
        x0,_=g(f0,X,Y); x1,y1=g(f1,X,Y); xc=g(PI/2,X,Y)[0]*0
        ex=np.maximum(x0,x1)+(gcosh(g,f1,X,Y)); M=np.maximum(M,Mfac(ex/w,y1/w))
    return M
def gcosh(g,f1,X,Y):           # part of the real displacement caused by cosh(y)-1 at f1 (zero for the radial case)
    return g(f1,X,Y)[0]-g(f1,X,Y)[0] if not hasattr(g,'ch') else g.ch(f1,X,Y)
E
rm out/lib_draft.py
cat > out/src/plan_errors.py <<'E'
# quick look at the size of the error constants, to pick cell size and node numbers
import numpy as np
E=lambda M,rho,n:2*M*rho**-n/(rho-1)
def M(hx,rho,th=False):
    X,Y=(rho+1/rho)/2,(rho-1/rho)/2; f=np.linspace(0,np.pi/2,50); v=(1-hx*X*np.cos(f))**2-(hx*Y*np.sin(f))**2; v=np.where(hx*X*np.cos(f)<1,v,-1).min(); return v**-2. if v>0 else np.inf
for kap in (.2,.25,.3,.35,.4,.45):
    r=np.linspace(1.2,12,200)
    s=[min(E(M(kap,x),x,n-1) for x in r)*(2+2/np.pi*np.log(n))**2 for n in (6,8,10,12)]
    t=[min(8*E(M(kap,x),x,2*n-1)/4 for x in r) for n in (4,5,6,7)]
    print(kap,"interp n=6,8,10,12",["%.1e"%q for q in s],"gauss n=4..7",["%.1e"%q for q in t])
E
python3 -I out/src/plan_errors.py
cat > out/src/tail.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from core import *
p=params(dict(m=.08,al=.06,c=[[.98,-1.31,1.87],[1.75,1.75,-.49]]))
x,w=np.polynomial.legendre.leggauss(40); th=np.pi/2*(x+1); wt=w*np.pi/2; y=np.arange(-7,7,.05); u=np.cos(th)
Y=sum(p['c'][i,j]*u**j for i in range(2) for j in range(3)); eta=.5*(1+Y/np.sqrt(1+Y*Y)); F=1/(2*np.pi**2*np.sqrt(1-p['a']**2)*eta)
for b in (2,2.2,2.3,2.4,2.5,2.6):
    o=[]
    for k in (0,1):
        K=sum(kern(p,u[:,None],np.sin(th)[:,None],np.exp(v)*u[None],np.exp(v)*np.sin(th)[None],0.)[k]*np.exp((4-b)*v)*.05 for v in y)
        o.append(np.linalg.eigvals(K*(F*wt*np.sin(th)*(u**2 if k==0 else np.sin(th)**2))[None]).real.max())
    print(b,o)
E
python3 -I out/src/tail.py $PWD/out/src
````

### TOOL RESULT  2026-12-23T08:32:54

````
Wed Dec 23 08:32:53 UTC 2026
0.2 interp n=6,8,10,12 ['2.6e-02', '8.8e-04', '2.7e-05', '7.9e-07'] gauss n=4..7 ['1.6e-04', '4.6e-06', '1.2e-07', '3.2e-09']
0.25 interp n=6,8,10,12 ['1.1e-01', '6.0e-03', '2.9e-04', '1.3e-05'] gauss n=4..7 ['1.1e-03', '4.8e-05', '2.0e-06', '8.2e-08']
0.3 interp n=6,8,10,12 ['4.0e-01', '3.0e-02', '2.1e-03', '1.3e-04'] gauss n=4..7 ['5.4e-03', '3.4e-04', '2.1e-05', '1.2e-06']
0.35 interp n=6,8,10,12 ['1.2e+00', '1.2e-01', '1.2e-02', '1.0e-03'] gauss n=4..7 ['2.2e-02', '1.9e-03', '1.6e-04', '1.2e-05']
0.4 interp n=6,8,10,12 ['3.4e+00', '4.5e-01', '5.4e-02', '6.1e-03'] gauss n=4..7 ['8.1e-02', '9.0e-03', '9.6e-04', '9.8e-05']
0.45 interp n=6,8,10,12 ['9.1e+00', '1.5e+00', '2.3e-01', '3.2e-02'] gauss n=4..7 ['2.7e-01', '3.8e-02', '5.0e-03', '6.5e-04']
2 [np.float64(0.9603889889970953), np.float64(0.9670136111373615)]
2.2 [np.float64(0.9710654505656453), np.float64(0.9777637102721308)]
2.3 [np.float64(0.984718987945348), np.float64(0.9915114185320029)]
2.4 [np.float64(1.0044324382874477), np.float64(1.011360835783094)]
2.5 [np.float64(1.0308606730713126), np.float64(1.0379713499562904)]
2.6 [np.float64(1.064935243435332), np.float64(1.072280936790155)]
````

### TOOL CALL Bash  2026-12-23T08:33:28

````
command:
cd /WORK; date -u
cat > out/src/proto2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from core import *
import scipy.sparse as sp
def run(o,b,lR,lR3,kap=.4,ns=5,nt=5,ext=4.):
    p=params(o); w0=lambda r:np.sqrt(.0963+(1-p['a']**2)*r*r)
    # tail Perron vectors on theta Gauss nodes
    x,w=np.polynomial.legendre.leggauss(40); th=np.pi/2*(x+1); wt=w*np.pi/2; y=np.arange(-7,7,.05); u=np.cos(th); c=p['c']
    Y=sum(c[i,j]*u**j for i in range(c.shape[0]) for j in range(c.shape[1])); eta=.5*(1+Y/np.sqrt(1+Y*Y)); F=1/(2*np.pi**2*np.sqrt(1-p['a']**2)*eta)
    e,sc=edges(p,kap,np.exp(lR)); R=e[-1]; e2,al2=edges(p,kap,R*np.exp(ext)); allc=np.vstack([sc,al2[al2[:,0]>=R*.999]]); ncore=len(sc)
    s2=np.vstack([sc,al2[(al2[:,0]>=R*.999)&(al2[:,0]<np.exp(lR3))]])
    tc,par=refine(p,allc,nt,1e-3); gx,gw=np.polynomial.legendre.leggauss(nt)
    rs,ts=nodes(s2,cheb(ns)); rt,tt=nodes(tc,gx); W0=(np.outer(gw,gw).ravel()[None]*((tc[:,1]-tc[:,0])*(tc[:,3]-tc[:,2])/4)[:,None])*rt**2*np.sin(tt)/f(p,rt,tt)
    zt=rt*np.cos(tt);Rt=rt*np.sin(tt);zs=(rs*np.cos(ts)).ravel();Rs=(rs*np.sin(ts)).ravel(); m2=nt*nt;n2=ns*ns
    print("s",len(s2),"t",len(tc),"R",R)
    N=len(zs);K=[np.empty((N,zt.size),np.float32) for _ in (0,1)]
    for i in range(0,N,64):
        k0,k1=kern(p,zs[i:i+64,None],Rs[i:i+64,None],zt.ravel()[None],Rt.ravel()[None]); K[0][i:i+64]=k0*(W0*(zt-p['al'])**2).ravel();K[1][i:i+64]=k1*(W0*Rt**2).ravel()
    inn=np.where(par<ncore)[0]; r_=[];c_=[];v_=[]
    for q,j in enumerate(inn):
        P=allc[par[j]]; rr=rt[j].reshape(nt,nt)[:,0];aa=tt[j].reshape(nt,nt)[0]
        M=np.kron(lagr(ns,(2*rr-P[0]-P[1])/(P[1]-P[0])),lagr(ns,(2*aa-P[2]-P[3])/(P[3]-P[2]))); r_.append(np.repeat(np.arange(m2)+q*m2,n2));c_.append(np.tile(np.arange(n2)+par[j]*n2,m2));v_.append(M.ravel())
    Im=sp.csr_matrix((np.concatenate(v_),(np.concatenate(r_),np.concatenate(c_))),shape=(len(inn)*m2,ncore*n2))
    mask=np.repeat(par<ncore,m2); nc=ncore*n2; res=[]
    for k in (0,1):
        Kt=sum(kern(p,u[:,None],np.sin(th)[:,None],np.exp(v)*u[None],np.exp(v)*np.sin(th)[None],0.)[k]*np.exp((4-b)*v)*.05 for v in y)*(F*wt*np.sin(th)*(u**2 if k==0 else np.sin(th)**2))[None]
        g=np.ones(40)
        for it in range(80): g=Kt@g; nu=g.max(); g/=nu
        co=np.polyfit(u,g,8); gam=lambda t:np.polyval(co,np.cos(t))
        tail=(gam(tt)*(rt/R)**-b).ravel()[~mask]; Tc=K[k][:,mask]@Im.astype(np.float32); src=K[k][:,~mask]@tail.astype(np.float32)
        gt=(gam(ts)*(rs/R)**-b).ravel()[nc:]
        for nun in (.99,.994):
            h=np.linalg.solve(nun*np.eye(nc)-Tc[:nc].astype(float),src[:nc].astype(float))
            U=Tc[nc:]@h+src[nc:]; q=U/gt; rad=rs.ravel()[nc:]
            print("k",k,"tail nu",nu,"core target",nun,"core positive",h.min()>0,"tail region ratio max",q.max(),"at r/R",rad[q.argmax()]/R,"last ratio max",q[rad>rad.max()*.8].max(),flush=True)
if __name__=="__main__":
    o=dict(m=.08,al=.06,c=[[.98,-1.31,1.87],[1.75,1.75,-.49]])
    for b,lR,l3 in ((2.3,3,5),(2.3,4,5.5),(2.25,4,5.5)): print("b",b,lR); run(o,b,lR,l3)
E
OMP_NUM_THREADS=5 python3 -I out/src/proto2.py $PWD/out/src; date -u
````

### TOOL RESULT  2026-12-23T08:33:41

````
Wed Dec 23 08:33:28 UTC 2026
b 2.3 3
s 220 t 375 R 25.423378081396955
k 0 tail nu 0.9847189879453473 core target 0.99 core positive True tail region ratio max 0.9827025431559498 at r/R 5.222642196999794 last ratio max 0.9827025431559498
k 0 tail nu 0.9847189879453473 core target 0.994 core positive True tail region ratio max 0.9793873250998724 at r/R 5.9584931492564355 last ratio max 0.9793873250998724
k 1 tail nu 0.9915114185320015 core target 0.99 core positive True tail region ratio max 0.9883573022890677 at r/R 5.9584931492564355 last ratio max 0.9883573022890677
k 1 tail nu 0.9915114185320015 core target 0.994 core positive True tail region ratio max 0.9862830005147792 at r/R 5.9584931492564355 last ratio max 0.9862830005147792
b 2.3 4
s 244 t 399 R 54.598150033144236
k 0 tail nu 0.9847189879453473 core target 0.99 core positive True tail region ratio max 0.9606320591439802 at r/R 5.040282902718296 last ratio max 0.9606320591439802
k 0 tail nu 0.9847189879453473 core target 0.994 core positive True tail region ratio max 0.9566868555527397 at r/R 5.040282902718296 last ratio max 0.9566868555527397
k 1 tail nu 0.9915114185320015 core target 0.99 core positive True tail region ratio max 0.9664419270607604 at r/R 5.040282902718296 last ratio max 0.9664419270607604
k 1 tail nu 0.9915114185320015 core target 0.994 core positive True tail region ratio max 0.9637553426693793 at r/R 5.040282902718296 last ratio max 0.9637553426693793
b 2.25 4
s 244 t 399 R 54.598150033144236
k 0 tail nu 0.9771665311222688 core target 0.99 core positive True tail region ratio max 0.9562996927561064 at r/R 5.040282902718296 last ratio max 0.9562996927561064
k 0 tail nu 0.9771665311222688 core target 0.994 core positive True tail region ratio max 0.9525549068734739 at r/R 5.040282902718296 last ratio max 0.9525549068734739
k 1 tail nu 0.9839068710876037 core target 0.99 core positive True tail region ratio max 0.9621264236130558 at r/R 5.040282902718296 last ratio max 0.9621264236130558
k 1 tail nu 0.9839068710876037 core target 0.994 core positive True tail region ratio max 0.9595765704051676 at r/R 5.040282902718296 last ratio max 0.9595765704051676
Wed Dec 23 08:33:41 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:34:55

````
command:
cd /WORK; date -u
echo "- $(date -u '+%F %H:%M') UTC: prototype: core r < 25 solved against a tail r^(-2.2) gives a positive supersolution with ratio 0.99 for both sectors at m = 0.08, alpha = 0.06, 6-parameter partition. Writing the certified checker." >> out/log.md
cat > out/verify_a.py <<'E'
import numpy as np, json, sys, time
from fractions import Fraction as Fr
PI=np.pi; UP=1+1e-9; DN=1-1e-9       # rounding allowance, proof.md Section 7
RHOS=[1.4,1.8,2.2,2.6,3.,3.5,4.,5.,6.,7.,8.,10.,12.,15.,20.]
def cheb(n): return np.cos(PI*(np.arange(n)+.5)/n)[::-1]
def dct(n):
    k=np.arange(n); T=np.cos(k[:,None]*np.arccos(cheb(n))[None])*2/n; T[0]/=2; return T
def Tv(n,x): return np.cos(np.arange(n)[:,None]*np.arccos(np.clip(x,-1,1))[None])
def leb(n): return (1+2/PI*np.log(n))*UP
class Model:
    def __init__(s,m,al,c):
        m=Fr(m);al=Fr(al);a=1/(m+1);A=1/(m+2);C=(1-a)*(1+A);CP=C-al**2*(1+a)**2; assert CP>0 and C/2-al**2*a-al**2*a*a>0
        s.a,s.A,s.C,s.CP,s.al,s.lam,s.d=map(float,(a,A,C,CP,al,2*a,1-a*a)); s.c=[[float(Fr(x)) for x in r] for r in c]; s.S1=sum(abs(x) for r in s.c for x in r)
    def w(s,r,C=None): return np.sqrt(s.d*r*r+(s.CP if C is None else C))*DN
    def Y(s,z,R):
        t=np.hypot(z-s.A,R); u=(z-s.A)/np.maximum(t,1e-300); T=(t-1)/(t+1); return sum(c*T**(2*i+1)*u**j for i,r in enumerate(s.c) for j,c in enumerate(r))
    def f(s,r,th):
        Y=s.Y(r*np.cos(th),r*np.sin(th)); return 2*PI**2*np.sqrt(s.d*r*r+s.C)*.5/(1+Y*Y-Y*np.sqrt(1+Y*Y))   # eta=(1+Y/sqrt(1+Y^2))/2
def kern(p,zs,Rs,zt,Rt,q=1.):
    lam=p.lam; al=p.al*q; X=zs*zs+Rs*Rs+(zt*zt+Rt*Rt+p.C*q*q)+(lam*zs)*zt; B2=(lam*Rs)**2*(Rt*Rt)
    Y=X-(lam*(zs-al))*(zt-al); rG=np.sqrt(X*X-B2); rP=np.sqrt(Y*Y-B2)
    return (X+Y)/(rP*rG*(rP+rG))*(2*PI*lam), 1/(rG*(X+rG))*(2*PI*lam)
def Mfac(kind,h,r,w,rho,extra=0.,NF=24):
    """sup |K|/K(ref) when one polar coordinate runs over the ellipse of parameter rho (half width h)"""
    X,Y=(rho+1/rho)/2,(rho-1/rho)/2; fs=np.linspace(0,PI/2,NF+1); M=0.
    for f0,f1 in zip(fs[:-1],fs[1:]):
        if kind=='r': ex=h*X*np.cos(f0); ey=h*Y*np.sin(f1)
        else: y=h*Y*np.sin(f1); ex=r*(h*X*np.cos(f0)+np.cosh(y)-1); ey=r*np.sinh(y)
        ex=(ex+extra)/w*UP; ey=ey/w*UP; v=np.where(ex<1,(1-ex)**2,0)-ey*ey; M=np.maximum(M,np.where(v>1e-3,np.maximum(v,1e-3)**-2.,np.inf))
    return M*UP
def interp_eps(kind,h,r,w,n):         # relative sup-norm error of degree n-1 best approximation
    return np.min([2*Mfac(kind,h,r,w,q)*q**-(n-1.)/(q-1) for q in RHOS],0)*UP
def grid_edges(p,kap,A,R,Rmax,nang):
    e=[0.,A/3,2*A/3,A]
    while e[-1]<Rmax:
        h=2*kap*p.w(e[-1]); h=2*kap*p.w(e[-1]+h/2); e.append(e[-1]+h)
        if e[-2]<R and e[-1]>=R*.97: e[-1]=R
    out=[]
    for r0,r1 in zip(e[:-1],e[1:]):
        n=nang if r0>=R else max(2,int(np.ceil(PI*r1/(2*kap*p.w((r0+r1)/2)))))
        out+=[(r0,r1,PI*i/n,PI*(i+1)/n) for i in range(n)]
    return np.array(out)
def mids(c): return (c[:,0]+c[:,1])/2,(c[:,1]-c[:,0])/2,(c[:,2]+c[:,3])/2,(c[:,3]-c[:,2])/2
def nodes(c,x):
    rm,hr,tm,ht=mids(c); n=len(x); return np.repeat(rm[:,None]+hr[:,None]*x,n,1),np.tile(tm[:,None]+ht[:,None]*x,(1,n))
def tipcell(p,c): return (c[...,2]==0)&(c[...,0]<=p.A)&(c[...,1]>=p.A)
def refine(p,cells,n,tol,maxlev=9):
    x=cheb(n);xf=np.linspace(-1,1,7);L=(dct(n).T@Tv(n,xf)).T; act=np.array(cells);par=np.arange(len(cells));O=[];Pa=[]
    for lev in range(maxlev+1):
        rm,hr,tm,ht=mids(act); r,t=nodes(act,x); V=(1/p.f(r,t)).reshape(-1,n,n); r2,t2=nodes(act,xf); W=1/p.f(r2,t2).reshape(-1,7,7)
        ok=(np.abs(np.einsum('ai,cij,bj->cab',L,V,L)/W-1).max((1,2))<tol)&~tipcell(p,act)
        if lev==maxlev: ok[:]=True
        O.append(act[ok]);Pa.append(par[ok]); act=act[~ok];par=par[~ok]
        if not len(act): break
        rm,hr,tm,ht=mids(act); nw=[];np_=[]
        for i in range(len(act)):
            a0,a1,b0,b1=act[i]; sr=[(a0,rm[i]),(rm[i],a1)];st=[(b0,tm[i]),(tm[i],b1)]; dr=2*hr[i];dt=2*ht[i]*rm[i]
            if dt>1.6*dr: sr=[(a0,a1)]
            elif dr>1.6*dt: st=[(b0,b1)]
            for u in sr:
                for v in st: nw.append(u+v);np_.append(par[i])
        act=np.array(nw);par=np.array(np_)
    return np.vstack(O),np.concatenate(Pa)
class G:
    """g_k: node values on core cells (r<R), gamma(theta)(r/R)^-b outside with gamma given on nang angular cells"""
    def __init__(s,cells,ncore,R,b,nang,n,core,gam): s.c=cells;s.nc=ncore;s.R=R;s.b=b;s.na=nang;s.n=n;D=dct(n);s.core=np.einsum('ai,cij,bj->cab',D,core.reshape(-1,n,n),D);s.g=gam@D.T; s.cv=core
    def at(s,par,r,t):            # r,t arrays (cells,pts), par index into cells
        out=np.empty_like(r); i=par<s.nc
        if i.any():
            rm,hr,tm,ht=mids(s.c[par[i]]); X=np.cos(np.arange(s.n)[:,None,None]*np.arccos(np.clip((r[i]-rm[:,None])/hr[:,None],-1,1))); Y=np.cos(np.arange(s.n)[:,None,None]*np.arccos(np.clip((t[i]-tm[:,None])/ht[:,None],-1,1)))
            out[i]=np.einsum('cab,acp,bcp->cp',s.core[par[i]],X,Y,optimize=True)
        if (~i).any():
            j=np.rint(s.c[par[~i],2]/(PI/s.na)).astype(int); tm=(j+.5)*PI/s.na; Y=np.cos(np.arange(s.n)[:,None,None]*np.arccos(np.clip((t[~i]-tm[:,None])/(PI/2/s.na),-1,1)))
            out[~i]=np.einsum('cb,bcp->cp',s.g[j],Y)*(r[~i]/s.R)**-s.b
        return out
E
python3 -I - <<'E'
import importlib.util,numpy as np,time
s=importlib.util.spec_from_file_location('v','out/verify_a.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
p=v.Model('2/25','3/50',[['0.98','-1.31','1.87'],['1.75','1.75','-0.49']])
for kap,n in ((.2,8),(.24,9),(.24,10),(.28,10)):
    R=25.;nang=int(np.ceil(np.pi/(2*kap*np.sqrt(p.d)))); c=v.grid_edges(p,kap,p.A,R,np.exp(8.6),nang); ns=(c[:,0]<150).sum()
    tc,par=v.refine(p,c,5,1e-3); rm,hr,tm,ht=v.mids(c[c[:,0]<150]); w=p.w(rm)
    er=v.interp_eps('r',hr,rm,w,n); et=v.interp_eps('t',ht,c[c[:,0]<150][:,1],p.w(c[c[:,0]<150][:,1]),n); L=v.leb(n)
    print(kap,n,"nang",nang,"core",(c[:,0]<R).sum(),"s cells",ns,"t",len(tc),"pairs %.2e"%(ns*n*n*len(tc)*25),"interp err",((1+L)*er+L*(1+L)*et).max())
E
date -u
````

### TOOL RESULT  2026-12-23T08:34:56

````
Wed Dec 23 08:34:55 UTC 2026
0.2 8 nang 21 core 535 s cells 787 t 1387 pairs 1.75e+09 interp err 0.003965782235688074
0.24 9 nang 18 core 378 s cells 558 t 1008 pairs 1.14e+09 interp err 0.001803760590204611
0.24 10 nang 18 core 378 s cells 558 t 1008 pairs 1.41e+09 interp err 0.000466490290961607
0.28 10 nang 15 core 288 s cells 423 t 765 pairs 8.09e+08 interp err 0.0031665300525368645
Wed Dec 23 08:34:56 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:35:19

````
command:
cd /WORK; date -u
cat > out/src/make_cert.py <<'E'
# builds out/cert_stability.json: coarse linear solve + one Nystrom step. usage: make_cert.py OUTDIR
import sys, json, numpy as np, importlib.util, time
od=sys.argv[1]; vf=sys.argv[2]
s=importlib.util.spec_from_file_location('v',vf);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=dict(m='2/25',alpha='3/50',eta=[['0.98','-1.31','1.87'],['1.75','1.75','-0.49']],b='2.2',R=25,Rd=150,Rfar=5400,kappa=.24,nang=18,n=10,nt=5)
p=v.Model(P['m'],P['alpha'],P['eta']); b=float(P['b']); PI=np.pi
x,w=np.polynomial.legendre.leggauss(48); th=PI/2*(x+1); wt=w*PI/2; y=np.arange(-9,9,.04); u=np.cos(th)
Y=sum(c*u**j for r in p.c for j,c in enumerate(r)); F=1/(2*PI**2*np.sqrt(p.d)*.5*(1+Y/np.sqrt(1+Y*Y)))
Kt=[0,0]
for t in y:
    k=v.kern(p,u[:,None],np.sin(th)[:,None],np.exp(t)*u[None],np.exp(t)*np.sin(th)[None],0.)
    for i in (0,1): Kt[i]=Kt[i]+k[i]*np.exp((4-b)*t)*.04*(F*wt*np.sin(th)*(u**2 if i==0 else np.sin(th)**2))[None]
fine=v.grid_edges(p,P['kappa'],p.A,P['R'],P['Rfar'],P['nang']); fc=fine[fine[:,0]<P['R']]
nc=5; cc=v.grid_edges(p,.3,p.A,P['R'],P['Rfar'],14); core=(cc[:,0]<P['R']).sum(); tc,par=v.refine(p,cc,5,1e-3); gx,gw=np.polynomial.legendre.leggauss(5)
rt,tt=v.nodes(tc,gx); _,hr,_,ht=v.mids(tc); W0=(hr*ht)[:,None]*np.outer(gw,gw).ravel()[None]*rt**2*np.sin(tt)/p.f(rt,tt); zt=rt*np.cos(tt);Rt=rt*np.sin(tt); W=[W0*(zt-p.al)**2,W0*Rt**2]
def app(rs,ts,vecs):  # sum over t nodes
    o=[np.empty(rs.size) for _ in vecs]; z=(rs*np.cos(ts)).ravel();R=(rs*np.sin(ts)).ravel()
    for i in range(0,z.size,16):
        K=v.kern(p,z[i:i+16,None],R[i:i+16,None],zt.ravel()[None],Rt.ravel()[None])
        for k in (0,1): o[k][i:i+16]=K[k]@vecs[k]
    return o
rs,ts=v.nodes(cc[:core],v.cheb(nc)); N=rs.size; out=dict(P); L=v.dct(nc).T; ii=par<core
rm,hr1,tm,ht1=v.mids(cc[par[ii]]); X=np.einsum('ai,acp->cpi',v.dct(nc),np.cos(np.arange(nc)[:,None,None]*np.arccos(np.clip((rt[ii]-rm[:,None])/hr1[:,None],-1,1)))); Yy=np.einsum('ai,acp->cpi',v.dct(nc),np.cos(np.arange(nc)[:,None,None]*np.arccos(np.clip((tt[ii]-tm[:,None])/ht1[:,None],-1,1))))
I=np.einsum('cpi,cpj->cpij',X,Yy).reshape(ii.sum(),25,nc*nc)
z=(rs*np.cos(ts)).ravel();R=(rs*np.sin(ts)).ravel(); T=[np.zeros((N,N)),np.zeros((N,N))]; src=[None,None]; gam=[]
for k in (0,1):
    g=np.ones(48)
    for it in range(200): g=Kt[k]@g; nu=g.max(); g/=nu
    gam.append(np.polyfit(u,g,10)); print("tail value",k,nu)
gf=lambda k,t:np.polyval(gam[k],np.cos(t))
tail=[np.where(ii[:,None],0,gf(k,tt)*(rt/P['R'])**-b*W[k]).ravel() for k in (0,1)]; src=app(rs,ts,tail); t0=time.time()
ptr=np.argsort(par[ii],kind='stable'); 
for i in range(0,N,64):
    K=v.kern(p,z[i:i+64,None,None],R[i:i+64,None,None],zt[ii][None],Rt[ii][None])
    for k in (0,1):
        B=np.einsum('scp,cpj->scj',K[k]*W[k][ii][None],I,optimize=True); M=T[k][i:i+64].reshape(-1,core,nc*nc)
        for c in range(core): M[:,c]=B[:,par[ii]==c].sum(1)
print("N",N,time.time()-t0,flush=True); full=[]
for k in (0,1):
    h=np.linalg.solve(.99*np.eye(N)-T[k],src[k]); print(k,"positive",h.min()>0,h.max())
    q=np.zeros_like(rt); q[ii]=np.einsum('cpj,cj->cp',I,h.reshape(core,-1)[par[ii]]); full.append((q*W[k]).ravel()+tail[k])
rf,tf=v.nodes(fc,v.cheb(P['n'])); o=app(rf,tf,full); tn=((np.arange(P['nang'])+.5)*PI/P['nang'])[:,None]+PI/2/P['nang']*v.cheb(P['n'])[None]
for k in (0,1): out['core%d'%k]=[float('%.7g'%a) for a in o[k]/.99]; out['gamma%d'%k]=[[float('%.7g'%a) for a in r] for r in gf(k,tn)]
json.dump(out,open(od+'/cert_stability.json','w')); print("fine core cells",len(fc),"done",time.time()-t0)
E
OMP_NUM_THREADS=5 timeout 200 python3 -I out/src/make_cert.py $PWD/out $PWD/out/verify_a.py; ls -la out/*.json; date -u
````

### TOOL RESULT  2026-12-23T08:35:33

````
Wed Dec 23 08:35:19 UTC 2026
tail value 0 0.9710674013180438
tail value 1 0.97776567441667
N 6375 3.3443288803100586
0 positive True 3508.753171375621
1 positive True 1884.5205295370638
fine core cells 378 done 12.15267038345337
-rw-rw-r-- 1 user user 752175 Dec 23 08:35 out/cert_stability.json
Wed Dec 23 08:35:33 UTC 2026
````

## ASSISTANT  2026-12-23T08:35:35

The certificate is built (0.75 MB). Next, the rigorous checks: the majorant of 1/f by interval automatic differentiation, the core inequality, and the scaling tail.

### TOOL CALL Bash  2026-12-23T08:36:01

````
command:
cd /WORK; date -u
cat > out/verify_b.py <<'E'
# ---------- interval arithmetic with first derivatives (outward rounded) ----------
def ro(l,h): return l-np.abs(l)*1e-15-1e-290,h+np.abs(h)*1e-15+1e-290
def imul(a,b):
    q=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]; return ro(np.minimum(np.minimum(q[0],q[1]),np.minimum(q[2],q[3])),np.maximum(np.maximum(q[0],q[1]),np.maximum(q[2],q[3])))
def iadd(a,b): return ro(a[0]+b[0],a[1]+b[1])
class J:                       # interval value v and derivative intervals d = (d/dr, d/dtheta)
    def __init__(s,v,d): s.v=v;s.d=d
    def __add__(s,o):
        if not isinstance(o,J): return J(iadd(s.v,(o,o)),s.d)
        return J(iadd(s.v,o.v),[iadd(x,y) for x,y in zip(s.d,o.d)])
    __radd__=__add__
    def __mul__(s,o):
        if not isinstance(o,J): return J(imul(s.v,(o,o)),[imul(x,(o,o)) for x in s.d])
        return J(imul(s.v,o.v),[iadd(imul(x,o.v),imul(s.v,y)) for x,y in zip(s.d,o.d)])
    __rmul__=__mul__
    def un(s,v,dv): return J(ro(*v),[imul(x,ro(*dv)) for x in s.d])
    def inv(s): assert (s.v[0]>0).all(); l,h=s.v; return s.un((1/h,1/l),(-1/l**2,-1/h**2))
    def sqrt(s): l,h=s.v; l=np.maximum(l,1e-300); return s.un((np.sqrt(l),np.sqrt(h)),(.5/np.sqrt(h),.5/np.sqrt(l)))
def fJ(p,r,t,point):           # f on boxes r=(lo,hi), t=(lo,hi) inside [0,pi]
    o=np.ones_like(r[0]); z=0*o; one=(o,o);zer=(z,z)
    jr=J(r,[one,zer]); c=J(ro(np.cos(t[1]),np.cos(t[0])),[zer,ro(-smax(t),-smin(t))])
    zz=jr*c; r2=J(ro(r[0]**2,r[1]**2),[ro(2*r[0],2*r[1]),zer]); s2=r2+zz*(-2*p.A)+p.A**2
    # s^2 = (r-A)^2 + 2Ar(1-cos t): direct lower bound, avoids cancellation near the tip
    lo=np.where((r[0]<=p.A)&(r[1]>=p.A),0,np.minimum((r[0]-p.A)**2,(r[1]-p.A)**2))+4*p.A*r[0]*np.sin(t[0]/2)**2
    s2.v=(np.maximum(s2.v[0],lo*(1-1e-13)),s2.v[1]); s=s2.sqrt(); T=(s+1).inv()*(-2.)+1.; u=(zz+(-p.A))*s.inv(); u.v=(np.maximum(u.v[0],-1),np.minimum(u.v[1],1))
    Y=None; Tp=T; T2=T*T
    for i,row in enumerate(p.c):
        q=row[-1]
        for cc in row[-2::-1]: q=u*q+cc
        q=q*Tp; Y=q if Y is None else Y+q; Tp=Tp*T2
    # eta(Y)=(1+Y/sqrt(1+Y^2))/2 increasing, eta'=(1+Y^2)^(-3/2)/2
    e=lambda y: .5*np.where(y>0,1+y/np.sqrt(1+y*y),1/(1+y*y+np.abs(y)*np.sqrt(1+y*y)))
    l,h=Y.v; m=np.where((l<0)&(h>0),0,np.minimum(abs(l),abs(h))); M=np.maximum(abs(l),abs(h)); E=Y.un((e(l)*(1-1e-14),e(h)*(1+1e-14)),(.5*(1+M*M)**-1.5*(1-1e-14),.5*(1+m*m)**-1.5*(1+1e-14)))
    return (r2*p.d+p.C).sqrt()*(2*PI**2)*E
def smax(t): return np.where((t[0]<=PI/2)&(t[1]>=PI/2),1.,np.maximum(np.sin(t[0]),np.sin(t[1])))
def smin(t): return np.maximum(0,np.minimum(np.sin(t[0]),np.sin(t[1]))-1e-16)
def polyJ(cf,x,y,hr,ht):       # tensor Chebyshev series on boxes, x,y intervals in [-1,1]
    o=np.ones_like(x[0]);z=0*o; X=J(x,[(o/hr,o/hr),(z,z)]);Yy=J(y,[(z,z),(o/ht,o/ht)]); n=cf.shape[1]
    def T(v):
        L=[J((o,o),[(z,z),(z,z)]),v]
        for i in range(2,n): L.append(v*L[-1]*2.+L[-2]*(-1.))
        return L
    A=T(X);B=T(Yy); S=None
    for i in range(n):
        q=None
        for j in range(n): w=B[j]*cf[:,i,j]; q=w if q is None else q+w
        q=A[i]*q; S=q if S is None else S+q
    return S
def check_majorant(p,cells,V,maxit=9,eta_scale=1.):
    """V: node values of F on each cell. proves F*f>=1 on every cell by the mean value form, adaptive boxes"""
    n=int(round(V.shape[1]**.5)); D=dct(n); cf=np.einsum('ai,cij,bj->cab',D,V.reshape(-1,n,n),D); tip=tipcell(p,cells); ok=True
    y=p.S1; elow=.5/(1+y*y+y*np.sqrt(1+y*y))*(1-1e-12); r0=cells[tip,0]; need=1/(2*PI**2*np.sqrt(p.d*r0**2+p.C)*elow); ok&=bool((V[tip].min(1)>=need*(1+1e-12)).all() and np.ptp(V[tip],axis=1).max()==0)
    ids=np.where(~tip)[0]; k=6; g=np.linspace(-1,1,k+1); I=np.repeat(ids,k*k); x0=np.tile(np.repeat(g[:-1],k),len(ids));x1=np.tile(np.repeat(g[1:],k),len(ids));y0=np.tile(np.tile(g[:-1],k),len(ids));y1=np.tile(np.tile(g[1:],k),len(ids)); tot=0; rm,hr,tm,ht=mids(cells)
    for it in range(maxit):
        bad=[]
        for a in range(0,len(I),40000):
            i=I[a:a+40000]; bx=[q[a:a+40000] for q in (x0,x1,y0,y1)]; tot+=len(i)
            def ev(xl,xh,yl,yh):
                R=ro(rm[i]+hr[i]*xl,rm[i]+hr[i]*xh); Tt=ro(tm[i]+ht[i]*yl,tm[i]+ht[i]*yh); Tt=(np.clip(Tt[0],0,PI),np.clip(Tt[1],0,PI)); R=(np.maximum(R[0],0),R[1])
                return polyJ(cf[i],(xl,xh),(yl,yh),hr[i],ht[i])*fJ(p,R,Tt,False)
            xm=(bx[0]+bx[1])/2;ym=(bx[2]+bx[3])/2; c=ev(xm,xm,ym,ym); w=ev(*bx)
            lo=c.v[0]-np.maximum(abs(w.d[0][0]),abs(w.d[0][1]))*hr[i]*(bx[1]-bx[0])/2*(1+1e-12)-np.maximum(abs(w.d[1][0]),abs(w.d[1][1]))*ht[i]*(bx[3]-bx[2])/2*(1+1e-12)
            f=~(lo*eta_scale>=1); bad.append(np.where(f)[0]+a)
        bad=np.concatenate(bad)
        if not len(bad): return ok,tot
        X0,X1,Y0,Y1=(q[bad] for q in (x0,x1,y0,y1)); XM=(X0+X1)/2;YM=(Y0+Y1)/2; I=np.tile(I[bad],4)
        x0=np.r_[X0,XM,X0,XM];x1=np.r_[XM,X1,XM,X1];y0=np.r_[Y0,Y0,YM,YM];y1=np.r_[YM,YM,Y1,Y1]
        if len(I)>3e6: break
    return False,tot
E
cat out/verify_a.py out/verify_b.py > out/verify.py
cat > out/src/t1.py <<'E'
import importlib.util,numpy as np,time,json,sys
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2]));p=v.Model(P['m'],P['alpha'],P['eta']); c=v.grid_edges(p,P['kappa'],p.A,P['R'],P['Rfar'],P['nang'])
for tol,maj in ((1e-3,3e-3),):
    t0=time.time(); tc,par=v.refine(p,c,5,tol); r,t=v.nodes(tc,v.cheb(5)); V=(1+maj)/p.f(r,t); tip=v.tipcell(p,tc); y=p.S1
    V[tip]=(1.000001/(2*np.pi**2*np.sqrt(p.d*tc[tip,0]**2+p.C)*.5/(1+y*y+y*np.sqrt(1+y*y))))[:,None]; print(len(tc),tip.sum(),"tip cell",tc[tip])
    print(v.check_majorant(p,tc,V),time.time()-t0)
E
python3 -I out/src/t1.py $PWD/out/verify.py out/cert_stability.json; date -u
````

### TOOL RESULT  2026-12-23T08:36:26

````
Wed Dec 23 08:36:01 UTC 2026
1008 2 tip cell [[0.48045623 0.48076923 0.         0.00061359]
 [0.48076923 0.48112277 0.         0.00051133]]
(False, 5387068) 25.71432900428772
Wed Dec 23 08:36:26 UTC 2026
````

## ASSISTANT  2026-12-23T08:36:29

The majorant check stopped at its box limit. I'll find which cells fail, with a small iteration cap so it runs quickly.

### TOOL CALL Bash  2026-12-23T08:36:34

````
command:
cd /WORK
cat > out/src/t2.py <<'E'
import importlib.util,numpy as np,time,json,sys
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2]));p=v.Model(P['m'],P['alpha'],P['eta']); c=v.grid_edges(p,P['kappa'],p.A,P['R'],P['Rfar'],P['nang'])
tc,par=v.refine(p,c,5,1e-3); tip=v.tipcell(p,tc); tc=tc[~tip]; r,t=v.nodes(tc,v.cheb(5)); V=1.003/p.f(r,t)
x=np.linspace(-1,1,21); L=(v.dct(5)[email redacted](5,x)).T; r2,t2=v.nodes(tc,x); q=np.einsum('ai,cij,bj->cab',L,V.reshape(-1,5,5),L)*p.f(r2,t2).reshape(-1,21,21); print("float min F f",q.min(),"max",q.max(), "cells below 1.001:",(q.min((1,2))<1.001).sum())
bad=[];cnt=[]
import io
for i in range(0,len(tc),12):
    ok,tot=v.check_majorant(p,tc[i:i+12],V[i:i+12],maxit=4)
    if not ok: bad.append(i)
print("bad groups",len(bad),"of",len(tc)//12)
bc=[j for i in bad for j in range(i,min(i+12,len(tc))) if not v.check_majorant(p,tc[j:j+1],V[j:j+1],maxit=4)[0]]
print(len(bc)); print(np.c_[tc[bc],q[bc].min((1,2))][:25].round(4))
E
timeout 60 python3 -I out/src/t2.py $PWD/out/verify.py out/cert_stability.json
````

### TOOL RESULT  2026-12-23T08:36:34

````
Exit code 1
float min F f 1.0013237999833076 max 1.0050760388258142 cells below 1.001: 0
Traceback (most recent call last):
  File "/WORK/out/src/t2.py", line 9, in <module>
    ok,tot=v.check_majorant(p,tc[i:i+12],V[i:i+12],maxit=4)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 127, in check_majorant
    y=p.S1; elow=.5/(1+y*y+y*np.sqrt(1+y*y))*(1-1e-12); r0=cells[tip,0]; need=1/(2*PI**2*np.sqrt(p.d*r0**2+p.C)*elow); ok&=bool((V[tip].min(1)>=need*(1+1e-12)).all() and np.ptp(V[tip],axis=1).max()==0)
                                                                                                                                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 43, in _amax
    return umr_maximum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation maximum which has no identity
````

### TOOL CALL Bash  2026-12-23T08:36:38

````
command:
cd /WORK
python3 -I - <<'E'
for f in ('out/verify_b.py',):
    s=open(f).read()
    s=s.replace("ok=True\n    y=p.S1; elow","ok=True\n    if tip.any():\n     y=p.S1; elow",1); open(f,'w').write(s)
E
cat out/verify_a.py out/verify_b.py > out/verify.py; timeout 60 python3 -I out/src/t2.py $PWD/out/verify.py out/cert_stability.json
````

### TOOL RESULT  2026-12-23T08:36:47

````
float min F f 1.0013237999833076 max 1.0050760388258142 cells below 1.001: 0
bad groups 12 of 83
89
[[0.1603 0.3205 0.     0.4488 1.0022]
 [0.1603 0.3205 0.4488 0.8976 1.0028]
 [0.3205 0.4808 0.6283 0.9425 1.0029]
 [0.4808 0.6618 0.5236 0.7854 1.0029]
 [0.6618 0.8644 0.     0.2244 1.0022]
 [0.6618 0.8644 0.2244 0.4488 1.0026]
 [0.6618 0.8644 0.4488 0.6732 1.0029]
 [0.8644 1.0952 0.     0.2094 1.0028]
 [0.8644 1.0952 0.2094 0.4189 1.0029]
 [0.3205 0.4006 0.     0.1571 1.0026]
 [0.3205 0.4006 0.1571 0.3142 1.0029]
 [0.3205 0.4006 0.3142 0.4712 1.003 ]
 [0.4006 0.4808 0.3142 0.4712 1.0029]
 [0.5713 0.6618 0.     0.1309 1.0025]
 [0.5713 0.6618 0.1309 0.2618 1.0028]
 [0.4808 0.5713 0.2618 0.3927 1.0028]
 [0.5713 0.6618 0.2618 0.3927 1.0029]
 [0.4006 0.4407 0.     0.0785 1.0026]
 [0.4006 0.4407 0.0785 0.1571 1.0029]
 [0.4006 0.4407 0.1571 0.2356 1.003 ]
 [0.4407 0.4808 0.1571 0.2356 1.003 ]
 [0.526  0.5713 0.     0.0654 1.0027]
 [0.526  0.5713 0.0654 0.1309 1.0029]
 [0.4808 0.526  0.1309 0.1963 1.0028]
 [0.526  0.5713 0.1309 0.1963 1.003 ]]
````

### TOOL CALL Bash  2026-12-23T08:36:58

````
command:
cd /WORK
cat > out/src/t3.py <<'E'
import importlib.util,numpy as np,time,json,sys
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2]));p=v.Model(P['m'],P['alpha'],P['eta']); c=v.grid_edges(p,P['kappa'],p.A,P['R'],P['Rfar'],P['nang'])
c0,tol,ml=float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
tc,par=v.refine(p,c,5,tol,ml); tip=v.tipcell(p,tc); print(len(tc),np.unique(tc[tip],axis=0)[:1]); tc=tc[~tip]; r,t=v.nodes(tc,v.cheb(5)); rm,hr,tm,ht=v.mids(tc); dist=np.hypot(rm*np.cos(tm)-p.A,rm*np.sin(tm))
V=(1.002+c0*np.minimum(1,.05/dist))[:,None]/p.f(r,t); t0=time.time()
for mi in (3,4,5,6,7,8):
    if time.time()-t0>12: break
    print(mi,v.check_majorant(p,tc,V,maxit=mi),round(time.time()-t0,1),flush=True)
E
for a in ".02 5e-4 8" ".04 5e-4 7" ".03 1e-3 6"; do echo "== $a"; timeout 50 python3 -I out/src/t3.py $PWD/out/verify.py out/cert_stability.json $a & done; wait
````

### TOOL RESULT  2026-12-23T08:37:11

````
== .02 5e-4 8
== .04 5e-4 7
== .03 1e-3 6
981 [[0.47826522 0.48076923 0.         0.00490874]]
3 (False, 135420) 0.8
1011 [[0.47951723 0.48076923 0.         0.00245437]]
3 (False, 145260) 0.8
1023 [[0.48014323 0.48076923 0.         0.00122718]]
3 (False, 172476) 0.9
4 (False, 215756) 1.8
4 (False, 215772) 1.9
4 (False, 319172) 2.5
5 (False, 281336) 3.2
5 (False, 287348) 3.4
6 (False, 317784) 4.8
5 (False, 496760) 5.0
6 (False, 352804) 5.1
7 (True, 323948) 6.4
7 (True, 376172) 7.0
8 (True, 323948) 8.1
6 (False, 744888) 8.9
8 (True, 376172) 8.9
7 (False, 975020) 13.7
[1]   Done                    timeout 50 python3 -I out/src/t3.py $PWD/out/verify.py out/cert_stability.json $a
[2]-  Done                    timeout 50 python3 -I out/src/t3.py $PWD/out/verify.py out/cert_stability.json $a
[3]+  Done                    timeout 50 python3 -I out/src/t3.py $PWD/out/verify.py out/cert_stability.json $a
````

## ASSISTANT  2026-12-23T08:37:36

The majorant check now passes in about 7 seconds with a valid certificate. Next are the core inequality and the scaling-tail check.

### TOOL CALL Bash  2026-12-23T08:38:22

````
command:
cd /WORK; date -u
cat > out/verify_c.py <<'E'
# ---------- the supersolution inequality ----------
def make_majorant(p,cells,nt=5):
    tc,par=refine(p,cells,nt,5e-4,8); tip=tipcell(p,tc); rm,hr,tm,ht=mids(tc); r,t=nodes(tc,cheb(nt)); dist=np.hypot(rm*np.cos(tm)-p.A,rm*np.sin(tm))
    V=(1.002+.03*np.minimum(1,.05/np.maximum(dist,1e-9)))[:,None]/p.f(r,t); y=p.S1
    if tip.any(): V[tip]=(1.000001/(2*PI**2*np.sqrt(p.d*tc[tip,0]**2+p.C)*.5/(1+y*y+y*np.sqrt(1+y*y))))[:,None]
    return tc,par,V
def Ylow(p,r0,ua,ub):          # lower bound of Y for |s'|>=r0 and cos(theta) in [ua,ub]
    s0=r0-p.A; ua=np.maximum(ua-2*p.A/r0,-1);ub=np.minimum(ub+2*p.A/r0,1); um=(ua+ub)/2;h=(ub-ua)/2; J_=len(p.c[0]); co=[sum(r[j] for r in p.c) for j in range(J_)]
    v=sum(co[j]*um**j for j in range(J_))-h*sum(j*abs(co[j]) for j in range(J_)); return v-2/(s0+1)*sum((2*i+1)*sum(map(abs,r)) for i,r in enumerate(p.c))
def etaf(y): return .5*(1+y/np.sqrt(1+y*y))*(1-1e-12)
def quad_err(p,c,nt,sup_g,cg,cF,wfun,wmin,pw=None):
    """per cell: factor e_c with |integral - Gauss sum| <= e_c K(s,centre). sup_g(rlo) or Chebyshev coefficients cg; wfun(k-specific) returns bounds"""
    rm,hr,tm,ht=mids(c); best=[np.full(len(c),np.inf)]*2; sm=smax((c[:,2],c[:,3])); r1=c[:,1]
    for q in RHOS:
        X,Y=(q+1/q)/2,(q-1/q)/2; po=q**np.arange(cF.shape[1] if cF is not None else 1); tl=8*2*q**-(2*nt-1.)/(q-1)*2/1.
        for d in (0,1):
            if d==0:
                M=Mfac('r',hr,rm,wmin,q,extra=rm*ht); rc=rm+hr*X; dz=hr*X; sn=sm; Fb=1. if cF is None else np.abs(cF).sum(2)@po
            else:
                M=Mfac('t',ht,r1,wmin,q,extra=hr); y=ht*Y; dv=ht*X+np.cosh(y)-1+np.sinh(y); rc=r1; dz=r1*dv; sn=sm+dv; Fb=1. if cF is None else np.abs(cF).sum(1)@po
            b=hr*ht*tl*M*sn*Fb*sup_g(d,q,X,rc)*wfun(d,dz,rc,sn)
            best[d]=np.minimum(best[d],np.where(np.isfinite(b),b,np.inf))
    return (best[0]+best[1])*UP
def supersolution(P,G0,nu,mode='full',log=lambda *a:None,cells_subset=None):
    """returns (ok, worst relative margin). Checks T g <= nu g for all |s|>=0 (both sectors)."""
    p=Model(P['m'],P['alpha'],P['eta']); nt=P['nt'];n=P['n'];R=float(P['R']);b=float(P['b']);na=P['nang']
    cells=grid_edges(p,P['kappa'],p.A,R,P['Rfar'],na); nc=int((cells[:,0]<R).sum()); R2=cells[-1,1]
    gs=[G(cells,nc,R,b,na,n,np.array(G0['core%d'%k]),np.array(G0['gamma%d'%k])) for k in (0,1)]
    # positivity of g
    for g in gs:
        for cf in (g.core,g.g[:,None,:]):
            a=np.abs(cf).sum((1,2)); 
            if not (2*cf[:,0,0]-a>0).all(): return False,'g not positive'
    tc,par,V=make_majorant(p,cells,nt); ok,tot=check_majorant(p,tc,V); log('majorant F f >= 1 on %d cells, %d boxes: %s'%(len(tc),tot,ok))
    if not ok: return False,'majorant'
    gx,gw=np.polynomial.legendre.leggauss(nt); r,t=nodes(tc,gx); rm,hr,tm,ht=mids(tc); D=dct(nt); cF=np.einsum('ai,cij,bj->cab',D,V.reshape(-1,nt,nt),D); Tx=Tv(nt,gx)
    F=np.einsum('cab,ai,bj->cij',cF,Tx,Tx).reshape(len(tc),-1); W0=(hr*ht)[:,None]*np.outer(gw,gw).ravel()[None]*r*r*np.sin(t)*F; zt=r*np.cos(t);Rt=r*np.sin(t)
    rn,tn=nodes(tc,cheb(n)); Dn=dct(n); wm=p.w(rm); core=par<nc; vec=[];ec=[];cgs=[]
    gmax=[np.abs(g.g).sum(1).max()*UP for g in gs]
    zdev=np.maximum(np.abs(tc[:,[0]]*np.cos(tc[:,2:])-p.al),np.abs(tc[:,[1]]*np.cos(tc[:,2:])-p.al)).max(1)
    for k in (0,1):
        gv=gs[k].at(par,r,t); vec.append((gv*W0*((zt-p.al)**2 if k==0 else Rt**2)).ravel())
        cg=np.abs(np.einsum('ai,cij,bj->cab',Dn,gs[k].at(par,rn,tn).reshape(-1,n,n),Dn)); cgs.append(cg)
        def sg(d,q,X,rc,k=k,cg=cg):
            po=q**np.arange(n); o=cg.sum(2-d)@po if d==0 else cg.sum(1)@po
            if d==0: lo=rm-hr*X; o=np.where(core,o,np.where(lo>0,gmax[k]*(np.maximum(lo,1e-9)/R)**-b,np.inf))
            return o
        wf=(lambda d,dz,rc,sn:(zdev+dz)**2*rc**2) if k==0 else (lambda d,dz,rc,sn:(rc*sn)**2*rc**2)
        ec.append(quad_err(p,tc,nt,sg,None,cF,wf,wm))
    zc=rm*np.cos(tm);Rc=rm*np.sin(tm)
    S=cells[cells[:,0]<P['Rd']]; 
    Rs_=S[:,1].max(); beta=1-p.a*(Rs_+p.al)/R2; far=[2*fac*2*PI**0/beta**4*gmax[k]/(2*PI**2*np.sqrt(p.d)*etaf(Ylow(p,R2,-1.,1.)))*(R2/R)**-b/b*UP for k,fac in ((0,2*PI*p.lam*(1+p.al/R2)**2),(1,PI*p.lam))]
    idx=np.arange(len(S)) if cells_subset is None else cells_subset(S); S=S[idx]
    rs,ts=nodes(S,cheb(n)); srm,shr,stm,sht=mids(S); er=interp_eps('r',shr,srm,p.w(srm),n); et=interp_eps('t',sht,S[:,1],p.w(S[:,1]),n); L=leb(n); eps=(1+L)*er+L*(1+L)*et
    z=(rs*np.cos(ts)).ravel();Q=(rs*np.sin(ts)).ravel(); H=[np.empty(z.size) for _ in (0,1)];E=[np.empty(z.size) for _ in (0,1)]; zf=zt.ravel()[None];Rf=Rt.ravel()[None]; ch=6
    for i in range(0,z.size,ch):
        K=kern(p,z[i:i+ch,None],Q[i:i+ch,None],zf,Rf); Kc=kern(p,z[i:i+ch,None],Q[i:i+ch,None],zc[None],Rc[None])
        for k in (0,1): H[k][i:i+ch]=K[k]@vec[k]; E[k][i:i+ch]=Kc[k]@ec[k]
    worst=np.inf; allok=True
    for k in (0,1):
        gn=gs[k].at(idx,rs,ts); h=H[k].reshape(gn.shape)*UP; e=E[k].reshape(gn.shape)*UP; d=h-nu*gn*DN; cf=np.einsum('ai,cij,bj->cab',Dn,d.reshape(-1,n,n),Dn)
        Sup=L*L*(h+e).max(1)/(1-eps); q_=[]
        for q in RHOS:
            lo=(srm-shr*(q+1/q)/2)/R; q_.append(np.where(lo>0,2*np.maximum(lo,1e-9)**-b*q**-(n-1.)/(q-1),np.inf))
        eg=np.where(S[:,0]>=R,(1+L)*np.min(q_,0)*gmax[k]*nu,0)
        val=cf[:,0,0]+np.abs(cf).sum((1,2))-np.abs(cf[:,0,0])+L*L*e.max(1)+eps*Sup+far[k]+eg; mar=-val/gn.mean(1)
        log('sector k=%s: node ratio max %.5f, quadrature error %.1e, interpolation error %.1e, far part %.1e, smallest margin %.4f at r=%.2f'%(('0','>=1')[k],(h/gn).max(),(e/gn).max(),(eps*Sup/gn.min(1)).max(),(far[k]/gn.min(1)).max(),mar.min(),srm[mar.argmin()]))
        worst=min(worst,mar.min()); allok&=bool((val<0).all())
    if mode!='full' or not allok: return allok,worst
    a_,w_=scaling_tail(P,p,gs,cgs,cF,tc,par,nc,nu,R,R2,b,na,n,gmax,log); return allok and a_,min(worst,w_)
def scaling_tail(P,p,gs,cgs,cF,tc,par,nc,nu,R,R2,b,na,n,gmax,log,nsub=12,nr=48):
    N=na*nsub; dth=PI/N; Gam=[np.zeros(N),np.zeros(N)]; nt=cF.shape[1]; sq=lambda n:np.arange(n)**2.
    ua=np.cos((np.arange(N)+1)*dth);ub=np.cos(np.arange(N)*dth); thc=(np.arange(N)+.5)*dth
    gsub=[]
    for k in (0,1):            # sup of gamma on the sub-intervals
        x=(2*np.arange(nsub)+1)/nsub-1; v=gs[k].g@Tv(n,x)+(np.abs(gs[k].g)@sq(n))[:,None]/nsub; gsub.append(v.ravel())
    Fr=1/(2*PI**2*np.sqrt(p.d)*etaf(Ylow(p,R2,ua,ub)))
    for k in (0,1):
        w=(np.maximum(abs(ua),abs(ub))+p.al/R2)**2 if k==0 else smax((thc-dth/2,thc+dth/2))**2; Gam[k]=np.maximum(Gam[k],gsub[k]*Fr*w)
    xr=(2*np.arange(nr)+1)/nr-1
    for c in range(len(tc)):
        r0,r1,a0,a1=tc[c]; m=int(np.ceil((a1-a0)/dth*(1-1e-9))); xt=(2*np.arange(m)+1)/m-1; re=np.linspace(r0,r1,nr+1); rl,rh=re[:-1],re[1:]; te=np.linspace(a0,a1,m+1); cl=np.cos(te)
        aF=np.abs(cF[c]); Fv=Tv(nt,xr).T@cF[c]@Tv(nt,xt)+(sq(nt)@aF).sum()/nr+(aF@sq(nt)).sum()/m
        j0=np.floor(te[:-1]/dth+1e-9).astype(int); j1=np.minimum(np.ceil(te[1:]/dth-1e-9).astype(int),N)-1
        for k in (0,1):
            if k==0: rr=np.maximum(rl,1e-9)[:,None]; w=np.max([np.abs(rh[:,None]*cl[None,:-1]-p.al),np.abs(rh[:,None]*cl[None,1:]-p.al),np.abs(rl[:,None]*cl[None,:-1]-p.al),np.abs(rl[:,None]*cl[None,1:]-p.al)],0)**2; w=np.where(rl[:,None]>=R,np.max([np.abs(cl[None,i:i+m]-p.al/q[:,None]) for i in (0,1) for q in (rr[:,0],rh)],0)**2*rh[:,None],w*rh[:,None]**(b-1)*R**-b)
            else: s=smax((te[:-1],te[1:])); w=np.where(rl[:,None]>=R,s[None]**2*rh[:,None],s[None]**2*rh[:,None]**(b+1)*R**-b)
            if par[c]<nc:
                C_=gs[k].at(np.array([par[c]]),*nodes(tc[c:c+1],cheb(n))).reshape(n,n); C_=dct(n)@C_@dct(n).T; aC=np.abs(C_); gv=Tv(n,xr).T@C_@Tv(n,xt)+(sq(n)@aC).sum()/nr+(aC@sq(n)).sum()/m
            else: gv=np.maximum(gsub[k][np.minimum(j0,N-1)],gsub[k][j1])[None]
            v=(gv*Fv*w).max(0)
            for j in range(m):
                q=slice(j0[j],j1[j]+1); Gam[k][q]=np.maximum(Gam[k][q],v[j])
    e=[np.exp(-5.)]; 
    while e[-1]<np.exp(5.): e.append(e[-1]*(1+2*.2*np.sqrt(p.d)))
    e=np.array(e); c=np.array([(x0,x1,j*dth,(j+1)*dth) for x0,x1 in zip(e[:-1],e[1:]) for j in range(N)]); nx=len(e)-1
    gx,gw=np.polynomial.legendre.leggauss(4); r,t=nodes(c,gx); rm,hr,tm,ht=mids(c); W=(hr*ht)[:,None]*np.outer(gw,gw).ravel()*r**(3-b)*np.sin(t); z=(r*np.cos(t)).ravel()[None];Q=(r*np.sin(t)).ravel()[None]
    er=quad_err(p,c,4,lambda d,q,X,rc:1.,None,None,lambda d,dz,rc,sn:rc**(3-b),np.sqrt(p.d)*rm*DN)
    S=np.array([(1.,1.,PI*i/na,PI*(i+1)/na) for i in range(na)]); ts=((S[:,2]+S[:,3])/2)[:,None]+PI/2/na*cheb(n)[None]; H=np.empty((2,na*n));E=np.empty((2,na*n)); g_=[np.tile(Gam[k],nx) for k in (0,1)]
    for i in range(na*n):
        a=ts.ravel()[i]; K=kern(p,np.cos(a),np.sin(a),z,Q,0.); Kc=kern(p,np.cos(a),np.sin(a),rm*np.cos(tm),rm*np.sin(tm),0.)
        for k in (0,1): H[k,i]=(K[k].reshape(len(c),-1)*W).sum(1)@g_[k]; E[k,i]=(Kc[k]*er)@g_[k]
    ok=True;worst=np.inf; L=leb(n); et=interp_eps('t',PI/2/na,1.,np.sqrt(p.d)*DN,n); eps=(1+L)*et
    for k in (0,1):
        G1=(Gam[k]*smax((thc-dth/2,thc+dth/2))).sum()*dth; fac=(2*PI*p.lam,PI*p.lam)[k]; ends=fac*G1*(e[0]**(4-b)/(4-b)/(1-p.a*e[0])**4+e[-1]**-b/b/(1-p.a/e[-1])**4)
        D=1. if k else 1/(1-p.lam*p.al*1.2072/((1-p.a)*P['Rd'])); h=H[k].reshape(na,n)*UP*D; e_=(E[k].reshape(na,n)+ends)*UP*D; gn=gs[k].g@Tv(n,cheb(n)); cf=(h-nu*gn*DN)@dct(n).T
        val=cf[:,0]+np.abs(cf[:,1:]).sum(1)+L*e_.max(1)+eps*L*(h+e_).max(1)/(1-eps); mar=-val/gn.mean(1); log('sector k=%s, |s|>=%g: node ratio max %.5f, error %.1e, smallest margin %.4f'%(('0','>=1')[k],P['Rd'],(h/gn).max(),(e_/gn).max(),mar.min())); ok&=bool((val<0).all());worst=min(worst,mar.min())
    return ok,worst
E
cat out/verify_a.py out/verify_b.py out/verify_c.py > out/verify.py
cat > out/src/t4.py <<'E'
import importlib.util,numpy as np,time,json,sys
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2])); t0=time.time(); st=int(sys.argv[3])
print(v.supersolution(P,P,.998,'full' if len(sys.argv)<5 else 'x',lambda *a:print(round(time.time()-t0,1),*a,flush=True),None if st==1 else (lambda S:np.arange(0,len(S),st))),time.time()-t0)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I out/src/t4.py $PWD/out/verify.py out/cert_stability.json 15; date -u
````

### TOOL RESULT  2026-12-23T08:38:27

````
Wed Dec 23 08:38:22 UTC 2026
3.7 majorant F f >= 1 on 1023 cells, 733360 boxes: True
4.9 sector k=0: node ratio max 0.99620, quadrature error 3.2e-01, interpolation error 4.2e-03, far part 3.9e-03, smallest margin -2.0467 at r=0.08
4.9 sector k=>=1: node ratio max 0.99435, quadrature error 1.8e-01, interpolation error 3.8e-03, far part 2.0e-03, smallest margin -1.1805 at r=0.08
(False, np.float64(-2.0467090183124865)) 4.947393417358398
Wed Dec 23 08:38:27 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:38:44

````
command:
cd /WORK
python3 -I - <<'E'
s=open('out/verify_c.py').read()
s=s.replace("tl=8*2*q**-(2*nt-1.)/(q-1)*2/1.","tl=16*q**-(2*nt-1.)/(q-1)")
s=s.replace("p=Model(P['m'],P['alpha'],P['eta']); nt=P['nt'];n=P['n']","p=Model(P['m'],P['alpha'],P['eta']); nt=P['nt'];ng=P['ng'];n=P['n']")
s=s.replace("gx,gw=np.polynomial.legendre.leggauss(nt); r,t=nodes(tc,gx)","gx,gw=np.polynomial.legendre.leggauss(ng); r,t=nodes(tc,gx)")
s=s.replace("quad_err(p,tc,nt,sg","quad_err(p,tc,ng,sg")
s=s.replace("Sup=L*L*(h+e).max(1)/(1-eps); q_=[]","hf=np.abs(np.einsum('ai,cij,bj->cab',Dn,h.reshape(-1,n,n),Dn)).sum((1,2)); Sup=(hf+L*L*e.max(1))/(1-eps); q_=[]")
s=s.replace("(1.002+.03*np.minimum(1,.05/np.maximum(dist,1e-9)))","(1+P_MAJ[0]+P_MAJ[1]*np.minimum(1,.05/np.maximum(dist,1e-9)))").replace("tc,par=refine(p,cells,nt,5e-4,8)","tc,par=refine(p,cells,nt,P_MAJ[2],8)")
s="P_MAJ=(.001,.02,3e-4)\n"+s
open('out/verify_c.py','w').write(s)
s=open('out/src/make_cert.py').read(); s=s.replace("n=10,nt=5)","n=10,nt=6,ng=7)").replace(".99*np.eye",".988*np.eye").replace("o[k]/.99]","o[k]/.988]"); open('out/src/make_cert.py','w').write(s)
s=open('out/src/t4.py').read(); s=s.replace("t0=time.time()","P.update(json.loads(sys.argv[5])) if len(sys.argv)>5 else 0; t0=time.time()",1).replace("len(sys.argv)<5","sys.argv[4]=='full'"); open('out/src/t4.py','w').write(s)
E
cat out/verify_a.py out/verify_b.py out/verify_c.py > out/verify.py
OMP_NUM_THREADS=5 timeout 100 python3 -I out/src/make_cert.py $PWD/out $PWD/out/verify.py | tail -3
export OMP_NUM_THREADS=1
for q in '{"nt":5,"ng":6}' '{"nt":6,"ng":7}' '{"nt":5,"ng":8}' '{"nt":6,"ng":8}'; do (timeout 100 python3 -I out/src/t4.py $PWD/out/verify.py out/cert_stability.json 15 x "$q" > "out/runs/t4_$q.log" 2>&1 &) ; done; sleep 28; tail -n 5 out/runs/t4_*.log; date -u
````

### TOOL RESULT  2026-12-23T08:39:26

````
0 positive True 4008.9688680216127
1 positive True 2056.0900446359146
fine core cells 378 done 12.232173919677734
==> out/runs/t4_{"nt":5,"ng":6}.log <==
6.5 majorant F f >= 1 on 1050 cells, 1237044 boxes: True
8.2 sector k=0: node ratio max 1.03813, quadrature error 1.2e-02, interpolation error 5.8e-04, far part 3.9e-03, smallest margin -0.0763 at r=27.47
8.2 sector k=>=1: node ratio max 1.00190, quadrature error 7.0e-03, interpolation error 5.5e-04, far part 2.0e-03, smallest margin -0.0383 at r=0.08
(False, np.float64(-0.0763449215005152)) 8.162119388580322

==> out/runs/t4_{"nt":5,"ng":8}.log <==
6.3 majorant F f >= 1 on 1050 cells, 1237044 boxes: True
10.1 sector k=0: node ratio max 1.03813, quadrature error 6.7e-05, interpolation error 5.4e-04, far part 3.9e-03, smallest margin -0.0494 at r=27.47
10.1 sector k=>=1: node ratio max 1.00190, quadrature error 4.0e-05, interpolation error 5.3e-04, far part 2.0e-03, smallest margin -0.0052 at r=27.47
(False, np.float64(-0.04938700970131571)) 10.120490312576294

==> out/runs/t4_{"nt":6,"ng":7}.log <==
7.9 majorant F f >= 1 on 990 cells, 1243916 boxes: True
10.0 sector k=0: node ratio max 1.03813, quadrature error 1.3e-03, interpolation error 5.4e-04, far part 3.9e-03, smallest margin -0.0513 at r=27.47
10.0 sector k=>=1: node ratio max 1.00190, quadrature error 6.5e-04, interpolation error 5.3e-04, far part 2.0e-03, smallest margin -0.0064 at r=27.47
(False, np.float64(-0.05127739439412674)) 10.003596305847168

==> out/runs/t4_{"nt":6,"ng":8}.log <==
7.8 majorant F f >= 1 on 990 cells, 1243916 boxes: True
10.4 sector k=0: node ratio max 1.03813, quadrature error 9.6e-05, interpolation error 5.4e-04, far part 3.9e-03, smallest margin -0.0494 at r=27.47
10.4 sector k=>=1: node ratio max 1.00190, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 2.0e-03, smallest margin -0.0052 at r=27.47
(False, np.float64(-0.04938722312131727)) 10.362035751342773
Wed Dec 23 08:39:26 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:39:36

````
command:
cd /WORK
sed -i 's/Rfar=5400/Rfar=14000/; s/ng=7)/ng=8)/; s/\.988\*np\.eye/TG*np.eye/; s#o\[k\]/\.988\]#o[k]/TG]#; s/^od=sys.argv\[1\]; vf=sys.argv\[2\]/od=sys.argv[1]; vf=sys.argv[2]; TG=float(sys.argv[3])/' out/src/make_cert.py
sed -i "s/nt=5)/nt=5)/; s/log('sector k=%s: node ratio max %.5f,/log('ratio core %.5f tail %.5f'%((h\/gn)[S[:,1]<=R].max(),(h\/gn)[S[:,0]>=R].max())); log('sector k=%s: node ratio max %.5f,/" out/verify_c.py
cat out/verify_a.py out/verify_b.py out/verify_c.py > out/verify.py
for T in .989 .990 .991 .992; do mkdir -p out/runs/c$T; (OMP_NUM_THREADS=1 timeout 110 sh -c "python3 -I out/src/make_cert.py $PWD/out/runs/c$T $PWD/out/verify.py $T && python3 -I out/src/t4.py $PWD/out/verify.py out/runs/c$T/cert_stability.json 13 x" > out/runs/c$T.log 2>&1 &); done; sleep 50; tail -n 6 out/runs/c.9*.log; date -u
````

### TOOL RESULT  2026-12-23T08:40:26

````
==> out/runs/c.989.log <==
8.2 majorant F f >= 1 on 1098 cells, 1263356 boxes: True
11.3 ratio core 0.99227 tail 1.01520
11.3 sector k=0: node ratio max 1.01520, quadrature error 9.6e-05, interpolation error 5.4e-04, far part 3.4e-04, smallest margin -0.0214 at r=27.47
11.3 ratio core 0.99146 tail 0.98866
11.3 sector k=>=1: node ratio max 0.99146, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0054 at r=0.08
(False, np.float64(-0.021419505098948587)) 11.349506139755249

==> out/runs/c.990.log <==
8.1 majorant F f >= 1 on 1098 cells, 1263356 boxes: True
11.3 ratio core 0.99327 tail 0.99478
11.3 sector k=0: node ratio max 0.99478, quadrature error 9.6e-05, interpolation error 5.4e-04, far part 3.4e-04, smallest margin 0.0034 at r=27.47
11.3 ratio core 0.99247 tail 0.98102
11.3 sector k=>=1: node ratio max 0.99247, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0045 at r=0.08
(True, np.float64(0.0034092410763456194)) 11.277055978775024

==> out/runs/c.991.log <==
8.0 majorant F f >= 1 on 1098 cells, 1263356 boxes: True
11.2 ratio core 0.99427 tail 0.97824
11.2 sector k=0: node ratio max 0.99427, quadrature error 9.6e-05, interpolation error 5.4e-04, far part 3.4e-04, smallest margin 0.0027 at r=0.08
11.2 ratio core 0.99347 tail 0.97992
11.2 sector k=>=1: node ratio max 0.99347, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0036 at r=0.08
(True, np.float64(0.0026765346881130847)) 11.170424461364746

==> out/runs/c.992.log <==
8.1 majorant F f >= 1 on 1098 cells, 1263356 boxes: True
11.1 ratio core 0.99528 tail 0.97301
11.1 sector k=0: node ratio max 0.99528, quadrature error 9.6e-05, interpolation error 5.4e-04, far part 3.4e-04, smallest margin 0.0017 at r=0.08
11.1 ratio core 0.99447 tail 0.97930
11.1 sector k=>=1: node ratio max 0.99447, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0026 at r=0.08
(True, np.float64(0.0017250240307740276)) 11.07420539855957
Wed Dec 23 08:40:26 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:40:36

````
command:
cd /WORK
echo "- $(date -u '+%F %H:%M') UTC: certified checker passes on a 1/13 sample of the core cells at m = 0.08, nu = 0.998. Full run started. Next: instability above the 2+1 threshold by a trial charge in sector 1+." >> out/log.md
(OMP_NUM_THREADS=1 sh -c "python3 -I out/src/make_cert.py $PWD/out $PWD/out/verify.py .9905 && python3 -I out/src/t4.py $PWD/out/verify.py out/cert_stability.json 1 full" > out/runs/full1.log 2>&1 &)
cat > out/src/inst.py <<'E'
# sector 1+ trial: xi=(sxq)_z phi, phi=(|s||q|)^(-11/4) h(x,u), x=ln(s/q); value nu = 2<chi,K1 chi>/<chi,L chi>
import sys; sys.path.insert(0,sys.argv[1])
from explore import *
from scipy.optimize import minimize
from scipy.linalg import eigh
def setup(m,W,h,nu):
    x,u,X,U,Wt,nx,n=grid(W,h,nu); K=kern(m,1,X[:,None],U[:,None],X[None],U[None])*np.exp(1.25*(X[:,None]+X[None]))
    sn=np.sqrt(1-U*U); w=Wt*sn; return X,U,Wt,sn,K*(w[:,None]*w[None]),ell(m,X,U)*sn*sn*Wt
for m in (.074,.0744,.0745,.0746):
    r=oneplus(m,30,.2,12,500)[0]; o=[]
    for W in (4,6,8):
        X,U,Wt,sn,A,B=setup(m,W,.2,12)
        # Ritz basis: products (cosh x + g)^(-p/2)-like, times u^j, cut at |x|<=W
        bas=[]
        for e in (0,1,2,3):
            for j in range(3): bas.append(np.cosh(X/2)**(-.5*e-.25)*U**j)
        bas=np.array(bas); a=2*bas@A@bas.T; b=[email redacted](B)@bas.T; w=eigh(a,b,eigvals_only=True); o.append(round(w[-1],5))
    print(m,"grid value",round(r,5),"ritz W=4,6,8",o,flush=True)
E
OMP_NUM_THREADS=3 timeout 60 python3 -I out/src/inst.py $PWD/out/src; sleep 5; cat out/runs/full1.log
````

### TOOL RESULT  2026-12-23T08:40:45

````
0.074 grid value 1.00727 ritz W=4,6,8 [np.float64(0.99077), np.float64(0.99633), np.float64(0.99739)]
0.0744 grid value 1.0032 ritz W=4,6,8 [np.float64(0.98668), np.float64(0.99229), np.float64(0.9934)]
0.0745 grid value 1.00219 ritz W=4,6,8 [np.float64(0.98567), np.float64(0.99129), np.float64(0.99241)]
0.0746 grid value 1.00118 ritz W=4,6,8 [np.float64(0.98466), np.float64(0.99029), np.float64(0.99142)]
tail value 0 0.9710674013180438
tail value 1 0.97776567441667
N 6375 3.3556039333343506
````

## ASSISTANT  2026-12-23T08:40:51

The small Ritz basis isn't good enough. I'll measure how much of the loss comes from the window size and how much from the basis, by using the full grid eigenvector on finite windows.

### TOOL CALL Bash  2026-12-23T08:40:54

````
command:
cd /WORK
cat > out/src/inst2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from explore import *
for m in (.0737,.074):
    print(m,"2+1",round(nu21(m),5),[(W,round(oneplus(m,W,.2,12,700)[0],5)) for W in (4,6,8,10,14)],flush=True)
v,x,u,H,_=oneplus(.074,14,.2,12,900)
H=H/H.max()/np.sqrt(1-u*u)
i0=len(x)//2
for i in range(i0,len(x),5): print(round(x[i],2),np.round(H[i],4).tolist())
E
OMP_NUM_THREADS=3 timeout 50 python3 -I out/src/inst2.py $PWD/out/src; tail -n 9 out/runs/full1.log; date -u
````

### TOOL RESULT  2026-12-23T08:40:56

````
0.0737 2+1 0.998 [(4, np.float64(0.99909)), (6, np.float64(1.00672)), (8, np.float64(1.009)), (10, np.float64(1.00981)), (14, np.float64(1.01026))]
0.074 2+1 0.99514 [(4, np.float64(0.99596)), (6, np.float64(1.00361)), (8, np.float64(1.00591)), (10, np.float64(1.00673)), (14, np.float64(1.00718))]
0.0 [2.864, 2.1715, 1.567, 1.142, 0.855, 0.6617, 0.5305, 0.441, 0.38, 0.3393, 0.3138, 0.3008]
1.0 [0.9209, 0.8582, 0.767, 0.6688, 0.5776, 0.4996, 0.4366, 0.3875, 0.3506, 0.3242, 0.3069, 0.2976]
2.0 [0.3773, 0.3703, 0.3587, 0.3439, 0.3274, 0.3106, 0.2948, 0.2807, 0.2688, 0.2596, 0.2532, 0.2496]
3.0 [0.2067, 0.2054, 0.2032, 0.2003, 0.1969, 0.1932, 0.1895, 0.186, 0.183, 0.1805, 0.1787, 0.1777]
4.0 [0.1238, 0.1236, 0.1231, 0.1224, 0.1217, 0.1208, 0.12, 0.1192, 0.1184, 0.1178, 0.1174, 0.1171]
5.0 [0.0764, 0.0763, 0.0762, 0.076, 0.0759, 0.0757, 0.0755, 0.0753, 0.0751, 0.075, 0.0749, 0.0748]
6.0 [0.0475, 0.0475, 0.0474, 0.0474, 0.0474, 0.0473, 0.0473, 0.0472, 0.0472, 0.0471, 0.0471, 0.0471]
7.0 [0.0295, 0.0295, 0.0295, 0.0295, 0.0294, 0.0294, 0.0294, 0.0294, 0.0294, 0.0294, 0.0294, 0.0294]
8.0 [0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182, 0.0182]
9.0 [0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111, 0.0111]
10.0 [0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066, 0.0066]
11.0 [0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038, 0.0038]
12.0 [0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021, 0.0021]
13.0 [0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001]
14.0 [0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003, 0.0003]
tail value 0 0.9710674013180438
tail value 1 0.97776567441667
N 6375 3.3556039333343506
Wed Dec 23 08:40:56 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:41:50

````
command:
cd /WORK; tail -n 9 out/runs/full1.log; date -u
cat > out/verify_d.py <<'E'
# ---------- instability: trial charge in the sector L=1, even parity ----------
def Mfac_x(h,s,w,rho,extra=0.,NF=24):
    X,Y=(rho+1/rho)/2,(rho-1/rho)/2; fs=np.linspace(0,PI/2,NF+1); M=0.
    for f0,f1 in zip(fs[:-1],fs[1:]):
        x=h*X*np.cos(f0); y=h*Y*np.sin(f1); g=y<1.5; y=np.minimum(y,1.5); ex=(s*(np.exp(x)-1+1-np.cos(y))+extra)/w*UP; ey=s*np.exp(x)*np.sin(y)/w*UP
        v=np.where(ex<1,(1-ex)**2,0)-ey*ey; M=np.maximum(M,np.where((v>1e-3)&g,np.maximum(v,1e-3)**-2.,np.inf))
    return M*UP
def trial_value(P,mass=None,log=lambda *a:None):
    """rigorous lower bound of N=2<chi,K chi> and upper bound of D=<chi,L chi> per unit of log scale"""
    p=Model(mass or P['m'],'1/1000',[['0'],['1']]); a,A,d=p.a,p.A,p.d; W=P['W'];nh=P['nh']; cf=np.array(P['h']); na_,nb=cf.shape[1:]; ng=P['ng']; kap=P['kappa']
    cells=[]
    for i in range(-nh,nh):
        x0,x1=i*W/nh,(i+1)*W/nh; s1=np.exp(x1); wmin=p.w(max(0,np.exp(x0)-A),p.C); m=int(np.ceil(s1*(x1-x0)/(2*kap*wmin))); m=max(m,1); mt=max(3,int(np.ceil(PI*s1/(2*kap*wmin))))
        for j in range(m):
            for k in range(mt): cells.append((x0+(x1-x0)*j/m,x0+(x1-x0)*(j+1)/m,PI*k/mt,PI*(k+1)/mt,i))
    c=np.array(cells); hi=c[:,4].astype(int); c=c[:,:4]; xm,hx,tm,ht=mids(c); C_=cf[np.where(hi>=0,hi,-hi-1)]; sg=np.where(hi>=0,1.,-1.); x0=np.where(hi>=0,hi,-hi-1)*W/nh+W/nh/2; hw=W/nh/2
    gx,gw=np.polynomial.legendre.leggauss(ng); x,t=nodes(c,gx); xi=np.clip((sg[:,None]*x-x0[:,None])/hw,-1,1); w=(hx*ht)[:,None]*np.outer(gw,gw).ravel()
    TA=np.cos(np.arange(na_)[:,None,None]*np.arccos(xi)); TB=np.cos(np.arange(nb)[:,None,None]*t); h=np.einsum('cab,acp,bcp->cp',C_,TA,TB,optimize=True)
    den=lambda x,t:2*PI**2*np.sqrt(2*d*np.cosh(x)+2*a*(1-a)*np.cos(t)); D=(w*den(x,t)*np.sin(t)**3*h*h).sum()
    PP=np.exp(2.25*x)*np.sin(t)**3*h; q=(w*PP).ravel(); s=np.exp(x); z=(s*np.cos(t)+A).ravel();R=(s*np.sin(t)).ravel(); sm=np.exp(xm); zc=sm*np.cos(tm)+A;Rc=sm*np.sin(tm); wc=p.w(np.hypot(zc,Rc),p.C)
    # coefficients of h on each cell, in x (Chebyshev, cell coordinates) for every b
    nx=cheb(na_); xx=xm[:,None]+hx[:,None]*nx; X2=np.clip((sg[:,None]*xx-x0[:,None])/hw,-1,1); T2=np.cos(np.arange(na_)[:,None,None]*np.arccos(X2)); cc=np.einsum('ka,acp,cab->ckb',np.linalg.inv(Tv(na_,nx).T),np.einsum('acp->acp',T2)*0+0 if False else np.zeros((na_,len(c),na_)),C_) if False else np.einsum('kp,acp,cab->ckb',dct(na_),T2,C_,optimize=True); ac=np.abs(cc)
    sinm=smax((c[:,2],c[:,3])); b_=[np.full(len(c),np.inf)]*4
    for r in RHOS:
        X,Y=(r+1/r)/2,(r-1/r)/2; tl=16*r**-(2*ng-1.)/(r-1)
        hs=(ac.sum(2)@(r**np.arange(na_))); xr=np.abs(xm)+hx*X; yx=hx*Y
        M=Mfac_x(hx,sm,wc,r,extra=sm*ht); v=hx*ht*tl*M*np.exp(2.25*(xm+hx*X))*sinm**3*hs; b_[0]=np.minimum(b_[0],v)
        lo=2*d*np.cos(np.minimum(yx,1.5))-2*a*(1-a); v=np.where((yx<1.5)&(lo>0),hx*ht*tl*2*PI**2*np.sqrt(2*d*np.cosh(xr)+2*a*(1-a))*sinm**3*hs**2,np.inf); b_[2]=np.minimum(b_[2],v)
        yt=ht*Y; ch=np.cosh(np.arange(nb)[None]*yt[:,None]); ht_=(ac.sum(1)*ch).sum(1); sn=sinm+ht*X+np.cosh(yt)-1+np.sinh(yt); smx=np.exp(c[:,1])
        M=Mfac('t',ht,smx,wc,r,extra=smx-sm); v=hx*ht*tl*M*np.exp(2.25*c[:,1])*sn**3*ht_; b_[1]=np.minimum(b_[1],v)
        lo=2*d-2*a*(1-a)*np.cosh(yt); v=np.where(lo>0,hx*ht*tl*2*PI**2*np.sqrt(2*d*np.cosh(np.abs(xm)+hx)+2*a*(1-a)*np.cosh(yt))*sn**3*ht_**2,np.inf); b_[3]=np.minimum(b_[3],v)
    e=(b_[0]+b_[1])*UP; eD=(b_[2]+b_[3]).sum()*UP; N=0.;Q=np.empty(len(c)); aq=np.abs(q); ch_=8
    for i in range(0,len(q),ch_): N+=q[i:i+ch_]@(kern(p,z[i:i+ch_,None],R[i:i+ch_,None],z[None],R[None])[1]@q)
    see=0.
    for i in range(0,len(c),16):
        Q[i:i+16]=kern(p,zc[i:i+16,None],Rc[i:i+16,None],z[None],R[None])[1]@aq; see+=(e[i:i+16]@(kern(p,zc[i:i+16,None],Rc[i:i+16,None],zc[None],Rc[None])[1]@e))
    N*=2; eN=2*(2*(e@Q)+see)*UP; log('trial: %d cells, %d nodes, N=%.6f +- %.1e, D=%.6f +- %.1e, ratio >= %.5f'%(len(c),len(q),N,eN,D,eD,(N*DN-eN)/(D*UP+eD))); return (N*DN-eN)/(D*UP+eD)
E
cat > out/src/make_trial.py <<'E'
import sys,json,numpy as np; sys.path.insert(0,sys.argv[1]); from explore import *
m,ms,W,nh=.0744,'93/1250',12,24; v,x,u,H,_=oneplus(m,W,.125,20,1500); print("grid ratio",v)
H=H/H.max()/np.sqrt(1-u*u); th=np.arccos(u); na,nb=6,9; out=[]
B=np.cos(np.arange(nb)[:,None]*th[None])
for i in range(nh):
    a,b=i*W/nh,(i+1)*W/nh; j=(x>=a-.13)&(x<=b+.13); X=np.polynomial.chebyshev.chebvander((x[j]-(a+b)/2)/((b-a)/2),na-1); M=np.einsum('pa,bq->pqab',X,B).reshape(-1,na*nb); w=np.sqrt(np.repeat(1.,j.sum()*20))
    c=np.linalg.lstsq(M,H[j].ravel(),rcond=1e-9)[0]; out.append([[float('%.6g'%y) for y in r] for r in c.reshape(na,nb)])
json.dump(dict(m=ms,W=W,nh=nh,ng=6,kappa=.3,h=out),open(sys.argv[2],'w'))
E
cat out/verify_a.py out/verify_b.py out/verify_c.py out/verify_d.py > out/verify.py
cat > out/src/t5.py <<'E'
import importlib.util,json,sys,time
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2])); P.update(json.loads(sys.argv[3])); t=time.time(); v.trial_value(P,None,print); print(time.time()-t)
E
OMP_NUM_THREADS=3 timeout 50 python3 -I out/src/make_trial.py $PWD/out/src out/cert_instability.json && OMP_NUM_THREADS=1 timeout 60 python3 -I out/src/t5.py $PWD/out/verify.py out/cert_instability.json '{"kappa":0.45}'; tail -n 4 out/runs/full1.log; date -u
````

### TOOL RESULT  2026-12-23T08:42:53

````
fine core cells 378 done 21.52728271484375
7.9 majorant F f >= 1 on 1098 cells, 1263356 boxes: True
45.5 ratio core 0.99464 tail 0.98830
45.5 sector k=0: node ratio max 0.99464, quadrature error 1.0e-04, interpolation error 5.4e-04, far part 3.4e-04, smallest margin 0.0022 at r=0.24
45.5 ratio core 0.99323 tail 0.98033
45.5 sector k=>=1: node ratio max 0.99323, quadrature error 5.5e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0038 at r=0.57
46.8 sector k=0, |s|>=150: node ratio max 1.70548, error 4.0e-04, smallest margin -0.7167
46.8 sector k=>=1, |s|>=150: node ratio max 1.06575, error 2.6e-04, smallest margin -0.0698
(False, np.float64(-0.7166577409063147)) 46.77738380432129
Wed Dec 23 08:41:50 UTC 2026
grid ratio 1.0029592162293104
45.5 sector k=>=1: node ratio max 0.99323, quadrature error 5.5e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0038 at r=0.57
46.8 sector k=0, |s|>=150: node ratio max 1.70548, error 4.0e-04, smallest margin -0.7167
46.8 sector k=>=1, |s|>=150: node ratio max 1.06575, error 2.6e-04, smallest margin -0.0698
(False, np.float64(-0.7166577409063147)) 46.77738380432129
Wed Dec 23 08:42:53 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:43:10

````
command:
cd /WORK
cat > out/src/t6.py <<'E'
import importlib.util,numpy as np,json,sys
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2]));p=v.Model(P['m'],P['alpha'],P['eta']); R=25.;b=2.2;na=18
c=v.grid_edges(p,P['kappa'],p.A,R,P['Rfar'],na); nc=int((c[:,0]<R).sum()); idx=np.arange(len(c)); x=np.linspace(-.99,.99,5); r,t=v.nodes(c,x)
for k in (0,1):
    g=v.G(c,nc,R,b,na,P['n'],np.array(P['core%d'%k]),np.array(P['gamma%d'%k])); w=(r*np.cos(t)-p.al)**2 if k==0 else (r*np.sin(t))**2
    D=g.at(idx,r,t)/p.f(r,t)*w*r**(b-1)*R**-b; j=np.minimum((t/np.pi*36).astype(int),35); ref=np.array([D[-na*2:][j[-na*2:]==q].max() for q in range(36)])
    for a0,a1 in ((0,1),(1,3),(3,8),(8,15),(15,25),(25,40),(40,70),(70,150),(150,1000)):
        i=(r>a0)&(r<=a1); print(k,(a0,a1),"max excess/ max ref %.4f"%((D[i]-ref[j[i]]).max()/ref.max()),end='; ')
    print()
E
python3 -I out/src/t6.py $PWD/out/verify.py out/cert_stability.json
python3 -I - <<'E'
import numpy as np
W=12;nh=24
for kap in (.3,.45,.6):
    d=1-(1/1.0744)**2;A=1/2.0744;C=(1-1/1.0744)*(1+A);n=0
    for i in range(-nh,nh):
        x0,x1=i*W/nh,(i+1)*W/nh;s1=np.exp(x1);w=np.sqrt(d*max(0,np.exp(x0)-A)**2+C);n+=max(1,int(np.ceil(s1*(x1-x0)/(2*kap*w))))*max(3,int(np.ceil(np.pi*s1/(2*kap*w))))
    print(kap,"cells",n)
E
````

### TOOL RESULT  2026-12-23T08:43:10

````
0 (0, 1) max excess/ max ref 6.7996; 0 (1, 3) max excess/ max ref 0.6340; 0 (3, 8) max excess/ max ref 0.1079; 0 (8, 15) max excess/ max ref 0.0521; 0 (15, 25) max excess/ max ref 0.0268; 0 (25, 40) max excess/ max ref 0.0063; 0 (40, 70) max excess/ max ref 0.0039; 0 (70, 150) max excess/ max ref 0.0023; 0 (150, 1000) max excess/ max ref 0.0011; 
1 (0, 1) max excess/ max ref 0.0517; 1 (1, 3) max excess/ max ref 0.0561; 1 (3, 8) max excess/ max ref 0.0444; 1 (8, 15) max excess/ max ref 0.0310; 1 (15, 25) max excess/ max ref 0.0344; 1 (25, 40) max excess/ max ref 0.0117; 1 (40, 70) max excess/ max ref 0.0068; 1 (70, 150) max excess/ max ref 0.0038; 1 (150, 1000) max excess/ max ref 0.0018; 
0.3 cells 2574
0.45 cells 1283
0.6 cells 723
````

### TOOL CALL Bash  2026-12-23T08:43:35

````
command:
cd /WORK
python3 -I - <<'E'
s=open('out/verify_c.py').read()
s=s.replace("    xr=(2*np.arange(nr)+1)/nr-1\n    for c in range(len(tc)):","    xr=(2*np.arange(nr)+1)/nr-1; RE=40.; inner=[]\n    for c in np.argsort(-tc[:,0],kind='stable'):          # outer cells first, so Gam is final when r<RE starts")
s=s.replace("""            v=(gv*Fv*w).max(0)
            for j in range(m):""","""            vv=gv*Fv*w; v=vv.max(0)
            if r0<RE:                # excess over the outer profile, weighted with r^(3-b) sin(theta) dr dtheta
                exc=np.maximum(vv-np.array([Gam[k][j0[j]:j1[j]+1].min() for j in range(m)])[None],0); inner[k]+=(exc*rh[:,None]**(3-b)*smax((te[:-1],te[1:]))[None]).sum()*(rh[0]-rl[0])*(te[1]-te[0]); continue
            for j in range(m):""").replace("RE=40.; inner=[]","RE=40.; inner=[0.,0.]")
s=s.replace("ends=fac*G1*(","Rd=P['Rd']; ends=fac*inner[k]*Rd**(b-4)/(1-p.a*RE_/Rd)**4+fac*G1*(").replace("    e=[np.exp(-5.)]; \n","    RE_=tc[tc[:,0]<RE,1].max(); e=[np.exp(-5.)]; \n")
s=s.replace("log('sector k=%s, |s|>=%g:","log('inner excess term %.2e'%(fac*inner[k]*Rd**(b-4)/(1-p.a*RE_/Rd)**4/gn.min())); log('sector k=%s, |s|>=%g:")
open('out/verify_c.py','w').write(s)
s=open('out/verify_d.py').read()
s=s.replace("def trial_value(","def kern1(p,zs,Rs,zt,Rt,tt):\n    X=(zs*zs+Rs*Rs+p.C)+tt+(p.lam*zs)*zt; B=(p.lam*Rs)*Rt; r=np.sqrt((X-B)*(X+B)); return 2*PI*p.lam/(r*(X+r))\ndef trial_value(")
s=s.replace("""    for i in range(0,len(q),ch_): N+=q[i:i+ch_]@(kern(p,z[i:i+ch_,None],R[i:i+ch_,None],z[None],R[None])[1]@q)""","""    tt=z*z+R*R
    for i in range(0,len(q),ch_):       # symmetric kernel: block (i, j>=i) twice, minus the diagonal block
        K=kern1(p,z[i:i+ch_,None],R[i:i+ch_,None],z[None,i:],R[None,i:],tt[None,i:]); N+=2*(q[i:i+ch_]@(K@q[i:]))-q[i:i+ch_]@(K[:,:ch_]@q[i:i+ch_])""")
s=s.replace("kern(p,zc[i:i+16,None],Rc[i:i+16,None],z[None],R[None])[1]","kern1(p,zc[i:i+16,None],Rc[i:i+16,None],z[None],R[None],tt[None])").replace("kern(p,zc[i:i+16,None],Rc[i:i+16,None],zc[None],Rc[None])[1]","kern1(p,zc[i:i+16,None],Rc[i:i+16,None],zc[None],Rc[None],(zc*zc+Rc*Rc)[None])")
s=s.replace("x0,x1=i*W/nh,(i+1)*W/nh; s1","x0,x1=i*W/nh,(i+1)*W/nh; kap=P['kappa']*(1+.5*min(1,max(0,max(x0,-x1)-1)/5)); s1").replace("; kap=P['kappa']\n","\n")
i=s.index("if False else np.zeros"); 
import re
a=s.index("cc=np.einsum('ka"); b=s.index("cc=")
end=s.index("ac=np.abs(cc)"); s=s[:a]+"cc=np.einsum('kp,acp,cab->ckb',dct(na_),T2,C_,optimize=True); "+s[end:]
open('out/verify_d.py','w').write(s)
s=open('out/src/t4.py').read(); s=s.replace("'full' if","'full' if"); open('out/src/t4.py','w').write(s)
E
cat out/verify_a.py out/verify_b.py out/verify_c.py out/verify_d.py > out/verify.py
cat > out/src/t7.py <<'E'
# tail only: core check replaced by a tiny subset
import importlib.util,json,sys,time
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open(sys.argv[2])); t=time.time(); print(v.supersolution(P,P,.998,'full',lambda *a:print(round(time.time()-t,1),*a,flush=True),lambda S:range(0,len(S),60)))
E
sed -i 's/idx=np.arange(len(S)) if cells_subset is None else cells_subset(S)/idx=np.arange(len(S)) if cells_subset is None else np.array(cells_subset(S))/' out/verify.py out/verify_c.py
export OMP_NUM_THREADS=1
(timeout 55 python3 -I out/src/t7.py $PWD/out/verify.py out/cert_stability.json > out/runs/t7.log 2>&1 &)
for q in '{"kappa":0.4,"ng":5}' '{"kappa":0.5,"ng":6}' '{"kappa":0.33,"ng":5}' ; do (timeout 58 python3 -I out/src/t5.py $PWD/out/verify.py out/cert_instability.json "$q" > "out/runs/t5_$q.log" 2>&1 &); done; sleep 50; tail -n 7 out/runs/t7.log; tail -n 3 out/runs/t5_*; date -u
````

### TOOL RESULT  2026-12-23T08:44:25

````
8.7 ratio core 0.99297 tail 0.98014
8.7 sector k=>=1: node ratio max 0.99297, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 1.7e-04, smallest margin 0.0040 at r=0.08
10.0 inner excess term 3.57e-03
10.0 sector k=0, |s|>=150: node ratio max 1.01375, error 3.9e-03, smallest margin -0.0254
10.0 inner excess term 3.12e-04
10.0 sector k=>=1, |s|>=150: node ratio max 1.00088, error 5.6e-04, smallest margin -0.0045
(False, np.float64(-0.025410935604833956))
==> out/runs/t5_{"kappa":0.33,"ng":5}.log <==
trial: 1522 cells, 38050 nodes, N=29.543901 +- 2.3e+00, D=29.457083 +- 1.7e-03, ratio >= 0.92567
4.4017157554626465

==> out/runs/t5_{"kappa":0.4,"ng":5}.log <==
trial: 1021 cells, 25525 nodes, N=29.543901 +- 5.2e+04, D=29.457083 +- 3.5e-03, ratio >= -1758.76934
2.328651189804077

==> out/runs/t5_{"kappa":0.5,"ng":6}.log <==
trial: 739 cells, 26604 nodes, N=29.543901 +- 2.2e+09, D=29.457083 +- 1.8e-04, ratio >= -74944790.78039
2.2837092876434326
Wed Dec 23 08:44:25 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:44:38

````
command:
cd /WORK
sed -i 's/RE=40\.;/RE=150.;/; s/nsub=12,nr=48/nsub=30,nr=64/' out/verify_c.py
sed -i "s/mt=max(3,/mt=max(P['mt'],/; s/^    e=(b_\[0\]+b_\[1\])\*UP;/    if P.get('dbg'): e=(b_[0]+b_[1]); o=np.argsort(-e*np.abs(w*PP).sum(1)**0)[:6]; print([(c[i].round(3).tolist(),b_[0][i],b_[1][i]) for i in o])\n    e=(b_[0]+b_[1])*UP;/; s/m=max(m,1)/m=max(m,P['mx'])/" out/verify_d.py
sed -i 's/Rd=150,Rfar=14000/Rd=400,Rfar=40000/' out/src/make_cert.py
cat out/verify_a.py out/verify_b.py out/verify_c.py out/verify_d.py > out/verify.py
export OMP_NUM_THREADS=1
(OMP_NUM_THREADS=2 timeout 59 sh -c "python3 -I out/src/make_cert.py $PWD/out $PWD/out/verify.py .9905 && python3 -I out/src/t7.py $PWD/out/verify.py out/cert_stability.json" > out/runs/t7.log 2>&1 &)
for q in '{"kappa":0.3,"ng":6,"mt":8,"mx":2,"dbg":1}' '{"kappa":0.25,"ng":6,"mt":8,"mx":2,"dbg":1}' ; do (timeout 58 python3 -I out/src/t5.py $PWD/out/verify.py out/cert_instability.json "$q" > "out/runs/t5_$q.log" 2>&1 &); done; sleep 53; tail -n 8 out/runs/t7.log; tail -n 3 out/runs/t5_*mt*; date -u
````

### TOOL RESULT  2026-12-23T08:45:32

````
9.1 sector k=0: node ratio max 0.99377, quadrature error 9.6e-05, interpolation error 5.4e-04, far part 5.1e-04, smallest margin 0.0031 at r=0.08
9.1 ratio core 0.99297 tail 0.98015
9.1 sector k=>=1: node ratio max 0.99297, quadrature error 4.9e-05, interpolation error 5.3e-04, far part 2.5e-04, smallest margin 0.0040 at r=0.08
12.2 inner excess term 1.23e-03
12.2 sector k=0, |s|>=400: node ratio max 0.98907, error 1.5e-03, smallest margin 0.0052
12.2 inner excess term 6.83e-04
12.2 sector k=>=1, |s|>=400: node ratio max 0.98832, error 9.0e-04, smallest margin 0.0072
(True, np.float64(0.0031493247443089892))
==> out/runs/t5_{"kappa":0.25,"ng":6,"mt":8,"mx":2,"dbg":1}.log <==
[([11.875, 12.0, 1.488, 1.653], np.float64(122.49673894575791), np.float64(1371.9167477452995)), ([11.875, 12.0, 1.653, 1.819], np.float64(121.24734286079699), np.float64(1361.4910754294815)), ([11.875, 12.0, 1.323, 1.488], np.float64(121.2443685392939), np.float64(1361.4668176473292)), ([11.875, 12.0, 1.819, 1.984], np.float64(111.5949236593623), np.float64(1280.307495616824)), ([11.875, 12.0, 1.157, 1.323], np.float64(111.58952332113664), np.float64(1280.2624955830615)), ([11.75, 11.875, 1.488, 1.653], np.float64(108.23115991315053), np.float64(1257.2465711370085))]
trial: 2856 cells, 102816 nodes, N=29.543901 +- 2.8e-03, D=29.457083 +- 8.5e-09, ratio >= 1.00285
27.711434841156006

==> out/runs/t5_{"kappa":0.3,"ng":6,"mt":8,"mx":2,"dbg":1}.log <==
[([11.833, 12.0, 1.571, 1.767], np.float64(16465.098096757927), np.float64(96881.11473408599)), ([11.833, 12.0, 1.374, 1.571], np.float64(16464.872853153807), np.float64(96880.0906600276)), ([11.833, 12.0, 1.767, 1.963], np.float64(15534.310001704243), np.float64(92660.51510023506)), ([11.833, 12.0, 1.178, 1.374], np.float64(15533.680645713515), np.float64(92657.61438878176)), ([11.667, 11.833, 1.571, 1.767], np.float64(13915.102304829115), np.float64(85020.78267388343)), ([11.667, 11.833, 1.374, 1.571], np.float64(13914.877421933847), np.float64(85019.720979955))]
trial: 2022 cells, 72792 nodes, N=29.543901 +- 7.1e-02, D=29.457083 +- 2.6e-08, ratio >= 1.00054
14.349700450897217
Wed Dec 23 08:45:31 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:46:39

````
command:
cd /WORK; T=/TOOLS
echo "- $(date -u '+%F %H:%M') UTC: certified trial charge at m = 0.0744 (ratio at least 1.0028) and certified scaling tail for the supersolution at m = 0.08. Halfway public issue search." >> out/log.md
python3 -I $T/list_issues.py PC-90638 | cut -c1-200; python3 -I $T/list_issues.py --comments 5054 2>&1 | cut -c1-900 | head -30
python3 -I $T/read_paper.py 1609.08342 --lines 72-127 | cut -c1-420; ls dl/sissa dl/castin dl/minlos; python3 -I $T/read_paper.py 1609.08342 --grep "13.6" | head; python3 -I $T/read_paper.py 1609.08342 --lines 28-46 | cut -c1-900
````

### TOOL CALL WebSearch  2026-12-23T08:46:40

````
query:
Michelangeli Pfeiffer "2+2" fermionic zero-range stability "3+1" rigorously known stable same mass ratio Correggi Dell'Antonio Finco Michelangeli Teta "class of Hamiltonians for a three-particle fermionic system at unitarity"

mode:
standard
````

### TOOL RESULT  2026-12-23T08:46:41

````
#5338 by wwwbxy123, 2026-12-23T08:13:31Z, labels type:solution,needs-review,no-checker,needs-credit-info
  [PC-90638] Solution: Stability of the 3+1 fermionic system with point interactions for all m >= 1/10
  Result: For the N = 3 Moser–Seiringer relative-coordinate quadratic form F_α, we prove T_off(ξ) >= -(97/100) T_diag(ξ) at m = 1/10 for all μ > 0 and all ξ ∈ H^{1/2}_{as}(R^6), and by concav

1 issue(s) name PC-90638
Schuture, 2026-12-22T08:11:16Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. An automatic text comparison found listed problems that may be related (this is only a hint; a maintainer will check whether they overlap): - PC-1130: Sharp stability window for a 2+2 Fermi mixture with zero-range contact interactions (https://openrsi-foun

yuema137, 2026-12-22T09:45:05Z
  Correction by the proposer. The first version of this issue gave the Moser–Seiringer range (m ≥ 0.36) as the best proved stability result. That was out of date within this collection: catalogue problem PC-4071 (stability uniform in N for one point-interacting impurity) has two accepted solutions, #3286 and #3324, which prove stability for mass ratio up to 9/2, that is m ≥ 2/9, for every N and hence for N = 3. I missed PC-4071 in my duplicate search (the title says "point-interacting impurity", my keywords were "point interaction" and "zero-range"). The body is now corrected: the proved range is m ≥ 2/9, the target m = 0.1 is 2.2 times below it (not 3.6), and a paragraph states the relation to PC-4071. The present problem differs in fixing N = 3, where the numerical threshold 13.384 is known; it neither implies nor follows from a uniform-in-N result. If you judge it better handl

Schuture, 2026-12-22T09:47:36Z
  Thank you for your comment. A maintainer will read it and reply in this thread within 3 days. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-22T15:23:10Z
  Thank you for correcting the proved range and for stating the relation to PC-4071. The literature check will use the corrected text (proved for m ≥ 2/9, target m = 0.1). It will also decide whether this fits better as a separate fixed-N problem or as a milestone of PC-4071, and we will post the outcome here. 

Schuture, 2026-12-23T00:16:16Z
  Thank you for proposing this problem. It has been accepted as PC-90638 and will be listed in Physics Commons with proposer credit. 

5 comment(s) on #5054
   72: 
   73: (2.4)
   74: 
   75: and the subscript “as” indicates functions that are antisymmetric under permutations. For $u\in D(F_{\alpha})$, we have
   76: 
   77: $\displaystyle F_{\alpha}(u)$
   78: $\displaystyle=\left\langle w\left|-\sum\nolimits_{i=1}^{N}\Delta_{i}-\frac{2}{m+1}\sum\nolimits_{1\leq i<j\leq N}\nabla_{i}\cdot\nabla_{j}+\mu\right|w\right\rangle-\mu\left\|u\right\|^{2}_{L^{2}(\mathbb{R}^{3N})}$
   79: 
   80: $\displaystyle\quad+N\left(\alpha\left\|\xi\right\|_{L^{2}(\mathbb{R}^{3(N-1)})}^{2}+T_{\rm{diag}}(\xi)+T_{\rm{off}}(\xi)\right)$
   81: 
   82: (2.5)
   83: 
   84: where
   85: 
   86: $\displaystyle T_{\rm{diag}}(\xi)$
   87: $\displaystyle\coloneqq\int_{\mathbb{R}^{3(N-1)}}|\hat{\xi}(s,\vec{q})|^{2}L(s,\vec{q})\,\mathrm{d}s\,\mathrm{d}\vec{q}$
   88: 
   89: $\displaystyle T_{\rm{off}}(\xi)$
   90: $\displaystyle\coloneqq(N-1)\int_{\mathbb{R}^{3N}}\hat{\xi}^{\ast}(s,
[... 6023 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-23T08:46:41

````
query:
rigorous proof four-body Efimov effect 3+1 fermions critical mass instability point interactions mass ratio 13.384 unbounded below proof mathematical 2026

mode:
standard
````

### TOOL RESULT  2026-12-23T08:46:49

````
Web search results for query: "Michelangeli Pfeiffer "2+2" fermionic zero-range stability "3+1" rigorously known stable same mass ratio Correggi Dell'Antonio Finco Michelangeli Teta "class of Hamiltonians for a three-particle fermionic system at unitarity""

Links: [{"title":"iris.uniroma1.it","url":"https://iris.uniroma1.it/handle/11573/924209"},{"title":"iris.uniroma3.it","url":"https://iris.uniroma3.it/handle/11590/301662"},{"title":"class hamiltonians three particle fermionic system unitarity","url":"https://www.math.sissa.it/publication/class-hamiltonians-three-particle-fermionic-system-unitarity"},{"title":"iris.sissa.it","url":"https://iris.sissa.it/handle/20.500.11767/32519"},{"title":"ricerca.sns.it","url":"https://ricerca.sns.it/handle/11384/79617"},{"title":"Mathematical Physics","url":"https://doi.org/10.48550/arXiv.1505.04132"},{"title":"re.public.polimi.it","url":"https://re.public.polimi.it/handle/11311/1134399"},{"title":"A class of Hamiltonians for a three-particle fermionic system at unitarity","url":"https://openscience.sissa.it/items/[id]/full"},{"title":"s11040 015 9195 4","url":"https://link.springer.com/10.1007/s11040-015-9195-4"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1505.04132"}]

The search turned up the 2015 paper itself but nothing on the "2+2" or "3+1" questions, so the stability and same-mass-ratio parts of your query remain unanswered.

- **The paper:** "A Class of Hamiltonians for a Three-Particle Fermionic System at Unitarity" by Correggi, Dell'Antonio, Finco, Michelangeli and Teta appeared in *Mathematical Physics, Analysis and Geometry* 18:1 (2015), and is on arXiv as 1505.04132. Its setting is two identical fermions of mass one interacting via zero-range forces with a third particle of mass m ([source](https://web3.arxiv.org/pdf/1505.04132)).
- **Mass-ratio result:** The authors note that a standard lower-bounded Hamiltonian was already known for mass ratios above a critical value near 1/13.607. They prove that for mass ratios between about 1/13.607 and 1/8.62 there is an additional one-parameter family of self-adjoint, lower-bounded Hamiltonians ([source](https://iris.uniroma3.it/handle/11590/301662)).
- **Method:** The construction uses a quadratic form approach and adds a boundary condition describing the singular behaviour when all three particles coincide ([source](https://iris.uniroma1.it/handle/11573/924209)).
- **Related work in the same reference list:** The paper's bibliography includes a 2012 stability paper by Correggi, Dell'Antonio, Finco, Michelangeli and Teta on N fermions plus a different particle with zero-range interactions, and a 2015 energy lower bound for the unitary N+1 fermionic model by Correggi, Finco and Teta ([source](https://link.springer.com/10.1007/s11040-015-9195-4)). I did not open these, so I can't confirm their results for the 2+2 or 3+1 cases.

The search did not return the 2+2 or 3+1 stability results, nor a statement on whether these cases are rigorously known to be stable at equal masses. A follow-up search on those specific works would be needed.


````

### TOOL RESULT  2026-12-23T08:46:53

````
Web search results for query: "rigorous proof four-body Efimov effect 3+1 fermions critical mass instability point interactions mass ratio 13.384 unbounded below proof mathematical 2026"

Links: [{"title":"Four-body Efimov effect","url":"https://ar5iv.labs.arxiv.org/html/1006.4720"},{"title":"Condensed Matter > Quantum Gases","url":"https://arxiv.org/abs/1507.05580v1"},{"title":"link.aps.org","url":"https://link.aps.org/doi/10.1103/PhysRevA.92.053624"},{"title":"Efimov Physics: a review","url":"https://arxiv.org/pdf/1610.09805"},{"title":"Efimov physics beyond three particles","url":"https://arxiv.org/pdf/1812.11499"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2602.05942"},{"title":"Efimov physics in heteronuclear four-body systems","url":"https://arxiv.org/pdf/1109.1581"},{"title":"Comptes Rendus. Physique (Aug 2022)","url":"https://doaj.org/article/78e8e76652564fb3a12fd5d317bc112a"},{"title":"Universal few-body physics and cluster formation","url":"https://arxiv.org/pdf/1704.02029"},{"title":"Strong interactions: From methods to structures","url":"https://arxiv.org/pdf/1104.0847"}]

I found no rigorous mathematical proof of the four-body Efimov effect for 3+1 fermions at the 13.384 mass ratio. The 13.384 value comes from physics work, and the one 2026 rigorous paper I found covers a different system.

- **The 13.384 prediction is physics, not a proof.** Castin and co-workers used the zero-range model and solved the Schrödinger equation, reporting an interval of mass ratio 13.384<M/m<13.607 where there exists a purely four-body Efimov effect. Their paper says they combine analytical arguments with numerical solution of an integral equation. A review notes the effect appears in the L^Π = 1^+ channel, and that Bazak and Petrov obtained the same result more recently.
- **The 2026 rigorous paper is a different system.** Rau and Schulz (arXiv:2602.05942) prove that the Schrödinger operator for four particles in two dimensions, interacting solely through short-range three-body forces, can possess infinitely many bound states. This is a two-dimensional, three-body-force setting, not 3+1 fermions with pairwise point interactions.
- **Conflicting claims exist.** A 2015 paper on the 2+2 fermion problem concludes there is no possibility of a four-body Efimov effect for the fermions in that setting. A 2011 study on heteronuclear systems finds there is no true four-body Efimov effect, though it concerns bosonic trimers, and it notes that an earlier report had claimed a 3+1 fermion effect for a small range of mass ratios.
- **Your "unbounded below" phrasing** did not appear in any result, so I can't confirm a proof of that specific statement.

For a proof-level answer, you'd likely need to check whether the Rau–Schulz methods have been extended to point-interaction 3+1 fermions, which these results don't show.


````

### TOOL CALL Bash  2026-12-23T08:47:25

````
command:
cd /WORK
python3 -I - <<'E'
s=open('out/verify_c.py').read()
s=s.replace("if not (2*cf[:,0,0]-a>0).all(): return False,'g not positive'","if not (2*cf[:,0,0]-a>1e-3*a).all(): return dict(majorant=False,core=False,tail=False,margin=-1.)")
s=s.replace("if not ok: return False,'majorant'","if not ok: return dict(majorant=False,core=False,tail=False,margin=-1.)")
s=s.replace("if mode!='full' or not allok: return allok,worst","res=dict(majorant=True,core=allok,tail=None,margin=float(worst))\n    if mode!='full' or not allok: return res")
s=s.replace("return allok and a_,min(worst,w_)","res['tail']=bool(a_);res['tail_margin']=float(w_); return res")
s=s.replace('"""returns (ok, worst relative margin). Checks','"""Checks')
s=s.replace("            po=q**np.arange(n); o=cg.sum(2-d)@po if d==0 else cg.sum(1)@po\n","            po=q**np.arange(n); o=cg.sum(2)@po if d==0 else np.where(core,cg.sum(1),gth)@po\n")
s=s.replace("cgs.append(cg)\n","cgs.append(cg); gth=np.abs(gs[k].at(par,rn,tn).reshape(-1,n,n)[:,0]@Dn.T)*(tc[:,0]/rn.reshape(-1,n,n)[:,0,0])[:,None]**-b   # |g(r,.)|<=(r0/R)^-b |gamma| for r>=R\n")
s=s.replace("np.where(core,cg.sum(1),gth)","np.where(core[:,None],cg.sum(1),gth)").replace("def sg(d,q,X,rc,k=k,cg=cg):","def sg(d,q,X,rc,k=k,cg=cg,gth=gth):")
s=s.replace("(tc[:,0]/rn.reshape(-1,n,n)[:,0,0])[:,None]**-b","(np.maximum(tc[:,0],1e-9)/rn.reshape(-1,n,n)[:,0,0])[:,None]**-b")
open('out/verify_c.py','w').write(s)
s=open('out/verify_d.py').read(); i=s.index("    if P.get('dbg')"); j=s.index("    e=(b_[0]+b_[1])*UP;"); s=s[:i]+s[j:]
s=s.replace("q=(w*PP).ravel();","q=(w*PP).ravel(); assert (h>1e-4*np.abs(h).max(1,keepdims=True)).all() or P.get('any'); ")
open('out/verify_d.py','w').write(s)
open('out/verify_e.py','w').write('''# ---------- exact identities (rational arithmetic) and the main program ----------
def exact_identities(m):
    m=Fr(m); a=1/(m+1);A=1/(m+2);C=(1-a)*(1+A);d=1-a*a; assert d==m*(m+2)/(m+1)**2 and 2*a*(1-a)==2*m/(m+1)**2 and C==m/(m+1)*(A+1)
    vals=[Fr(-3),Fr(-1),Fr(0),Fr(1,2),Fr(2),Fr(5,3)]; import random; rnd=random.Random(1); al=Fr(3,50)
    dot=lambda x,y:sum(i*j for i,j in zip(x,y))
    for _ in range(400):
        s,t,q=([rnd.choice(vals)*rnd.randint(1,7) for _ in range(3)] for _ in range(3)); mu=Fr(rnd.randint(0,9),4)
        g=dot(s,s)+dot(t,t)+dot(q,q)+2*a*(dot(s,t)+dot(s,q)+dot(t,q))+mu; sp=[x+A*y for x,y in zip(s,q)];tp=[x+A*y for x,y in zip(t,q)]
        assert g==dot(sp,sp)+dot(tp,tp)+2*a*dot(sp,tp)+C*dot(q,q)+mu                                             # shift
        assert d*(dot(s,s)+dot(q,q))+2*a*(1-a)*dot(s,q)==d*dot(sp,sp)+C*dot(q,q)                                 # L^2
        assert dot(s,s)+dot(q,q)+2*a*dot(s,q)-a*a*dot([x+y for x,y in zip(s,q)],[x+y for x,y in zip(s,q)])==d*dot(sp,sp)+C*dot(q,q)
        S,T=sp,tp; QG=dot(S,S)+dot(T,T)+2*a*dot(S,T)+C; QP=QG-2*a*(S[2]-al)*(T[2]-al)
        v=[a*S[0],a*S[1],a*al]; k2=d*(S[0]**2+S[1]**2)+S[2]**2+C+2*a*al*S[2]-2*a*al**2-a*a*al**2
        assert QP==sum((x+y)**2 for x,y in zip(T,v))+k2 and QG==sum((x+a*y)**2 for x,y in zip(T,S))+d*dot(S,S)+C  # squares
        assert k2>=d*dot(S,S)+C-al**2*(1+a)**2
        As=lambda z:dot(z,z)+C/2+2*a*al*z[2]-a*al**2
        assert QP==As(S)+As(T)+2*a*(S[0]*T[0]+S[1]*T[1]) and As(S)>=C/2-a*al**2-a*a*al**2>0
    return True
def two_plus_one(m):           # kappa/(2 pi^2 sqrt(1-a^2)) for the 2+1 system
    a=1/(1+float(m)); return 2/(PI*a*a)*(a/np.sqrt(1-a*a)-np.arcsin(a))
def main():
    t0=time.time(); say=lambda *x:print('   [%5.1fs]'%(time.time()-t0),*x,flush=True); P=json.load(open('cert_stability.json')); Q=json.load(open('cert_instability.json')); res=[]
    def claim(i,ok,txt): res.append(bool(ok)); print('CLAIM %d: %s  %s'%(i,'PASS' if ok else 'FAIL',txt),flush=True)
    nu=.998; r=supersolution(P,P,nu,'full',say)
    ok=exact_identities(P['m']) and exact_identities(Q['m'])
    claim(1,ok and r['majorant'],'exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)')
    claim(2,ok and r['majorant'] and r['core'] and r['tail'],'supersolution T g <= 0.998 g in all sectors, so T_off >= -0.998 T_diag at m = 2/25')
    claim(3,ok and r['majorant'] and r['core'] and r['tail'] and Fr(P['m'])==Fr(2,25) and concavity_check(say),'stability for every m >= 2/25 and every alpha (claim 2 and concavity)')
    v=trial_value(Q,None,say); claim(4,ok and v>1.002 and Fr(Q['m'])==Fr(93,1250),'trial charge: -T_off/T_diag >= %.5f > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744'%(np.floor(v*1e5)/1e5))
    k1,k2=two_plus_one(Fr(93,1250)),two_plus_one(Fr(147,2000)); k3=two_plus_one(Fr(734,10000)); say('2+1 values at m = 0.0744, 0.0735, 0.0734: %.6f %.6f %.6f'%(k1,k2,k3))
    claim(5,k1<.992 and k2<1-1e-5 and k3>1+1e-5 and res[3],'2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)')
    # negative controls
    sub=lambda S:np.arange(0,len(S),25); quiet=lambda *x:None
    P2=dict(P); P2['m']='93/1250'; c1=supersolution(P2,P,nu,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, stability certificate used at m = 0.0744: rejected =',a,'margin %.4f'%c1['margin'])
    P3=dict(P); n2=P['n']**2; x=list(P['core0']); j=100; x[j*n2:(j+1)*n2]=[.97*y for y in x[j*n2:(j+1)*n2]]; P3['core0']=x; c2=supersolution(P3,P3,nu,'core',quiet,lambda S:np.array([j-1,j,j+1])); b=not c2['core']; say('control 2, one cell of the certificate lowered by 3 percent: rejected =',b,'margin %.4f'%c2['margin'])
    Q2=dict(Q); Q2['m']='2/25'; v2=trial_value(Q2,None,quiet); c=v2<1; say('control 3, trial charge at the stable mass m = 0.08: ratio %.4f, rejected ='%v2,c)
    claim(6,a and b and c,'negative controls are rejected'); print('ALL CLAIMS PASS' if all(res) else 'SOME CLAIM FAILED','(%.0f s)'%(time.time()-t0)); return 0 if all(res) else 1
def concavity_check(say):
    """numerical illustration of d^2L/da^2 = -int 2B^2/D^3 dt (proved in proof.md), one point"""
    s2,q2,sq,mu,a=1.3,.7,-.4,.5,.6; v2=s2+q2+2*sq; g=lambda a:2*PI**2*np.sqrt(s2+q2+2*a*sq-a*a*v2+mu); h=1e-3; l=(g(a+h)-2*g(a)+g(a-h))/h**2
    x,w=np.polynomial.legendre.leggauss(400); y=(x+1)/2; r=y/(1-y); jw=w/2/(1-y)**2; u,wu=np.polynomial.legendre.leggauss(80); B=2*(r[:,None]*np.sqrt(v2)*u+sq); D=r[:,None]**2+s2+q2+mu+a*B; i=(2*B**2/D**3*wu).sum(1)@(jw*r*r)*2*PI
    say('second derivative of L in a: %.6f, minus the integral: %.6f'%(l,-i)); return abs(l+i)<1e-4*abs(l)
if __name__=='__main__': sys.exit(main())
''')
E
cat out/verify_[a-e].py > out/verify.py
python3 -I - <<'E'
import json
f='out/cert_instability.json';d=json.load(open(f));d.update(kappa=.25,ng=6,mt=8,mx=2);json.dump(d,open(f,'w'))
E
cd out; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" >> runs/verify_exit.txt) & sleep 58; tail -n 20 /WORK/out/check_output.txt | cut -c1-260
````

### TOOL RESULT  2026-12-23T08:48:24

````
[  8.0s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [ 55.6s] ratio core 0.99464 tail 0.98830
   [ 55.6s] sector k=0: node ratio max 0.99464, quadrature error 1.0e-04, interpolation error 5.4e-04, far part 5.1e-04, smallest margin 0.0022 at r=0.24
   [ 55.6s] ratio core 0.99323 tail 0.98034
   [ 55.6s] sector k=>=1: node ratio max 0.99323, quadrature error 5.5e-05, interpolation error 5.3e-04, far part 2.5e-04, smallest margin 0.0038 at r=0.57
````

## ASSISTANT  2026-12-23T08:48:44

The core stage passes in full, and the remaining stages are still running. Meanwhile I'll write the proof.

### TOOL CALL Bash  2026-12-23T08:50:10

````
command:
cat > /WORK/out/proof.md <<'E'
# Three heavy fermions and one light particle: stability for m >= 0.08, instability for m <= 0.0744

## 1. Setting and results

Notation follows Moser and Seiringer, arXiv:1609.08342, Eqs. (2.2)-(2.7) with N = 3. Write

- a = 1/(m+1), lambda = 2a, A = 1/(m+2) = a/(1+a), d = 1 - a^2 = m(m+2)/(m+1)^2, C = (1-a)(1+A) = (m/(m+1))(1+A).
- D(s,t,q) = s^2+t^2+q^2 + 2a(s.t+s.q+t.q) + mu and G = 1/D, for s, t, q in R^3.
- L(s,q) = 2 pi^2 ( d(s^2+q^2) + 2a(1-a) s.q + mu )^(1/2).
- xi is antisymmetric, T_diag(xi) = int |xi(s,q)|^2 L ds dq, T_off(xi) = 2 int xi*(s,q) xi(t,q) G ds dt dq, T = T_diag + T_off.
- F_alpha(u) = <w|H+mu|w> - mu|u|^2 + 3( alpha|xi|^2 + T(xi) ) for u = w + G xi, where <w|H+mu|w> >= 0.

F_alpha does not depend on mu > 0. A subscript a or mu on T, L is used when the dependence matters. The system is *stable at m* if F_alpha is bounded below for every real alpha.

**Theorem 1.** Let m = 2/25. For all mu > 0 and all antisymmetric xi in H^(1/2)(R^6): T_off(xi) >= -(499/500) T_diag(xi).

**Theorem 2.** For every m >= 2/25 (mass ratio at most 12.5) and every real alpha, F_alpha is closed and bounded below. F_alpha >= 0 for alpha >= 0, and F_alpha(u) >= -(250 alpha/pi^2)^2 |u|^2 for alpha < 0.

**Theorem 3.** For every m <= 93/1250 = 0.0744 (mass ratio at least 13.4409) and every real alpha, F_alpha is unbounded below.

**Corollary 4.** Let m_c(3+1) be the infimum of the masses at which the 3+1 system is stable. The system is stable for every m > m_c(3+1) and 0.0744 <= m_c(3+1) <= 0.08. The 2+1 critical mass satisfies 0.0734 < m_c(2+1) < 0.0735. So m_c(3+1) > m_c(2+1), and for every m in (m_c(2+1), 0.0744] the 2+1 system is stable and the 3+1 system is not.

Theorem 1 rests on a finite computation (Sections 3-5, claims 1 and 2 of `verify.py`). Theorem 3 rests on another (Section 6, claim 4). All other steps are proved by hand here.

## 2. Concavity in a, and the proof of Theorem 2 from Theorem 1

**Lemma 1.** Fix mu > 0 and a bounded antisymmetric xi with compact support. Then a -> T_a(xi) is concave on [0,1), and T_0(xi) >= T_diag,0(xi) >= 2 pi^2 sqrt(mu) |xi|^2.

*Proof.* Write D = P + aB with P = s^2+t^2+q^2+mu and B = 2(s.t+s.q+t.q). Since B = |s+t+q|^2 - (s^2+t^2+q^2), D >= (1-a)(s^2+t^2+q^2) + mu > 0. As a function of t, D = |t+a(s+q)|^2 + k^2 with k = L/(2 pi^2). Hence 2 pi^2 k = lim_K int_{|t|<K} (|t|^(-2) - 1/D) dt. Indeed the shift by a(s+q) changes the integral by O(1/K), and int (|t|^(-2) - (|t|^2+k^2)^(-1)) dt = 4 pi k^2 int_0^inf dr/(r^2+k^2) = 2 pi^2 k. The truncated integral is smooth in a, with second derivative -int_{|t|<K} 2B^2/D^3 dt. The integrand is O(|t|^(-4)), uniformly for a in compact subsets of [0,1) and (s,q) in compact sets. So the second derivatives converge uniformly and L'' = -int W dt with W = 2B^2/D^3. Also (1/D)'' = W. Therefore

T_a'' = - int |xi(s,q)|^2 W ds dt dq + 2 int xi*(s,q) xi(t,q) W ds dt dq.

Put X(s,t,q) = xi(s,q) + xi(q,t) + xi(t,s). W is symmetric under permutations of s, t, q. The three squares in |X|^2 contribute equally. The three cross terms are related by cyclic relabelling, so they contribute equally too, and xi(q,t) = -xi(t,q). Hence int |X|^2 W = 3 int |xi(s,q)|^2 W - 6 Re int xi*(s,q) xi(t,q) W = -3 T_a''. So T_a'' = -(1/3) int |X|^2 W <= 0.

At a = 0, T_off = 2 int_0^inf dr int dq e^(-r(q^2+mu)) |int e^(-r s^2) xi(s,q) ds|^2 >= 0, and L_0 = 2 pi^2 (s^2+q^2+mu)^(1/2) >= 2 pi^2 sqrt(mu). QED

*Proof of Theorem 2.* Let a0 = 25/27 be the value at m = 2/25. For m >= 2/25, a = x a0 with x in (0,1]. By concavity and Theorem 1,

T_a(xi) >= x T_{a0}(xi) + (1-x) T_0(xi) >= (1/500) ( x T_diag,a0(xi) + (1-x) T_diag,0(xi) ).

The quadratic form under the root in L_a has the eigenvalues (1-a)(1+2a) and 1-a on symmetric and antisymmetric combinations of (s,q). So L_a >= 2 pi^2 ((1-a)(s^2+q^2)+mu)^(1/2) and L_a <= 2 pi^2 ((9/8)(s^2+q^2)+mu)^(1/2). It follows that T_a(xi) >= c |xi|^2_{H^(1/2)} with c > 0 depending on mu, and T_a(xi) >= (2 pi^2/500) sqrt(mu) |xi|^2. Both sides are continuous in H^(1/2) (arXiv:1609.08342, Section 3, for T_off), so the bounds extend from bounded compactly supported xi to all xi.

Thus F_alpha(u) >= -mu|u|^2 + 3(alpha + (pi^2/250) sqrt(mu)) |xi|^2. For alpha >= 0 let mu -> 0. For alpha < 0 take sqrt(mu) = 250|alpha|/pi^2. For closedness take mu larger than this value. Then F_alpha(u) + mu|u|^2 >= <w|H+mu|w> + c'|xi|^2_{H^(1/2)} with c' > 0, because a small part of the H^(1/2) bound can be kept. Let u_n = w_n + G xi_n converge in L^2 and be Cauchy for F_alpha. Then w_n converges in H^1 and xi_n in H^(1/2), so G xi_n converges in L^2 (|G xi|^2 <= const |xi|^2/sqrt(mu)), and F_alpha(u_n - u) -> 0. QED

## 3. Reduction of Theorem 1 to two positive kernels

From here to Section 5, m = 2/25, a = 25/27, A = 25/52, alpha0 = 3/50 (a parameter of the proof, not the coupling), nu = 499/500.

**Partition.** For s, q != 0 let tau = (|s|-|q|)/(|s|+|q|), u = s.q/(|s||q|),

Y = tau (0.98 - 1.31u + 1.87u^2) + tau^3 (1.75 + 1.75u - 0.49u^2), eta = (1 + Y/sqrt(1+Y^2))/2.

Y changes sign under s <-> q, so eta(s,q) + eta(q,s) = 1. By antisymmetry |xi(s,q)| = |xi(q,s)|, and L is symmetric. Hence T_diag(xi) = 2 int |xi|^2 L eta ds dq. It suffices to prove, for almost every fixed q, that int int phi*(s) phi(t) G(s,t,q) ds dt >= -nu int f(s)|phi(s)|^2 ds with f = L_{mu=0} eta, for all phi. (L_mu >= L_0.) By scaling take |q| = 1, so mu is replaced by mu/|q|^2. Let q = e_z.

**Shift.** With s' = s + Aq and t' = t + Aq (primes dropped below), D = s^2+t^2+lambda s.t + C + mu and L_0 = 2 pi^2 (d s^2 + C)^(1/2). Write s = (s_perp, z), R = |s_perp|, r = |s|, and theta for the angle to q.

Define Q_G(s,t) = s^2+t^2+lambda s.t+C and Q_P(s,t) = Q_G - lambda (z-alpha0)(z'-alpha0). Then (claim 1 checks these identities in exact arithmetic)

- (3.1) Q_G = |t+as|^2 + d s^2 + C.
- (3.2) Q_P = |t + v|^2 + k^2(s), v = a(s_perp, alpha0), k^2(s) >= d s^2 + C_P, C_P = C - alpha0^2 (1+a)^2 > 0.
- (3.3) Q_P = E(s)+E(t)+lambda s_perp.t_perp, E(s) = s^2 + C/2 + lambda alpha0 z - a alpha0^2 >= C/2 - a alpha0^2 - a^2 alpha0^2 > 0.

Put w(r) = (d r^2 + C_P)^(1/2). By (3.1), (3.2) and symmetry in s and t, both Q_G and Q_P are at least w(|s|)^2 and at least w(|t|)^2.

**Sectors.** Expand phi in e^(ik phi). The kernel of G in sector k is G_k(s,t) = int_0^(2pi) cos(k phi)/(X + mu + B cos phi) d phi = (2 pi/rho)(-B/(X+mu+rho))^|k|, with X = s^2+t^2+C+lambda z z', B = lambda R R', rho = ((X+mu)^2-B^2)^(1/2). So |G_k| <= |G_1| for |k| >= 1.

*Sectors |k| >= 1.* |G_1(s,t)| = R R' K_1, and integration by parts in phi gives K_1 = int lambda sin^2 phi/(X+mu+B cos phi)^2 d phi. This decreases in mu, so we may put mu = 0. Then K_1 = 2 pi lambda/(rho(X+rho)).

*Sector k = 0.* Let P be the kernel 1/(Q_P+mu). By (3.3) its azimuthal mean is int_0^inf e^(-x mu) e^(-xE(s)) e^(-xE(t)) 2 pi I_0(x lambda R R') dx. I_0 has a power series in (R R')^2 with positive coefficients, so P_0 is positive semidefinite. Therefore -G_0 <= -G_0 + P_0 as quadratic forms, and -1/(Q_G+mu) + 1/(Q_P+mu) = lambda (z-alpha0)(z'-alpha0)/((Q_G+mu)(Q_P+mu)). So -G_0+P_0 = (z-alpha0)(z'-alpha0) K_0 with K_0 = int lambda/((Q_G+mu)(Q_P+mu)) d phi > 0. Again K_0 decreases in mu and we put mu = 0. Then K_0 = 2 pi lambda (X+Y_P)/(rho_P rho (rho_P+rho)), Y_P = X - lambda(z-alpha0)(z'-alpha0), rho_P = (Y_P^2-B^2)^(1/2).

**Lemma 2 (Schur test).** Let K(s,t) >= 0 be symmetric, f, chi > 0, and int K(s,t) chi(t) dt <= nu f(s) chi(s) almost everywhere. Then int int K|phi(s)||phi(t)| <= nu int f|phi|^2.
*Proof.* |phi(s)phi(t)| <= (chi(t)/chi(s)|phi(s)|^2 + chi(s)/chi(t)|phi(t)|^2)/2. Integrate and use symmetry. QED

Apply Lemma 2 with K = |z-alpha0||z'-alpha0|K_0, chi = |z-alpha0| g_0/f and with K = R R' K_1, chi = R g_1/f. Let w_0(t) = (z'-alpha0)^2 and w_1(t) = R'^2. Theorem 1 follows from the existence of positive functions g_0, g_1 of (r,theta) with

(3.4)  (T_k g_k)(s) := int K_k(s,t) w_k(t) g_k(t)/f(t) r'^2 sin(theta') dr' dtheta' <= nu g_k(s), for all s, k = 0, 1.

## 4. The certificate and how (3.4) is checked for |s| <= 400

**Form of g.** `cert_stability.json` gives g_k. The half plane (r,theta) is cut into cells. On cells with r < 25, g_k is the polynomial of degree 9 in each variable through given values at 10 x 10 Chebyshev nodes. For r >= 25, g_k = gamma_k(theta)(r/25)^(-11/5), where gamma_k is a polynomial of degree 9 on each of 18 equal angular cells. g_k may jump between cells, which is allowed. Positivity is read off the Chebyshev coefficients (c_00 exceeds the sum of the other moduli).

**Majorant of 1/f.** The cells are refined, and on each refined cell c a polynomial F_c of degree 4 in each variable is fixed with F_c f >= 1 on c. This is proved with interval arithmetic: on each small box the mean value form is used, value at the centre minus half widths times interval bounds of the partial derivatives of F_c f. On the few cells that touch the point s = 0 of the unshifted variable (r = A, theta = 0), where f is not smooth, F_c is a constant and f >= 2 pi^2 (d r_0^2+C)^(1/2) (1 - S/sqrt(1+S^2))/2 is used, with r_0 the lower radius and S the sum of the moduli of the coefficients of Y. Replacing 1/f by F_c only increases T_k g_k.

**Lemma 3 (complex displacement).** Let Q be Q_G or Q_P, let s be real, t real with w = w(|t|), and x, y in R^3 with |x| < w. Then |Q(s, t+x+iy)| >= Q(s,t) ((1-|x|/w)^2 - (|y|/w)^2) whenever the bracket is positive.
*Proof.* By (3.1), (3.2), Q(s,t+x+iy) = |t+v+x|^2 - |y|^2 + k^2 + 2i y.(t+v+x). The number |t+v|^2+k^2 = Q(s,t) is the square of the length of (t+v,k) in R^4, so |t+v+x|^2+k^2 >= (sqrt(Q)-|x|)^2. Hence Re Q(s,t+x+iy) >= Q((1-|x|/sqrt(Q))^2 - |y|^2/Q), and the bracket increases with Q >= w^2. QED

By symmetry the same holds for displacements of s. K_0 and K_1 are integrals over phi of nonnegative multiples of 1/(QQ'). So if one polar coordinate of t becomes complex, K_k is analytic there and |K_k| <= M K_k(s,t_ref) with M = ((1-|x|/w)^2-(|y|/w)^2)^(-2). The displacements are as follows. Moving r by x+iy changes t by a vector with real part |x| and imaginary part |y|. Moving theta by x+iy at radius r gives r(cosh y n(theta+x) + i sinh y n'(theta+x)), with n(theta) = (sin theta, cos theta). The real displacement is at most r(|x|+cosh y-1) and the imaginary one is r|sinh y|. The program covers the ellipse by 24 arcs and takes the worst corner of each arc.

**Lemma 4 (approximation).** Let h be analytic on the ellipse E_rho with foci -1, 1 and half axes (rho+1/rho)/2, (rho-1/rho)/2, continuous up to the boundary, |h| <= M there. (i) There is a polynomial p of degree n with |h-p| <= 2M rho^(-n)/(rho-1) on [-1,1]. (ii) The n point Gauss rule has error at most 8M rho^(-(2n-1))/(rho-1). (iii) Interpolation in n Chebyshev nodes has error at most (1+Lambda_n) 2M rho^(-(n-1))/(rho-1), with Lambda_n <= 1+(2/pi)log n.
*Proof.* (i) The Chebyshev coefficients satisfy |c_j| <= 2M rho^(-j). Sum over j > n. (ii) The rule is exact in degree 2n-1 and has positive weights of sum 2, so the error is at most 4 times the best error. (iii) Interpolation reproduces polynomials of degree n-1 and has norm Lambda_n, for which the stated bound is classical. QED

**Quadrature in t.** On each refined cell with r < R2 (R2 is about 40000) the integral of K_k w_k g_k F_c r^2 sin(theta) is replaced by the tensor Gauss rule with 8 x 8 nodes. The error is split as (I_r - Q_r)I_theta + Q_r(I_theta - Q_theta), so only one coordinate is complex at a time. Lemma 4(ii) bounds each part by h_r h_theta 16 M' rho^(-15)/(rho-1). Here M' is the bound M of Lemma 3 relative to the cell centre (the real displacement in the other coordinate is added) times bounds for the entire factors: Chebyshev coefficients for g_k and F_c, and elementary bounds for w_k, r^2, sin(theta), r^(-11/5). The best rho from a fixed list is used. This gives numbers e_c with |error| <= sum_c e_c K_k(s, centre of c).

**The part r' > R2.** For |s| <= S_max, both Q_G and Q_P are at least (r'-a(S_max+alpha0))^2 >= beta^2 r'^2, beta = 1-a(S_max+alpha0)/R2. With 1/f <= 1/(2 pi^2 sqrt(d) r' eta_low) the integral is bounded explicitly. Here eta_low comes from Y >= sum_j c_j u^j - (2/(|s|+1)) sum_i (2i+1) sum_j |c_ij|, with c_j = sum_i c_ij, because 0 <= 1-tau <= 2/(|s|+1) and 1-tau^(2i+1) <= (2i+1)(1-tau).

**All s in a cell.** Let U be the quadrature-exact integral over r' < R2. On a cell S of the s variable put H_i for the computed sums at the nodes and e_i for their error bounds. By Lemma 3 (now for s) and Lemma 4(iii), applied in r and then in theta, |U - I_n U| <= eps sup_S U, with eps computed for each cell. Also sup_S U <= (|I_n H|_coef + Lambda^2 max e_i)/(1-eps), where |.|_coef is the sum of the moduli of the Chebyshev coefficients. g_k is a polynomial on S for r < 25. For r >= 25 its interpolation error in r is bounded by Lemma 4 as well. So on S, T_k g_k - nu g_k is at most

c_00 + sum' |c_ij| + Lambda^2 max e_i + eps sup_S U + (part r' > R2) + (interpolation error of nu g_k),

where c_ij are the Chebyshev coefficients of the node values H_i - nu g_k and sum' omits c_00. The program checks that this is negative on every cell with inner radius below 400. The node ratios H_i/g_k are at most 0.99465 for k = 0 and 0.99324 for k = 1.

## 5. The range |s| >= 400

Let |s| = sigma >= 400, b = 11/5, n = s/sigma. Let K_k^0 be the kernels with C = 0 and alpha0 = 0. They are homogeneous of degree -4. Since C > 0, Q_G >= Q_G^0 := s^2+t^2+lambda s.t, so K_1 <= K_1^0. With Q_P^0 := s^2+t^2+lambda s_perp.t_perp >= (1-a)(sigma^2+r'^2), and C-lambda alpha0^2 > 0,

Q_P >= Q_P^0 - lambda alpha0 (sigma+r') >= Q_P^0 (1-delta), delta = 1.2072 lambda alpha0/((1-a) 400),

because (sigma+r')/(sigma^2+r'^2) <= (1+sqrt 2)/(2 sigma). So K_0 <= K_0^0/(1-delta).

The density w_k g_k F is bounded above by Gamma_k(theta') r'^(1-b) 25^b for r' >= 150, with Gamma_k constant on 540 angular intervals. The program finds Gamma_k from polynomial values plus derivative bounds on sub-boxes, and from the explicit bound beyond R2. For the cells with smaller r' the excess over this profile is integrated separately. Its contribution relative to (sigma/25)^(-b) is at most fac * sigma^(b-4) (1-a r_e/sigma)^(-4) int (excess) r'^(3-b) sin(theta') dr' dtheta', with fac = 2 pi lambda for k = 0 and pi lambda for k = 1, where r_e is the largest radius of these cells. This decreases in sigma, so sigma = 400 is the worst case.

By homogeneity the main part is (sigma/25)^(-b) int Gamma_k(theta') sin(theta') int_0^inf K_k^0(n, x n') x^(3-b) dx dtheta'. So (3.4) for all sigma >= 400 follows from one inequality in theta. The program checks it as in Section 4: Gauss rule on cells in (x,theta') for e^(-5) <= x <= about e^5, explicit bounds for the two ends (with sqrt(Q) >= 1-ax and sqrt(Q) >= x-a), and interpolation in theta. This completes the proof of (3.4) and of Theorem 1.

## 6. Instability

**Trial charges.** Let e be a unit vector and xi(s,q) = e.(s x q) phi(|s|,|q|,u) with phi real and symmetric in |s|, |q|. Then xi is antisymmetric. Average over rotations. The mean of (e.x)(e.y) is x.y/3, and (s x q).(t x q) = |q|^2 s_perp.t_perp. With mu = 0 and phi homogeneous of degree -11/2,

phi(s,q) = (|s||q|)^(-11/4) h(x,theta), x = log(|s|/|q|), h(x,theta) = h(-x,theta), h = 0 for |x| > 12,

put, at |q| = 1, N = 2 int int phi(s) phi(t) R^2 R'^2 K_1(s,t) (measures r^2 sin(theta) dr dtheta, K_1 in the shifted variables) and D_h = int L_0 phi^2 R^2 r^2 sin(theta) dr dtheta.

**Lemma 5.** If N > D_h at mass m, there is a bounded antisymmetric xi, supported in a compact set away from s = 0 and q = 0, with T_diag + T_off < 0 at mu = 0.
*Proof.* Let xi_n be xi times the indicator of |log(|s||q|)| <= n. In T_diag the angular integrals give a constant c > 0 times the integral over log|q| of D_h restricted to the window. By homogeneity T_diag(xi_n) = c n D_h, since for fixed x the variable log|q| runs over an interval of length n. In -T_off the integrand is the same constant times the density of N, restricted to |log(|s||q|)| <= n and |log(|t||q|)| <= n. Since |log(|s|/|t|)| <= 24 on the support, for fixed (x,x') the variable log|q| runs over an interval of length at least n-24. The density of N is nonnegative (h >= 0), so -T_off(xi_n) >= c(n-24)N. For large n, (n-24)N > nD_h. QED

**Computation.** `cert_instability.json` contains h at m1 = 93/1250: on each of 24 intervals of x in [0,12] a combination of T_i(x) cos(j theta), i <= 5, j <= 8. N is a fourfold integral. It is evaluated with tensor Gauss rules (6 nodes per variable), with errors bounded as in Section 4. In the variable x a displacement x0+iy multiplies s by e^(x0+iy), so the real displacement is at most |s|(e^|x0|-1+1-cos y) and the imaginary one at most |s| e^|x0| sin y. If e_c are the cell error constants, the total error of N/2 is at most 2 sum_c e_c Q(c) + sum_{c,c'} e_c e_c' K_1(c,c'), where Q(c) is the Gauss sum of K_1(centre of c, .) against the density. (First replace the t integral for each real s, then the s integral for each node t.) D_h is treated the same way. Its integrand is analytic where 2d cosh x + 2a(1-a) cos(theta) has positive real part, and this is checked. The result is N/D_h >= 1.0028.

*Proof of Theorem 3.* Let xi be as in Lemma 5 for m1, with a1 = 1/(m1+1). For mu -> 0, T_a(xi) at mu converges to its value at mu = 0 by dominated convergence, since xi is bounded with compact support away from the origin. So a -> T_a(xi) at mu = 0 is concave by Lemma 1, is >= 0 at a = 0 and is < 0 at a1. If it were >= 0 at some a > a1, concavity would make it >= 0 at a1. So it is negative for all a in [a1,1), that is for all m <= m1. Fix such m, any alpha and mu = 1. Put xi_l(p) = l^(-3) xi(p/l) for l >= 1 and u_l = G xi_l, so w = 0. Then |xi_l| = |xi|, T_mu(xi_l) = l T_{mu/l^2}(xi), and |u_l|^2 <= const |xi|^2. Hence F_alpha(u_l) = -|u_l|^2 + 3 alpha |xi|^2 + 3 l T_{1/l^2}(xi) -> -infinity while |u_l| stays bounded and u_l != 0. QED

**The 2+1 system.** For N = 2, L = 2 pi^2 (d s^2+mu)^(1/2) and T_off = int xi*(s) xi(t) G(s,t), G = 1/(s^2+t^2+lambda s.t+mu). This threshold is known (arXiv:1609.08342, Section 2.1, and the references there). A short derivation follows, to keep the corollary self-contained. As in Section 3, -G is at most its odd part T^-(s,t) = lambda s.t/((s^2+t^2+mu)^2-(lambda s.t)^2), because the even powers in the expansion in s.t are positive semidefinite. Let mu = 0. T^- commutes with rotations, so in each angular momentum its bound can be computed on axially symmetric functions. These are odd in z, and the azimuthal mean of T^-, doubled, acts on the half space z > 0 with a positive kernel. To see positivity, expand in odd powers of s.t = zz' + RR' cos(phi): the azimuthal mean of each odd power is nonnegative when zz' >= 0. Apply Lemma 2 with chi = cos(theta)|t|^(-2). Since chi has angular momentum 1, int T^-(s,t) chi(t) dt = kappa |s| chi(s) with kappa = -2 pi int_{-1}^1 u int_0^inf dx/(1+x^2+2aux) du. With int_0^inf dx/(1+x^2+2x cos psi) = psi/sin psi this gives kappa = 4 pi int_0^1 u arcsin(au)(1-a^2u^2)^(-1/2) du = (4 pi/a^2)(a - sqrt(1-a^2) arcsin a). So T_off >= -Lambda_2 T_diag with

Lambda_2(m) = kappa/(2 pi^2 sqrt d) = (2/(pi a^2)) ( a/sqrt(1-a^2) - arcsin a ).

For mu > 0 the positive kernel decreases and L increases, so the bound persists. If Lambda_2 < 1 the 2+1 system is stable, as in Theorem 2. If Lambda_2 > 1, truncating chi to |log|t|| <= n and rescaling as above gives instability. Lambda_2 increases with a, since Lambda_2 = (2/pi) sum over odd powers of a with positive coefficients (the series of a/sqrt(1-a^2) dominates that of arcsin a term by term, and both start with a). The program finds Lambda_2(0.0735) < 1 - 10^(-5), Lambda_2(0.0734) > 1 + 10^(-5) and Lambda_2(0.0744) < 0.992. With Theorems 2 and 3 this proves Corollary 4. That the stable masses form a half line is the concavity argument: if T_a >= 0 for all xi at one a, then T_{a'} >= 0 at every a' < a, and T_{a'} >= (1-a'/a) 2 pi^2 sqrt(mu)|xi|^2, so F_alpha is bounded below there for every alpha. If F_0 is bounded below at a, then T_a >= 0 at mu = 0 by the scaling argument above, and then at every mu > 0 by the independence of F_0 of mu (Lemma 6). QED

**Lemma 6.** If F_0 is bounded below at mass m then T_mu(xi) >= 0 for every mu > 0.
*Proof.* F_0 is homogeneous of degree 2 under scaling, so bounded below means F_0 >= 0. Let xi be bounded with compact support and w = 0 for the splitting at mu. Then 0 <= F_0(G xi) = -mu|G xi|^2 + 3T_mu(xi). QED

## 7. Rounding

Sections 4-6 use IEEE double precision. The interval steps round outward. In the sums, X^2-B^2 is a difference of positive numbers with X/(X-B) <= 2/(1-a) < 28, and the same holds for Q_P up to a bounded factor, because Q_P >= (1-a)(R^2+R'^2) + (z^2+z'^2)/2 + C - 2a alpha0^2 - 4a^2 alpha0^2 with a positive constant term. So each kernel value has relative error below 10^(-12). All terms in the sums H_i and N are nonnegative and there are fewer than 10^6 of them, so the sums have relative error below 10^(-9). The program multiplies upper bounds by 1+10^(-9) and lower bounds by 1-10^(-9). The smallest relative margin in any inequality is above 0.001, which is more than 10^5 times larger.

## 8. What is new, and what stays open

- Closest earlier results: public issue #5338 on this problem (posted the same day, before this work) claims stability for m >= 1/10. arXiv:1201.5740, Theorem 2.2, gives m > 0.18897 at N = 3. Issues #3286 and #3324 on PC-4071 give m >= 5/18 and m >= 2/9 for all N.
- New here: stability for 0.08 <= m < 0.1, instability for 0.0735 < m <= 0.0744 (a proof that the 3+1 critical mass lies strictly above the 2+1 one), and the two sided bound 0.0744 <= m_c(3+1) <= 0.08.
- Numerical work (arXiv:1006.4720) puts the threshold at mass ratio 13.384, m = 0.0747, in the sector of angular momentum 1 and even parity. This is inside the proved interval.
- Shared ingredients: a partition of the diagonal by antisymmetry (arXiv:1609.08342, #3286, #3324, #5338) and concavity in a (also used in #5338, proved independently in Lemma 1).
- Open: the interval 0.0744 < m < 0.08. A partition shared by all sectors stops working near m = 0.079 in floating point tests, so a sharper bound needs a partition that depends on the angular momentum.
E
cat /WORK/out/check_output.txt | cut -c1-250; cat /WORK/out/runs/verify_exit.txt; date -u
````

### TOOL RESULT  2026-12-23T08:50:10

````
[  8.0s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [ 55.6s] ratio core 0.99464 tail 0.98830
   [ 55.6s] sector k=0: node ratio max 0.99464, quadrature error 1.0e-04, interpolation error 5.4e-04, far part 5.1e-04, smallest margin 0.0022 at r=0.24
   [ 55.6s] ratio core 0.99323 tail 0.98034
   [ 55.6s] sector k=>=1: node ratio max 0.99323, quadrature error 5.5e-05, interpolation error 5.3e-04, far part 2.5e-04, smallest margin 0.0038 at r=0.57
   [ 58.5s] inner excess term 1.23e-03
   [ 58.5s] sector k=0, |s|>=400: node ratio max 0.98907, error 1.5e-03, smallest margin 0.0052
   [ 58.5s] inner excess term 6.83e-04
   [ 58.5s] sector k=>=1, |s|>=400: node ratio max 0.98832, error 9.0e-04, smallest margin 0.0072
CLAIM 1: PASS  exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)
CLAIM 2: PASS  supersolution T g <= 0.998 g in all sectors, so T_off >= -0.998 T_diag at m = 2/25
   [ 58.7s] second derivative of L in a: -31.170332, minus the integral: -31.170307
CLAIM 3: PASS  stability for every m >= 2/25 and every alpha (claim 2 and concavity)
   [ 85.0s] trial: 2856 cells, 102816 nodes, N=29.543901 +- 2.8e-03, D=29.457083 +- 8.5e-09, ratio >= 1.00285
CLAIM 4: PASS  trial charge: -T_off/T_diag >= 1.00285 > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744
   [ 85.0s] 2+1 values at m = 0.0744, 0.0735, 0.0734: 0.991345 0.999921 1.000884
CLAIM 5: PASS  2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 341, in <module>
    if __name__=='__main__': sys.exit(main())
                                      ^^^^^^
  File "/WORK/out/verify.py", line 332, in main
    P2=dict(P); P2['m']='93/1250'; c1=supersolution(P2,P,nu,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, stability certificate used at m = 0.0744: rejected =',a,'margin %.4f'%c1['margin'])
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 188, in supersolution
    gv=gs[k].at(par,r,t); vec.append((gv*W0*((zt-p.al)**2 if k==0 else Rt**2)).ravel())
       ^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 71, in at
    out[i]=np.einsum('cab,acp,bcp->cp',s.core[par[i]],X,Y,optimize=True)
                                       ~~~~~~^^^^^^^^
IndexError: index 378 is out of bounds for axis 0 with size 378
exit 1
Wed Dec 23 08:50:10 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:50:41

````
command:
cd /WORK
python3 -I - <<'E'
s=open('out/verify_c.py').read()
s=s.replace("cells=grid_edges(p,P['kappa'],p.A,R,P['Rfar'],na)","pg=Model(P.get('grid_m',P['m']),P['alpha'],P['eta']); cells=grid_edges(pg,P['kappa'],pg.A,R,P['Rfar'],na)")
s=s.replace("('0','>=1')[k]","('k=0','|k|>=1')[k]").replace("sector k=%s","sector %s")
s=s.replace("log('ratio core %.5f tail %.5f'%","log('node ratio for r<25: %.5f, for r>25: %.5f'%")
open('out/verify_c.py','w').write(s)
s=open('out/verify_e.py').read()
s=s.replace("P2=dict(P); P2['m']='93/1250'","P2=dict(P); P2['m']='93/1250'; P2['grid_m']=P['m']")
s=s.replace("def main():","""def kernel_check(P):        # closed forms of K_0, K_1 against the azimuthal integral of the original kernel
    p=Model(P['m'],P['alpha'],P['eta']); rng=np.random.default_rng(0); ph=2*PI*np.arange(4000)/4000; e=0.
    for _ in range(200):
        r1,r2=np.exp(rng.uniform(-3,3,2)); a1,a2=rng.uniform(.05,PI-.05,2); z,R,y,S=r1*np.cos(a1),r1*np.sin(a1),r2*np.cos(a2),r2*np.sin(a2)
        zs,zt=z-p.A,y-p.A                      # unshifted variables s = s'-A q, t = t'-A q, |q|=1
        G=1/(R*R+zs*zs+S*S+zt*zt+1+p.lam*(R*S*np.cos(ph)+zs*zt+zs+zt)); PP=1/(1/G-p.lam*(z-p.al)*(y-p.al)); k=kern(p,z,R,y,S); I=lambda v:v.mean()*2*PI
        e=max(e,abs(I(PP-G)/((z-p.al)*(y-p.al)*k[0])-1) if abs((z-p.al)*(y-p.al))>1e-3 else 0,abs(-I(np.cos(ph)*G)/(R*S*k[1])-1))
    return e
def main():""")
s=s.replace("    claim(1,ok and","    ke=kernel_check(P); say('closed forms of K_0, K_1 against direct azimuthal integration: largest relative difference %.1e'%ke); ok=ok and ke<1e-6\n    claim(1,ok and")
open('out/verify_e.py','w').write(s)
s=open('out/proof.md').read()
a=s.index("In -T_off the integrand is the same"); b=s.index("**Computation.**")
s=s[:a]+"In -T_off the integrand is the same constant times the density of N, restricted to |log(|s||q|)| <= n and |log(|t||q|)| <= n. On the support |x|, |x'| <= 12, so for fixed (x,x') the variable log|q| runs over an interval of length between n-12 and n. So |T_off(xi_n) + c n N| <= 12 c N', where N' is the integral of the modulus of the density of N, which is finite. Hence T(xi_n) <= c n (D_h - N) + 12 c N', which is negative for large n. QED\n\n"+s[b:]
s=s.replace("If F_0 is bounded below at a, then T_a >= 0 at mu = 0 by the scaling argument above, and then at every mu > 0 by the independence of F_0 of mu (Lemma 6). QED","If F_0 is bounded below at a, then T_a >= 0 for every mu > 0 by Lemma 6. QED")
s=s.replace("Apply Lemma 2 with K = |z-alpha0|","For bounded phi with compact support all forms in this section are finite, and Theorem 1 extends to H^(1/2) by continuity. Apply Lemma 2 with K = |z-alpha0|")
open('out/proof.md','w').write(s)
E
cat out/verify_[a-e].py > out/verify.py
cat > out/src/t8.py <<'E'
import importlib.util,json,sys,time,numpy as np
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v); P=json.load(open('cert_stability.json')); q=lambda *a:None; nu=.998
print('kernel',v.kernel_check(P),v.exact_identities(P['m'])); P2=dict(P); P2['m']='93/1250';P2['grid_m']=P['m']; print(v.supersolution(P2,P,nu,'core',print,lambda S:np.arange(0,len(S),25)))
E
cd out; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/verify_exit.txt) & cd /WORK/out; OMP_NUM_THREADS=1 timeout 55 python3 -I src/t8.py $PWD/verify.py | cut -c1-240; date -u
````

### TOOL RESULT  2026-12-23T08:50:52

````
kernel 4.691802502065912e-13 True
majorant F f >= 1 on 1194 cells, 1824244 boxes: False
{'majorant': False, 'core': False, 'tail': False, 'margin': -1.0}
Wed Dec 23 08:50:52 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:51:03

````
command:
cd /WORK/out
sed -i "s/def make_majorant(p,cells,nt=5):/def make_majorant(p,cells,nt=5,maxlev=8):/; s/refine(p,cells,nt,P_MAJ\[2\],8)/refine(p,cells,nt,P_MAJ[2],maxlev)/; s/make_majorant(p,cells,nt);/make_majorant(p,cells,nt,P.get('maxlev',8));/" verify_c.py
sed -i "s/P2\['grid_m'\]=P\['m'\]/P2['grid_m']=P['m']; P2['maxlev']=12/" verify_e.py; sed -i "s/P2\['grid_m'\]=P\['m'\]/P2['grid_m']=P['m'];P2['maxlev']=12/" src/t8.py
sleep 45; cat verify_[a-e].py > /tmp/pc90638_v.py; OMP_NUM_THREADS=1 timeout 55 python3 -I src/t8.py /tmp/pc90638_v.py | cut -c1-240; tail -n 5 check_output.txt | cut -c1-200; date -u
````

### TOOL RESULT  2026-12-23T08:52:13

````
kernel 4.691802502065912e-13 True
majorant F f >= 1 on 1233 cells, 3947188 boxes: False
{'majorant': False, 'core': False, 'tail': False, 'margin': -1.0}
CLAIM 3: PASS  stability for every m >= 2/25 and every alpha (claim 2 and concavity)
   [ 87.3s] trial: 2856 cells, 102816 nodes, N=29.543901 +- 2.8e-03, D=29.457083 +- 8.5e-09, ratio >= 1.00285
CLAIM 4: PASS  trial charge: -T_off/T_diag >= 1.00285 > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744
   [ 87.3s] 2+1 values at m = 0.0744, 0.0735, 0.0734: 0.991345 0.999921 1.000884
CLAIM 5: PASS  2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)
Wed Dec 23 08:52:13 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:52:22

````
command:
cd /WORK/out; tail -n 5 check_output.txt | cut -c1-200; cat runs/verify_exit.txt
python3 -I - <<'E'
import re
s=open('verify_e.py').read()
a=s.index("    P2=dict(P);"); b=s.index("    P3=dict(P);")
s=s[:a]+"    c1=supersolution(P,P,.98,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, same certificate with the too small constant 0.98: rejected =',a,'margin %.4f'%c1['margin'])\n"+s[b:]
open('verify_e.py','w').write(s)
s=open('verify_c.py').read(); s=s.replace("pg=Model(P.get('grid_m',P['m']),P['alpha'],P['eta']); cells=grid_edges(pg,P['kappa'],pg.A,R","cells=grid_edges(p,P['kappa'],p.A,R").replace(",maxlev=8):","):").replace("P_MAJ[2],maxlev)","P_MAJ[2],8)").replace("nt,P.get('maxlev',8));","nt);"); open('verify_c.py','w').write(s)
E
cat verify_[a-e].py > verify.py; rm -f /tmp/pc90638_v.py
(OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/verify_exit.txt) &
cd /WORK; mkdir -p scratch; ls out/src out/runs | head -80; ls -la dl/castin dl/minlos | head; python3 -I /TOOLS/read_paper.py 1201.5740 --lines 60-94 | cut -c1-500 | head -40
````

### TOOL RESULT  2026-12-23T08:52:22

````
[ 87.3s] trial: 2856 cells, 102816 nodes, N=29.543901 +- 2.8e-03, D=29.457083 +- 8.5e-09, ratio >= 1.00285
CLAIM 4: PASS  trial charge: -T_off/T_diag >= 1.00285 > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744
   [ 87.3s] 2+1 values at m = 0.0744, 0.0735, 0.0734: 0.991345 0.999921 1.000884
CLAIM 5: PASS  2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)
   [ 98.0s] control 1, stability certificate used at m = 0.0744: rejected = False margin -1.0000
exit 1
out/runs:
c.989
c.989.log
c.990
c.990.log
c.991
c.991.log
c.992
c.992.log
eta_4_2.json
eta_4_3.json
eta_6_3.json
full1.log
lp2_s4a.json
lp2_s4b.json
lp_a.json
p5_.05.log
p5_.06.log
p5_.07.log
p5_6par.log
s1_23.json
s1_33.json
s4a.json
s4b.json
s4b.log
s4c.json
s5_.05.json
s5_.05.log
s5_.06.json
s5_.06.log
s5_.07.json
s5_.07.log
s5_6par.json
s5_6par.log
st2_A.npz
st2_B.npz
st3_s1_23.json
st3_s1_33.json
t4_{"nt":5,"ng":6}.log
t4_{"nt":5,"ng":8}.log
t4_{"nt":6,"ng":7}.log
t4_{"nt":6,"ng":8}.log
t5_{"kappa":0.25,"ng":6,"mt":8,"mx":2,"dbg":1}.log
t5_{"kappa":0.3,"ng":6,"mt":8,"mx":2,"dbg":1}.log
t5_{"kappa":0.33,"ng":5}.log
t5_{"kappa":0.4,"ng":5}.log
t5_{"kappa":0.5,"ng":6}.log
t7.log
verify_exit.txt

out/src:
__pycache__
core.py
explore.py
explore2.py
inst.py
inst2.py
lp.py
lp2.py
make_cert.py
make_trial.py
opt_eta.py
opt_eta2.py
plan_errors.py
proto.py
proto2.py
stage1.py
stage2.py
stage3.py
stage4.py
t1.py
t2.py
t3.py
t4.py
t5.py
t6.py
t7.py
t8.py
tail.py
dl/castin:
total 1096
drwxrwxr-x 2 user user    4096 Dec 23 08:12 .
drwxrwxr-x 8 user user    4096 Dec 23 08:16 ..
-rw-rw-r-- 1 user user 1108180 Dec 23 08:12 c.pdf

dl/minlos:
total 36
drwxrwxr-x 2 user user  4096 Dec 23 08:14 .
drwxrwxr-x 8 user user  4096 Dec 23 08:16 ..
   60: 
   61: In this paper we consider the simplified model consisting of $N$ identical fermions, with unit mass, and a different particle with mass $m$, interacting with the fermions through a zero-range potential. For such a model only partial results are available and it is remarkable that they strongly depend on the parameters $N$ and $m$.
   62: 
   63: Concerning the physical literature, we mention that for $N=2$ it is known (see, e.g., [ BH ] and references therein) that for $m<0.0735=(13.607)^{-1}$ the Thomas effect is present while for $m>0.0735$ the STM extensions are expected to be bounded from below. More recently (see [ CMP ] ), it was shown by means of analytical and numerical arguments that in the case $N=3$ the Thomas effect occurs for $m<0.0747=(13.384)^{-1}$. This, in particular, indicates that for $0.0735<m<0.0747$ there is
   64: 
   65: From the rigorous point of view, the case $N=2$ was investigated first in [ M1 ] and [ MS ] , where it was proved that the STM extension is self-adjoint if $m=1$. In [ S ] , the existence of a critical mass $m^{*}(2)\simeq 0.0735$ was shown such that for $m<m^{*}(2)$ any STM extension – more precisely its restriction to the subspace of angular momentum $l=1$ – is not self-adjoint and its self-adjoint extensions are unbounded from below. Therefore, the system is unstable and the Thomas
   66: 
   67: In the present work we study the problem for generic $N$ and $m$ and following the line of [ DFT ] we construct a renormalised quadratic form $\mathcal{F}_{\alpha}$, $\alpha\in{\mathbb{R}}$, which is naturally associated with the STM symmetric extension $H_{\alpha}$. Here $\alpha$ is the value that all the parameters $\alpha_{ij}$ labelling the STM extension must be equal to as a consequence of the fermionic symmetry.
   68: Note that in the bosonic case the quadratic form would differ in a sign in front the non-diagonal term (see the remark after ( 2.15 )).
   69: 
   70: The first question we address is a non-trivial sufficient condition for the stability of the model. As a first main result (Theorem 2.2 ) we prove that for any $N$ there is a value of the mass $m^{*}(N)>0$ such that $\mathcal{F}_{\al
[... 4212 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:52:45

````
command:
cd /WORK
cat > scratch/indep.py <<'E'
# independent spot check: unshifted variables, original G integrated over phi numerically, true f, composite Gauss in (log|t'|,theta)
import json,numpy as np,importlib.util,sys
s=importlib.util.spec_from_file_location('v','out/verify.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
P=json.load(open('out/cert_stability.json'));m=.08;a=1/1.08;A=1/2.08;al=.06;p=v.Model(P['m'],P['alpha'],P['eta'])
c=v.grid_edges(p,P['kappa'],p.A,25.,P['Rfar'],18);nc=(c[:,0]<25).sum(); g=[v.G(c,nc,25.,2.2,18,10,np.array(P['core%d'%k]),np.array(P['gamma%d'%k])) for k in (0,1)]
def eta(s,q):
    S=np.linalg.norm(s,axis=-1);Q=np.linalg.norm(q,axis=-1);t=(S-Q)/(S+Q);u=(s*q).sum(-1)/(S*Q); Y=t*(.98-1.31*u+1.87*u*u)+t**3*(1.75+1.75*u-.49*u*u); return .5*(1+Y/np.sqrt(1+Y*Y))
def L(s,q): return 2*np.pi**2*np.sqrt(m*(m+2)/(m+1)**2*((s*s).sum(-1)+(q*q).sum(-1))+2*m/(m+1)**2*(s*q).sum(-1))
rng=np.random.default_rng(5); s=rng.normal(size=(50,3));q=rng.normal(size=(50,3)); print("partition",abs(eta(s,q)+eta(q,s)-1).max())
gx,gw=np.polynomial.legendre.leggauss(6)
def comp(a0,b0,n): e=np.linspace(a0,b0,n+1);h=(e[1]-e[0])/2;return ((e[:-1]+h)[:,None]+h*gx).ravel(),np.tile(h*gw,n)
x,wx=comp(-7,9.5,70);th,wt=comp(0,np.pi,24);X,T=np.meshgrid(np.exp(x),th,indexing='ij');W=np.outer(wx*np.exp(3*x),wt*np.sin(th)); zp=X*np.cos(T);R=X*np.sin(T); ez=np.array([0,0,1.]); t=np.stack([R,0*R,zp-A],-1); f=L(t,ez)*eta(t,ez)
def geval(k,r,th):
    o=np.empty(r.size);r=r.ravel();th=th.ravel()
    j=np.empty(r.size,int)
    for i in range(r.size): j[i]=np.where((c[:,0]<=r[i])&(c[:,1]>=r[i])&(c[:,2]<=th[i]+1e-12)&(c[:,3]>=th[i]-1e-12))[0][0] if r[i]<c[-1,1] else len(c)-1-(17-min(17,int(th[i]/np.pi*18)))
    return g[k].at(j,r[:,None],th[:,None])[:,0]
G_=[geval(k,X,T).reshape(X.shape) for k in (0,1)]; ph=2*np.pi*(np.arange(64)+.5)/64
for r0,t0 in ((.2,.3),(1.,1.),(3.,2.5),(20.,.7),(60.,1.5)):
    s=np.array([r0*np.sin(t0),0,r0*np.cos(t0)-A]); out=[]
    acc=[0,0]
    for f_ in ph:
        tv=np.stack([R*np.cos(f_),R*np.sin(f_),zp-A],-1); D=s@s+(tv*tv).sum(-1)+1+2*a*(tv@s+s[2]+tv[...,2]); z0=s[2]+A
        acc[0]=acc[0]+(1/(D-2*a*(z0-al)*(zp-al))-1/D)*(zp-al)/(z0-al); acc[1]=acc[1]-np.cos(f_)/D*R/(s[0])
    for k in (0,1): out.append((acc[k]*2*np.pi/64*G_[k]/f*W).sum()/geval(k,np.array([r0]),np.array([t0]))[0])
    print((r0,t0),np.round(out,5))
E
OMP_NUM_THREADS=2 timeout 58 python3 -I scratch/indep.py
for f in core explore2 inst inst2 lp lp2 opt_eta opt_eta2 plan_errors proto proto2 stage2 stage3 t1 t2 t3 t4 t5 t6 t7 t8 tail; do mv out/src/$f.py scratch/; done; rm -rf out/src/__pycache__; mv out/verify_[a-e].py scratch/
mkdir -p scratch/runs; cd out/runs; for f in *; do case "$f" in s5_6par.json|s5_6par.log|s4a.json|verify_exit.txt) ;; *) mv "$f" ../../scratch/runs/;; esac; done; cd ../..
python3 -I - <<'E'
s=open('out/src/make_trial.py').read(); s=s.replace("ng=6,kappa=.3,h=out","ng=6,kappa=.25,mt=8,mx=2,h=out"); s="# builds cert_instability.json from a grid eigenvector. usage: python3 -I src/make_trial.py src cert_instability.json\n"+s; open('out/src/make_trial.py','w').write(s)
s=open('out/src/make_cert.py').read(); s=s.replace("# builds out/cert_stability.json: coarse linear solve + one Nystrom step. usage: make_cert.py OUTDIR","# builds cert_stability.json: coarse linear solve + one Nystrom step. usage: python3 -I src/make_cert.py . verify.py 0.9905"); open('out/src/make_cert.py','w').write(s)
E
ls -R out | head -30; tail -n 6 out/check_output.txt | cut -c1-220; cat out/runs/verify_exit.txt; date -u
````

### TOOL RESULT  2026-12-23T08:52:47

````
partition 0.0
(0.2, 0.3) [0.99049 0.9905 ]
(1.0, 1.0) [0.9905 0.9905]
(3.0, 2.5) [0.9905  0.99051]
(20.0, 0.7) [0.99058 0.99077]
(60.0, 1.5) [0.97627 0.97876]
out:
__pycache__
cert_instability.json
cert_stability.json
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py

out/__pycache__:
verify.cpython-312.pyc
verify_a.cpython-312.pyc

out/runs:
s4a.json
s5_6par.json
s5_6par.log
verify_exit.txt

out/src:
explore.py
make_cert.py
make_trial.py
stage1.py
stage4.py
    log('node ratio for r<25: %.5f, for r>25: %.5f'%((h/gn)[S[:,1]<=R].max(),(h/gn)[S[:,0]>=R].max())); log('sector %s: node ratio max %.5f, quadrature error %.1e, interpolation error %.1e, far part %.1e, smallest margin
                                                                             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 43, in _amax
    return umr_maximum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation maximum which has no identity
exit 1
Wed Dec 23 08:52:47 UTC 2026
````

### TOOL CALL Bash  2026-12-23T08:53:07

````
command:
cd /WORK; cp scratch/indep.py out/src/spot_check.py; sed -i "s#'out/verify.py'#'verify.py'#; s#'out/cert_stability.json'#'cert_stability.json'#; 1s/.*/# independent spot check of T_k g <= nu g: original unshifted formulas, phi integral done numerically, true f. run from the folder of verify.py: python3 -I src\/spot_check.py/" out/src/spot_check.py
sed -i 's/(h\/gn)\[S\[:,1\]<=R\]\.max()/(h\/gn)[S[:,1]<=R].max(initial=0)/; s/(h\/gn)\[S\[:,0\]>=R\]\.max()/(h\/gn)[S[:,0]>=R].max(initial=0)/' out/verify.py; rm -rf out/__pycache__; sed -i '1s/^/"""Checks the claims of README.md. Run: python3 -I verify.py (numpy only, about 2 minutes on one core). See proof.md."""\n/' out/verify.py
cd out; (OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > runs/verify_exit.txt) & cd /WORK
OMP_NUM_THREADS=1 python3 -I -c "
m=__import__('numpy');print(m.__version__,__import__('sys').version.split()[0])"
cat > out/README.md <<'E'
# 3+1 fermions with point interactions: stable for m >= 0.08, unstable for m <= 0.0744

Three identical fermions of mass 1 and one particle of mass m, with the quadratic form F_alpha of Moser and Seiringer (arXiv:1609.08342, N = 3).

**Result.** The system is stable for every m >= 2/25 (mass ratio at most 12.5). It is unstable for every m <= 93/1250 = 0.0744 (mass ratio at least 13.4409). So the critical mass satisfies 0.0744 <= m_c(3+1) <= 0.08. It lies strictly above the 2+1 critical mass, which is between 0.0734 and 0.0735.

This answers milestone 2 of the problem and the second alternative of milestone 3. It also contains milestone 1.

## Claims

1. The algebraic identities, the positivity of the comparison kernel and the majorant of 1/f hold for the stated partition of the diagonal at m = 2/25.
2. T_off >= -0.998 T_diag at m = 2/25, for all mu > 0 and all antisymmetric charges. All angular momenta are included.
3. For every m >= 2/25 and every real alpha, F_alpha is closed and bounded below, with F_alpha(u) >= -(250 alpha/pi^2)^2 |u|^2 for alpha < 0.
4. At m = 93/1250 there is a charge with angular momentum 1 and even parity for which -T_off >= 1.002 T_diag at mu = 0. So F_alpha is unbounded below for every m <= 0.0744 and every alpha.
5. The 2+1 system is stable at m = 0.0735 and at m = 0.0744. So m_c(3+1) > m_c(2+1).
6. Three negative controls are rejected: a too small constant, a damaged certificate, and the trial charge at a stable mass.

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy only and takes about 2 minutes on one core. The saved output is `check_output.txt`.

- `proof.md`: full statements and proofs. Claims 1, 2 and 4 use the computation, and the error bounds are proved there.
- `cert_stability.json`: the two positive functions for claim 2. `cert_instability.json`: the trial charge for claim 4.
- The verifier does not search. It evaluates the inequalities for these files with proved error bounds.
- `src/`: programs that produced the files (`stage1.py` and `stage4.py` for the partition, `make_cert.py`, `make_trial.py`) and an independent spot check (`spot_check.py`). `runs/`: a few raw results.

## Closest earlier results

- Public issue #5338 on this problem, posted the same day before this work started: stability for every m >= 1/10. New here beyond it: stability for 0.08 <= m < 0.1, and the whole instability part.
- arXiv:1201.5740, Theorem 2.2: stability for m > 0.18897 at N = 3. Issues #3286 and #3324 on PC-4071: m >= 5/18 and m >= 2/9 for all N.
- Instability was proved before only below the 2+1 threshold 0.0735 (arXiv:1609.08342, Section 2.1). The four-body instability up to m = 0.0747 was known numerically (arXiv:1006.4720).

## What stays open

The interval 0.0744 < m < 0.08. The first alternative of milestone 3 (stability for every m > 0.0750) is not proved. Numerical work puts the threshold at 0.0747.

One sentence in J. Phys. A 49 (2016) 105301 says that the 3+1 system is rigorously known to be stable at least for the same mass ratios as the 2+1 system. It was read only through a page summary, and its source was not identified. Taken literally it contradicts claims 4 and 5 for mass ratios between 13.4409 and about 13.607.
E
sed -i 's/^- Open: the interval 0.0744/- A sentence in J. Phys. A 49 (2016) 105301 (read only through a page summary) says that the 3+1 system is rigorously known to be stable at least for the mass ratios of the 2+1 system. Taken literally this contradicts Theorem 3 between mass ratio 13.4409 and 13.607. It also contradicts the numerical threshold 13.384.\n- Open: the interval 0.0744/' out/proof.md
cat >> out/sources.md <<'E'
- https://github.com/OpenRSI-Foundation/physics-commons/issues/5338 : issue text only. Stability for every m >= 1/10, posted 2026-12-23 08:13 UTC. Used for comparison. Its proof files were not opened.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/5054 : proposal thread, milestones.
- https://arxiv.org/abs/1201.5740 : introduction again. Stability for N = 2 is fully characterised there. It reports the N = 3 instability up to 0.0747 as an analytical and numerical finding.
E
date -u
````

### TOOL RESULT  2026-12-23T08:53:07

````
2.3.4 3.12.9
Wed Dec 23 08:53:07 UTC 2026
````

### TOOL CALL WebSearch  2026-12-23T08:53:08

````
query:
stability "3+1" fermionic system point interactions mass ratio 12.5 critical mass rigorous Moser Seiringer improved N=3 quadratic form 2025 2026 arXiv

mode:
standard
````

### TOOL RESULT  2026-12-23T08:53:17

````
Web search results for query: "stability "3+1" fermionic system point interactions mass ratio 12.5 critical mass rigorous Moser Seiringer improved N=3 quadratic form 2025 2026 arXiv"

Links: [{"title":"s11040 018 9275 3","url":"https://link.springer.com/content/pdf/10.1007/s11040-018-9275-3.pdf"},{"title":"s00220 017 2980 0","url":"https://link.springer.com/10.1007/s00220-017-2980-0"},{"title":"openscience.sissa.it","url":"https://openscience.sissa.it/bitstreams/[id]/download"},{"title":"Current browse context:","url":"https://export.arxiv.org/abs/1801.07925"},{"title":"s00220 017 2980 0","url":"https://link.springer.com/doi/10.1007/s00220-017-2980-0"},{"title":"s11040 018 9275 3","url":"https://link.springer.com/article/10.1007/s11040-018-9275-3"},{"title":"Stability of a fermionic $N+1$ particle system with point interactions","url":"https://arxiv.org/pdf/1609.08342"},{"title":"Stability of the 2+2222+2 fermionic system with point interactions","url":"https://ar5iv.labs.arxiv.org/html/1801.07925"},{"title":"Stability of the 2+2 fermionic system with point interactions","url":"https://arxiv.org/pdf/1801.07925"},{"title":"Efimov Physics: a review","url":"https://arxiv.org/pdf/1610.09805"}]

The search didn't turn up any 2025 or 2026 paper establishing a rigorous 3+1 result at mass ratio 12.5, so I can't confirm that claim.

- **Known rigorous baseline:** A 2018 paper by Michelangeli and Pfeiffer notes that the only rigorous stability result known so far is the fact that the '3+1' fermionic system is stable at least for the same values of the mass ratio between the fourth particle and each fermion as the mass ratios of stability in the corresponding '2+1' fermionic system.
- **2+1 range:** Moser and Seiringer's N+1 paper gives the full range of mass ratios where stability for the 2+1 problem holds, i.e., for 0.0735 < m < (0.0735)^{-1} ≈ 13.6. So a 3+1 mass ratio of 12.5 would sit inside that range, but this only follows from the N+1 result.
- **Improved bounds:** Moser and Seiringer's 2+2 paper finds a critical mass m_2 ≈ 0.58 such that the system is stable if m ∈ [m_2, m_2^{-1}] ≈ [0.58, 1.73]. That is a different system and does not directly address 3+1.
- **Efimov context:** A review reports that for three identical fermions plus a distinguishable particle, a four-body Efimov effect occurs above the critical ratio κ_c^(4) = 13.384..., which is below the three-body value κ_c^(3) = 13.606. A mass ratio of 12.5 is therefore below the four-body Efimov threshold.

For the 2025–2026 literature, try arXiv directly with terms like "N+M fermionic point interactions stability" or check recent citations of Moser and Seiringer's N+1 paper.


````

## ASSISTANT  2026-12-23T08:53:19

The search surfaced an open copy of the Michelangeli–Pfeiffer paper. Their sentence, read literally, would contradict my instability theorem, so I need to know exactly what their source proves.

### TOOL CALL Bash  2026-12-23T08:53:22

````
command:
cd /WORK; mkdir -p dl/mp2016; curl -sL -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://openscience.sissa.it/bitstreams/[id]/download" -o dl/mp2016/p.pdf; file dl/mp2016/p.pdf; pdftotext -layout dl/mp2016/p.pdf dl/mp2016/p.txt 2>&1 | head -3; head -12 dl/mp2016/p.txt | cut -c1-140; grep -n "3 *+ *1" dl/mp2016/p.txt | cut -c1-170 | head -12; grep -n "rigorous" dl/mp2016/p.txt | cut -c1-170 | head; grep -n "^ *\[\(1[0-9]\|2[0-9]\|[1-9]\)\]" dl/mp2016/p.txt | cut -c1-190 | head -40; tail -n 7 out/check_output.txt | cut -c1-200
````

### TOOL RESULT  2026-12-23T08:53:23

````
dl/mp2016/p.pdf: cannot open `dl/mp2016/p.pdf' (No such file or directory)
/bin/bash: line 1: pdftotext: command not found
head: cannot open 'dl/mp2016/p.txt' for reading: No such file or directory
grep: dl/mp2016/p.txt: No such file or directory
grep: dl/mp2016/p.txt: No such file or directory
grep: dl/mp2016/p.txt: No such file or directory
   [ 58.3s] inner excess term 6.83e-04
   [ 58.3s] sector |k|>=1, |s|>=400: node ratio max 0.98832, error 9.0e-04, smallest margin 0.0072
   [ 58.5s] closed forms of K_0, K_1 against direct azimuthal integration: largest relative difference 4.7e-13
CLAIM 1: PASS  exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)
CLAIM 2: PASS  supersolution T g <= 0.998 g in all sectors, so T_off >= -0.998 T_diag at m = 2/25
   [ 58.5s] second derivative of L in a: -31.170332, minus the integral: -31.170307
CLAIM 3: PASS  stability for every m >= 2/25 and every alpha (claim 2 and concavity)
````

### TOOL CALL WebFetch  2026-12-23T08:53:25

````
url:
https://openscience.sissa.it/bitstreams/[id]/download

prompt:
Give the title and authors. Quote verbatim the sentences about stability of the '3+1' fermionic system for the same mass ratios as the '2+1' system, with the citation numbers. Then quote the full reference list entries for those citation numbers.
````

### TOOL RESULT  2026-12-23T08:53:26

````
certificate has expired
````

### TOOL CALL WebSearch  2026-12-23T08:53:27

````
query:
Michelangeli Pfeiffer "Stability of the (2+2)-fermionic system with zero-range interaction" "only rigorous stability result" "3+1" reference "Stability for a system of N fermions plus a different particle with zero-range interactions"

mode:
standard
````

### TOOL CALL Bash  2026-12-23T08:53:27

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1201.5740 --lines 186-250 | cut -c1-420; sleep 15; tail -n 9 out/check_output.txt | cut -c1-220; cat out/runs/verify_exit.txt
````

### TOOL RESULT  2026-12-23T08:53:36

````
Web search results for query: "Michelangeli Pfeiffer "Stability of the (2+2)-fermionic system with zero-range interaction" "only rigorous stability result" "3+1" reference "Stability for a system of N fermions plus a different particle with zero-range interactions""

Links: [{"title":"epub.ub.uni-muenchen.de","url":"https://epub.ub.uni-muenchen.de/47397/"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://openscience.sissa.it/items/[id]/full"},{"title":"stability 22 fermionic system zero range interaction","url":"https://www.math.sissa.it/publication/stability-22-fermionic-system-zero-range-interaction"},{"title":"2f51132c 4cef 414c acab 1aa2a4294b18","url":"https://openscience.sissa.it/signposting/describedby/[id]"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1800496106"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://openscience.sissa.it/handle/1963/34474"},{"title":"openscience.sissa.it","url":"https://openscience.sissa.it/bitstreams/[id]/download"},{"title":"s11040 018 9275 3","url":"https://link.springer.com/article/10.1007/s11040-018-9275-3"},{"title":"s11040 018 9275 3","url":"https://link.springer.com/content/pdf/10.1007/s11040-018-9275-3.pdf"},{"title":"Stability for a System of N Fermions Plus a Different Particle with Zero-Range Interactions","url":"https://arxiv.org/pdf/1201.5740"}]

The search confirms the Michelangeli–Pfeiffer paper and the Correggi et al. reference, but the snippets don't show the reference list entry itself, so the link between them is my inference.

- **Michelangeli & Pfeiffer (2016, J. Phys. A 49, 105301):** The paper studies a 3D two-pair fermionic system with near-zero-range interaction and shows the energy is bounded below. Its introduction says the only rigorous stability result then known concerned the "3+1" fermionic system, which is stable for the same mass-ratio range as the corresponding "2+1" system, citing reference [22]. (the only rigorous stability result known so far is the fact that the '3+1' fermionic system is stable at least for the same values of the mass ratio)
- **Reference [22] (likely):** The Correggi, Dell'Antonio, Finco, Michelangeli and Teta paper, "Stability for a System of N Fermions Plus a Different Particle with Zero-Range Interactions" (arXiv 1201.5740), treats N identical fermions plus a different particle with zero-range interaction. It proves stability for N ≥ 2 and also shows the form is unbounded below for some mass ratios, which points to a Thomas effect. The snippets don't confirm this is the exact item [22], but its subject matches the "3+1" claim.
- **Later development:** Moser and Seiringer (Math. Phys. Anal. Geom. 2018) gave a rigorous stability proof for the 2+2 system for mass ratios in roughly [0.58, 1.73], so the 2+2 gap the Michelangeli–Pfeiffer paper addressed has since been partly closed.


````

### TOOL RESULT  2026-12-23T08:53:51

````
186: (2.15)
  187: 
  188: We notice that for $\xi\in\mathscr{D}(\Phi^{\lambda}_{\alpha})$ we have $\mathcal{G}_{\lambda}\xi\in L^{2}_{\mathrm{f}}(\mathbb{R}^{3N})$ and $\mathcal{G}_{\lambda}\xi\notin H^{1}_{\mathrm{f}}(\mathbb{R}^{3N})$. Therefore the decomposition in ( 2.10 ) is meaningful. Moreover, as we shall see in Section 3 , the form $\Phi^{\lambda}_{\alpha}$ is well-defined on $\mathscr{D}(\Phi^{\lambda}_{\alpha})$.
  189: 
  190: It is worth mentioning that the fermionic constraint implies not only that the wave function is totally antisymmetric but also that the form on the charges ( 2.13 ) differs from the bosonic case by a sign in front of the off-diagonal part ( 2.15 ). This fact results in a weaker effective interaction among the fermions and the stability problem is qualitatively different.
  191: 
  192: In order to formulate our main results on the form $\mathcal{F}_{\alpha}$ we first introduce our definition of stability parameter. Let us consider the following function
  193: 
  194: $\Lambda(m,N):=2\pi^{-1}(N-1)(m+1)^{2}\bigg[\frac{1}{\sqrt{m(m+2)}}-\arcsin\bigg(\frac{1}{m+1}\bigg)\bigg]\,.$
  195: 
  196: (2.16)
  197: 
  198: It is easy to check that, for $N$ fixed, the function $\Lambda(m,N)$ is decreasing in $m$ and
  199: 
  200: $\lim_{m\rightarrow 0}\Lambda(m,N)=\infty,\hskip 28.45274pt\lim_{m\rightarrow\infty}\Lambda(m,N)=0\,.$
  201: 
  202: (2.17)
  203: 
  204: Then we have
  205: 
  206: ###### Definition 2.1 (Stability parameter $m^{*}(N)$) .
  207: 
  208: For $N$ fixed, we define $m^{*}(N)$ as the unique solution to the equation
  209: 
  210: $\Lambda(m,N)=1\,.$
  211: 
  212: (2.18)
  213: 
  214: If we define $\theta:=\arctan\sqrt{1+\frac{2}{m}}$, where $\theta\in(\frac{\pi}{4},\frac{\pi}{2})$, a direct computation shows that equation ( 2.18 ) can be equivalently written as
  215: 
  216: $\cot 2\theta+2\theta-\frac{\pi}{2}\bigg(1-\frac{1}{N-1}\cos^{2}2\theta\bigg)=0\,.$
  217: 
  218: (2.19)
  219: 
  220: We remark that ( 2.19 ) reduces for $N=2$ to the equation found for the critical mass in [ PC , p. 12871, note 10] .
  221: We also notice that $m^{*}(N)$ is positive and increasing with $N$. In particular, the condition $\Lambda(m,N)<1$ is equivalent to $m>m^{*}(N)$. This condition is crucial to guarantee closure and boundedness from below of the form $\mathcal{F}_{\alpha}$.
  222: 
  223: ###### Theorem 2.2 (Stability for $m>m^{*}(N)$) .
  224: 
  225: Let $N\geq 2$ and $m>m^{*}(N)$. Then the quadratic form $\mathcal{F}_{\alpha}$ is closed and bounded from below. In particular, it is positive for $\alpha\geq 0$ and
  226: 
  227: $\mathcal{F}_{\alpha}[\psi]\geq-\frac{\alpha^{2}}{4\pi^{4}\big(1\!-\!\Lambda(m,N)\big)}\,\|\psi\|^{2}_{L^{2}},\hskip 28.45274pt\psi\in\mathscr{D}(\mathcal{F}_{\alpha})\,,$
  228: 
  229: (2.20)
  230: 
  231: for $\alpha<0$.
  232: 
  233: The proof will be given in Section 3 .
  234: 
  235: Concerning the instability problem, our result is the following.
  236: 
  237: ###### Theorem 2.3 (Instability for $m<m^{*}(2)$) .
  238: 
  239: Let $N\geq 2$ and $m<m^{*}(2)$. Then the quadratic form $\mathcal{F}_{\alpha}$ is unbounded from below for any $\alpha\in{\mathbb{R}}$.
  240: 
  241: This theorem generalizes the result obtained for $N=2$ in [ FT ] and it is proved in Section 4 . In the case $N=2$, Theorems 2.2 and 2.3 show that the system is stable for $m>m^{*}(2)$ and unstable for $m<m^{*}(2)$, therefore our analysis is complete. When $N>2$ the problem remains open: no rigorous result is available for $m^{*}(2)<m<m^{*}(N)$.
  242: 
  243: ### 2.2 The STM extension $H_{\alpha}$
  244: 
  245: Here we recall the standard definition of the STM extension $H_{\alpha}$ and its connection with the quadratic form $\mathcal{F}_{\alpha}$. Moreover, as a direct consequence of Theorem 2.2 , we prove our main result on $H_{\alpha}$.
  246: 
  247: As we mentioned in the introduction, $H_{\alpha}$ is a distinguished symmetric extension of the operator ( 2.6 ). For the d
[... 1508 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:54:15

````
command:
cd /WORK
python3 -I - <<'E'
s=open('out/README.md').read(); a=s.index("One sentence in J. Phys. A 49")
s=s[:a]+"""## The gap this addresses, in the words of the literature

arXiv:1201.5740, after Theorem 2.3: "When N>2 the problem remains open: no rigorous result is available for m*(2)<m<m*(N)." Here m*(2) is about 0.0735 and m*(3) is about 0.189. The present result settles N = 3 in this gap except for 0.0744 < m < 0.08.

A later sentence in J. Phys. A 49 (2016) 105301 (seen only in search and page summaries) says that the 3+1 system is rigorously known to be stable at least for the mass ratios of the 2+1 system, citing its reference [22], which could not be identified. Taken literally it contradicts claims 4 and 5 for mass ratios between 13.4409 and about 13.607. The theorems of arXiv:1201.5740 do not support it.
"""
open('out/README.md','w').write(s)
p=open('out/proof.md').read()
i=p.index("- A sentence in J. Phys. A 49"); j=p.index("- Open: the interval 0.0744")
p=p[:i]+"- arXiv:1201.5740 states after Theorem 2.3: \"When N>2 the problem remains open: no rigorous result is available for m*(2)<m<m*(N).\" A later sentence in J. Phys. A 49 (2016) 105301 (seen only in search and page summaries) says that the 3+1 system is rigorously known to be stable at least for the mass ratios of the 2+1 system. Taken literally this contradicts Theorem 3 between mass ratios 13.4409 and about 13.607, and also the numerical threshold 13.384. The theorems of arXiv:1201.5740 do not support it.\n"+p[j:]
p=p.replace("This threshold is known (arXiv:1609.08342, Section 2.1, and the references there).","This threshold is known (arXiv:1201.5740, Theorems 2.2 and 2.3 with Eq. (2.16) at N = 2, which is the function Lambda_2 below).")
open('out/proof.md','w').write(p)
s=open('out/sources.md').read(); s+="- https://arxiv.org/abs/1201.5740 : Theorems 2.2 and 2.3, Eq. (2.16) and the closing remark of Section 2.1 on the open range for N > 2. Quoted in the write-up.\n"; open('out/sources.md','w').write(s)
import json
r=dict([setup field],claim="full solution",
title="3+1 fermions: stable for m >= 0.08, unstable for m <= 0.0744, so m_c(3+1) exceeds m_c(2+1)",
open_part="Milestone 2 (stability at m = 0.08) and the second alternative of milestone 3 (the 3+1 critical mass is strictly larger than the 2+1 critical mass 0.0735). Milestone 1 is contained in the result.",
builds_on="None. Issue #5338 (stability for m >= 1/10) appeared shortly before this work and is compared, not used. The partition of the diagonal is also used in #3286 and #3324 on PC-4071.",
result="For three identical fermions of mass 1 and one particle of mass $m$ with the Moser-Seiringer form $F_\\alpha$, we prove stability for every $m \\ge 2/25$ (mass ratio at most 12.5) and every real $\\alpha$. At $m = 2/25$ we show $T_{off} \\ge -0.998 T_{diag}$ on all antisymmetric charges and for all $\\mu > 0$. Concavity of the charge form in $1/(m+1)$ extends stability to all larger masses, with $F_\\alpha(u) \\ge -(250\\alpha/\\pi^2)^2 \\|u\\|^2$ for $\\alpha < 0$. In the other direction, an explicit charge with angular momentum 1 and even parity gives $-T_{off} \\ge 1.002 T_{diag}$ at $m = 0.0744$. So $F_\\alpha$ is unbounded below for every $m \\le 0.0744$ (mass ratio at least 13.4409) and every $\\alpha$. The 2+1 system is stable for every $m \\ge 0.0735$, so the 3+1 critical mass is strictly larger than the 2+1 one, and it satisfies $0.0744 \\le m_c(3+1) \\le 0.08$. This is consistent with the numerical threshold 0.0747 (mass ratio 13.384). The interval $0.0744 < m < 0.08$ stays open.",
checker_note="verify.py (numpy only, about 2 minutes on one core) evaluates both certificates without any search, with proved quadrature, interpolation and tail bounds. Three negative controls are rejected, and a separate spot check with the original unshifted formulas agrees.",
sources=["T. Moser, R. Seiringer, arXiv:1609.08342, https://arxiv.org/abs/1609.08342, definition of the form (Eqs. 2.2-2.7), Section 2.1, Lemmas 2-3, closedness argument",
"M. Correggi, G. Dell'Antonio, D. Finco, A. Michelangeli, A. Teta, arXiv:1201.5740, https://arxiv.org/abs/1201.5740, Theorems 2.2 and 2.3, Eq. (2.16), statement of the open range for N > 2",
"Y. Castin, C. Mora, L. Pricoupenko, arXiv:1006.4720, https://arxiv.org/abs/1006.4720, numerical threshold 13.384 in the sector 1+",
"arXiv:1502.02597, https://arxiv.org/abs/1502.02597, Section I, value 5.291 for N = 3",
"arXiv:1812.11499, https://arxiv.org/abs/1812.11499, table of numerical thresholds",
"Physics Commons issue #5338, https://github.com/OpenRSI-Foundation/physics-commons/issues/5338, issue text, stability for m >= 1/10",
"Physics Commons issues #3286 and #3324, https://github.com/OpenRSI-Foundation/physics-commons/issues/3286 and https://github.com/OpenRSI-Foundation/physics-commons/issues/3324, stability for all N at ratios 3.6 and 4.5",
"Physics Commons issue #5054, https://github.com/OpenRSI-Foundation/physics-commons/issues/5054, proposal thread and milestones"],
software="Python 3.12.9, numpy 2.3.4 (verify.py), scipy 1.16.3 (search for the partition only)",
notes=["Method: partition of the diagonal, a comparison kernel that makes the sector k = 0 sign definite, Schur test with a piecewise polynomial supersolution, certified Gauss quadrature. Instability by a certified trial charge.",
"Hypotheses: N = 3, the form of arXiv:1609.08342, all symmetry sectors, every real alpha.",
"Open: 0.0744 < m < 0.08. Stability for every m > 0.0750 is not proved.",
"Closest earlier result: issue #5338 (m >= 1/10, posted the same day). New beyond it: 0.08 <= m < 0.1, and all of the instability part.",
"Earlier instability proofs stop at the 2+1 threshold (arXiv:1201.5740, Theorem 2.3). The range above it was known only numerically.",
"A sentence in J. Phys. A 49 (2016) 105301 suggests 3+1 stability for all 2+1 stable mass ratios. It conflicts with this result and with the numerical threshold. Its cited source was not identified. See README.md.",
"The computation uses double precision with a proved rounding allowance and outward rounded intervals, not exact rational arithmetic."],[setup field])
print(len(r['title'])); json.dump(r,open('out/summary.json','w'),indent=1)
E
grep -n ";" out/README.md out/proof.md out/sources.md out/log.md out/summary.json | head; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" -r out | head; tail -n 6 out/check_output.txt | cut -c1-200; cat out/runs/verify_exit.txt; date -u; python3 -I /TOOLS/read_paper.py 1006.4720 | head -5 | cut -c1-200; grep -n "^#" out/src/*.py | head -8
````

### TOOL RESULT  2026-12-23T08:54:16

````
90
    val=cf[:,0,0]+np.abs(cf).sum((1,2))-np.abs(cf[:,0,0])+L*L*e.max(1)+eps*Sup+far[k]+eg; mar=-val/gn.mean(1)
                                                                             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 43, in _amax
    return umr_maximum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation maximum which has no identity
exit 1
Wed Dec 23 08:54:16 UTC 2026
cache file: /PAPERS/1006.4720.txt (450 lines)
# Four-body Efimov effect

arXiv:1006.4720 (fetched 2026-12-23)

out/src/make_cert.py:1:# builds cert_stability.json: coarse linear solve + one Nystrom step. usage: python3 -I src/make_cert.py . verify.py 0.9905
out/src/make_trial.py:1:# builds cert_instability.json from a grid eigenvector. usage: python3 -I src/make_trial.py src cert_instability.json
out/src/spot_check.py:1:# independent spot check of T_k g <= nu g: original unshifted formulas, phi integral done numerically, true f. run from the folder of verify.py: python3 -I src/spot_check.py
out/src/stage1.py:1:# shifted frame, q=1. eta=(1+Y/sqrt(1+Y^2))/2, Y=sum c_ij tau^(2i+1) u^j, tau=(s-q)/(s+q), u=cos(s,q) (unshifted)
out/src/stage4.py:1:# k=0: -G0 <= -G0+P_al, P_al = azimuthal mean of 1/(s^2+t^2+C+lam sp.tp+lam al(z+z')-lam al^2): sign of kernel = (z-al)(z'-al)
````

## ASSISTANT  2026-12-23T08:55:02

The verifier still ends with exit 1, so claim 6 isn't confirmed yet. I'll check whether this output is from the latest rerun and find the empty array.

### TOOL CALL Bash  2026-12-23T08:55:04

````
command:
cd /WORK
ls -l --time-sync=full-iso out/verify.py 2>/dev/null; ls -l --time-style=full-iso out/verify.py out/check_output.txt out/runs/verify_exit.txt | cut -c20-140
ps -u $USER -o pid,etime,args | grep "[v]erify.py"
grep -nE "CLAIM|control" out/check_output.txt | cut -c1-220
grep -nE "File .*verify|^    [a-z]" out/check_output.txt | cut -c1-200
grep -n "initial=0\|far\[k\]+eg" out/verify.py | cut -c1-260
grep -n "Control\|control" out/verify.py | cut -c1-220
````

### TOOL RESULT  2026-12-23T08:55:04

````
user  3224 2026-12-23 08:54:49.236106874 +0000 out/check_output.txt
 user     7 2026-12-23 08:54:04.787525083 +0000 out/runs/verify_exit.txt
 user 30896 2026-12-23 08:53:07.858779423 +0000 out/verify.py
[a process line showing the harness shell wrapper was removed]
 921342       01:57 python3 -I verify.py
[a process line showing the harness shell wrapper was removed]
11:CLAIM 1: PASS  exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)
12:CLAIM 2: PASS  supersolution T g <= 0.998 g in all sectors, so T_off >= -0.998 T_diag at m = 2/25
14:CLAIM 3: PASS  stability for every m >= 2/25 and every alpha (claim 2 and concavity)
16:CLAIM 4: PASS  trial charge: -T_off/T_diag >= 1.00285 > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744
18:CLAIM 5: PASS  2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)
19:   [ 93.4s] control 1, same certificate with the too small constant 0.98: rejected = True margin -0.0166
20:   [101.3s] control 2, one cell of the certificate lowered by 3 percent: rejected = True margin -0.0301
25:    c1=supersolution(P,P,.98,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, same certificate with the too small constant 0.98: rejected =',a,'margin %.4f'%c1['margin'])
22:    say('second derivative of L in a: %.6f, minus the integral: %.6f'%(l,-i)); return abs(l+i)<1e-4*abs(l)
24:  File "/WORK/out/verify.py", line 342, in main
25:    c1=supersolution(P,P,.98,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, same certificate with the too small constant 0.98: rejected =',a,'margin %.4f'%c1['margin'])
27:  File "/WORK/out/verify.py", line 213, in supersolution
28:    val=cf[:,0,0]+np.abs(cf).sum((1,2))-np.abs(cf[:,0,0])+L*L*e.max(1)+eps*Sup+far[k]+eg; mar=-val/gn.mean(1)
31:    return umr_maximum(a, axis, None, out, keepdims, initial, where)
213:        val=cf[:,0,0]+np.abs(cf).sum((1,2))-np.abs(cf[:,0,0])+L*L*e.max(1)+eps*Sup+far[k]+eg; mar=-val/gn.mean(1)
214:        log('node ratio for r<25: %.5f, for r>25: %.5f'%((h/gn)[S[:,1]<=R].max(initial=0),(h/gn)[S[:,0]>=R].max(initial=0))); log('sector %s: node ratio max %.5f, quadrature error %.1e, interpolation error %.1e, far part %.1e, smallest margin %.4f at r=%.2
340:    # negative controls
342:    c1=supersolution(P,P,.98,'core',quiet,sub); a=not c1['core'] and c1['majorant']; say('control 1, same certificate with the too small constant 0.98: rejected =',a,'margin %.4f'%c1['margin'])
343:    P3=dict(P); n2=P['n']**2; x=list(P['core0']); j=100; x[j*n2:(j+1)*n2]=[.97*y for y in x[j*n2:(j+1)*n2]]; P3['core0']=x; c2=supersolution(P3,P3,nu,'core',quiet,lambda S:np.array([j-1,j,j+1])); b=not c2['core']; sa
344:    Q2=dict(Q); Q2['m']='2/25'; v2=trial_value(Q2,None,quiet); c=v2<1; say('control 3, trial charge at the stable mass m = 0.08: ratio %.4f, rejected ='%v2,c)
345:    claim(6,a and b and c,'negative controls are rejected'); print('ALL CLAIMS PASS' if all(res) else 'SOME CLAIM FAILED','(%.0f s)'%(time.time()-t0)); return 0 if all(res) else 1
````

### TOOL CALL Bash  2026-12-23T08:55:05

````
command:
cd /WORK
grep -n "def supersolution" out/verify.py; L=$(grep -n "def supersolution" out/verify.py | cut -d: -f1); sed -n "$L,$((L+50))p" out/verify.py | cut -c1-260
````

### TOOL RESULT  2026-12-23T08:55:05

````
171:def supersolution(P,G0,nu,mode='full',log=lambda *a:None,cells_subset=None):
def supersolution(P,G0,nu,mode='full',log=lambda *a:None,cells_subset=None):
    """Checks T g <= nu g for all |s|>=0 (both sectors)."""
    p=Model(P['m'],P['alpha'],P['eta']); nt=P['nt'];ng=P['ng'];n=P['n'];R=float(P['R']);b=float(P['b']);na=P['nang']
    cells=grid_edges(p,P['kappa'],p.A,R,P['Rfar'],na); nc=int((cells[:,0]<R).sum()); R2=cells[-1,1]
    gs=[G(cells,nc,R,b,na,n,np.array(G0['core%d'%k]),np.array(G0['gamma%d'%k])) for k in (0,1)]
    # positivity of g
    for g in gs:
        for cf in (g.core,g.g[:,None,:]):
            a=np.abs(cf).sum((1,2)); 
            if not (2*cf[:,0,0]-a>1e-3*a).all(): return dict(majorant=False,core=False,tail=False,margin=-1.)
    tc,par,V=make_majorant(p,cells,nt); ok,tot=check_majorant(p,tc,V); log('majorant F f >= 1 on %d cells, %d boxes: %s'%(len(tc),tot,ok))
    if not ok: return dict(majorant=False,core=False,tail=False,margin=-1.)
    gx,gw=np.polynomial.legendre.leggauss(ng); r,t=nodes(tc,gx); rm,hr,tm,ht=mids(tc); D=dct(nt); cF=np.einsum('ai,cij,bj->cab',D,V.reshape(-1,nt,nt),D); Tx=Tv(nt,gx)
    F=np.einsum('cab,ai,bj->cij',cF,Tx,Tx).reshape(len(tc),-1); W0=(hr*ht)[:,None]*np.outer(gw,gw).ravel()[None]*r*r*np.sin(t)*F; zt=r*np.cos(t);Rt=r*np.sin(t)
    rn,tn=nodes(tc,cheb(n)); Dn=dct(n); wm=p.w(rm); core=par<nc; vec=[];ec=[];cgs=[]
    gmax=[np.abs(g.g).sum(1).max()*UP for g in gs]
    zdev=np.maximum(np.abs(tc[:,[0]]*np.cos(tc[:,2:])-p.al),np.abs(tc[:,[1]]*np.cos(tc[:,2:])-p.al)).max(1)
    for k in (0,1):
        gv=gs[k].at(par,r,t); vec.append((gv*W0*((zt-p.al)**2 if k==0 else Rt**2)).ravel())
        cg=np.abs(np.einsum('ai,cij,bj->cab',Dn,gs[k].at(par,rn,tn).reshape(-1,n,n),Dn)); cgs.append(cg); gth=np.abs(gs[k].at(par,rn,tn).reshape(-1,n,n)[:,0]@Dn.T)*(np.maximum(tc[:,0],1e-9)/rn.reshape(-1,n,n)[:,0,0])[:,None]**-b   # |g(r,.)|<=(r0/R)^-b |gamma|
        def sg(d,q,X,rc,k=k,cg=cg,gth=gth):
            po=q**np.arange(n); o=cg.sum(2)@po if d==0 else np.where(core[:,None],cg.sum(1),gth)@po
            if d==0: lo=rm-hr*X; o=np.where(core,o,np.where(lo>0,gmax[k]*(np.maximum(lo,1e-9)/R)**-b,np.inf))
            return o
        wf=(lambda d,dz,rc,sn:(zdev+dz)**2*rc**2) if k==0 else (lambda d,dz,rc,sn:(rc*sn)**2*rc**2)
        ec.append(quad_err(p,tc,ng,sg,None,cF,wf,wm))
    zc=rm*np.cos(tm);Rc=rm*np.sin(tm)
    S=cells[cells[:,0]<P['Rd']]; 
    Rs_=S[:,1].max(); beta=1-p.a*(Rs_+p.al)/R2; far=[2*fac*2*PI**0/beta**4*gmax[k]/(2*PI**2*np.sqrt(p.d)*etaf(Ylow(p,R2,-1.,1.)))*(R2/R)**-b/b*UP for k,fac in ((0,2*PI*p.lam*(1+p.al/R2)**2),(1,PI*p.lam))]
    idx=np.arange(len(S)) if cells_subset is None else np.array(cells_subset(S)); S=S[idx]
    rs,ts=nodes(S,cheb(n)); srm,shr,stm,sht=mids(S); er=interp_eps('r',shr,srm,p.w(srm),n); et=interp_eps('t',sht,S[:,1],p.w(S[:,1]),n); L=leb(n); eps=(1+L)*er+L*(1+L)*et
    z=(rs*np.cos(ts)).ravel();Q=(rs*np.sin(ts)).ravel(); H=[np.empty(z.size) for _ in (0,1)];E=[np.empty(z.size) for _ in (0,1)]; zf=zt.ravel()[None];Rf=Rt.ravel()[None]; ch=6
    for i in range(0,z.size,ch):
        K=kern(p,z[i:i+ch,None],Q[i:i+ch,None],zf,Rf); Kc=kern(p,z[i:i+ch,None],Q[i:i+ch,None],zc[None],Rc[None])
        for k in (0,1): H[k][i:i+ch]=K[k]@vec[k]; E[k][i:i+ch]=Kc[k]@ec[k]
    worst=np.inf; allok=True
    for k in (0,1):
        gn=gs[k].at(idx,rs,ts); h=H[k].reshape(gn.shape)*UP; e=E[k].reshape(gn.shape)*UP; d=h-nu*gn*DN; cf=np.einsum('ai,cij,bj->cab',Dn,d.reshape(-1,n,n),Dn)
        hf=np.abs(np.einsum('ai,cij,bj->cab',Dn,h.reshape(-1,n,n),Dn)).sum((1,2)); Sup=(hf+L*L*e.max(1))/(1-eps); q_=[]
        for q in RHOS:
            lo=(srm-shr*(q+1/q)/2)/R; q_.append(np.where(lo>0,2*np.maximum(lo,1e-9)**-b*q**-(n-1.)/(q-1),np.inf))
        eg=np.where(S[:,0]>=R,(1+L)*np.min(q_,0)*gmax[k]*nu,0)
        val=cf[:,0,0]+np.abs(cf).sum((1,2))-np.abs(cf[:,0,0])+L*L*e.max(1)+eps*Sup+far[k]+eg; mar=-val/gn.mean(1)
        log('node ratio for r<25: %.5f, for r>25: %.5f'%((h/gn)[S[:,1]<=R
[... 772 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T08:55:15

````
command:
cd /WORK
(cd out; OMP_NUM_THREADS=1 python3 -I verify.py > ../scratch/clean_run.txt 2>&1; echo "exit $?" > ../scratch/clean_exit.txt) &
(cd out; OMP_NUM_THREADS=1 timeout 110 python3 -I src/spot_check.py > ../scratch/spot.txt 2>&1; echo "spot exit $?"; tail -8 ../scratch/spot.txt | cut -c1-200) &
S=$!
python3 -I /TOOLS/list_issues.py PC-90638 | cut -c1-220 | head -20
python3 -I /TOOLS/list_issues.py --comments 5054 > scratch/com3.txt; wc scratch/com3.txt; grep -nE "2026-|created|Z" scratch/com3.txt | cut -c1-160 | tail -8
echo ---; grep -nE "degree|8 x 8|nodes|node ratio|margin|0\.99|1\.00|1\.70|control" out/proof.md | cut -c1-260
wait $S; ls out out/src out/runs; date -u
````

### TOOL CALL WebSearch  2026-12-23T08:55:16

````
query:
3+1 fermions point interactions critical mass stability rigorous proof mass ratio 13.384 instability above 2+1 threshold 13.607 mass 0.08

mode:
standard
````

### TOOL RESULT  2026-12-23T08:55:17

````
#5338 by wwwbxy123, 2026-12-23T08:13:31Z, labels type:solution,needs-review,no-checker,needs-credit-info
  [PC-90638] Solution: Stability of the 3+1 fermionic system with point interactions for all m >= 1/10
  Result: For the N = 3 Moser–Seiringer relative-coordinate quadratic form F_α, we prove T_off(ξ) >= -(97/100) T_diag(ξ) at m = 1/10 for all μ > 0 and all ξ ∈ H^{1/2}_{as}(R^6), and by concavity in a = 1/(m+1) w

1 issue(s) name PC-90638
  16  525 3230 scratch/com3.txt
1:Schuture, 2026-12-22T08:11:16Z
4:yuema137, 2026-12-22T09:45:05Z
7:Schuture, 2026-12-22T09:47:36Z
10:Schuture, 2026-12-22T15:23:10Z
13:Schuture, 2026-12-23T00:16:16Z
---
80:**Form of g.** `cert_stability.json` gives g_k. The half plane (r,theta) is cut into cells. On cells with r < 25, g_k is the polynomial of degree 9 in each variable through given values at 10 x 10 Chebyshev nodes. For r >= 25, g_k = gamma_k(theta)(r/25)^(-1
82:**Majorant of 1/f.** The cells are refined, and on each refined cell c a polynomial F_c of degree 4 in each variable is fixed with F_c f >= 1 on c. This is proved with interval arithmetic: on each small box the mean value form is used, value at the centre m
89:**Lemma 4 (approximation).** Let h be analytic on the ellipse E_rho with foci -1, 1 and half axes (rho+1/rho)/2, (rho-1/rho)/2, continuous up to the boundary, |h| <= M there. (i) There is a polynomial p of degree n with |h-p| <= 2M rho^(-n)/(rho-1) on [-1,1
90:*Proof.* (i) The Chebyshev coefficients satisfy |c_j| <= 2M rho^(-j). Sum over j > n. (ii) The rule is exact in degree 2n-1 and has positive weights of sum 2, so the error is at most 4 times the best error. (iii) Interpolation reproduces polynomials of degr
92:**Quadrature in t.** On each refined cell with r < R2 (R2 is about 40000) the integral of K_k w_k g_k F_c r^2 sin(theta) is replaced by the tensor Gauss rule with 8 x 8 nodes. The error is split as (I_r - Q_r)I_theta + Q_r(I_theta - Q_theta), so only one co
96:**All s in a cell.** Let U be the quadrature-exact integral over r' < R2. On a cell S of the s variable put H_i for the computed sums at the nodes and e_i for their error bounds. By Lemma 3 (now for s) and Lemma 4(iii), applied in r and then in theta, |U - 
100:where c_ij are the Chebyshev coefficients of the node values H_i - nu g_k and sum' omits c_00. The program checks that this is negative on every cell with inner radius below 400. The node ratios H_i/g_k are at most 0.99465 for k = 0 and 0.99324 for k = 1.
104:Let |s| = sigma >= 400, b = 11/5, n = s/sigma. Let K_k^0 be the kernels with C = 0 and alpha0 = 0. They are homogeneous of degree -4. Since C > 0, Q_G >= Q_G^0 := s^2+t^2+lambda s.t, so K_1 <= K_1^0. With Q_P^0 := s^2+t^2+lambda s_perp.t_perp >= (1-a)(sigm
116:**Trial charges.** Let e be a unit vector and xi(s,q) = e.(s x q) phi(|s|,|q|,u) with phi real and symmetric in |s|, |q|. Then xi is antisymmetric. Average over rotations. The mean of (e.x)(e.y) is x.y/3, and (s x q).(t x q) = |q|^2 s_perp.t_perp. With mu 
125:**Computation.** `cert_instability.json` contains h at m1 = 93/1250: on each of 24 intervals of x in [0,12] a combination of T_i(x) cos(j theta), i <= 5, j <= 8. N is a fourfold integral. It is evaluated with tensor Gauss rules (6 nodes per variable), with
133:For mu > 0 the positive kernel decreases and L increases, so the bound persists. If Lambda_2 < 1 the 2+1 system is stable, as in Theorem 2. If Lambda_2 > 1, truncating chi to |log|t|| <= n and rescaling as above gives instability. Lambda_2 increases with a
136:*Proof.* F_0 is homogeneous of degree 2 under scaling, so bounded below means F_0 >= 0. Let xi be bounded with compact support and w = 0 for the splitting at mu. Then 0 <= F_0(G xi) = -mu|G xi|^2 + 3T_mu(xi). QED
140:Sections 4-6 use IEEE double precision. The interval steps round outward. In the sums, X^2-B^2 is a difference of positive numbers with X/(X-B) <= 2/(1-a) < 28, and the same holds for Q_P up to a bounded factor, because Q_P >= (1-a)(R^2+R'^2) + (z^2+z'^2)/
spo
[... 675 more characters cut ...]
````

### TOOL RESULT  2026-12-23T08:55:29

````
Web search results for query: "3+1 fermions point interactions critical mass stability rigorous proof mass ratio 13.384 instability above 2+1 threshold 13.607 mass 0.08"

Links: [{"title":"s11040 018 9275 3","url":"https://link.springer.com/content/pdf/10.1007/s11040-018-9275-3.pdf"},{"title":"s00220 017 2980 0","url":"https://link.springer.com/10.1007/s00220-017-2980-0"},{"title":"s00220 017 2980 0","url":"https://link.springer.com/doi/10.1007/s00220-017-2980-0"},{"title":"Stability of a fermionic $N+1$ particle system with point interactions","url":"https://arxiv.org/pdf/1609.08342"},{"title":"Stability of the 2+2222+2 fermionic system with point interactions","url":"https://ar5iv.labs.arxiv.org/html/1801.07925"},{"title":"IST 2017 880 v1%2B1 s00220 017 2980 0","url":"https://research-explorer-playground.test.ista.ac.at//download/741/4841/IST-2017-880-v1%2B1_s00220-017-2980-0.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1609.08342"},{"title":"Current browse context:","url":"https://export.arxiv.org/abs/1801.07925"},{"title":"s11040 018 9275 3","url":"https://link.springer.com/article/10.1007/s11040-018-9275-3"},{"title":"Stability of the 2+2 fermionic system with point interactions","url":"https://arxiv.org/pdf/1801.07925"}]

The search didn't turn up the figures in your query (13.384, 0.08, 13.607), and I couldn't find a rigorous proof of 3+1 stability at those values.

What the results do cover:

- **2+1 threshold:** The 2+1 system is stable for mass ratios between about 0.0735 and its inverse, roughly 13.6 for 0.0735 < m < (0.0735)^{-1} ≈ 13.6 [4]. Your 13.607 is close to that inverse, but the source gives ≈13.6 and not a more precise value.
- **N+1 generalization:** Moser and Seiringer proved that a critical mass exists for N fermions plus one other particle. Their critical mass m*, independent of N, sets the threshold, and it is determined by a two-dimensional optimization problem of a certain analytic function. This is a stability result for N+1 systems, with M=1, not for 3+1 as a separate case.
- **2+2 case:** Moser and Seiringer later gave a rigorous proof of stability for the 2+2 system in a certain window of mass ratios. Their critical mass is m₂ ≈ 0.58 such that the system is stable if m ∈ [m₂, m₂⁻¹] ≈ [0.58, 1.73]. They also note that the analysis in [11] suggests that the critical mass for the 2+2 case should be equal to m*, which is the 2+1 value.

I did not find any source giving a 3+1 critical mass ratio of 13.384 or a 0.08 threshold, nor a rigorous 3+1 stability proof. The closest rigorous results are the N+1 and 2+2 papers above. If your 13.384 and 0.08 values come from a specific paper, that paper is not in these results, and I'd check its source directly.


````

## ASSISTANT  2026-12-23T08:55:35

Nothing new has been posted on the problem, and the spot check agrees with the certificate. Next I'll correct the polynomial degree in the proof and wait for the clean run.

### TOOL CALL Bash  2026-12-23T08:55:37

````
command:
cd /WORK
sed -n 82p out/proof.md | cut -c1-900
grep -n "nt" out/cert_stability.json | head -c 200; python3 -I -c "
import json;d=json.load(open('out/cert_stability.json'));print({k:v for k,v in d.items() if not isinstance(v,list)})
r=json.load(open('out/summary.json'));print(list(r),len(r['title']))"
sed -i '82s/F_c of degree 4 in each variable/F_c of degree 5 in each variable/' out/proof.md; sed -n 82p out/proof.md | grep -c "degree 5"
sed -n 1,18p scratch/com3.txt | cut -c1-500
until [ -f scratch/clean_exit.txt ]; do sleep 3; done
cat scratch/clean_exit.txt; cut -c1-230 scratch/clean_run.txt; ps -u $USER -o pid,etime,args | grep "[p]ython3 -I verify.py" | cut -c1-80; date -u
````

### TOOL RESULT  2026-12-23T08:57:20

````
**Majorant of 1/f.** The cells are refined, and on each refined cell c a polynomial F_c of degree 4 in each variable is fixed with F_c f >= 1 on c. This is proved with interval arithmetic: on each small box the mean value form is used, value at the centre minus half widths times interval bounds of the partial derivatives of F_c f. On the few cells that touch the point s = 0 of the unshifted variable (r = A, theta = 0), where f is not smooth, F_c is a constant and f >= 2 pi^2 (d r_0^2+C)^(1/2) (1 - S/sqrt(1+S^2))/2 is used, with r_0 the lower radius and S the sum of the moduli of the coefficients of Y. Replacing 1/f by F_c only increases T_k g_k.
1:{"m": "2/25", "alpha": "3/50", "eta": [["0.98", "-1.31", "1.87"], ["1.75", "1.75", "-0.49"]], "b": "2.2", "R": 25, "Rd": 400, "Rfar": 40000, "kappa": 0.24, "nang": 18, "n": 10, "nt": 6, "ng": 8, "co{'m': '2/25', 'alpha': '3/50', 'b': '2.2', 'R': 25, 'Rd': 400, 'Rfar': 40000, 'kappa': 0.24, 'nang': 18, 'n': 10, 'nt': 6, 'ng': 8}
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes'] 90
1
Schuture, 2026-12-22T08:11:16Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer ques

yuema137, 2026-12-22T09:45:05Z
  Correction by the proposer. The first version of this issue gave the Moser–Seiringer range (m ≥ 0.36) as the best proved stability result. That was out of date within this collection: catalogue problem PC-4071 (stability uniform in N for one point-interacting impurity) has two accepted solutions, #3286 and #3324, which prove stability for mass ratio up to 9/2, that is m ≥ 2/9, for every N and hence for N = 3. I missed PC-4071 in my duplicate search (the title says "point-interacting impu

Schuture, 2026-12-22T09:47:36Z
  Thank you for your comment. A maintainer will read it and reply in this thread within 3 days. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

Schuture, 2026-12-22T15:23:10Z
  Thank you for correcting the proved range and for stating the relation to PC-4071. The literature check will use the corrected text (proved for m ≥ 2/9, target m = 0.1). It will also decide whether this fits better as a separate fixed-N problem or as a milestone of PC-4071, and we will post the outcome here. 

Schuture, 2026-12-23T00:16:16Z
  Thank you for proposing this problem. It has been accepted as PC-90638 and will be listed in Physics Commons with proposer credit. 

5 comment(s) on #5054
exit 0
   [  7.8s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [ 55.6s] node ratio for r<25: 0.99464, for r>25: 0.98830
   [ 55.6s] sector k=0: node ratio max 0.99464, quadrature error 1.0e-04, interpolation error 5.4e-04, far part 5.1e-04, smallest margin 0.0022 at r=0.24
   [ 55.7s] node ratio for r<25: 0.99323, for r>25: 0.98034
   [ 55.7s] sector |k|>=1: node ratio max 0.99323, quadrature error 5.5e-05, interpolation error 5.3e-04, far part 2.5e-04, smallest margin 0.0038 at r=0.57
   [ 58.5s] inner excess term 1.23e-03
   [ 58.5s] sector k=0, |s|>=400: node ratio max 0.98907, error 1.5e-03, smallest margin 0.0052
   [ 58.5s] inner excess term 6.83e-04
   [ 58.5s] sector |k|>=1, |s|>=400: node ratio max 0.98832, error 9.0e-04, smallest margin 0.0072
   [ 58.8s] closed forms of K_0, K_1 against direct azimuthal integration: largest relative difference 4.7e-13
CLAIM 1: PASS  exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)
C
[... 1113 more characters cut ...]
````

## ASSISTANT  2026-12-23T08:57:24

All six claims pass with exit 0. I'll save this clean output, finish the log and run the last hygiene checks.

### TOOL CALL Bash  2026-12-23T08:57:30

````
command:
cd /WORK
cp scratch/clean_run.txt out/check_output.txt; cp scratch/clean_exit.txt out/runs/verify_exit.txt; cp scratch/spot.txt out/runs/spot_check.txt
rm -rf out/__pycache__ out/src/__pycache__
tail -3 out/log.md | cut -c1-200
D=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E

## $D
- Full run of verify.py: claims 1 to 6 pass, exit 0, 123 seconds on one core. Two earlier runs stopped in the negative controls because of errors in the control code. These were fixed. Claims 1 to 5 passed in those runs too.
- Spot check with the original unshifted formulas (src/spot_check.py, output in runs/spot_check.txt): T g / g is at most 0.9908 at five points, below 0.998.
- Final public issue search: only #5338 (stability for m >= 1/10) on this problem. No new comments in thread #5054. A fresh web search found no 3+1 result that covers m = 0.08 or the instability at 0.0744.
- Corrected the stated degree of the majorant polynomials in the proof (5, as in the certificate).
E
echo "- J. Phys. A 49 (2016) 105301: not opened. One sentence on 3+1 stability seen in search and page summaries only. Mentioned as such, not used." >> out/sources.md
python3 -I - <<'E'
import json;r=json.load(open('out/summary.json'));r['checker_note']=r['checker_note'].replace('about 2 minutes','about 2 minutes, exit 0');json.dump(r,open('out/summary.json','w'),indent=1)
E
echo "== checks"; grep -nE ";" out/*.md out/summary.json | cut -c1-160 | head
grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|scratch/|nu\.edu|read_paper\.py" out | cut -c1-160 | head
du -sh out; find out -type f | wc -l; ls wait.json job.done 2>&1 | head -2
grep -nE "J\. Phys|could not be identified|page summary" out/*.md | cut -c1-220
python3 -I -c "
import json;s=json.load(open('out/summary.json'))['result'];import re;print(len(re.findall(r'[.](?= [A-Z]|$)',s)),'sentences')"
````

### TOOL RESULT  2026-12-23T08:57:31

````
- 2026-12-23 08:34 UTC: prototype: core r < 25 solved against a tail r^(-2.2) gives a positive supersolution with ratio 0.99 for both sectors at m = 0.08, alpha = 0.06, 6-parameter partition. Writing 
- 2026-12-23 08:40 UTC: certified checker passes on a 1/13 sample of the core cells at m = 0.08, nu = 0.998. Full run started. Next: instability above the 2+1 threshold by a trial charge in sector 1+.
- 2026-12-23 08:46 UTC: certified trial charge at m = 0.0744 (ratio at least 1.0028) and certified scaling tail for the supersolution at m = 0.08. Halfway public issue search.
== checks
892K	out
20
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
out/README.md:41:A later sentence in J. Phys. A 49 (2016) 105301 (seen only in search and page summaries) says that the 3+1 system is rigorously known to be stable at least for the mass ratios of the 2+1 system, citing i
out/log.md:7:- 2026-12-23 08:16 UTC: prior-work search. No proof at m = 0.1 found. Correction: arXiv:1201.5740 at N = 3 already gives m > 0.18897 (ratio 5.291), stronger than 2/9. A sentence in J. Phys. A 49, 105301 clai
out/proof.md:148:- arXiv:1201.5740 states after Theorem 2.3: "When N>2 the problem remains open: no rigorous result is available for m*(2)<m<m*(N)." A later sentence in J. Phys. A 49 (2016) 105301 (seen only in search an
out/sources.md:14:- https://iopscience.iop.org/article/10.1088/1751-8113/49/10/105301/meta : introduction, read through a page summary. A sentence on 3+1 stability whose cited source still has to be checked.
out/sources.md:19:- J. Phys. A 49 (2016) 105301: not opened. One sentence on 3+1 stability seen in search and page summaries only. Mentioned as such, not used.
8 sentences
````

### TOOL CALL Bash  2026-12-23T08:57:35

````
command:
cd /WORK
sed -i '19d' out/sources.md
sed -i '14s/whose cited source still has to be checked\./whose cited source could not be identified. The full text was not reachable. Mentioned as such, not used in any proof./' out/sources.md
sed -n '14p;$p' out/sources.md | cut -c1-260; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; tail -1 out/check_output.txt; ls out
````

### TOOL RESULT  2026-12-23T08:57:35

````
- https://iopscience.iop.org/article/10.1088/1751-8113/49/10/105301/meta : introduction, read through a page summary. A sentence on 3+1 stability whose cited source could not be identified. The full text was not reachable. Mentioned as such, not used in any pr
- https://arxiv.org/abs/1201.5740 : Theorems 2.2 and 2.3, Eq. (2.16) and the closing remark of Section 2.1 on the open range for N > 2. Quoted in the write-up.
[setup value]
ALL CLAIMS PASS (123 s)
README.md
cert_instability.json
cert_stability.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-23T08:57:36

Done.

## USER  2026-12-23T09:04:16

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T09:04:19

````
command:
cd /WORK
date -u; ls -la --time-style=full-iso . out | cut -c20-140; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-23T09:04:19

````
Wed Dec 23 09:04:19 UTC 2026


an user  4096 2026-12-23 09:04:16.419510026 +0000 .
an user  4096 2026-12-23 08:57:37.286303809 +0000 ..
an user 10025 2026-12-23 09:04:16.419510026 +0000 [setup file]
an user  6657 2026-12-23 07:45:17.387937371 +0000 notes_statement.md
an user  4096 2026-12-23 07:43:55.094984368 +0000 code
an user  4096 2026-12-23 08:53:22.750974542 +0000 dl
an user  4096 2026-12-23 07:38:24.119163850 +0000 input
an user  4096 2026-12-23 08:57:35.222276847 +0000 out
an user  3349 2026-12-23 07:45:17.387937371 +0000 notes_plan.md
an user  5739 2026-12-23 08:16:30.190452206 +0000 notes_literature.md
an user  6232 2026-12-23 09:04:16.419510026 +0000 notes_review.md
an user  4096 2026-12-23 08:15:35.297307489 +0000 runs
an user  4096 2026-12-23 08:57:18.310055918 +0000 scratch



 user   4096 2026-12-23 08:57:35.222276847 +0000 .
 user   4096 2026-12-23 09:04:16.419510026 +0000 ..
 user   3617 2026-12-23 08:54:16.027672238 +0000 README.md
 user  17551 2026-12-23 08:47:26.034285668 +0000 cert_instability.json
 user 752273 2026-12-23 08:44:59.268343790 +0000 cert_stability.json
 user   2088 2026-12-23 08:57:30.946220992 +0000 check_output.txt
 user   3618 2026-12-23 08:57:30.966221253 +0000 log.md
 user  22941 2026-12-23 08:55:37.824742488 +0000 proof.md
 user   4230 2026-12-23 08:57:30.994221619 +0000 summary.json
 user   4096 2026-12-23 08:57:30.954221097 +0000 runs
 user   2321 2026-12-23 08:57:35.222276847 +0000 sources.md
 user   4096 2026-12-23 08:53:07.846779267 +0000 src
 user  30896 2026-12-23 08:53:07.858779423 +0000 verify.py
  44 1087 6232 notes_review.md
[setup line removed]
Closest earlier result: Physics Commons issue #5338 (2026-12-23), stability of the 3+1 system for every m >= 1/10, no instability claim. In the literature: arXiv:1201.5740 Theorem 2.2 (stability for m > m*(3), about 0.189) and arXiv:1609.08342 Sec. 2.1 (instability only for m <= 0.0735).
[setup line removed]

## Summary

The submission proves stability of the 3+1 system for every m >= 0.08 and instability for every m <= 0.0744, so 0.0744 <= m_c(3+1) <= 0.08 and m_c(3+1) > m_c(2+1).
I found no fatal problem. The checker passes when I run it. My own code reproduces the key numbers. No public result covers 0.08 <= m < 0.1 or a rigorous instability above the 2+1 threshold.

## What I checked and how

1. Statement. The form is that of arXiv:1609.08342, Eqs. (2.2)-(2.7), N = 3. I compared L, G and the factor N-1 = 2 in T_off with the paper text (lines 80-96 of the arXiv HTML). They agree.
   The task (m = 0.1) is contained in Theorem 2. Milestone 2 (m = 0.08) is Theorem 2. Milestone 3 is met through its second alternative (Corollary 4). The first alternative (every m > 0.0750) is not proved and the text says so. "Full solution" is the right type.
2. Proof, by hand.
   - Shift identity: with A = a/(1+a) the linear terms in q cancel and the constant is 1 - 2aA = (1-a)(1+A) = C. Correct.
   - Completion of the square D = |t + a(s+q)|^2 + k^2 with k = L/(2 pi^2). Correct.
   - Lemma 1 (concavity in a). I redid the count of the cross terms of |X|^2. Each equals minus the off-diagonal term, so T'' = -(1/3) int |X|^2 W. Correct. T_off >= 0 at a = 0 by the Gaussian representation. Correct.
   - Theorem 2 from Theorem 1: the chord inequality on [0, a0], the bound (2 pi^2/500) sqrt(mu) |xi|^2 and the constant (250 alpha/pi^2)^2 are right.
   - Identiti
[... 4444 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T09:04:32

````
command:
cd /WORK
sed -n 1,170p out/verify.py
````

### TOOL RESULT  2026-12-23T09:04:32

````
"""Checks the claims of README.md. Run: python3 -I verify.py (numpy only, about 2 minutes on one core). See proof.md."""
import numpy as np, json, sys, time
from fractions import Fraction as Fr
PI=np.pi; UP=1+1e-9; DN=1-1e-9       # rounding allowance, proof.md Section 7
RHOS=[1.4,1.8,2.2,2.6,3.,3.5,4.,5.,6.,7.,8.,10.,12.,15.,20.]
def cheb(n): return np.cos(PI*(np.arange(n)+.5)/n)[::-1]
def dct(n):
    k=np.arange(n); T=np.cos(k[:,None]*np.arccos(cheb(n))[None])*2/n; T[0]/=2; return T
def Tv(n,x): return np.cos(np.arange(n)[:,None]*np.arccos(np.clip(x,-1,1))[None])
def leb(n): return (1+2/PI*np.log(n))*UP
class Model:
    def __init__(s,m,al,c):
        m=Fr(m);al=Fr(al);a=1/(m+1);A=1/(m+2);C=(1-a)*(1+A);CP=C-al**2*(1+a)**2; assert CP>0 and C/2-al**2*a-al**2*a*a>0
        s.a,s.A,s.C,s.CP,s.al,s.lam,s.d=map(float,(a,A,C,CP,al,2*a,1-a*a)); s.c=[[float(Fr(x)) for x in r] for r in c]; s.S1=sum(abs(x) for r in s.c for x in r)
    def w(s,r,C=None): return np.sqrt(s.d*r*r+(s.CP if C is None else C))*DN
    def Y(s,z,R):
        t=np.hypot(z-s.A,R); u=(z-s.A)/np.maximum(t,1e-300); T=(t-1)/(t+1); return sum(c*T**(2*i+1)*u**j for i,r in enumerate(s.c) for j,c in enumerate(r))
    def f(s,r,th):
        Y=s.Y(r*np.cos(th),r*np.sin(th)); return 2*PI**2*np.sqrt(s.d*r*r+s.C)*.5/(1+Y*Y-Y*np.sqrt(1+Y*Y))   # eta=(1+Y/sqrt(1+Y^2))/2
def kern(p,zs,Rs,zt,Rt,q=1.):
    lam=p.lam; al=p.al*q; X=zs*zs+Rs*Rs+(zt*zt+Rt*Rt+p.C*q*q)+(lam*zs)*zt; B2=(lam*Rs)**2*(Rt*Rt)
    Y=X-(lam*(zs-al))*(zt-al); rG=np.sqrt(X*X-B2); rP=np.sqrt(Y*Y-B2)
    return (X+Y)/(rP*rG*(rP+rG))*(2*PI*lam), 1/(rG*(X+rG))*(2*PI*lam)
def Mfac(kind,h,r,w,rho,extra=0.,NF=24):
    """sup |K|/K(ref) when one polar coordinate runs over the ellipse of parameter rho (half width h)"""
    X,Y=(rho+1/rho)/2,(rho-1/rho)/2; fs=np.linspace(0,PI/2,NF+1); M=0.
    for f0,f1 in zip(fs[:-1],fs[1:]):
        if kind=='r': ex=h*X*np.cos(f0); ey=h*Y*np.sin(f1)
        else: y=h*Y*np.sin(f1); ex=r*(h*X*np.cos(f0)+np.cosh(y)-1); ey=r*np.sinh(y)
        ex=(ex+extra)/w*UP; ey=ey/w*UP; v=np.where(ex<1,(1-ex)**2,0)-ey*ey; M=np.maximum(M,np.where(v>1e-3,np.maximum(v,1e-3)**-2.,np.inf))
    return M*UP
def interp_eps(kind,h,r,w,n):         # relative sup-norm error of degree n-1 best approximation
    return np.min([2*Mfac(kind,h,r,w,q)*q**-(n-1.)/(q-1) for q in RHOS],0)*UP
def grid_edges(p,kap,A,R,Rmax,nang):
    e=[0.,A/3,2*A/3,A]
    while e[-1]<Rmax:
        h=2*kap*p.w(e[-1]); h=2*kap*p.w(e[-1]+h/2); e.append(e[-1]+h)
        if e[-2]<R and e[-1]>=R*.97: e[-1]=R
    out=[]
    for r0,r1 in zip(e[:-1],e[1:]):
        n=nang if r0>=R else max(2,int(np.ceil(PI*r1/(2*kap*p.w((r0+r1)/2)))))
        out+=[(r0,r1,PI*i/n,PI*(i+1)/n) for i in range(n)]
    return np.array(out)
def mids(c): return (c[:,0]+c[:,1])/2,(c[:,1]-c[:,0])/2,(c[:,2]+c[:,3])/2,(c[:,3]-c[:,2])/2
def nodes(c,x):
    rm,hr,tm,ht=mids(c); n=len(x); return np.repeat(rm[:,None]+hr[:,None]*x,n,1),np.tile(tm[:,None]+ht[:,None]*x,(1,n))
def tipcell(p,c): return (c[...,2]==0)&(c[...,0]<=p.A)&(c[...,1]>=p.A)
def refine(p,cells,n,tol,maxlev=9):
    x=cheb(n);xf=np.linspace(-1,1,7);L=(dct(n).T@Tv(n,xf)).T; act=np.array(cells);par=np.arange(len(cells));O=[];Pa=[]
    for lev in range(maxlev+1):
        rm,hr,tm,ht=mids(act); r,t=nodes(act,x); V=(1/p.f(r,t)).reshape(-1,n,n); r2,t2=nodes(act,xf); W=1/p.f(r2,t2).reshape(-1,7,7)
        ok=(np.abs(np.einsum('ai,cij,bj->cab',L,V,L)/W-1).max((1,2))<tol)&~tipcell(p,act)
        if lev==maxlev: ok[:]=True
        O.append(act[ok]);Pa.append(par[ok]); act=act[~ok];par=par[~ok]
        if not len(act): break
        rm,hr,tm,ht=mids(act); nw=[];np_=[]
        for i in range(len(act)):
            a0,a1,b0,b1=act[i]; sr=[(a0,rm[i]),(rm[i],a1)];st=[(b0,tm[i]),(tm[i],b1)]; dr=2*hr[i];dt=2*ht[i]*rm[i]
            if dt>1.6*dr: sr=[(a0,a1)]
            elif dr>1.6*dt: st=[(b0,b1)]
            for u in sr:
                for v in st: nw.append(u+v);np_.append(par[i])
        act=np.array(nw);par=np.array(np_)
    r
[... 7960 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T09:04:33

````
command:
cd /WORK
sed -n 217,339p out/verify.py; echo =====; sed -n 78,150p out/proof.md
````

### TOOL RESULT  2026-12-23T09:04:33

````
if mode!='full' or not allok: return res
    a_,w_=scaling_tail(P,p,gs,cgs,cF,tc,par,nc,nu,R,R2,b,na,n,gmax,log); res['tail']=bool(a_);res['tail_margin']=float(w_); return res
def scaling_tail(P,p,gs,cgs,cF,tc,par,nc,nu,R,R2,b,na,n,gmax,log,nsub=30,nr=64):
    N=na*nsub; dth=PI/N; Gam=[np.zeros(N),np.zeros(N)]; nt=cF.shape[1]; sq=lambda n:np.arange(n)**2.
    ua=np.cos((np.arange(N)+1)*dth);ub=np.cos(np.arange(N)*dth); thc=(np.arange(N)+.5)*dth
    gsub=[]
    for k in (0,1):            # sup of gamma on the sub-intervals
        x=(2*np.arange(nsub)+1)/nsub-1; v=gs[k].g@Tv(n,x)+(np.abs(gs[k].g)@sq(n))[:,None]/nsub; gsub.append(v.ravel())
    Fr=1/(2*PI**2*np.sqrt(p.d)*etaf(Ylow(p,R2,ua,ub)))
    for k in (0,1):
        w=(np.maximum(abs(ua),abs(ub))+p.al/R2)**2 if k==0 else smax((thc-dth/2,thc+dth/2))**2; Gam[k]=np.maximum(Gam[k],gsub[k]*Fr*w)
    xr=(2*np.arange(nr)+1)/nr-1; RE=150.; inner=[0.,0.]
    for c in np.argsort(-tc[:,0],kind='stable'):          # outer cells first, so Gam is final when r<RE starts
        r0,r1,a0,a1=tc[c]; m=int(np.ceil((a1-a0)/dth*(1-1e-9))); xt=(2*np.arange(m)+1)/m-1; re=np.linspace(r0,r1,nr+1); rl,rh=re[:-1],re[1:]; te=np.linspace(a0,a1,m+1); cl=np.cos(te)
        aF=np.abs(cF[c]); Fv=Tv(nt,xr).T@cF[c]@Tv(nt,xt)+(sq(nt)@aF).sum()/nr+(aF@sq(nt)).sum()/m
        j0=np.floor(te[:-1]/dth+1e-9).astype(int); j1=np.minimum(np.ceil(te[1:]/dth-1e-9).astype(int),N)-1
        for k in (0,1):
            if k==0: rr=np.maximum(rl,1e-9)[:,None]; w=np.max([np.abs(rh[:,None]*cl[None,:-1]-p.al),np.abs(rh[:,None]*cl[None,1:]-p.al),np.abs(rl[:,None]*cl[None,:-1]-p.al),np.abs(rl[:,None]*cl[None,1:]-p.al)],0)**2; w=np.where(rl[:,None]>=R,np.max([np.abs(cl[None,i:i+m]-p.al/q[:,None]) for i in (0,1) for q in (rr[:,0],rh)],0)**2*rh[:,None],w*rh[:,None]**(b-1)*R**-b)
            else: s=smax((te[:-1],te[1:])); w=np.where(rl[:,None]>=R,s[None]**2*rh[:,None],s[None]**2*rh[:,None]**(b+1)*R**-b)
            if par[c]<nc:
                C_=gs[k].at(np.array([par[c]]),*nodes(tc[c:c+1],cheb(n))).reshape(n,n); C_=dct(n)@C_@dct(n).T; aC=np.abs(C_); gv=Tv(n,xr).T@C_@Tv(n,xt)+(sq(n)@aC).sum()/nr+(aC@sq(n)).sum()/m
            else: gv=np.maximum(gsub[k][np.minimum(j0,N-1)],gsub[k][j1])[None]
            vv=gv*Fv*w; v=vv.max(0)
            if r0<RE:                # excess over the outer profile, weighted with r^(3-b) sin(theta) dr dtheta
                exc=np.maximum(vv-np.array([Gam[k][j0[j]:j1[j]+1].min() for j in range(m)])[None],0); inner[k]+=(exc*rh[:,None]**(3-b)*smax((te[:-1],te[1:]))[None]).sum()*(rh[0]-rl[0])*(te[1]-te[0]); continue
            for j in range(m):
                q=slice(j0[j],j1[j]+1); Gam[k][q]=np.maximum(Gam[k][q],v[j])
    RE_=tc[tc[:,0]<RE,1].max(); e=[np.exp(-5.)]; 
    while e[-1]<np.exp(5.): e.append(e[-1]*(1+2*.2*np.sqrt(p.d)))
    e=np.array(e); c=np.array([(x0,x1,j*dth,(j+1)*dth) for x0,x1 in zip(e[:-1],e[1:]) for j in range(N)]); nx=len(e)-1
    gx,gw=np.polynomial.legendre.leggauss(4); r,t=nodes(c,gx); rm,hr,tm,ht=mids(c); W=(hr*ht)[:,None]*np.outer(gw,gw).ravel()*r**(3-b)*np.sin(t); z=(r*np.cos(t)).ravel()[None];Q=(r*np.sin(t)).ravel()[None]
    er=quad_err(p,c,4,lambda d,q,X,rc:1.,None,None,lambda d,dz,rc,sn:rc**(3-b),np.sqrt(p.d)*rm*DN)
    S=np.array([(1.,1.,PI*i/na,PI*(i+1)/na) for i in range(na)]); ts=((S[:,2]+S[:,3])/2)[:,None]+PI/2/na*cheb(n)[None]; H=np.empty((2,na*n));E=np.empty((2,na*n)); g_=[np.tile(Gam[k],nx) for k in (0,1)]
    for i in range(na*n):
        a=ts.ravel()[i]; K=kern(p,np.cos(a),np.sin(a),z,Q,0.); Kc=kern(p,np.cos(a),np.sin(a),rm*np.cos(tm),rm*np.sin(tm),0.)
        for k in (0,1): H[k,i]=(K[k].reshape(len(c),-1)*W).sum(1)@g_[k]; E[k,i]=(Kc[k]*er)@g_[k]
    ok=True;worst=np.inf; L=leb(n); et=interp_eps('t',PI/2/na,1.,np.sqrt(p.d)*DN,n); eps=(1+L)*et
    for k in (0,1):
        G1=(Gam[k]*smax((thc-dth/2,thc+dth/2))).sum()*dth; fac=(2*PI*p.lam,PI*p.lam)[k]; Rd=P['Rd']; ends=fac*inner[k]*Rd**(b-4)/(1-p.a*RE_/Rd)**4+fac*G1*(e[0]**(4-b)/(4-b)/(1-p.a*e[0])**4+e[-1]**
[... 23806 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T09:04:34

````
command:
P="python3 -I /TOOLS/read_paper.py"; $P 1201.5740 --grep "2.16" | cut -c1-600 | head -20; $P 1201.5740 --grep "2.17" | cut -c1-400 | head; $P 1201.5740 --grep "0.189" | cut -c1-400|head -8
````

### TOOL RESULT  2026-12-23T09:04:34

````
72: Such a critical mass was first conjectured in [ M2 ] and is precisely the unique root of an explicit equation (see ( 2.16 ) and ( 2.18 ) in Section 2 ). It turns out that $m^{*}(N)$ is increasing with $N$ and that the condition $m>m^{*}(N)$ guarantees the stability also in the limit of infinitely ma
  196: (2.16)
  711: where $\Lambda(m,\!N)$ is defined in ( 2.16 ). Then, by ( 3.30 ),
  202: (2.17)
````

### TOOL CALL WebSearch  2026-12-23T09:04:35

````
query:
Michelangeli Pfeiffer "Stability of the (2+2)-fermionic system with zero-range interaction" arXiv

mode:
standard
````

### TOOL RESULT  2026-12-23T09:04:45

````
Web search results for query: "Michelangeli Pfeiffer "Stability of the (2+2)-fermionic system with zero-range interaction" arXiv"

Links: [{"title":"epub.ub.uni-muenchen.de","url":"https://epub.ub.uni-muenchen.de/47397/"},{"title":"stability 22 fermionic system zero range interaction","url":"https://www.math.sissa.it/publication/stability-22-fermionic-system-zero-range-interaction"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://openscience.sissa.it/items/[id]/full"},{"title":"2f51132c 4cef 414c acab 1aa2a4294b18","url":"https://openscience.sissa.it/signposting/describedby/[id]"},{"title":"openscience.sissa.it","url":"https://openscience.sissa.it/bitstreams/[id]/download"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1800496106"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://openscience.sissa.it/handle/1963/34474"},{"title":"Current browse context:","url":"https://export.arxiv.org/abs/1801.07925"},{"title":"s11040 018 9275 3","url":"https://link.springer.com/content/pdf/10.1007/s11040-018-9275-3.pdf"},{"title":"A Class of Hamiltonians for a Three-Particle Fermionic System at Unitarity","url":"https://arxiv.org/pdf/1505.04132"}]

I couldn't find an arXiv listing for this exact paper. The search turned up its SISSA preprint record and its journal publication instead.

- **Publication:** It appeared as SISSA preprint 29/2015/MATE, and the authors' journal version is in J. Phys. A, vol. 49, no. 10, article 105301 (2016), per the LMU repository entry and the library catalog record.
- **Content:** The paper studies a 3D model of two distinct pairs of identical fermions with a two-body interaction whose effective range is essentially zero. The interaction is modelled by the Bethe–Peierls contact condition with a given two-body scattering length.
- **Main result:** The authors derive the energy quadratic form and show analytically and numerically that the energy of the model is bounded below, describing a stable system.
- **Full text:** The SISSA repository hosts a PDF of the preprint, which is 17 pages long.

A related paper, which is on arXiv, is Moser and Seiringer's "Stability of the 2+2 Fermionic System with Point Interactions" (arXiv:1801.07925, 2018). It gives a rigorous stability proof for a window of mass ratios. It is not the Michelangeli–Pfeiffer paper, so it may be what a search for the arXiv version is picking up.


````

### TOOL CALL Bash  2026-12-23T09:06:30

````
command:
cd /WORK
mkdir -p dl/sissa2015; curl -sL -m 60 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/sissa2015/p.pdf "https://openscience.sissa.it/bitstreams/[id]/download"; file dl/sissa2015/p.pdf; which pdftotext && pdftotext -layout dl/sissa2015/p.pdf dl/sissa2015/p.txt; grep -n "3 *+ *1\|N *+ *1\|13\.\|rigorous" dl/sissa2015/p.txt | cut -c1-200 | head -30; grep -n "^ *\[[0-9]*\]" dl/sissa2015/p.txt | tail -30 | cut -c1-200
P="python3 -I /TOOLS/read_paper.py"; $P 1201.5740 --lines 185-225 | cut -c1-700
python3 -I - <<'E'
import json,numpy as np
d=json.load(open('out/cert_instability.json'));print({k:v for k,v in d.items() if k!='h'},np.array(d['h']).shape)
E
````

### TOOL RESULT  2026-12-23T09:06:30

````
dl/sissa2015/p.pdf: cannot open `dl/sissa2015/p.pdf' (No such file or directory)
grep: dl/sissa2015/p.txt: No such file or directory
grep: dl/sissa2015/p.txt: No such file or directory
  185: 
  186: (2.15)
  187: 
  188: We notice that for $\xi\in\mathscr{D}(\Phi^{\lambda}_{\alpha})$ we have $\mathcal{G}_{\lambda}\xi\in L^{2}_{\mathrm{f}}(\mathbb{R}^{3N})$ and $\mathcal{G}_{\lambda}\xi\notin H^{1}_{\mathrm{f}}(\mathbb{R}^{3N})$. Therefore the decomposition in ( 2.10 ) is meaningful. Moreover, as we shall see in Section 3 , the form $\Phi^{\lambda}_{\alpha}$ is well-defined on $\mathscr{D}(\Phi^{\lambda}_{\alpha})$.
  189: 
  190: It is worth mentioning that the fermionic constraint implies not only that the wave function is totally antisymmetric but also that the form on the charges ( 2.13 ) differs from the bosonic case by a sign in front of the off-diagonal part ( 2.15 ). This fact results in a weaker effective interaction among the fermions and the stability problem is qualitatively different.
  191: 
  192: In order to formulate our main results on the form $\mathcal{F}_{\alpha}$ we first introduce our definition of stability parameter. Let us consider the following function
  193: 
  194: $\Lambda(m,N):=2\pi^{-1}(N-1)(m+1)^{2}\bigg[\frac{1}{\sqrt{m(m+2)}}-\arcsin\bigg(\frac{1}{m+1}\bigg)\bigg]\,.$
  195: 
  196: (2.16)
  197: 
  198: It is easy to check that, for $N$ fixed, the function $\Lambda(m,N)$ is decreasing in $m$ and
  199: 
  200: $\lim_{m\rightarrow 0}\Lambda(m,N)=\infty,\hskip 28.45274pt\lim_{m\rightarrow\infty}\Lambda(m,N)=0\,.$
  201: 
  202: (2.17)
  203: 
  204: Then we have
  205: 
  206: ###### Definition 2.1 (Stability parameter $m^{*}(N)$) .
  207: 
  208: For $N$ fixed, we define $m^{*}(N)$ as the unique solution to the equation
  209: 
  210: $\Lambda(m,N)=1\,.$
  211: 
  212: (2.18)
  213: 
  214: If we define $\theta:=\arctan\sqrt{1+\frac{2}{m}}$, where $\theta\in(\frac{\pi}{4},\frac{\pi}{2})$, a direct computation shows that equation ( 2.18 ) can be equivalently written as
  215: 
  216: $\cot 2\theta+2\theta-\frac{\pi}{2}\bigg(1-\frac{1}{N-1}\cos^{2}2\theta\bigg)=0\,.$
  217: 
  218: (2.19)
  219: 
  220: We remark that ( 2.19 ) reduces for $N=2$ to the equation found for the critical mass in [ PC , p. 12871, note 10] .
  221: We also notice that $m^{*}(N)$ is positive and increasing with $N$. In particular, the condition $\Lambda(m,N)<1$ is equivalent to $m>m^{*}(N)$. This condition is crucial to guarantee closure and boundedness from below of the form $\mathcal{F}_{\alpha}$.
  222: 
  223: ###### Theorem 2.2 (Stability for $m>m^{*}(N)$) .
  224: 
  225: Let $N\geq 2$ and $m>m^{*}(N)$. Then the quadratic form $\mathcal{F}_{\alpha}$ is closed and bounded from below. In particular, it is positive for $\alpha\geq 0$ and
{'m': '93/1250', 'W': 12, 'nh': 24, 'ng': 6, 'kappa': 0.25, 'mt': 8, 'mx': 2} (24, 6, 9)
````

### TOOL CALL Bash  2026-12-23T09:06:35

````
command:
cd /WORK
for u in "https://openscience.sissa.it/bitstreams/[id]/download" "https://epub.ub.uni-muenchen.de/47397/"; do curl -sSL -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/sissa2015/x -w "%{http_code} %{content_type}\n" "$u" 2>&1 | tail -2; done; ls -l dl/sissa2015
````

### TOOL CALL WebSearch  2026-12-23T09:06:35

````
query:
Michelangeli Pfeiffer (2+2)-fermionic system "3+1" "only rigorous stability result" stable "same values of the mass ratio" reference [22]

mode:
standard
````

### TOOL RESULT  2026-12-23T09:06:36

````
how to fix it, please visit the web page mentioned above.
000 
200 text/html; charset=utf-8
total 24
-rw-rw-r-- 1 user user 23507 Dec 23 09:06 x
````

### TOOL CALL WebFetch  2026-12-23T09:06:36

````
url:
https://openscience.sissa.it/bitstreams/[id]/download

prompt:
Quote verbatim every sentence about the 3+1 or N+1 fermionic system being stable or unstable, with the reference numbers, and give the bibliography entries for those reference numbers verbatim.
````

### TOOL RESULT  2026-12-23T09:06:37

````
certificate has expired
````

### TOOL RESULT  2026-12-23T09:06:48

````
Web search results for query: "Michelangeli Pfeiffer (2+2)-fermionic system "3+1" "only rigorous stability result" stable "same values of the mass ratio" reference [22]"

Links: [{"title":"epub.ub.uni-muenchen.de","url":"https://epub.ub.uni-muenchen.de/47397/"},{"title":"2f51132c 4cef 414c acab 1aa2a4294b18","url":"https://openscience.sissa.it/signposting/describedby/[id]"},{"title":"openscience.sissa.it","url":"https://openscience.sissa.it/bitstreams/[id]/download"},{"title":"Current browse context:","url":"https://export.arxiv.org/abs/1801.07925"},{"title":"s11040 018 9275 3","url":"https://link.springer.com/article/10.1007/s11040-018-9275-3"},{"title":"Stability of the (2+2)-fermionic system with zero-range interaction","url":"https://openscience.sissa.it/handle/1963/34474"},{"title":"Stability of the 2+2 fermionic system with point interactions","url":"https://arxiv.org/pdf/1801.07925"},{"title":"Stability of the 2+2 fermionic system with point interactions","url":"https://portal.mardi4nfdi.de/wiki/Publication:1664576"},{"title":"Stability of the 2+2 fermionic system with point interactions","url":"https://research-explorer.ista.ac.at/record/154"},{"title":"s00220 017 2980 0","url":"https://link.springer.com/10.1007/s00220-017-2980-0"}]

The search turned up the 2016 paper you're asking about and a later follow-up, but the snippets don't identify reference [22].

- **Michelangeli and Pfeiffer (2016)** studied the (2+2)-fermionic system with zero-range interaction. They show analytically and numerically that the energy of the model is bounded below, thus describing a stable system.
- **The "3+1" claim:** In their introduction, they note that the 3+1 case of three identical fermions plus a different particle has one rigorous stability result. Per the paper's text, it is that the 3+1 system is stable for the same fourth-particle mass ratios that give stability in the corresponding 2+1 system, citing [22]. The snippet does not show what [22] is, so I can't confirm its authorship.
- **Later rigorous 2+2 result:** Moser and Seiringer (2018) show that there is a critical mass ratio $m_2 \approx 0.58$ such that the system is stable, i.e., the energy is bounded from below, for $m \in [m_2, m_2^{-1}]$. They also note that whether $m_2 = m^*$ still represents an open problem.


````

### TOOL CALL Bash  2026-12-23T09:06:59

````
command:
cd /WORK
rm dl/sissa2015/x
P="python3 -I /TOOLS/read_paper.py"
for i in 1609.08342 1801.07925 1807.00739; do echo "== $i"; $P $i | head -2|cut -c1-150; for w in "0.0747" "13.384" "3+1" "N=3" "four-body"; do $P $i --grep "$w" 2>/dev/null | cut -c1-700 | head -3; done; done
cat > scratch/t1.py <<'E'
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,json,ctypes,ctypes.util,platform,time
import numpy as np
exec(open('out/verify.py').read().split("def main():")[0].split('"""',2)[2])
lm=ctypes.CDLL(ctypes.util.find_library('m')); print(platform.machine(),lm.fegetround())
rng=np.random.default_rng(1)
x=rng.random((9,5001));y=rng.random(5001);M=rng.random((4,5001))
def alll(): return [x*y,x+y,x/(y+1),np.sqrt(x),x@y,M@x.T,x.sum(1),(x*y).sum()]
r={}
for n,c in (('up',0x800),('dn',0x400),('near',0)):
    print(lm.fesetround(c),end=' '); r[n]=alll(); lm.fesetround(0)
for u,d,n in zip(r['up'],r['dn'],r['near']): print((np.asarray(u)>=n).all(),(d<=n).all(),np.mean(np.asarray(u)>d))
# positivity of h on every cell
P=json.load(open('out/cert_instability.json'));cf=np.array(P['h']);W=12;nh=24
b=np.arange(9);mn=9
for sx in (4,16):
  for st in (400,1600):
    X0=(np.arange(sx)*2+1)/sx-1;T=(np.arange(st)+.5)*PI/st
    A=np.cos(np.arange(6)[:,None]*np.arccos(X0));B=np.cos(b[:,None]*T)
    H=np.einsum('iab,ap,bq->ipq',cf,A,B);er=(np.abs(cf).sum(2)*np.arange(6)**2).sum(1)/sx+(np.abs(cf).sum(1)*b).sum(1)*PI/2/st
    print(sx,st,'min h',H.min((1,2))[[0,10,20,22,23]],'lower bound/h max',((H.min((1,2))-er)/H.max((1,2))).round(4))
E
python3 -I scratch/t1.py
````

### TOOL RESULT  2026-12-23T09:06:59

````
== 1609.08342
cache file: /PAPERS/1609.08342.txt (1287 lines)
# Stability of a fermionic $N+1$ particle system with point interactions
 1151: Y. Castin, C. Mora, L. Pricoupenko, Four-Body Efimov
 1181: S. Endo, Y. Castin, Absence of a four-body Efimov effect in the $2+2$ fermionic problem , Phys. Rev. A 92 , 053624 (2015).
== 1801.07925
cache file: /PAPERS/1801.07925.txt (685 lines)
# Stability of the 2+2 fermionic system with point interactions
    7: We give a lower bound on the ground state energy of a system of two fermions of one species interacting with two fermions of another species via point interactions. We show that there is a critical mass ratio m_c \approx 0.58 such that the system is stable, i.e., the energy is bounded from below, fo
   23: We give a lower bound on the ground state energy of a system of two fermions of one species interacting with two fermions of another species via point interactions. We show that there is a critical mass ratio $m_{2}\approx 0.58$ such that the system is stable, i.e., the energy is bounded from below,
  568: Absence of a four-body Efimov effect in the $2+2$ fermionic
== 1807.00739
cache file: /PAPERS/1807.00739.txt (2107 lines)
# Energy contribution of a point interacting impurity in a Fermi gas
x86_64 0
0 0 0 True True 1.0
True True 0.2487280321713435
False False 0.556755315603546
True True 1.0
True True 1.0
True True 1.0
True True 1.0
True True 1.0
4 400 min h [0.3014513  0.06076324 0.00385999 0.00156083 0.00077243] lower bound/h max [-0.0161  0.0655  0.2399  0.4179  0.5533  0.6464  0.7072  0.7456  0.7692
  0.7831  0.7909  0.7947  0.7957  0.7948  0.7921  0.7879  0.7818  0.7733
  0.7616  0.7451  0.7209  0.6834  0.6192  0.4924]
4 1600 min h [0.30145067 0.06076323 0.00385999 0.00156083 0.00077243] lower bound/h max [-0.0116  0.0687  0.2417  0.419   0.5539  0.6468  0.7075  0.7458  0.7693
  0.7832  0.791   0.7947  0.7958  0.7948  0.7922  0.7879  0.7818  0.7733
  0.7616  0.7451  0.7209  0.6834  0.6192  0.4924]
16 400 min h [0.30130355 0.05943102 0.00372604 0.0014778  0.0007106 ] lower bound/h max [0.0643 0.1337 0.2823 0.4376 0.5596 0.645  0.7012 0.7367 0.7585 0.7714
 0.7784 0.7817 0.7824 0.7812 0.7783 0.7738 0.7674 0.7586 0.7464 0.7294
 0.7046 0.6663 0.6015 0.4797]
16 1600 min h [0.30130281 0.05943101 0.00372604 0.0014778  0.0007106 ] lower bound/h max [0.0688 0.1367 0.284  0.4386 0.5603 0.6454 0.7014 0.7369 0.7586 0.7714
 0.7785 0.7818 0.7825 0.7812 0.7783 0.7738 0.7674 0.7586 0.7464 0.7294
 0.7046 0.6663 0.6015 0.4797]
````

### TOOL CALL Bash  2026-12-23T09:08:26

````
command:
cd /WORK
cp out/verify.py scratch/verify_before_review.py
cat > scratch/patch.py <<'E'
f='out/verify.py'; s=open(f).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]); s=s.replace(a,b)
rep("import numpy as np, json, sys, time\n","import os\nfor v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v_]='1'     # the rounding mode is a property of one thread\nimport numpy as np, json, sys, time, ctypes, platform\n")
rep("PI=np.pi; UP=1+1e-9; DN=1-1e-9       # rounding allowance, proof.md Section 7\n","PI=np.pi; UP=1+1e-9; DN=1-1e-9       # allowance for the short scalar computations, proof.md Section 7\n")
rep("def kern(p,zs,Rs,zt,Rt,q=1.):",'''# ---------- upward rounding for the large sums ----------
class upward:
    """with upward(): every +,*,/,sqrt of numpy (also inside matrix products) is rounded towards +infinity"""
    code={'x86_64':0x800,'AMD64':0x800,'aarch64':0x400000,'arm64':0x400000}.get(platform.machine())
    try: lib=ctypes.CDLL(None); lib.fesetround
    except Exception: lib=None
    def __enter__(s):
        if s.lib is None or s.code is None or s.lib.fesetround(s.code)!=0: raise RuntimeError('directed rounding is not available on this machine')
    def __exit__(s,*a): s.lib.fesetround(0)
def rounding_test():
    """compares sums, products, quotients, roots and matrix products in upward mode with exact rational values"""
    rng=np.random.default_rng(3); ok=True
    for n in (1,3,8,17,64,257):
        x=rng.random((6,n))+.1; y=rng.random(n)+.1; c=rng.random((n,3))+.1
        with upward(): R=[x+y,x*y,x/y,np.sqrt(x),-((-x)*y),x@y,x@c,x.sum(1)]
        X=[[Fr(float(v)) for v in r] for r in x]; Y=[Fr(float(v)) for v in y]; Cc=[[Fr(float(v)) for v in r] for r in c]; F=lambda v:Fr(float(v)); I=range(6);N=range(n)
        ok&=all(F(R[0][i,j])>=X[i][j]+Y[j] and F(R[1][i,j])>=X[i][j]*Y[j] and F(R[2][i,j])*Y[j]>=X[i][j] and F(R[3][i,j])**2>=X[i][j] and F(R[4][i,j])<=X[i][j]*Y[j] for i in I for j in N)
        ok&=all(F(R[5][i])>=sum(X[i][j]*Y[j] for j in N) and F(R[7][i])>=sum(X[i]) and all(F(R[6][i,k])>=sum(X[i][j]*Cc[j][k] for j in N) for k in range(3)) for i in I)
    return bool(ok)
def kern_up(p,zs,Rs,zt,Rt,q=1.):
    """upper bounds of K_0, K_1. call in upward mode. a name ending in n holds an upper bound of MINUS the quantity"""
    lam=p.lam; la=p.lam*p.al*q; lam_=2*PI*lam; Cq=p.C*q*q; S=(zs*zs+Rs*Rs)+(zt*zt+Rt*Rt+Cq); Sn=((-zs)*zs+(-Rs)*Rs)+((-zt)*zt+(-Rt)*Rt+(-Cq))
    X=S+lam*(zs*zt); Xn=Sn+lam*((-zs)*zt); Y=S+la*zs+la*zt; Yn=Sn+la*(-zs)+la*(-zt)+la*p.al*q      # Y = Q_P part: S + la(z+z') - la alpha0
    B2=(lam*Rs)*(lam*Rs)*(Rt*Rt); Dn=Xn*(-Xn)+B2; En=Yn*(-Yn)+B2; assert (Dn<0).all() and (En<0).all() and (Xn<0).all() and (Yn<0).all()
    gn=Dn/np.sqrt(-Dn); pn=En/np.sqrt(-En)                                                         # minus lower bounds of the two roots
    return (X+Y)/(-((pn*(-gn))*(-(pn+gn))))*lam_, 1/(-(gn*(-(Xn+gn))))*lam_
def kern1_neg(p,zs,Rs,zt,Rt,tt):
    """upper bound of -K_1. call in upward mode"""
    X=(zs*zs+Rs*Rs+p.C)+tt+p.lam*(zs*zt); r=np.sqrt((X+p.lam*((-Rs)*Rt))*(X+p.lam*(Rs*Rt))); return (-(2*PI*p.lam))/(r*(X+r))
LD=np.longdouble
def gauss_ld(n):
    x=np.polynomial.legendre.leggauss(n)[0].astype(LD)
    for _ in range(3):
        a,b=LD(1)*np.ones_like(x),x.copy()
        for k in range(2,n+1): a,b=b,((2*k-1)*x*b-(k-1)*a)/k
        d=n*(x*b-a)/(x*x-1); x=x-b/d
    a,b=np.ones_like(x),x.copy()
    for k in range(2,n+1): a,b=b,((2*k-1)*x*b-(k-1)*a)/k
    d=n*(x*b-a)/(x*x-1); return x,2/((1-x*x)*d*d)
def cheb_ld(n,x):
    T=[np.ones_like(x),x]
    for k in range(2,n): T.append(2*x*T[-1]-T[-2])
    return np.array(T[:n])
def weights_ld(p,gs,tc,par,cF,ng):
    """second computation of the two weight vectors, in extended precision and with Chebyshev recurrences, and the size of their terms"""
    gx,gw=gauss_ld(ng); c=tc.astype(LD); rm,hr,tm,ht=mids(c); r=rm[:,None]+hr[:,None]*np.repeat(gx,ng); t=tm[:,None]+ht[:,None]*np.tile(gx,ng); T=cheb_ld(cF.shape[1],gx)
    F=np.einsum('cab,ai,bj->cij',cF.astype(LD),T,T).reshape(len(c),-1); W=(hr*ht)[:,None]*np.outer(gw,gw).ravel()*r*r*np.sin(t)*F; z=r*np.cos(t);R=r*np.sin(t); out=[]; al=LD(p.al)
    for k in (0,1):
        g=gs[k]; v=np.empty_like(r); i=par<g.nc; Rm,Hr,Tm,Ht=mids(g.c[par[i]].astype(LD)); X=cheb_ld(g.n,(r[i]-Rm[:,None])/Hr[:,None]);Yy=cheb_ld(g.n,(t[i]-Tm[:,None])/Ht[:,None])
        q=np.zeros_like(v[i]); cf=g.core[par[i]].astype(LD)
        for a in range(g.n): q+=X[a]*sum(cf[:,a,b][:,None]*Yy[b] for b in range(g.n))
        v[i]=q; pi=4*np.arctan(LD(1)); j=np.rint(g.c[par[~i],2]/(PI/g.na)).astype(int); Yy=cheb_ld(g.n,(t[~i]-((j+LD(.5))*pi/g.na)[:,None])/(pi/2/g.na)); cg=g.g[j].astype(LD)
        v[~i]=sum(cg[:,b][:,None]*Yy[b] for b in range(g.n))*(r[~i]/g.R)**(-LD(g.b)); w=(z-al)**2 if k==0 else R*R; e=(r+al)**2 if k==0 else R*R; out.append(((v*W*w).ravel(),(v*W*e).ravel()))
    return out
def kern(p,zs,Rs,zt,Rt,q=1.):''')
rep("cells_subset=None):\n    \"\"\"Checks","cells_subset=None,probe=None):\n    \"\"\"Checks")
rep("    zc=rm*np.cos(tm);Rc=rm*np.sin(tm)\n    S=cells","""    ext=weights_ld(p,gs,tc,par,cF,ng); dev=0.
    for k in (0,1):          # both computations of the weights must agree, the larger one plus an allowance is used
        x,env=(v.astype(float) for v in ext[k]); dev=max(dev,float((np.abs(vec[k]-x)/env).max())); vec[k]=np.maximum(vec[k],x)*(1+1e-12)+1e-12*env; assert (vec[k]>=0).all()
    log('weights in double and in extended precision: largest difference %.1e of the size of the terms'%dev)
    if not dev<1e-12: return dict(majorant=True,core=False,tail=False,margin=-1.)
    zc=rm*np.cos(tm);Rc=rm*np.sin(tm)
    S=cells""")
rep("""        K=kern(p,z[i:i+ch,None],Q[i:i+ch,None],zf,Rf); Kc=kern(p,z[i:i+ch,None],Q[i:i+ch,None],zc[None],Rc[None])
        for k in (0,1): H[k][i:i+ch]=K[k]@vec[k]; E[k][i:i+ch]=Kc[k]@ec[k]
""","""        with upward():
            K=kern_up(p,z[i:i+ch,None],Q[i:i+ch,None],zf,Rf); Kc=kern_up(p,z[i:i+ch,None],Q[i:i+ch,None],zc[None],Rc[None])
            for k in (0,1): H[k][i:i+ch]=K[k]@vec[k]; E[k][i:i+ch]=Kc[k]@ec[k]
    if probe is not None: probe.update(p=p,gs=gs,tc=tc,par=par,cF=cF,ec=ec,vec=vec,far=far,S=S,idx=idx,H=H,E=E,eps=eps,zt=zt.ravel(),Rt=Rt.ravel(),R2=R2,rs=rs,ts=ts,nc=nc)
""")
rep("gmax,log); res['tail']","gmax,log,probe=probe); res['tail']")
rep("log,nsub=30,nr=64):","log,nsub=30,nr=64,probe=None):")
rep("""a=ts.ravel()[i]; K=kern(p,np.cos(a),np.sin(a),z,Q,0.); Kc=kern(p,np.cos(a),np.sin(a),rm*np.cos(tm),rm*np.sin(tm),0.)
        for k in (0,1): H[k,i]=(K[k].reshape(len(c),-1)*W).sum(1)@g_[k]; E[k,i]=(Kc[k]*er)@g_[k]
""","""a=ts.ravel()[i]; ca,sa,zm,Rm=np.cos(a),np.sin(a),rm*np.cos(tm),rm*np.sin(tm)
        with upward():
            K=kern_up(p,ca,sa,z,Q,0.); Kc=kern_up(p,ca,sa,zm,Rm,0.)
            for k in (0,1): H[k,i]=(K[k].reshape(len(c),-1)*W).sum(1)@g_[k]; E[k,i]=(Kc[k]*er)@g_[k]
""")
rep("cf=(h-nu*gn*DN)@dct(n).T\n","cf=(h-nu*gn*DN)@dct(n).T\n        if probe is not None: probe['tail%d'%k]=(ts,h,e_)\n")
rep("def trial_value(P,mass=None,log=lambda *a:None):","def trial_value(P,mass=None,log=lambda *a:None,probe=None):")
rep("    cells=[]\n    for i in range(-nh,nh):","""    # h > 0 on the whole support: values at centres of small boxes minus derivative bounds
    X0=(2*np.arange(16)+1)/16-1; T0=(np.arange(400)+.5)*PI/400; i_=np.arange(na_);b0=np.arange(nb); low=(np.einsum('iab,ap,bq->ipq',cf,Tv(na_,X0),np.cos(b0[:,None]*T0))).min((1,2))-(np.abs(cf).sum(2)@(i_**2))/16-(np.abs(cf).sum(1)@b0)*PI/800
    log('trial function: h > 0 on the whole support: %s, smallest lower bound on an interval relative to its size %.3f'%(bool((low>0).all()),(low/np.abs(cf).sum((1,2))).min()))
    if not (low>1e-9*np.abs(cf).sum((1,2))).all(): return -np.inf
    cells=[]
    for i in range(-nh,nh):""")
rep("""D=(w*den(x,t)*np.sin(t)**3*h*h).sum()
""","""
    # second computation of h and of the weights in extended precision (Chebyshev recurrences)
    lx,lw=gauss_ld(ng); cl=c.astype(LD); Xm,Hx,Tm,Ht=mids(cl); xl=Xm[:,None]+Hx[:,None]*np.repeat(lx,ng); tl_=Tm[:,None]+Ht[:,None]*np.tile(lx,ng); wl=(Hx*Ht)[:,None]*np.outer(lw,lw).ravel(); TA=cheb_ld(na_,(sg[:,None]*xl-x0[:,None])/LD(hw)); TB=cheb_ld(nb,np.cos(tl_))
    hl=sum(TA[a_]*sum(C_[:,a_,b][:,None].astype(LD)*TB[b] for b in range(nb)) for a_ in range(na_)); st=np.sin(tl_); D=float((wl*2*(4*np.arctan(LD(1)))**2*np.sqrt(2*d*np.cosh(xl)+2*a*(1-a)*np.cos(tl_))*st**3*hl*hl).sum()); ql=(wl*np.exp(LD(2.25)*xl)*st**3*hl).ravel().astype(float)
""")
rep("PP=np.exp(2.25*x)*np.sin(t)**3*h; q=(w*PP).ravel(); assert (h>1e-4*np.abs(h).max(1,keepdims=True)).all() or P.get('any');","PP=np.exp(2.25*x)*np.sin(t)**3*h; q=(w*PP).ravel(); dev=float(np.abs(q/ql-1).max()); assert dev<1e-11 and (ql>0).all(); q=np.minimum(q,ql)*(1-1e-11);")
rep("den=lambda x,t:2*PI**2*np.sqrt(2*d*np.cosh(x)+2*a*(1-a)*np.cos(t)); \n","\n")
rep("""    for i in range(0,len(q),ch_):       # symmetric kernel: block (i, j>=i) twice, minus the diagonal block
        K=kern1(p,z[i:i+ch_,None],R[i:i+ch_,None],z[None,i:],R[None,i:],tt[None,i:]); N+=2*(q[i:i+ch_]@(K@q[i:]))-q[i:i+ch_]@(K[:,:ch_]@q[i:i+ch_])
""","""    with upward():                      # lower bound of the sum: every step bounds -N from above
        for i in range(0,len(q),ch_):   # symmetric kernel: the diagonal block once, the blocks to its right twice
            K=kern1_neg(p,z[i:i+ch_,None],R[i:i+ch_,None],z[None,i:],R[None,i:],tt[None,i:]); b=q[i:i+ch_]; N+=b@(K[:,:ch_]@b)
            if i+ch_<len(q): N+=2*(b@(K[:,ch_:]@q[i+ch_:]))
    N=-N; aq=aq*(1+1e-10)
""")
rep("log('trial: %d cells, %d nodes, N=%.6f +- %.1e,","\n    if probe is not None: probe.update(p=p,c=c,e=e,q=q,z=z,R=R,zc=zc,Rc=Rc,tt=tt,C_=C_,sg=sg,x0=x0,hw=hw,N=N,eN=eN,D=D,eD=eD)\n    log('trial: weights agree to %.1e with extended precision'%dev); log('trial: %d cells, %d nodes, N=%.6f +- %.1e,")
rep("nu=.998; r=supersolution","nu=.998; rt=rounding_test(); say('upward rounding against exact rational values:',rt); r=supersolution")
rep("ok=exact_identities(P['m']) and exact_identities(Q['m'])\n","ok=rt and exact_identities(P['m']) and exact_identities(Q['m'])\n")
rep("%(k1,k2,k3))\n","%(k1,k2,k3))\n    lo,hi=.1,.4                   # comparison only: root of Lambda(m,3) = 2 Lambda_2(m) = 1, arXiv:1201.5740 Eq. (2.16)\n    for _ in range(60): mid=(lo+hi)/2; lo,hi=(mid,hi) if 2*two_plus_one(mid)>1 else (lo,mid)\n    say('for comparison: Theorem 2.2 of arXiv:1201.5740 at N = 3 gives stability for m > %.5f'%hi)\n")
open(f,'w').write(s)
E
python3 -I scratch/patch.py && cat > scratch/quick.py <<'E'
import sys,json,time,os; sys.path.insert(0,'out'); os.chdir('out'); sys.dont_write_bytecode=True
import verify as V, numpy as np
P=json.load(open('cert_stability.json'));Q=json.load(open('cert_instability.json')); print(V.rounding_test())
p=V.Model('2/25','3/50',P['eta']); rng=np.random.default_rng(0); a=np.exp(rng.uniform(-3,8,(4,200000)));a[0]*=rng.choice([-1,1],200000);a[2]*=rng.choice([-1,1],200000)
for q in (1.,0.):
    K=V.kern(p,*a,q)
    with V.upward(): U=V.kern_up(p,*a,q)
    print([((u/k-1).min(),(u/k-1).max()) for u,k in zip(U,K)])
k=V.kern1(p,*a,a[2]**2+a[3]**2)
with V.upward(): n=V.kern1_neg(p,*a,a[2]**2+a[3]**2)
print((-n/k-1).min(),(-n/k-1).max())
E
python3 -I scratch/quick.py; cd out; (python3 -I verify.py > ../scratch/r1.txt 2>&1; echo "exit $?" >> ../scratch/r1.txt) & sleep 100; cut -c1-220 /WORK/scratch/r1.txt
````

### TOOL RESULT  2026-12-23T09:10:06

````
Traceback (most recent call last):
  File "/WORK/scratch/quick.py", line 2, in <module>
    import verify as V, numpy as np
ModuleNotFoundError: No module named 'verify'
   [  0.1s] upward rounding against exact rational values: True
   [  7.9s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [  8.5s] weights in double and in extended precision: largest difference 3.8e-13 of the size of the terms
````

### TOOL CALL Bash  2026-12-23T09:10:19

````
command:
cd /WORK
cut -c1-200 scratch/r1.txt | tail -4; pkill -P $$ 2>/dev/null; ps -u $USER -o pid,args | grep "[p]ython3 -I verify.py" | awk '{print $1}' | xargs -r kill
cat > scratch/patch2.py <<'E'
f='out/verify.py'; s=open(f).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]); s=s.replace(a,b)
rep("""            K=kern_up(p,z[i:i+ch,None],Q[i:i+ch,None],zf,Rf); Kc=kern_up(p,z[i:i+ch,None],Q[i:i+ch,None],zc[None],Rc[None])
            for k in (0,1): H[k][i:i+ch]=K[k]@vec[k]; E[k][i:i+ch]=Kc[k]@ec[k]
""","""            for out,zz,RR,vv in ((H,zf,Rf,vec),(E,zc[None],Rc[None],ec)):
                for j in range(0,zz.shape[1],BL):
                    K=kern_up(p,z[i:i+ch,None],Q[i:i+ch,None],zz[:,j:j+BL],RR[:,j:j+BL])
                    for k in (0,1): out[k][i:i+ch]+=K[k]@vv[k][j:j+BL]
""")
rep("H=[np.empty(z.size) for _ in (0,1)];E=[np.empty(z.size) for _ in (0,1)]","H=[np.zeros(z.size) for _ in (0,1)];E=[np.zeros(z.size) for _ in (0,1)]")
rep("""            K=kern1_neg(p,z[i:i+ch_,None],R[i:i+ch_,None],z[None,i:],R[None,i:],tt[None,i:]); b=q[i:i+ch_]; N+=b@(K[:,:ch_]@b)
            if i+ch_<len(q): N+=2*(b@(K[:,ch_:]@q[i+ch_:]))
""","""            zi,Ri,b=z[i:i+ch_,None],R[i:i+ch_,None],q[i:i+ch_]; N+=b@(kern1_neg(p,zi,Ri,z[None,i:i+ch_],R[None,i:i+ch_],tt[None,i:i+ch_])@b)
            for j in range(i+ch_,len(q),BL): N+=2*(b@(kern1_neg(p,zi,Ri,z[None,j:j+BL],R[None,j:j+BL],tt[None,j:j+BL])@q[j:j+BL]))
""")
rep("LD=np.longdouble\n","LD=np.longdouble; BL=1024             # block length, keeps the work arrays in the cache\n")
rep("ch=6\n","ch=10\n"); rep("ch_=8\n","ch_=16\n")
open(f,'w').write(s)
E
python3 -I scratch/patch2.py
sed -i "s#sys.path.insert(0,'out')#sys.path.insert(0,os.path.abspath('out'))#" scratch/quick.py; python3 -I scratch/quick.py
(cd out; python3 -I verify.py > ../scratch/r2.txt 2>&1; echo "exit $?" >> ../scratch/r2.txt) &
sleep 45; cut -c1-220 scratch/r2.txt
````

### TOOL RESULT  2026-12-23T09:11:04

````
[  0.1s] upward rounding against exact rational values: True
   [  7.9s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [  8.5s] weights in double and in extended precision: largest difference 3.8e-13 of the size of the terms
True
[(np.float64(1.2476353283830122e-10), np.float64(0.027799794217694185)), (np.float64(2.220446049250313e-16), np.float64(2.55351295663786e-14))]
[(np.float64(8.881784197001252e-16), np.float64(2.1316282072803006e-14)), (np.float64(2.220446049250313e-16), np.float64(2.1538326677728037e-14))]
-2.098321516541546e-14 1.5543122344752192e-15
   [  0.1s] upward rounding against exact rational values: True
   [  7.7s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [  8.2s] weights in double and in extended precision: largest difference 3.8e-13 of the size of the terms
````

## ASSISTANT  2026-12-23T09:11:08

The comparison caught a slip of mine. The numerator of K₀ was missing a −λα₀² term, so the bound was valid but up to 3% loose. I'll fix it and restart.

### TOOL CALL Bash  2026-12-23T09:11:39

````
command:
cd /WORK
ps -u $USER -o pid,args | grep "[p]ython3 -I verify.py" | awk '{print $1}' | xargs -r kill
sed -i 's/Y=S+la\*zs+la\*zt; Yn=/Y=S+la*zs+la*zt+(-la)*(p.al*q); Yn=/; s/+la\*p.al\*q      # Y/+la*(p.al*q)      # Y/' out/verify.py; grep -c "(-la)\*(p.al\*q)" out/verify.py
# la*q-free check of rounding of p.al*q: q is 0 or 1, exact
python3 -I scratch/quick.py
(cd out; python3 -I verify.py > ../scratch/r3.txt 2>&1; echo "exit $?" >> ../scratch/r3.txt) &
cat > out/src/audit.py <<'E'
# compares the error bounds used by verify.py with true errors. not part of the proof. run from the folder of verify.py: python3 -I src/audit.py [stability|trial]
import sys,os,json; sys.path.insert(0,os.getcwd()); sys.dont_write_bytecode=True
import numpy as np, verify as V
rng=np.random.default_rng(5); PI=np.pi; ALL=True
def rec(name,err,bound):
    global ALL
    q=np.max(np.asarray(err)/np.asarray(bound)); ALL&=bool(q<=1); print('%-78s largest error/bound %.3f  %s'%(name,q,'ok' if q<=1 else 'VIOLATED'),flush=True)
def mfac(p):                     # Lemma 3 with the factors used in the code: complex kernels against the reference point
    for kind in 'rt':
        w=0.
        for _ in range(4000):
            r=np.exp(rng.uniform(-4,5)); th=rng.uniform(0,PI); wr=p.w(r); h=rng.uniform(.05,.3)*(wr if kind=='r' else wr/r); rho=rng.choice(V.RHOS[:8]); M=float(np.ravel(V.Mfac(kind,np.array([h]),np.array([r]),np.array([wr]),rho))[0])
            if not np.isfinite(M): continue
            f=rng.uniform(0,2*PI,24); d=h*((rho+1/rho)/2*np.cos(f)+1j*(rho-1/rho)/2*np.sin(f)); rr,tt=(r+d,th) if kind=='r' else (r,th+d); s=np.exp(rng.uniform(-4,5)); a=rng.uniform(0,PI)
            ph=(np.arange(64)+.5)*2*PI/64; z,R=rr*np.cos(tt)+0*d,rr*np.sin(tt)+0*d; zs,Rs=s*np.cos(a),s*np.sin(a)
            def Q(z,R): G=zs*zs+Rs*Rs+z*z+R*R+p.C+p.lam*(zs*z+Rs*R*np.cos(ph)[:,None]); return G,G-p.lam*(zs-p.al)*(z-p.al)
            G,Pq=Q(z,R); G0,P0=Q(np.array([r*np.cos(th)]),np.array([r*np.sin(th)])); w=max(w,(abs(G0*P0/(G*Pq))/M).max(),(abs(G0*G0/(G*G))/M).max())
        rec('complex displacement factor, coordinate '+kind,w,1.)
def stability():
    P=json.load(open('cert_stability.json')); pr={}; S_=lambda S:np.unique(np.r_[0:6,rng.integers(0,len(S),24),len(S)-1]); 
    V.supersolution(P,P,.998,'full',lambda *a:None,S_,probe=pr); p,gs,tc,par,cF,S,idx=(pr[k] for k in ('p','gs','tc','par','cF','S','idx')); n=P['n']; nt=P['nt']; mfac(p)
    def cellint(zs,Rs,x,w):      # contributions of all cells for both sectors with a given one dimensional rule
        r,t=V.nodes(tc,x); rm,hr,tm,ht=V.mids(tc); T=V.Tv(nt,x); F=np.einsum('cab,ai,bj->cij',cF,T,T).reshape(len(tc),-1); W=(hr*ht)[:,None]*np.outer(w,w).ravel()*r*r*np.sin(t)*F; z,R=r*np.cos(t),r*np.sin(t)
        A=[gs[k].at(par,r,t)*W*((z-p.al)**2 if k==0 else R*R) for k in (0,1)]
        return lambda zs,Rs:[(V.kern(p,zs,Rs,z,R)[k]*A[k]).sum(1) for k in (0,1)]
    g8=np.polynomial.legendre.leggauss(P['ng']); x,w=np.polynomial.legendre.leggauss(12); g24=(np.r_[x/2-.5,x/2+.5],np.r_[w,w]/2)
    lo=cellint(0,0,*g8); hi=cellint(0,0,*g24); rm,_,tm,_=V.mids(tc); zc,Rc=rm*np.cos(tm),rm*np.sin(tm); q=[0.,0.]; qi=[0.,0.]; sh=(len(S),n,n); L=V.leb(n)
    for j in range(len(S)):
        r=rng.uniform(S[j,0],S[j,1]); t=rng.uniform(S[j,2],S[j,3]); a,b=lo(r*np.cos(t),r*np.sin(t)),hi(r*np.cos(t),r*np.sin(t)); Kc=V.kern(p,r*np.cos(t),r*np.sin(t),zc,Rc)
        m=V.mids(S[j:j+1]); X=V.Tv(n,np.array([(r-m[0][0])/m[1][0]])); Y=V.Tv(n,np.array([(t-m[2][0])/m[3][0]])); D=V.dct(n)
        for k in (0,1):
            fl=1e-13*np.abs(b[k]); q[k]=max(q[k],((abs(a[k]-b[k])-fl)/(pr['ec'][k]*Kc[k])).max()); h=pr['H'][k].reshape(sh)[j]; In=(X.T@(D@h@D.T)@Y)[0,0]; qi[k]=max(qi[k],abs(In-a[k].sum())/(pr['eps'][j]*h.max()+1e-10*h.max()))
    for k in (0,1): rec('Gauss error on each cell, sector %d, %d points s, %d cells'%(k,len(S),len(tc)),q[k],1.); rec('interpolation in s at random points, sector %d'%k,qi[k],1.)
    # part beyond R2 at the largest |s| of the core range
    x,w=np.polynomial.legendre.leggauss(40); u=np.linspace(0,12,25); th=(np.arange(18)[:,None]+(x+1)/2).ravel()*PI/18; wt=np.tile(w,18)*PI/36
    lr=(u[:-1,None]+(u[1]-u[0])*(x+1)/2).ravel(); wr=np.tile(w,24)*(u[1]-u[0])/2; r=pr['R2']*np.exp(lr)[:,None]; j=(th//(PI/18)).astype(int); Rmax=S[:,1].max()
    for k in (0,1):
        gam=np.einsum('jb,bj->j',gs[k].g[j],V.Tv(n,((th-(j+.5)*PI/18)/(PI/36)))); z,R=r*np.cos(th),r*np.sin(th); f=p.f(r+0*z,th+0*z); b=0
        for a in np.linspace(.01,PI-.01,9): b=max(b,(V.kern(p,Rmax*np.cos(a),Rmax*np.sin(a),z,R)[k]*(gam*(r/gs[k].R)**-gs[k].b)/f*((z-p.al)**2 if k==0 else R*R)*r**3*np.sin(th)*wr[:,None]*wt).sum())
        rec('part beyond R2, sector %d'%k,b,pr['far'][k])
    # the scaling step: direct value of T g at |s| >= 400 with the exact 1/f-majorant sums, against the bound in theta
    for k in (0,1):
        ts,h,e=pr['tail%d'%k]; w=0
        for sg in (400.,900.,4000.):
            for i in range(0,18,2):
                a=ts[i,rng.integers(n)]; jn=int(np.argmin(abs(ts[i]-a))); w=max(w,hi(sg*np.cos(a),sg*np.sin(a))[k].sum()/((h[i,jn]+e[i,jn])*(sg/gs[k].R)**-gs[k].b))
        rec('scaling step, sector %d, |s| = 400, 900, 4000'%k,w,1.)
def trial():
    P=json.load(open('cert_instability.json')); pr={}; V.trial_value(P,None,lambda *a:None,probe=pr); p,c,e=pr['p'],pr['c'],pr['e']; nx,nb=pr['C_'].shape[1:]
    def rule(x,w):
        r,t=V.nodes(c,x); xm,hx,tm,ht=V.mids(c); xi=(pr['sg'][:,None]*r-pr['x0'][:,None])/pr['hw']; h=np.einsum('cab,acp,bcp->cp',pr['C_'],np.cos(np.arange(nx)[:,None,None]*np.arccos(np.clip(xi,-1,1))),np.cos(np.arange(nb)[:,None,None]*t))
        W=(hx*ht)[:,None]*np.outer(w,w).ravel()*np.exp(2.25*r)*np.sin(t)**3*h; s=np.exp(r); z,R=s*np.cos(t)+p.A,s*np.sin(t); D=((hx*ht)[:,None]*np.outer(w,w).ravel()*2*PI**2*np.sqrt(2*p.d*np.cosh(r)+2*p.a*(1-p.a)*np.cos(t))*np.sin(t)**3*h*h).sum()
        return z,R,W,D
    A=rule(*np.polynomial.legendre.leggauss(6)); B=rule(*np.polynomial.legendre.leggauss(14)); q=0; f=lambda z0,R0,A:(V.kern1(p,z0,R0,A[0],A[1],A[0]**2+A[1]**2)*A[2]).sum(1)
    for i in rng.integers(0,len(c),150):
        th=rng.uniform(0,PI); s=np.exp(rng.uniform(-12,12)); z0,R0=(pr['zc'][i],pr['Rc'][i]) if i%2 else (s*np.cos(th)+p.A,s*np.sin(th)); a,b=f(z0,R0,A),f(z0,R0,B); q=max(q,((abs(a-b)-1e-13*abs(b))/(e*V.kern1(p,z0,R0,pr['zc'],pr['Rc'],pr['zc']**2+pr['Rc']**2))).max())
    rec('trial charge: Gauss error on each cell, 150 points s, %d cells'%len(c),q,1.); rec('trial charge: error of D',abs(A[3]-B[3]),pr['eD']+1e-9)
    C=rule(*np.polynomial.legendre.leggauss(8)); n=len(C[2].ravel()); zz,RR,ww=(v.ravel() for v in C[:3]); tt=zz*zz+RR*RR; sel=rng.choice(n,1500,replace=False); print('trial charge: N lower sum %.7f, error bound %.1e'%(pr['N'],pr['eN']))
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'all'
    if m!='trial': stability()
    if m!='stability': trial()
    print('ALL BOUNDS HOLD' if ALL else 'A BOUND IS VIOLATED'); sys.exit(0 if ALL else 1)
E
sed -i '/^    C=rule(\*np.polynomial.legendre.leggauss(8))/d' out/src/audit.py
sleep 50; cut -c1-220 scratch/r3.txt
````

### TOOL RESULT  2026-12-23T09:11:39

````
Exit code 144
````

### TOOL CALL Bash  2026-12-23T09:11:40

````
command:
cd /WORK/out
(python3 -I src/audit.py stability > ../scratch/a1.txt 2>&1; echo "exit $?" >> ../scratch/a1.txt) &
(python3 -I src/audit.py trial > ../scratch/a2.txt 2>&1; echo "exit $?" >> ../scratch/a2.txt) &
sleep 75; cd ..; tail -20 scratch/a1.txt | cut -c1-200; tail -8 scratch/a2.txt | cut -c1-200; cut -c1-220 scratch/r3.txt; date -u
````

### TOOL RESULT  2026-12-23T09:12:55

````
[1]-  Done                    ( python3 -I src/audit.py stability > ../scratch/a1.txt 2>&1; echo "exit $?" >> ../scratch/a1.txt )
[2]+  Done                    ( python3 -I src/audit.py trial > ../scratch/a2.txt 2>&1; echo "exit $?" >> ../scratch/a2.txt )
python3: can't open file '/WORK/out/src/audit.py': [Errno 2] No such file or directory
exit 2
python3: can't open file '/WORK/out/src/audit.py': [Errno 2] No such file or directory
exit 2
cut: scratch/r3.txt: No such file or directory
Wed Dec 23 09:12:55 UTC 2026
````

## ASSISTANT  2026-12-23T09:12:58

My kill pattern matched the shell that was running it, so nothing in that command took effect. I'll redo it, stopping only the verifier process, and write the audit file separately.

### TOOL CALL Write  2026-12-23T09:13:22

````
file_path:
/WORK/out/src/audit.py

content:
# compares the error bounds used by verify.py with true errors. not part of the proof. run from the folder of verify.py: python3 -I src/audit.py [stability|trial]
import sys,os,json; sys.path.insert(0,os.getcwd()); sys.dont_write_bytecode=True
import verify as V, numpy as np
rng=np.random.default_rng(5); PI=np.pi; ALL=True; leg=np.polynomial.legendre.leggauss
def rec(name,err,bound):
    global ALL
    q=float(np.max(np.asarray(err)/np.asarray(bound))); ALL&=bool(q<=1); print('%-82s largest error/bound %.3g  %s'%(name,q,'ok' if q<=1 else 'VIOLATED'),flush=True)
def mfac(p):
    """Lemma 3 with the factors used in the code: integrands at complex points against the reference point"""
    ph=(np.arange(64)+.5)*2*PI/64
    for kind in 'rt':
        w=0.;cnt=0
        for _ in range(3000):
            r=np.exp(rng.uniform(-4,5)); th=rng.uniform(0,PI); wr=p.w(r); h=rng.uniform(.05,.3)*(wr if kind=='r' else wr/r); rho=rng.choice(V.RHOS[:8])
            M=float(np.ravel(V.Mfac(kind,np.array([h]),np.array([r]),np.array([wr]),rho))[0])
            if not np.isfinite(M): continue
            cnt+=1; f=rng.uniform(0,2*PI,24); d=h*((rho+1/rho)/2*np.cos(f)+1j*(rho-1/rho)/2*np.sin(f)); rr,tt=(r+d,th+0*d) if kind=='r' else (r+0*d,th+d)
            s=np.exp(rng.uniform(-4,5)); a=rng.uniform(0,PI); zs,Rs=s*np.cos(a),s*np.sin(a)
            def Q(z,R):
                G=zs*zs+Rs*Rs+z*z+R*R+p.C+p.lam*(zs*z+Rs*R*np.cos(ph)[:,None]); return G,G-p.lam*(zs-p.al)*(z-p.al)
            G,PQ=Q(rr*np.cos(tt),rr*np.sin(tt)); G0,P0=Q(np.array([r*np.cos(th)]),np.array([r*np.sin(th)])); w=max(w,(abs(G0*P0/(G*PQ))/M).max(),(abs(G0*G0/(G*G))/M).max())
        rec('complex displacement factor, coordinate %s, %d cases'%(kind,cnt),w,1.)
def stability():
    P=json.load(open('cert_stability.json')); pr={}; r1=np.random.default_rng(6); pick=lambda S:np.unique(np.r_[0:6,r1.integers(0,len(S),24),len(S)-1])
    res=V.supersolution(P,P,.998,'full',lambda *a:None,pick,probe=pr); print('verifier accepts the sampled cells:',res); p,gs,tc,par,cF,S=(pr[k] for k in ('p','gs','tc','par','cF','S')); n=P['n']; nt=P['nt']; mfac(p)
    def rule(x,w):               # contributions of all cells for a given one dimensional rule
        r,t=V.nodes(tc,x); rm,hr,tm,ht=V.mids(tc); T=V.Tv(nt,x); F=np.einsum('cab,ai,bj->cij',cF,T,T).reshape(len(tc),-1); W=(hr*ht)[:,None]*np.outer(w,w).ravel()*r*r*np.sin(t)*F; z,R=r*np.cos(t),r*np.sin(t)
        A=[gs[k].at(par,r,t)*W*((z-p.al)**2 if k==0 else R*R) for k in (0,1)]
        def ev(zs,Rs): K=V.kern(p,zs,Rs,z,R); return [(K[k]*A[k]).sum(1) for k in (0,1)]
        return ev
    x,w=leg(12); lo=rule(*leg(P['ng'])); hi=rule(np.r_[x/2-.5,x/2+.5],np.r_[w,w]/2); rm,_,tm,_=V.mids(tc); zc,Rc=rm*np.cos(tm),rm*np.sin(tm); q=[0.,0.]; qi=[0.,0.]; D=V.dct(n)
    for j in range(len(S)):
        r=rng.uniform(S[j,0],S[j,1]); t=rng.uniform(S[j,2],S[j,3]); zs,Rs=r*np.cos(t),r*np.sin(t); a,b=lo(zs,Rs),hi(zs,Rs); Kc=V.kern(p,zs,Rs,zc,Rc)
        m=[v[0] for v in V.mids(S[j:j+1])]; X=V.Tv(n,np.array([(r-m[0])/m[1]])); Y=V.Tv(n,np.array([(t-m[2])/m[3]]))
        for k in (0,1):
            q[k]=max(q[k],((abs(a[k]-b[k])-1e-13*b[k])/(pr['ec'][k]*Kc[k])).max()); h=pr['H'][k].reshape(len(S),n,n)[j]; In=(X.T@(D@h@D.T)@Y)[0,0]; qi[k]=max(qi[k],(abs(In-a[k].sum())-1e-11*h.max())/(pr['eps'][j]*h.max()))
    for k in (0,1):
        rec('Gauss error on each cell, sector %d, %d points s, %d cells'%(k,len(S),len(tc)),q[k],1.); rec('interpolation in s at random points, sector %d'%k,qi[k],1.)
    # part beyond R2 at the largest |s| of the core range
    x,w=leg(40); u=np.linspace(0,12,25); th=(np.arange(18)[:,None]+(x+1)/2).ravel()*PI/18; wt=np.tile(w,18)*PI/36; lr=(u[:-1,None]+.5*(x+1)/2).ravel(); wr=np.tile(w,24)*.25; r=pr['R2']*np.exp(lr)[:,None]; j=(th//(PI/18)).astype(int); Rm=S[:,1].max()
    for k in (0,1):
        gam=np.einsum('jb,bj->j',gs[k].g[j],V.Tv(n,(th-(j+.5)*PI/18)/(PI/36))); z,R=r*np.cos(th),r*np.sin(th); f=p.f(r+0*z,th+0*z); b=0
        for a in np.linspace(.01,PI-.01,9): b=max(b,(V.kern(p,Rm*np.cos(a),Rm*np.sin(a),z,R)[k]*(gam*(r/gs[k].R)**-gs[k].b)/f*((z-p.al)**2 if k==0 else R*R)*r**3*np.sin(th)*wr[:,None]*wt).sum())
        rec('part beyond R2, sector %d'%k,b,pr['far'][k])
    # scaling step: direct sums at large |s| against the bound in theta (the part beyond R2 is left out, it is below the bound)
    for k in (0,1):
        ts,h,e=pr['tail%d'%k]; w_=0; cf=(h+e)@D.T
        for sg in (400.,900.,4000.):
            for i in range(0,18,2):
                y=rng.uniform(-1,1); a=(i+.5+y/2)*PI/18; w_=max(w_,hi(sg*np.cos(a),sg*np.sin(a))[k].sum()*(sg/gs[k].R)**gs[k].b/(cf[i]@V.Tv(n,np.array([y])))[0])
        rec('scaling step, sector %d, |s| = 400, 900, 4000'%k,w_,1.)
def trial():
    P=json.load(open('cert_instability.json')); pr={}; V.trial_value(P,None,lambda *a:None,probe=pr); p,c,e=pr['p'],pr['c'],pr['e']; nx,nb=pr['C_'].shape[1:]; zc,Rc=pr['zc'],pr['Rc']
    def rule(x,w):
        r,t=V.nodes(c,x); xm,hx,tm,ht=V.mids(c); xi=(pr['sg'][:,None]*r-pr['x0'][:,None])/pr['hw']; h=np.einsum('cab,acp,bcp->cp',pr['C_'],np.cos(np.arange(nx)[:,None,None]*np.arccos(np.clip(xi,-1,1))),np.cos(np.arange(nb)[:,None,None]*t),optimize=True)
        W0=(hx*ht)[:,None]*np.outer(w,w).ravel()*np.sin(t)**3*h; s=np.exp(r); return s*np.cos(t)+p.A,s*np.sin(t),W0*np.exp(2.25*r),(W0*h*2*PI**2*np.sqrt(2*p.d*np.cosh(r)+2*p.a*(1-p.a)*np.cos(t))).sum()
    A=rule(*leg(6)); B=rule(*leg(14)); q=0; f=lambda z0,R0,A:(V.kern1(p,z0,R0,A[0],A[1],A[0]**2+A[1]**2)*A[2]).sum(1)
    for i in rng.integers(0,len(c),150):
        th=rng.uniform(0,PI); s=np.exp(rng.uniform(-12,12)); z0,R0=(zc[i],Rc[i]) if i%2 else (s*np.cos(th)+p.A,s*np.sin(th)); a,b=f(z0,R0,A),f(z0,R0,B); q=max(q,((abs(a-b)-1e-13*abs(b))/(e*V.kern1(p,z0,R0,zc,Rc,zc**2+Rc**2))).max())
    rec('trial charge: Gauss error on each cell, 150 points s, %d cells'%len(c),q,1.); rec('trial charge: error of D',max(0,abs(A[3]-B[3])-1e-12*B[3]),pr['eD'])
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'all'
    if m!='trial': stability()
    if m!='stability': trial()
    print('ALL BOUNDS HOLD' if ALL else 'A BOUND IS VIOLATED'); sys.exit(0 if ALL else 1)

````

### TOOL RESULT  2026-12-23T09:13:22

````
File created successfully at: /WORK/out/src/audit.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-23T09:13:25

````
command:
cd /WORK
pgrep -u $USER -f '^python3 -I verify.py$' | xargs -r kill
grep -c "(-la)\*(p.al\*q)" out/verify.py
sed -i 's/Y=S+la\*zs+la\*zt; Yn=/Y=S+la*zs+la*zt+(-la)*(p.al*q); Yn=/; s/+la\*p.al\*q      # Y/+la*(p.al*q)      # Y/' out/verify.py; grep -c "(-la)\*(p.al\*q)" out/verify.py
python3 -I scratch/quick.py
(cd out; python3 -I verify.py > ../scratch/r3.txt 2>&1; echo "exit $?" >> ../scratch/r3.txt) &
(cd out; python3 -I src/audit.py stability > ../scratch/a1.txt 2>&1; echo "exit $?" >> ../scratch/a1.txt) &
(cd out; python3 -I src/audit.py trial > ../scratch/a2.txt 2>&1; echo "exit $?" >> ../scratch/a2.txt) &
sleep 80; for f in r3 a1 a2; do echo "== $f"; tail -22 scratch/$f.txt | cut -c1-220; done
````

### TOOL RESULT  2026-12-23T09:14:45

````
0
1
True
[(np.float64(1.1102230246251565e-15), np.float64(2.7755575615628914e-14)), (np.float64(2.220446049250313e-16), np.float64(2.55351295663786e-14))]
[(np.float64(8.881784197001252e-16), np.float64(2.1316282072803006e-14)), (np.float64(2.220446049250313e-16), np.float64(2.1538326677728037e-14))]
-2.098321516541546e-14 1.5543122344752192e-15
[2]-  Done                    ( cd out; python3 -I src/audit.py stability > ../scratch/a1.txt 2>&1; echo "exit $?" >> ../scratch/a1.txt )
[3]+  Done                    ( cd out; python3 -I src/audit.py trial > ../scratch/a2.txt 2>&1; echo "exit $?" >> ../scratch/a2.txt )
== r3
   [  0.1s] upward rounding against exact rational values: True
   [  8.1s] majorant F f >= 1 on 1188 cells, 1279556 boxes: True
   [  8.6s] weights in double and in extended precision: largest difference 3.8e-13 of the size of the terms
== a1
verifier accepts the sampled cells: {'majorant': True, 'core': True, 'tail': True, 'margin': 0.002619613729384375, 'tail_margin': 0.005164460272889924}
complex displacement factor, coordinate r, 2956 cases                              largest error/bound 0.878  ok
complex displacement factor, coordinate t, 2745 cases                              largest error/bound 0.845  ok
Gauss error on each cell, sector 0, 31 points s, 1188 cells                        largest error/bound 3.31e-09  ok
interpolation in s at random points, sector 0                                      largest error/bound 1.79e-08  ok
Gauss error on each cell, sector 1, 31 points s, 1188 cells                        largest error/bound 1.21e-08  ok
interpolation in s at random points, sector 1                                      largest error/bound 0  ok
part beyond R2, sector 0                                                           largest error/bound 0.0467  ok
part beyond R2, sector 1                                                           largest error/bound 0.0942  ok
scaling step, sector 0, |s| = 400, 900, 4000                                       largest error/bound 0.986  ok
scaling step, sector 1, |s| = 400, 900, 4000                                       largest error/bound 0.993  ok
ALL BOUNDS HOLD
exit 0
== a2
trial charge: Gauss error on each cell, 150 points s, 2856 cells                   largest error/bound 4.89e-05  ok
trial charge: error of D                                                           largest error/bound 0  ok
ALL BOUNDS HOLD
exit 0
````

### TOOL CALL Bash  2026-12-23T09:15:11

````
command:
cd /WORK
cat > scratch/docs.py <<'E'
f='out/proof.md'; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("This gives numbers e_c with |error| <= sum_c e_c K_k(s, centre of c).","This gives numbers e_c with |error| <= sum_c e_c K_k(s, centre of c). The integrand is nonnegative, since F_c > 0 (from F_c f >= 1) and g_k > 0.")
rep("(First replace the t integral for each real s, then the s integral for each node t.)","(First replace the t integral for each real s. The error is at most the integral over s of |density(s)| sum_c' e_c' K_1(s,c'). Then replace the s integral, in this bound and in the main term. This uses that the density is nonnegative, so that its modulus is analytic on each cell and Q(c) is its Gauss sum.) The density is nonnegative because h > 0 on the whole support. The program proves this from the values of h at the centres of 16 x 400 boxes on each interval, minus bounds for the derivatives: |T_i'| <= i^2 and |d cos(j theta)/d theta| <= j.")
i=s.index("## 7. Rounding"); j=s.index("## 8. What is new")
s=s[:i]+"""## 7. Rounding and a map of the error bounds

**Interval steps.** The majorant step F_c f >= 1 uses interval arithmetic with outward rounding.

**Large sums with directed rounding.** The sums H_i and their error sums, the sums of Section 5, and N are computed with the processor in the mode "round towards plus infinity". In this mode every +, *, / and square root returns an upper bound of the exact result. An expression built from increasing operations therefore gives an upper bound. A lower bound of x is obtained as minus an upper bound of -x.
- For H_i the program needs upper bounds of K_0 and K_1. It forms upper bounds of the numerator and of minus the denominator. X^2-B^2 and Y^2-B^2 are bounded below in this way, with Y = X - lambda(z-alpha0)(z'-alpha0) expanded so that it has no product of differences. A lower bound of sqrt(v) is v/(upper bound of sqrt(v)). The sums have nonnegative weights, so rounding up in the matrix products gives upper bounds.
- For N the program needs a lower bound. It sums upper bounds of -K_1 against nonnegative weights.
- The mode belongs to one thread, so the program uses one thread. It first compares sums, products, quotients, roots and matrix products in this mode with exact rational values. If the mode is not available it stops with an error.

**Weights.** The weights (Gauss weight, g_k, F_c, w_k and the volume factor) are short products. They are computed twice: in double precision, and in extended precision with other formulas (Gauss nodes refined by Newton steps, Chebyshev recurrences in place of the arccos form). The two agree to 4*10^(-13) of the size of the terms for claim 2, and the program stops if the difference exceeds 10^(-12) (10^(-11) for claim 4). It then uses the larger value plus 10^(-12) of the size of the terms for claim 2, and the smaller value reduced by 10^(-11) for claim 4. D_h is summed in extended precision.

**Short scalar computations.** The bounds e_c, the constants a, A, C, lambda, the nodes s and the final sums of at most 100 coefficients per cell are computed in double precision. They have fewer than 10^3 operations each and condition numbers below 10^3, so their relative errors are below 10^(-10). They are covered by factors 1+10^(-9) and 1-10^(-9). The smallest relative margin in any inequality is above 0.001. This last step is an estimate by hand and not an interval computation.

**Map of the error bounds.** Every line of the code for these bounds was compared with its derivation.

| Function in `verify.py` | Bound | Justification |
|---|---|---|
| `Mfac`, `Mfac_x` | growth of K at complex points | Lemma 3, worst corner of each of 24 arcs |
| `quad_err` | cell constants e_c | Lemma 4(ii), factor 16 = 8 times 2 (length of the other interval) |
| `interp_eps`, `leb` | interpolation in s | Lemma 4(iii) |
| `far` in `supersolution` | part r' > R2 | Section 4, "The part r' > R2" |
| `Sup`, `eg` in `supersolution` | sup of U, interpolation of r^(-11/5) | Section 4, "All s in a cell" |
| `Ylow`, `etaf` | lower bound of eta for large radius | Section 4, 1-tau <= 2/(|s|+1) |
| `scaling_tail` | profile, excess and ends | Section 5 |
| `b_`, `eN`, `eD` in `trial_value` | errors of N and D_h | Section 6, "Computation" |

The program `src/audit.py` compares these bounds with true errors, which it finds from finer rules. It checks single cells, random points s and random complex points. All bounds hold in every test (`runs/audit_stability.txt`, `runs/audit_trial.txt`). This is a test of the code and not a part of the proof.

"""+s[j:]
rep("arXiv:1201.5740, Theorem 2.2, gives m > 0.18897 at N = 3.","arXiv:1201.5740, Theorem 2.2, gives m > m*(3) at N = 3, where m*(3) is the root of 2 Lambda_2(m) = 1 (its Eq. (2.16)). The program recomputes this root as 0.1890.")
rep("and also the numerical threshold 13.384.","and also the numerical threshold 13.384. An open copy of the preprint exists in the SISSA repository, but its server certificate had expired and the text was not read. No proof here uses this sentence.")
rep("- New here: stability for 0.08 <= m < 0.1, instability","- Priority for the stated task m = 0.1 belongs to #5338. New here: stability for 0.08 <= m < 0.1, instability")
open(f,'w').write(s)
f='out/README.md'; s=open(f).read()
rep(s.split('\n')[0],"# 3+1 fermions with point interactions: unstable at m = 0.0744, above the 2+1 threshold 0.0735, and stable for every m >= 0.08")
rep("## Claims\n","New beyond the earlier public result #5338 (m >= 1/10, which has priority for the task m = 0.1): stability for 0.08 <= m < 0.1, and the whole instability part.\n\n## Claims\n")
rep("- The verifier does not search.","- The large sums are computed with directed (outward) rounding, the majorant with interval arithmetic. The machine must support directed rounding (x86-64 or arm64 with a C library that has fesetround), otherwise the program stops with an error.\n- `python3 -I src/audit.py` from this folder compares every error bound in the code with true errors (about 1 minute). It is a test of the code, not part of the proof.\n- The verifier does not search.")
rep("citing its reference [22], which could not be identified.","citing its reference [22], which could not be identified (an open copy exists in the SISSA repository, but its server certificate had expired).")
open(f,'w').write(s)
E
python3 -I scratch/docs.py; grep -n "2 minutes\|0.18897\|0.189" out/README.md out/proof.md | cut -c1-160; cut -c1-200 scratch/r3.txt | tail -n +4; date -u
````

### TOOL RESULT  2026-12-23T09:15:11

````
out/README.md:22:`python3 -I verify.py` from this folder. It needs numpy only and takes about 2 minutes on one core. The saved output is `check_output.txt`.
out/README.md:34:- arXiv:1201.5740, Theorem 2.2: stability for m > 0.18897 at N = 3. Issues #3286 and #3324 on PC-4071: m >= 5/18 and m >= 2/9 for all N.
out/README.md:43:arXiv:1201.5740, after Theorem 2.3: "When N>2 the problem remains open: no rigorous result is available for m*(2)<m<m*(N)." Here m*(2) is about
out/proof.md:168:- Closest earlier results: public issue #5338 on this problem (posted the same day, before this work) claims stability for m >= 1/10. arXiv:120
Wed Dec 23 09:15:11 UTC 2026
````

### TOOL CALL Bash  2026-12-23T09:15:12

````
command:
cd /WORK
python3 -I /TOOLS/list_issues.py PC-90638 | grep "^#" | cut -c1-200
python3 -I /TOOLS/list_issues.py --comments 5054 | tail -1
for i in $(seq 25); do grep -q "^exit" scratch/r3.txt && break; sleep 4; done; cut -c1-220 scratch/r3.txt | tail -n +4; uptime
````

### TOOL RESULT  2026-12-23T09:16:54

````
#5338 by wwwbxy123, 2026-12-23T08:13:31Z, labels type:solution,needs-review,no-checker,needs-credit-info
5 comment(s) on #5054
   [132.8s] node ratio for r<25: 0.99464, for r>25: 0.98830
   [132.8s] sector k=0: node ratio max 0.99464, quadrature error 1.0e-04, interpolation error 5.4e-04, far part 5.1e-04, smallest margin 0.0022 at r=0.24
   [132.9s] node ratio for r<25: 0.99323, for r>25: 0.98034
   [132.9s] sector |k|>=1: node ratio max 0.99323, quadrature error 5.5e-05, interpolation error 5.3e-04, far part 2.5e-04, smallest margin 0.0038 at r=0.57
   [136.8s] inner excess term 1.23e-03
   [136.8s] sector k=0, |s|>=400: node ratio max 0.98907, error 1.5e-03, smallest margin 0.0052
   [136.8s] inner excess term 6.83e-04
   [136.8s] sector |k|>=1, |s|>=400: node ratio max 0.98832, error 9.0e-04, smallest margin 0.0072
   [137.0s] closed forms of K_0, K_1 against direct azimuthal integration: largest relative difference 4.7e-13
CLAIM 1: PASS  exact identities, positivity of the comparison kernel, F f >= 1 for the partition (m = 2/25, alpha = 3/50)
CLAIM 2: PASS  supersolution T g <= 0.998 g in all sectors, so T_off >= -0.998 T_diag at m = 2/25
   [137.1s] second derivative of L in a: -31.170332, minus the integral: -31.170307
CLAIM 3: PASS  stability for every m >= 2/25 and every alpha (claim 2 and concavity)
   [137.1s] trial function: h > 0 on the whole support: True, smallest lower bound on an interval relative to its size 0.060
   [181.4s] trial: weights agree to 2.7e-13 with extended precision
   [181.4s] trial: 2856 cells, 102816 nodes, N=29.543901 +- 2.8e-03, D=29.457083 +- 8.5e-09, ratio >= 1.00285
CLAIM 4: PASS  trial charge: -T_off/T_diag >= 1.00285 > 1.002 at m = 93/1250 = 0.0744, so instability for every m <= 0.0744
   [181.4s] 2+1 values at m = 0.0744, 0.0735, 0.0734: 0.991345 0.999921 1.000884
   [181.4s] for comparison: Theorem 2.2 of arXiv:1201.5740 at N = 3 gives stability for m > 0.18897
CLAIM 5: PASS  2+1 system stable at m = 0.0735 and at 0.0744, so m_c(3+1) >= 0.0744 > m_c(2+1), with m_c(2+1) in (0.0734, 0.0735)
   [194.5s] control 1, same certificate with the too small constant 0.98: rejected = True margin -0.0166
   [203.2s] control 2, one cell of the certificate lowered by 3 percent: rejected = True margin -0.0301
 09:16:54 up 22 days, 10:27,  4 users,  load average: 178.70, 173.89, 175.60
````

## ASSISTANT  2026-12-23T09:16:58

Claims 1–5 pass with outward rounding, with every ratio and margin unchanged to the printed digits. I'll write the final files once the last control finishes.

### TOOL CALL Bash  2026-12-23T09:17:08

````
command:
cd /WORK
for i in $(seq 25); do grep -q "^exit" scratch/r3.txt && break; sleep 3; done; tail -4 scratch/r3.txt | cut -c1-160
grep -q "^exit 0" scratch/r3.txt || exit 1
grep -v "^exit" scratch/r3.txt > out/check_output.txt; echo "exit 0" > out/runs/verify_exit.txt
grep -v "^exit" scratch/a1.txt > out/runs/audit_stability.txt; grep -v "^exit" scratch/a2.txt > out/runs/audit_trial.txt
sed -i '1s/about 2 minutes on one core/3 to 4 minutes on one busy core/' out/verify.py; sed -i 's/takes about 2 minutes on one core/takes 3 to 4 minutes on one core of a busy machine/' out/README.md
sed -n 1p out/verify.py; rm -rf out/__pycache__
D=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E

## $D: revision after a review
- Rounding: the large sums in claims 2 and 4 now use directed rounding, tested against exact rational values. The weights are computed twice (double and extended precision, difference below 4e-13 of the size of the terms). The results did not change in the printed digits.
- While testing the new kernel bounds, one was found to be valid but up to 3 percent loose, because of a missing term. Fixed. The bounds are now within 3e-14 of the plain values.
- Audit: every error bound in the code was compared with its derivation. One gap was found and closed: the error bound for the trial charge needs h > 0 between the quadrature nodes, not only at the nodes. The program now proves this. The stated ratio does not change.
- Audit program src/audit.py: all bounds hold against true errors from finer rules (runs/audit_stability.txt, runs/audit_trial.txt).
- J. Phys. A 49 (2016) 105301: tried the open copy in the SISSA repository. The server certificate had expired, so the text was not read. The disclosure stays.
- The title now leads with the new part. The root m*(3) = 0.18897 is recomputed from Eq. (2.16) of arXiv:1201.5740.
- Full run of verify.py: claims 1 to 6 pass, exit 0. Public issue search: still only #5338, thread #5054 unchanged.
E
python3 -I - <<'E'
import json;p='out/summary.json';r=json.load(open(p))
r['title']="3+1 fermions: unstable at m = 0.0744, above the 2+1 threshold 0.0735, and stable for all m >= 0.08"
r['checker_note']="verify.py (numpy only, 3 to 4 minutes on one core, exit 0) evaluates both certificates without any search, with proved error bounds and directed rounding in all large sums. Three negative controls are rejected, and separate programs confirm the error bounds and the key values."
r['builds_on']=r['builds_on'].replace("is compared, not used.","is compared, not used. It has priority for the task m = 0.1.")
n=r['notes'];k=[i for i,x in enumerate(n) if x.startswith("The computation uses double")][0]
n[k]="Rounding: interval arithmetic for the majorant, directed rounding for the large sums, two computations of the weights. Short scalar formulas use double precision with an allowance of 1e-9, estimated by hand."
n.append("The value m*(3) = 0.18897 of arXiv:1201.5740 is recomputed from its Eq. (2.16).")
json.dump(r,open(p,'w'),indent=1); print(len(r['title']),r['builds_on'],len(n))
E
grep -n ";" out/*.md out/summary.json | head -5; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|scratch/|read_paper\.py" out | head -5 | cut -c1-150
python3 -I -c "import ast;ast.parse(open('out/verify.py').read());print('syntax ok')"; du -sh out; ls out out/runs | tr '\n' ' '; sed -n 1,12p out/README.md | cut -c1-250; date -u
````

### TOOL RESULT  2026-12-23T09:17:24

````
[236.3s] control 3, trial charge at the stable mass m = 0.08: ratio 0.9493, rejected = True
CLAIM 6: PASS  negative controls are rejected
ALL CLAIMS PASS (236 s)
exit 0
"""Checks the claims of README.md. Run: python3 -I verify.py (numpy only, 3 to 4 minutes on one busy core). See proof.md."""
98 None. Issue #5338 (stability for m >= 1/10) appeared shortly before this work and is compared, not used. It has priority for the task m = 0.1. The partition of the diagonal is also used in #3286 and #3324 on PC-4071. 8
syntax ok
928K	out
out: README.md cert_instability.json cert_stability.json check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/runs: audit_stability.txt audit_trial.txt s4a.json s5_6par.json s5_6par.log spot_check.txt verify_exit.txt # 3+1 fermions with point interactions: unstable at m = 0.0744, above the 2+1 threshold 0.0735, and stable for every m >= 0.08

Three identical fermions of mass 1 and one particle of mass m, with the quadratic form F_alpha of Moser and Seiringer (arXiv:1609.08342, N = 3).

**Result.** The system is stable for every m >= 2/25 (mass ratio at most 12.5). It is unstable for every m <= 93/1250 = 0.0744 (mass ratio at least 13.4409). So the critical mass satisfies 0.0744 <= m_c(3+1) <= 0.08. It lies strictly above the 2+1 cr

This answers milestone 2 of the problem and the second alternative of milestone 3. It also contains milestone 1.

New beyond the earlier public result #5338 (m >= 1/10, which has priority for the task m = 0.1): stability for 0.08 <= m < 0.1, and the whole instability part.

## Claims

Wed Dec 23 09:17:24 UTC 2026
````

### TOOL CALL Bash  2026-12-23T09:17:27

````
command:
cd /WORK/out
timeout 100 python3 -I src/spot_check.py | tail -6; rm -rf __pycache__ src/__pycache__; diff <(timeout 100 python3 -I src/spot_check.py | tail -6) <(tail -6 runs/spot_check.txt) && echo same; ls | grep -c pycache
````

### TOOL RESULT  2026-12-23T09:17:32

````
partition 0.0
(0.2, 0.3) [0.99049 0.9905 ]
(1.0, 1.0) [0.9905 0.9905]
(3.0, 2.5) [0.9905  0.99051]
(20.0, 0.7) [0.99058 0.99077]
(60.0, 1.5) [0.97627 0.97876]
same
1
````

### TOOL CALL Bash  2026-12-23T09:17:34

````
command:
cd /WORK; rm -rf out/__pycache__ out/src/__pycache__; ls out; python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'])"
````

### TOOL RESULT  2026-12-23T09:17:34

````
README.md
cert_instability.json
cert_stability.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
[setup value] full solution
````

## ASSISTANT  2026-12-23T09:17:35

Done.
