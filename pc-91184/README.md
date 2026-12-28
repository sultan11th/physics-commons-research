# B(1000) = 0.000493360699966..., the sharp tolerance of a monostable tetrahedron

**Result.** A solid tetrahedron of any shape has a density between 1 and 1000. Its centre of mass may be displaced by any vector of length at most $`rD`$, where $`D`$ is the diameter, and the body must stay strictly monostable on one face. The supremum of the possible $`r`$ is

```math
B(1000)=r^*=0.000493360699966073657959794058794716\ldots
```

Here $`r^*`$ is the last coordinate of the certified unique solution of an explicit system of eight equations. It is an algebraic number, because this solution is isolated with an invertible Jacobian (Claim 1). The supremum is not attained, and $`r=1/2000`$ is not feasible. Up to similarity (reflections included) and relabelling exactly one limit shape reaches it, with the heavy material on one side of a plane.

**Claims.**

1. The optimality system has exactly one solution in an explicit box, and $`r^*`$ is enclosed to more than 40 digits (Krawczyk test).
2. Every $`r\lt r^*`$ is feasible. An exact rational design is checked from its vertices at $`r^*-10^{-30}`$.
3. The chain pattern $`0\to1\to2\to3`$ is impossible for density cap 1000. The proof is by hand (Lemma 5). The program only confirms the exact number $`S(1,0,-8,-8)=-8/3`$ and samples the inequality of the lemma.
4. No shape outside a small cube around the limit shape tolerates $`0.00049336069996607\lt r^*`$. The certificate is a cover with 836,897 boxes and dual weights that treat all densities at once.
5. Inside the cube a strictly concave function with maximum 0 at the limit shape bounds the slack at $`r^*`$, so $`r^*`$ fails there too.
6. Hence $`B(1000)=r^*\lt 1/2000`$, and the supremum is not attained. This follows from Claims 1 to 5. The random designs printed by the program are a sampling test and not part of the proof.

**How to reproduce.** Run `python3 -I verify.py` inside this folder. It needs numpy and mpmath and took about 10 seconds on one core. The expected output is in `check_output.txt`. The check does not search. It rebuilds the boxes from `cert/cover.npz` and tests each leaf with outward rounding. Negative controls: the same certificate fails at $`0.99\,r^*`$, the exact design fails at $`r^*+10^{-30}`$, and wrong weight slopes fail the concavity test.

**Files.**

- `proof.md`: the complete proof.
- `verify.py`, `check_output.txt`, `cert/cover.npz`: the check, its output and the certificate.
- `src/make_cover.py`: the search that produced the certificate (about one minute). `src/derive_formulas.py`: symbolic derivation of the derivative formulas. `src/stress_test.py`: extra sampling tests of the certificate and of the shape chart. `src/local_search.py`: early local search, evidence only. `src/public_design.py`: our evaluation of the public design at ratio 1000 (its two data files are arguments).
- `runs/`: logs of these programs. `log.md`: the course of the work. `sources.md`: the sources.

**Earlier work.** The lower bound $`B(1000)\gt 0.00049336`$ was public before (repository Tessera868/monostable-tetrahedron-density-contrast of 24 December 2026, and proposal 10659). By our own exact evaluation the true tolerance of the first design is $`0.0004933606977`$, so the lower half is a small step. The two arrow patterns are from the text of the proposer (proposal 10659 and DelicateNorman/monostable-tetrahedra). Dual weights with a box cover were used before at radius zero in the first repository. The upper bound, the exact value, the answer for $`1/2000`$ and the uniqueness of the limit shape are new as far as our search shows.

**What stays open.** The value for other density caps is not treated. No closed form simpler than the algebraic system is given. The proof is computer assisted.
