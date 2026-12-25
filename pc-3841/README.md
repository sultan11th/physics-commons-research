# PC-3841: a second controller-field contact strictly improves cooling

**Answer: yes.** Let $`R=\gamma(2n_T+1)`$, $`p=n_T/(2n_T+1)`$ and $`\varepsilon=k/R`$. For every $`\gamma\gt 0`$ and $`n_T\gt 0`$, the infimum with the extra contact M is strictly smaller for all small enough $`k`$.

- **Without M**, for every auxiliary (any finite dimension, and bounded operators in infinite dimension, with any Hamiltonian, any Lindblad terms and any $`C'`$) and every setting of the target contacts, for $`\varepsilon\le4\cdot10^{-6}`$:
  the time-averaged population, and so every stationary population, obeys
  $`P\ge p-4p\varepsilon-8\sqrt{2/\pi}\,p\varepsilon^{3/2}-\varepsilon^2(516\ln(1/\varepsilon)+49(2n_T+1)+142)`$.
- **With M** $`=\sqrt R\,\sigma_-`$, one qubit reaches $`P\le p-4p\varepsilon-8p\varepsilon^{3/2}+12\varepsilon^2`$ for $`\varepsilon\le10^{-4}`$.
- Since $`\sqrt{2/\pi}\lt 0.798\lt 1`$, the second value is strictly lower. For $`n_T=1`$ this is certified for all $`k/R\le10^{-9}`$.

Reason: without M the auxiliary only sees a classical record of the field quadrature that the target also uses. With M it can absorb the emitted photon coherently.

## Claims
1. The equation of S is exact and free of $`C'`$. Trace parts of the contacts only add local Hamiltonians. (proof.md, Section 2)
2. $`C'`$ is removed exactly by a unitary on C that depends only on a classical record. (Section 4)
3. For all contacts and phases $`Q\ge0`$ and $`|c|^2\le(1-\zeta)^2+2\zeta Q`$, where $`\zeta=1/(2n_T+1)`$. This controls every non-optimal target setting. (Sections 3 and 7)
4. The lower bound without M stated above. (Theorem 1, Sections 3 to 9)
5. The one-qubit circuit with M has a closed-form steady state and obeys the upper bound stated above. (Theorem 2, Section 10)
6. The strict gap at explicit parameters. For $`n_T=1`$, $`\gamma=1`$, $`k=3\cdot10^{-10}`$ the certified gap is at least $`4.1\cdot10^{-16}`$. (Corollary)

Claims 1 to 6 are proved in `proof.md`. The program checks the algebra, the constants and the explicit parameters. The analytic steps of claim 4 are in the proof only, with numerical tests of the first-order lemma in the program.

## Reproduce
`python3 -I verify.py` (about 6 seconds, one core, needs numpy, sympy and mpmath). The output is in `check_output.txt`. Extra numerics, not needed for the proof: `src/filter_limit.py`, and `src/attack.py` (run as `python3 -I src/attack.py verify.py`), with results in `runs/`.

## Scope
- The gap is proved for small $`k/R`$ only. For $`n_T=1`$ the proof covers $`k/R\le10^{-9}`$, and at $`k/R=10^{-10}`$ the certified gap is only about $`4\cdot10^{-16}`$. This answers whether the infimum is ever smaller. It is not a practical advantage. The threshold comes from generous constants. Numerics suggest a gap at much larger $`k/R`$ too, for example at $`10^{-3}`$, but this is not proved.
- The better circuit uses $`M=\sqrt R\,\sigma_-`$. This contact is stronger than the bounded contacts, which scale as $`\sqrt k`$, by the factor $`(R/k)^{1/2}`$. The gain rests on M being unconstrained, as the problem states. Nothing is claimed for a bounded M.
- Nothing is claimed for $`k`$ comparable to or larger than $`\gamma`$. That includes the point $`\gamma=0.01k`$, $`n_T=1`$ (in the source's $`k`$) studied in arXiv:1606.06507, where the numerical search saw no difference.
- Convention: the source writes its contacts as $`\sqrt{2k}`$ times the operators, the problem and this text use $`\sqrt k`$. So the $`k`$ of the source is half the $`k`$ used here.
- Infinite-dimensional auxiliaries with unbounded operators are covered only if their reduced dynamics is a limit of finite-dimensional ones. Bounded operators with finitely many Lindblad terms are always covered (proof.md, Section 9).
- Whether $`\sqrt{2/\pi}`$ is the exact constant without M is supported by numerics and not claimed.

## Closest earlier result
Balouchi and Jacobs, arXiv:1606.06507, Section VI.2, pose the question. They report equal numerical values for both circuits with a one-qubit auxiliary at one parameter point, and no theorem. They write: "The fact that (a) and (b) given the same performance suggests that the addition of the interaction given by $`M`$ in (b) may not provide any additional power for the control process, at least when the dynamics of the auxiliary is unconstrained. This too may be a question worth pursuing in future work." The result here shows that M does provide additional power at weak coupling. New here: a lower bound for every auxiliary in the class above without M, an explicit better circuit with M, and the strict separation.
