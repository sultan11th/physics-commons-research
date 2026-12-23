# PC-90531: the MI-NH gap of a faithful model can close at two copies

**Result.** The answer to the question is no. An explicit faithful two-parameter model in dimension six (rational entries, cost `W = I`) has

- one copy: `C_NH(1) <= 0.8754526 < 0.8767146 <= C_MI(1)`,
- two copies: `C_MI(2) = C_NH(2)` exactly, with common value in `[0.4127385700, 0.4127385702]`.

The model is a direct sum, `0.99` times a qubit block plus `0.01` times a four-level block. `C(M)` is the bound for the full `M`-copy state with no extra factor `M`, and NH uses `L_ij = L_ji = L_ij^†`. Full definitions are in `proof.md`, Section 1.

## Claims

1. The model is valid: `S > 0`, `Tr S = 1`, `D_1, D_2` traceless, Hermitian, linearly independent.
2. `C_NH(1) <= 0.8754526` (exact feasible point).
3. `C_MI(1) >= 0.8767146`, so the one-copy gap is at least `0.0012621` (about 0.14 percent, exact dual certificate, all POVMs).
4. `C_MI(2) = C_NH(2)`, attained by a projective measurement (exactness criterion, Lemma 4, with a Newton-Kantorovich proof that an exact solution exists).
5. The effect is not fine tuned. It holds on an open set of real symmetric six-level models and cost matrices. This is proved by an argument (`proof.md`, Section 5). The program checks its inputs, an invertible Jacobian and strict inequalities, and also certifies one nearby model that is irreducible, so not a direct sum.

## Reproduce

`python3 -I verify.py` (needs numpy, takes a few seconds, exits 0 only if all claims pass). It reads the certificates and does not repeat any search. The output is in `check_output.txt`. A stress test repeats claim 4 with rounding allowances 1000 times larger. The negative controls are a lowered dual matrix, a perturbed two-copy solution, a lowered `L`, and the related model with `D_2/4`, whose solution violates the dual inequality.

Files: `cert_one_copy.json`, `cert_two_copies.json`, `control_two_copies.json` (certificates), `src/gen.py` (made them, run `python3 -I src/gen.py src .` with numpy and scipy), `src/crosscheck.py` (separate floating-point test on the full 36-dimensional space, output in `runs/crosscheck.txt`), `src/scan_weights.py` and `src/random_gap_search.py` (exploration, outputs in `runs/`).

## Relation to earlier results

- arXiv:2208.07386v4, Table 2, says for MI against NH: "GPT does not hold in general (Corollary 21 ). $S\succ 0$ remains open". Its Corollary 21 closes the gap at two copies for a rank-deficient state. New here: the same for a faithful state, with the NH bound at two copies strictly above the SLD bound. The model is real, so its Holevo and SLD bounds coincide, numerically 0.82130 at one copy and 0.41065 at two, against 0.41274 for MI and NH at two copies.
- Public issue #4722 proves persistence for two symmetric families of faithful models and leaves the general implication open. The present example shows that the general implication is false. It has no such symmetry.
- arXiv:2609.36874 closes a gap to the Holevo bound at two copies with a rank-two state and proves persistence for that bound at full rank. It leaves persistence of an MI-NH gap unresolved.

## Open

Copy numbers `M >= 3` for this model, the smallest dimension of a faithful counterexample, and complex perturbations in claim 5.
