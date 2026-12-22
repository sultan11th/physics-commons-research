# PC-90523: a certified Trotter bound 10 to 21 times below the v2 coefficient on record files

**Result.** A polynomial-time bound $A'$ for ordered number-conserving CSA/DF sums, valid on the whole electron sector for every $t$ and $r$. On accepted public files it is far below half of the coefficient $A$ of the QArena v2 rules, which is the test in the optional analytic extension of the problem.

| File | $A$ (reported lower endpoint) | $A'$ (upper bound) | $A/A'$ |
|---|---|---|---|
| Fe4S4 #14 | 9584.92 | 435.71 | 21.9 |
| Fe4S4 #19 (lowest Fe4S4 score on the board, 2026-12-22) | 5542.87 | 397.29 | 13.9 |
| FeMoco #20 (lowest FeMoco score on the board, 2026-12-22) | 54836.62 | 5336.01 | 10.2 |

**The primary question stays open.** The v2 score uses $A$, not $A'$, so no leaderboard score changes.

## Claims
1. The bound of `proof.md` holds for every ordered CSA/DF sum. The proof is in `proof.md`. The program also compares each part with exact matrices on nine small sectors, and a negative control with wrong constants fails.
2. Fe4S4 file #14: $A'\le435.71\le A/2$, with a nonzero commutator.
3. Fe4S4 file #19: $A'\le397.29\le A/2$, with a nonzero commutator.
4. FeMoco file #20: $A'\le5336.01\le A/2$, with a nonzero commutator.
5. The direct double-commutator step matters. Without it the same program gives 936.44 on #19.
6. With $A'$ and the reported reconstruction residual, file #19 meets the 0.0016 error budget at $t=1$ with 515 steps and 883,760,600 rotations, below $10^9$. This is not its v2 score (that is 3,298,228,880) and it does not answer the primary question.

Supplementary, not part of the numbered claims: P450 #21 gives $A'\le28815.17$ (reported $A$ 70116.00) and Ru XVIII #22 gives $A'\le2538.59$ (reported $A$ 15441.07). The program checks both with `--supplement`, and the output is in `runs/supplement.log`.

## Reproduce
`python3 -I verify.py` from this folder (numpy needed, about 6 minutes on one core). The output of our run is in `check_output.txt`. `python3 -I verify.py --one 19` prints one line per fragment. For the supplementary rows, download https://qarena.ai/a/4945.json (P450) and https://qarena.ai/a/4946.json (Ru) and run `python3 -I verify.py --supplement 4945.json 4946.json` (about 8 minutes, hashes are checked). Add `--pad 1024` to any call for the rounding test. `python3 -I verify.py --file PATH N ETA POLICY_JSON` runs any other file.

## Limits
- The values of $A$, the residuals and the scores are read from the public reports. The report pages of all five files were opened twice and agree. The verifier source needs an account and was not run.
- The reports carry the verifier build c29d6d630bb79ac4 and do not print the label v2. The submissions are dated after the v2 date. The public version history of the board says that version 2 of 13 December 2026 is current and that it changed only the runner file `run_one.py`, which "cannot alter any verdict or score here", so the verdicts are the same under both versions.
- The bound is not claimed to be optimal. Its distance to the true Trotter error on these files is unknown.
- Rounding control assumes IEEE double precision and the standard error model for matrix products. It is not directed-rounding interval arithmetic, so the last printed digit of $A'$ depends on that model. With all rounding allowances multiplied by 1024 the bounds are 436.18, 397.74 and 5344.35, still more than 5 times below $A/2$.
- The result answers the optional extension only.

## Data credit
`data/sub14.json.xz` is QArena submission #14 by grayarealabs. `data/sub19.json.xz` and `data/sub20.json.xz` are submissions #19 and #20 by joulebeat. All are CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), only recompressed here. The SHA-256 of the unpacked files matches the submission pages and is checked by the program.
