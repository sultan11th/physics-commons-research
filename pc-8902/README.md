# The two-state private code is optimal on the dephrasure slice q = 3p (and for every p, q)

**Answer: yes.** For every p in [0, 1/6] some lambda makes the two-state ensemble (1/2, lambda|+><+| + (1-lambda)|-><-|), (1/2, swapped) maximise I(X:B) - I(X:E) over all input ensembles of N(p,3p).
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
5. The numerical inequalities used by hand for the end ranges eta <= 0.002 and eta >= 4, in interval arithmetic.
6. The constants on the slice, two numerical tests of the theorem from output matrices (local optimisation with up to 4 states, and linear programming over all ensembles from a grid of states at 8 values of p in the strip), and the negative controls.
   These two tests are evidence only and no part of the proof.

## Reproduce

    cd out
    python3 -I verify.py        # about 3 minutes on one core, needs numpy, scipy and mpmath
    python3 -I verify.py 3      # one claim only

The saved output is `check_output.txt`. Two further tests are not part of the proof. `src/envelope_lp.py SEED COUNT` computes the convex envelope by linear programming directly from output matrices.
`src/random_inequalities.py SEED` samples the two convexity inequalities in floating point. Their outputs are in `runs/`.

## What was known, and what is new

- Closest earlier result: Physics Commons issue #2794, Theorem 1. It proves optimality for q <= j(p), which is p <= 0.10819225 on the slice. Section 5 of the proof covers that range again by the same kind of max-minus-min argument.
- Physics Commons issue #1753 shows that the private information vanishes for q >= g(p) = a^2/(1+a^2), which is p >= 0.12145073 on the slice.
- New: the strip between the two, 0.10819225 < p < 0.12145073 on the slice, and j(p) < q < g(p) for every p. This was the open part.

## What stays open

Nothing of the stated question. The theorem is about one channel use. It says nothing about several uses or the regularised private capacity.
