# Yes: one repeated pulse pair is optimal for all parameters and all periods

**Result.** Let $`0\lt \eta\lt 1`$, $`v\gt 0`$ and $`\alpha\lt p,q\lt 1`$ be arbitrary. For every $`N\ge1`$ and every period with positive dwell times,

```math
\frac{\log\rho(U)-pX-qY}{N}\le\max_{a,b\gt 0}\{\log\rho(E(b)^*E(a))-pa-qb\}.
```

This is the full question, answered yes. There is no smallness condition, no threshold and no numerical input in the proof.

**Idea.** All factors $`E(a)`$ and $`E(b)^*`$ are symmetric matrices, so a pulse sequence and its mirror image are transposes of each other. An optimal infinite chain is compared with its own mirror images. Second-order optimality fixes the sign of the asymmetry of the state at every pulse, and the sign alternates. So the asymmetry vanishes somewhere inside every dwell. Cutting there splits the chain into halves of real pulse pairs, and each half is bounded by the best pair.

## Claims

1. The inequality above holds for all parameters and all periods. *Proved in `proof.md`, Sections 3 to 7.* `verify.py` only tests it numerically.
2. The algebraic identities used in the proof, (2.1), (4.1) and (5.1), hold. *Proved in `proof.md` and verified symbolically by `verify.py`.*
3. Sign lemma (Lemma 7): at an optimal pulse the asymmetry component $`n_y`$ has positive real part at a change from $`-`$ to $`+`$ and negative real part at a change from $`+`$ to $`-`$. *Proved in `proof.md`.* `verify.py` checks the algebra symbolically, runs exact rational cases and a random test.
4. Mechanism (Lemmas 6 and 8): the mirror bounds hold and $`n_y`$ vanishes inside every dwell. *Proved in `proof.md`.* `verify.py` tests this at 60 best pairs, where the zero is at half dwell. It tests the mirror bound in the form (4.2) with two independent times.
5. Equality: if a period attains the bound, then its dwells are made of halves of maximizing pairs. If the maximizing pair is unique, only its repetitions attain the bound. *Proved in `proof.md`, Section 8.* `verify.py` tests three repetitions and perturbed periods.

PASS for claims 1, 4 and 5 means that a floating-point test found no violation. The theorem itself rests on the written proof.

## How to reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, scipy and sympy, and runs in about 6 seconds. It includes three negative controls that must be rejected. The output is in `check_output.txt`.

`src/attack.py SEED SECONDS` is a separate search for a counterexample with its own matrix exponential and optimiser. Its eight runs in `runs/` cover 3979 parameter points and 11937 starts with $`N=2,3,4`$ and found no violation.

## What stays open

The question as stated is settled. We do not prove that the maximizing pair is unique for all parameters. The question does not ask for this.

## Closest earlier results

* The [note that posed the question](https://github.com/DelicateNorman/telegraph-pulse-pairs/blob/f6dc13157d28ef6eeb7eca372c6a7f74032a4af3/proof.md) (proposal issue [#14434](https://github.com/OpenRSI-Foundation/physics-commons/issues/14434)) proves the inequality for $`p=q`$, on an open neighbourhood of such points, in the limit $`\eta=0`$, at four examples and on four small rectangles of $`(p,q)`$. Its two-norm test was not known to work always.
* Issue [#15463](https://github.com/OpenRSI-Foundation/physics-commons/issues/15463), [proof file](https://github.com/DTitovAI/physics-commons-research/blob/03da0a9d6852452e7d5645937f00213248322a55/pc-91498/proof.md): weak coupling, scaled prices in a compact set, $`v`$ below an unspecified threshold.
* Issue [#15516](https://github.com/OpenRSI-Foundation/physics-commons/issues/15516), [proof file](https://github.com/JRMark-Lab/openphysics/blob/762583b75a7de38e1ed3256a5000459fd4881862/PC-91498/proof.md), and a [public comment on it](https://github.com/OpenRSI-Foundation/physics-commons/issues/15516#issuecomment-8237095204): strong coupling, $`v`$ above a threshold, and small reference losses.
* Issue [#15617](https://github.com/OpenRSI-Foundation/physics-commons/issues/15617), [proof file](https://github.com/zqxie77/physics-commons/blob/b158adf946cac70d1206707225f68ef7dfa21b24/solutions/zqxie77/PC-91498/submission/proof.md): small reference losses, $`2-p-q\lt c\,v^2(1-\eta^2)/(1+v^2)`$ with an unspecified constant $`c`$.
* [arXiv:1009.0984](https://arxiv.org/abs/1009.0984), Theorem 1: CPMG is best for telegraph-like noise among sequences with a fixed number of pulses in the short-time limit. This is a different objective.

New here: all $`(\eta,v,p,q)`$ at once, including intermediate coupling and arbitrary unequal losses, by a different method. No step of the proof uses the results in these issues. Some of them contain more in their regimes, namely uniqueness of the best pair and quantitative penalties, which we do not claim in general.
