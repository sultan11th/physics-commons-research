# Yes: the Bedford-Smillie map to the exterior solenoid always has covering degree one

**Result.** Let $`F`$ be a polynomial automorphism of $`\mathbb C^2`$ with dynamical degree $`d\ge2`$ and $`|\det DF|\le1`$. Let $`J`$ be connected and $`F`$ hyperbolic on $`J`$. Then the map $`\Phi(p)=(\varphi(F^n(p)))_{n\in\mathbb Z}`$ from $`J^-\setminus K^+`$ to the exterior degree-$`d`$ solenoid has covering degree one. It is a homeomorphism that conjugates $`F`$ to the shift. Each sequence identifies exactly one point. This answers the whole question.

**Idea.** A covering of degree $`k`$ gives a continuous $`k`$-th root of $`\varphi`$ on $`J^-\setminus K^+`$. The root extends to a neighbourhood of the compact set $`K^-\cap\{|y|=R,|x|\le R\}`$ in $`\{|y|=R,|x|\le R\}`$. For large $`n`$ this neighbourhood contains the images under $`F^n`$ of the curves $`|P_n(t)|=R`$, where $`P_n(t)`$ is the second coordinate of $`F^n(0,t)`$, a polynomial of degree $`d^n`$. By the argument principle $`\varphi`$ winds $`d^n`$ times in total along these curves. So $`k`$ divides $`d^n`$. Bedford and Smillie proved $`\gcd(k,d)=1`$. So $`k=1`$.

## Claims

1. (Main theorem, proved in `proof.md`.) $`k=1`$ for every $`F`$ in the class. The program tests only the arithmetic end of the proof on a finite range.
2. (Lemma 4, a known fact, proved again for completeness.) A connected covering of the exterior solenoid of finite degree $`k`$ carries a continuous $`k`$-th root of $`\varphi`$. The program tests finite models of the return map.
3. (Lemmas 1 to 3, proved.) Filtration of $`\mathbb C^2`$, the form $`\varphi=ye^g`$ with bounded $`g`$, and $`K^-\setminus K^+=J^-\setminus K^+`$. The program tests the filtration of Lemma 1 with exact rational arithmetic on six maps, and the inequalities behind Lemma 2. It does not test Lemma 3.
4. (Lemma 5 and equation (5), proved.) The curves $`\{|P_n|=R\}`$ are mapped into the sets that shrink to $`K^-`$, and the total winding of $`\varphi`$ on them is $`d^n`$. The program tests this in floating point on the same six maps.
5. (Numerical illustration, not part of the proof.) On five quadratic maps the $`2^n`$-th return of a level curve of $`\varphi`$ in an unstable leaf comes back to its starting point as $`n`$ grows. Degree one requires this and degree $`k\gt 1`$ excludes it. The five maps have Jacobian of modulus at most 0.3 and may lie in the component that Mummert already covers, so this claim does not probe the new part. Their hyperbolicity was not certified.

## Reproduce

`python3 -I verify.py` (Python 3 with mpmath). It took about 30 seconds with up to 6 processes, and about 70 seconds of processor time in total. It exits with 0 only if all claim lines say PASS. Claims 1 to 5 each include a negative control. The output is in `check_output.txt`.

## What the result rests on

- Bedford and Smillie, part VI (Theorems 0.2 and 2.1) and part VII, Theorem 4.3(1): $`\Phi`$ is a covering of finite degree $`k`$ prime to $`d`$. These facts are part of the question.
- Everything else is proved in `proof.md`.

## Closest earlier results

- Bedford and Smillie, part VII (1999), Theorem 4.3: finite covering with $`\gcd(k,d)=1`$. After Corollary 4.2 they write that they do not know whether the map is a homeomorphism.
- Mummert, arXiv math/0611147, Theorem 1.4: degree one for the hyperbolic maps in the parameter component that is reached from Jacobian zero.
- Grigorian and Gumerov, arXiv math/0312288, Theorem 2: every connected $`k`$-fold covering of a solenoid is equivalent to the $`k`$-th power map. This is the known fact behind claim 2. It does not decide the value of $`k`$.
- New here: degree one for every hyperbolic $`F`$ with $`J`$ connected and $`|\det DF|\le1`$, with no assumption on the parameter component.

## What stays open

Nothing of the stated question. Maps that are not hyperbolic on $`J`$ are not treated.
