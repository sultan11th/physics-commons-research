# Strong Sobolev instability of zero for cubic NLS with rougher convolution potentials

Equation: $`-i u_t=-\Delta u+W*u+|u|^2u`$ on the rectangle with periods $`2\pi`$ and $`2\pi/\omega`$, $`W`$ with real Fourier coefficients, $`s\gt 1`$.
Strong $`H^s`$ instability of 0: data of arbitrarily small $`H^s`$ norm reach arbitrarily large $`H^s`$ norm in finite time.

**Answer to the question: yes, to both parts.** On all tori of the question the instability holds for every $`W\in H^{2s-1}`$. This contains every kernel in $`H^{2s}`$ and every class $`H^\sigma`$ with $`2s-1\le\sigma\lt 2s`$. The previous result (Giuliani, arXiv 2308.13468, Theorem 1.3) needs $`\sigma\gt 2s`$.

## Results (full proofs in proof.md)

1. **Theorem 1.** $`\omega=1`$, or $`\omega\gt 1`$ irrational with infinitely many $`p/q`$ satisfying $`|\omega-p/q|\le cq^{-2-2s}`$ for some constant $`c`$. Then 0 is strongly $`H^s`$ unstable for every $`W\in H^{2s-1}`$.
2. **Theorem 2.** For irrational $`\omega`$ much less is needed. (a) If $`1\lt s\le2`$, it is enough that $`\omega`$ is not badly approximable (almost every $`\omega`$) and $`W\in H^s`$. (b) If $`s\gt 2`$, it is enough that $`|\omega-p/q|\le q^{-2-\tau}`$ infinitely often for some $`\tau\gt 2(s-2)/3`$, and $`W\in H^{2s-1}`$.
3. **Theorem 3.** The square torus with $`W\in H^{2s-1}`$.

Method for irrational tori: one background mode of amplitude $`A`$ with $`A^2=2\langle c,d\rangle_\omega+W_m`$ makes a whole chain of right triangles resonant at once. The reduced system has a monotone transport identity that moves the action along the chain. Method for the square torus: the known resonant set is translated, and averaging over the translates finds one where $`W`$ is small.

## Claims and checks (`python3 -I verify.py`, one to two minutes)

Each claim is proved in proof.md. The program checks exact identities, the parameter choices on concrete examples, and the mechanism.

- CLAIM 1. The chain of right triangles has one common product and no other right angles (Lemmas 1 and 2, exact rational arithmetic).
- CLAIM 2. The cascade lemma (Lemma 3, exact identity, transport bound for J up to 400, constants).
- CLAIM 3. The three-wave reduction around the background mode (Proposition 4, identities and the exact list of resonant terms, with two wrong inputs that fail).
- CLAIM 4. The parameter choices for Theorem 2 on concrete tori, including tori with $`q^{2+2s}|\omega-p/q|`$ bounded below.
- CLAIM 5. A direct simulation of the equation follows the cascade when $`A`$ is tuned, with a potential of either sign at the background mode and a small one on the high modes. It is blocked when $`A`$ is not tuned or when the potential on the high modes is large compared with the transfer rate. This is an illustration and not part of the proof.
- CLAIM 6. The square torus: translation invariance of the defects, averaging over translates, constants (Theorem 3).

`python3 -I verify.py 4` runs one claim only. The square torus result uses the resonant set and the toy model orbit of arXiv 0808.1742 as published. These are cited and not checked again here.

## What stays open

Optimality of these classes. The square torus below $`2s-1`$. (arXiv 1211.1267, Theorem 1.5, states more for $`\omega=1`$. If that statement is correct as printed, Theorem 3 is contained in it. Its journal version could not be opened. Theorem 2 does not depend on this. See proof.md, Section 7.) Badly approximable $`\omega`$. For $`s\gt 2`$, rougher potentials and more tori. No bound for the time $`T`$ is given (see the remark at the end of Section 4 of proof.md).

Files: proof.md, verify.py, check_output.txt, sources.md, log.md, src/ (C simulation), runs/ (its output), result.json.
