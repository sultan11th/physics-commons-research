# No: for every k there is an H for which the eigenstate equations do not bound p^(2k) within the degree budget

**Result.** The question asks about every integer $`k\ge2`$, that is the fourth and higher even momentum moments. The answer is no for each of them. For every integer $`k\ge2`$ (and also for $`k=1`$) and every dimension $`d\ge3`$ there is a Hamiltonian $`H=\frac12p^2+V`$ with polynomial $`V\to\infty`$, hence bounded below and self-adjoint with discrete spectrum, such that for every real $`E`$ the feasible functionals at the
first admissible level $`K=D/2+k-1`$ have unbounded $`L(p_1^{2k})`$. In $`d=3`$ even $`L(p_j^2)`$ is unbounded there, for each $`j`$. So no finite $`C(H,E,k)`$ exists for this $`H`$, and the first half of Conjecture 1 of Keren (arXiv 2608.07047), which is stated for all $`H`$ of this class, is false for every $`k`$.
This does not say that the bound fails for every $`H`$. It is known to hold under sum-of-squares hypotheses (see below).

The potential in $`d=3`$ is $`V=R(\varphi_k)+\varepsilon|q|^{6k}+P(\varphi_k)`$. Here $`R`$ is Robinson's nonnegative sextic, $`\varphi_k`$ is a map built from the Chebyshev polynomial $`T_k`$, $`P=X_1X_2(X_1^2-X_2^2)`$, and $`\varepsilon\gt 0`$ is small. $`D=6k`$ and $`K=4k-1`$.
The values $`\varepsilon=10^{-3},10^{-5},10^{-8},10^{-11}`$ work for $`k=1,2,3,4`$. For larger $`k`$ every sufficiently small $`\varepsilon`$ works.

**Why it happens.** If the bound held, duality would give an identity $`C-p_j^2=\sum A^\dagger A-(\text{constraints})`$. The leading symbol of every constraint operator is $`\nabla F\cdot v`$ or $`V_eh`$. Both vanish at the zeros of $`R(\varphi_k)`$ when $`\varepsilon=0`$.
These zeros lie on no form of degree $`K`$, so such a symbol is never a sum of squares, and this persists for small $`\varepsilon`$.

## Claims

1. **Main theorem (answers the question).** The statement above, for all $`k\ge2`$ and also for $`k=1`$, all $`d\ge3`$ and all real $`E`$. The same $`H`$ also fails for all $`k'\le k`$. Proved in `proof.md` (Theorem 1, Corollary 2). The checker tests the finite algebraic inputs for $`k=1,2,3,4`$.
2. **Leading symbols.** The Euler relation $`q\cdot\nabla F=DF`$ lifts to an exact cancellation in the Weyl algebra, and the remaining leading symbols are as stated. Proved in `proof.md` (Lemmas 3 and 4). Checked exactly for all operator pairs at $`k=1,2`$.
3. **Explicit quartic (side result, $`k=1`$).** $`d=4`$, $`K=2`$, $`k=1`$, $`V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+\frac1{20}(x^4+y^4+z^4)-\frac12|q|^2`$. For every real $`E`$ and every $`T\ge20+2|E|`$ there is an explicit feasible $`L_T`$ with $`L_T(p_j^2)=(E+T)/3`$. Proved in `proof.md` (Theorem 3). The full feasibility is also checked exactly at four pairs $`(E,T)`$.
4. **Explicit sextic (side result, $`k=1`$).** $`d=3`$, $`K=3`$, $`k=1`$, $`V=R+\frac1{100}|q|^6+P`$. For every real $`E`$ and every $`T\ge10+2|E|`$ there is an explicit feasible $`L_T`$ with $`L_T(p_j^2)=T`$. Proved in `proof.md` (Theorem 4), where the positivity of two matrices for the whole range of $`T`$ is an exact computer check. The full feasibility is also checked exactly at four pairs $`(E,T)`$.
5. **Explicit potentials for $`k\le4`$.** The four values of $`\varepsilon`$ above satisfy the hypothesis of Theorem 1. Shown by ten exact functionals in `cert_eps.json` (Lemma 8(ii)), which the checker completes and tests in exact arithmetic.

