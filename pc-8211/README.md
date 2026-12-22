# Two-sided bounds for the height of the KPZ equation on a ring, at every coupling and every time

This is a partial result of modest scope. It does not give the exact law of the height. It is built from known ingredients: the lower bounds are Jensen's inequality, and the upper bound is a form estimate of known type with an explicit ground state. The upper bound is not sharp for large $\lambda$.

Equation: $\partial_t h=\frac12h''-\lambda(h')^2+\xi$ on the unit ring, Itô Cole-Hopf solution, centred by $m=\lambda+\lambda^3/3$ (the mean stationary speed). Put $a_k=2\pi^2k^2$ and $G(v)=\sum_{k\ge1}(a_k+v-\sqrt{a_k^2+2a_kv})$. For stationary Brownian-bridge data, every $\lambda>0$, $t>0$, $x$, and every $s\ge-\pi^2/(2\lambda)$,

$$\frac{s^2t}2\;\le\;\log E\,e^{s(h(x,t)-mt)}\;\le\;\frac{s^2t}2+\frac{s^2}6+t\,G(2\lambda s).$$

The function $v/2+G(v)$ is the known Edwards-Wilkinson scaling function $F_{EW}(v)$.

## Claims

1. Spatial mean, stationary data: the same bounds without the term $s^2/6$, for $\bar h_t-\bar h_0$.
2. Height at a point, stationary data: the display above.
3. Height at a point, flat data: for $s<0$ the same upper bound, and the lower bound loses $|s|\sqrt{\pi/8}$. For $s>0$ the same lower bound, and the upper bound gains $-\log\rho(s)$, with $\rho(s)=1-s\sqrt{\pi/8}\,e^{s^2/8}\mathrm{erfc}(s/\sqrt8)$. The mean height exceeds $mt$ by at most $\sqrt{\pi/8}<0.6267$.
4. Stationary data: $t\le\mathrm{Var}\,h(x,t)\le(1+\lambda^2/3)t+1/3$, and explicit Gaussian tail bounds.
5. Sharpness: at fixed $v=2\lambda s$ and $\lambda\to0$ the generating function of the mean converges to an explicit product whose growth rate is $G(v)$. So $G$ cannot be improved as a function of $v$ alone.

The proof is in `proof.md`. It uses two published theorems on energy solutions (arXiv:1508.07764 and arXiv:1208.6551). The rest is proved there, including a bound on the nonlinearity that is uniform in $\lambda$ and in the cut-off (Lemma 4a).

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about one minute). Output: `check_output.txt`. The checks combine exact algebra, symbolic identities, enclosures of $G$, truncated Galerkin matrices and negative controls. The exact first moment (stationary and flat data) and second moment (flat data) of $Z$ test the continuum inequality and the centring $m$ together. They support the proof but do not replace it.
`src/simulate_she.py` and `src/drift_constant.py` are Monte Carlo illustrations. Their output is in `runs/`.

## Closest earlier results

- Wu's bound for non-reversible Feynman-Kac semigroups (quoted in arXiv:math/0603021) is the abstract form of the main inequality.
- arXiv:0902.0570, eqs. (9) and (10), is the primary source of the function behind $F_{EW}$, from the weakly asymmetric exclusion process.
- arXiv:2401.15016, eq. (14), has $F_{EW}$ as the limit $\lambda\to0$ at large time. Here it becomes an upper bound at every $\lambda$.
- arXiv:2208.08413, eq. (417), has the flat-data product in the weak-noise limit. The stationary product in claim 5 is a variation of it.
- arXiv:2111.03650, Theorems 1.1 and 4.1, gives for stationary data on a large torus a variance rate which is of order $\lambda$ in our units, with constants that are not explicit. For large $\lambda$ this is stronger in order than claim 4, whose rate is of order $\lambda^2$. Claim 4 is explicit and is exact to order $\lambda^2$ for small $\lambda$.
- Public issue #5155 gives a convergent sequence of Gaussian integrals for flat data. It contains no inequality of this type.

## Open

A closed formula for the law at finite $\lambda$ and $t$, narrow-wedge data, the range $s<-\pi^2/(2\lambda)$, and sharp bounds for large $\lambda$.
