# The two-arc eight is optimal for every heading window with 4/5 < c < 1

**Result.** Let $`\pi/2\lt a\lt \pi`$, $`c=-\cos a`$, $`s=\sin a`$, $`t=s/c`$. For every $`4/5\lt c\lt 1`$ the least mean of $`x^2+y^2`$ over all closed unit-speed paths with $`|\theta'|\le1`$ and real heading in $`[-a,a]`$ is

```math
m(a)=M(a)=2+t^2\,\frac{a+t/3}{a+t}.
```

The period and the number of heading reversals are arbitrary (also infinite). The centred eight made of two unit arcs of angle $`2a`$ and two segments of length $`2t`$ is the only minimizer, up to phase and repetition. This answers the question as stated, with yes.

## Idea of the proof

1. Cut a closed path at the zeros of the heading, and cut each piece at its largest heading $`\theta_1`$. By a rotation of 180 degrees it is enough to bound one half path from below by an odd function of its starting point.
2. An exact identity turns the cost of a half path into a boundary term plus $`\int(1+\theta')S\,du`$.
3. An explicit Lyapunov function $`\Lambda=\min(A,\Lambda_2)`$ controls this integral. $`A`$ is exact for "hold, then fall". $`\Lambda_2`$ contains a term that depends on $`y+\cos\theta`$, which never decreases along a path.
4. Two pointwise inequalities remain. They are proved by hand for $`\theta_1-\theta\le\pi/2`$. Elsewhere the position is eliminated by the S-lemma, and strict inequalities in three parameters on compact boxes, limit $`c=1`$ included, are proved by interval arithmetic.

## Claims

1. The exact identities behind the reduction hold (symbolic check of 8 identities, used in Sections 1, 4, 5 and 6 of `proof.md`).
2. Family (P): the condition $`K\gt 0`$ holds for $`\theta_1\le1.8`$, $`\theta_1-\theta\ge\pi/2`$ (interval cover).
3. Family (Q): $`K\le0`$ implies $`A\gt \Lambda_2`$ for $`\theta_1\ge1.8`$ and $`\theta_1-\theta\ge\pi/2`$ (interval cover). The restriction on $`\theta`$ is needed: the implication fails at $`\theta=\theta_1`$. For $`\theta_1-\theta\lt \pi/2`$ the proof uses Lemma 6 instead.
4. Family (R): $`S^-+g\le0`$ implies $`A\lt \Lambda_2`$ for $`\theta_1\ge1.8`$, where $`\theta\ge1`$ if $`y+\cos\theta\ge5/2`$ and $`\theta\ge1.4`$ if $`y+\cos\theta\lt 5/2`$ (interval cover). For smaller $`\theta`$ the hypothesis cannot hold. That part is proved by hand in Section 6 of `proof.md`, not by the cover.
5. Tests from the bare definitions, floating point: the pointwise conditions at 60000 random points, the excursion inequality on 4000 random paths, and the closure and cost of the eight at 50 digits. These are tests, not part of the proof.
6. Theorem: $`m(a)=M(a)`$ for all $`4/5\lt c\lt 1`$, with uniqueness. The program confirms the inputs (claims 1 to 5) and three negative controls. The deduction and the uniqueness rest on the written proof in `proof.md`. Uniqueness goes beyond the question and has no computer check of its own.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy, sympy and mpmath, runs about 7 seconds on one core, and exits 0 only if every claim passes. The saved output is `check_output.txt`.

The multipliers in the checker came from a floating-point search (the three `src/multiplier_search*.py` files). The proof only needs that they are nonnegative and that the certified inequalities hold, so the search is not rerun. `src/adversarial.py` tries to break the inequalities by local search (log in `runs/adversarial.log`). It found nothing below rounding error.

## Closest earlier result and what is new

The note that posed the question (DelicateNorman, kite-heading-window, commit 94d74f4, Sections 3 to 7) proves $`m(a)=M(a)`$ with uniqueness for $`0\lt c\le4/5`$ and states: "Unresolved here. Is $`m(a)=M`$ also for every $`4/5\lt c\lt 1`$?" We take from it the feasible eight, the multiplier $`\lambda`$ and the splitting at zeros of the heading. New are the whole range $`4/5\lt c\lt 1`$, uniqueness there, and the method for one excursion (the identity, the odd boundary function and the two-branch Lyapunov function). The comparison used in the note loses a needed sign above $`4/5`$.

## What stays open

Nothing in the stated question. The planar model is an idealization, and no claim is made about other flight models. The range $`c\le4/5`$ is cited from the proposers' note, which is not refereed. It is not reproved or checked here.