## Where these examples sit in the budget

Keren writes in Sec. VII: "When $`\deg V=2K`$ the budget vanishes, (E) retains only $`\langle H\rangle=E`$, and no bound of this form can survive". The example there, due to Ye Zhou, is $`q^{2r}`$ at $`K=r`$, with unbounded $`\langle p^{2k}\rangle`$ for $`k\ge2`$. Those $`k`$ are outside the range $`2k-2\le2K-D`$, and for $`k=1`$ the bound holds in that example. So it does not answer the question.

- Claims 3 and 4 are at $`2K=D`$ with $`k=1`$. This case is inside the stated range of Conjecture 1, although the budget is zero there. The bound fails. It is outside the question, which starts at $`k=2`$.
- Claim 1 for $`k\ge2`$ has $`2K-D=2k-2\ge2`$. The equations $`L(OH)=E\,L(O)`$ are active for all $`O`$ up to degree $`2k-2`$, and $`L(p_j^2)`$ is still unbounded. Claim 5 makes $`H`$ explicit there for $`k=2,3,4`$.

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, exact arithmetic, about ten seconds. It reads `cert_eps.json`. The output is in `check_output.txt`. It includes wrong inputs that must fail.
`src/make_cert.py` (numpy, mpmath) writes `cert_eps.json`. `src/find_primes.py` found the primes used in claim 1. `src/explore_k1_d3.py` found the parameters of claim 4.
`src/numeric_k2.py` (numpy, floating point, evidence only, run for example as `python3 -I src/numeric_k2.py 1/100000 1000000 1` for $`\varepsilon`$, a scale and $`E`$) builds full functionals at $`k=2`$, $`D=12`$, $`K=7`$ with a moment matrix of size 1716. Its smallest eigenvalue at unit diagonal is about $`10^{-6}`$, with no rigorous error bound. The output for three values of $`\varepsilon`$ is in `runs/`.

## Closest earlier results and what is new

- The public review of the question (issue #17952, comment of 1 January 2027) gives a counterexample for $`k=1`$ at $`d=5`$, $`K=2`$, $`E=0`$. It says nothing for $`k\ge2`$. Our $`k=1`$ examples in $`d=4`$ and $`d=3`$ were found independently. The cases $`k\ge2`$ need a different argument, which is Theorem 1.
- Zhou and Keren, arXiv 2610.07775, Lemma III.1, prove the bound in the whole range under three sum-of-squares hypotheses. Our potentials violate the first of them, so there is no conflict.
- Keren, arXiv 2608.07047, poses the bound (Conjecture 1) and proves it for $`d=2`$, quartic $`V`$, $`K=3`$, $`k=2`$ (Proposition 1), using a sum-of-squares decomposition of $`V-\min V`$. The paper names the missing decomposition as the obstruction and gives no counterexample inside the budget.
- The argument with leading forms that cannot cancel comes from the theory of stable quadratic modules (Powers and Scheiderer, as credited by Netzer, arXiv 0807.4403). That theory is for commutative polynomials and does not contain this result.
- New here: counterexamples for every $`k\ge2`$, with proof, and explicit potentials for $`k=2,3,4`$. Side results: $`k=1`$ examples with explicit functionals in $`d=3`$ and $`d=4`$. Also known and only used here: Robinson's form and the form of Choi and Lam.

## What stays open

- For $`k\ge5`$ no value of $`\varepsilon`$ is given. For $`k\ge2`$ the unbounded functionals are proved to exist but are not written down.
- The potential depends on $`k`$. One single $`H`$ that fails for all $`k`$ at once is not given.
- Dimensions 1 and 2 are not treated, and we do not say which weaker hypothesis on $`V`$ would restore the bound.
