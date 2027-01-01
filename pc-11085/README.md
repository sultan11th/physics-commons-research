# Shear jamming of a poorly annealed hard-sphere glass in infinite dimension

**Question.** A glass prepared at $`\widehat\varphi_g=5.5`$ (just above $`\widehat\varphi_d\simeq4.81`$) is compressed below isotropic jamming and then sheared at fixed volume. Is there a range of densities where it jams at positive strain before it yields, once replica symmetry breaking is included, and where does this branch meet the yielding boundary?

**Answer. Yes.** For $`\widehat\varphi_g=5.5`$ the glass shear-jams for $`7.358\lesssim\widehat\varphi\lt 7.751`$ (numerical ends of the range). Inside it, the window $`7.454\le\widehat\varphi\le7.730`$ is proved. The jamming line starts at isotropic jamming ($`\gamma=0`$, $`\widehat\varphi=7.751`$), bends to lower density with strain, and joins the yielding boundary at

$`\gamma_c=0.4221(1)`$, $`\widehat\varphi_c=7.3584(2)`$, $`\Delta_r=1.663(1)`$ (numerical, converged up to seven steps of symmetry breaking).

Below $`\widehat\varphi_c`$ the glass yields at $`\gamma_y\simeq0.422`$, almost independent of density. The pressure at yielding diverges like $`1/(\widehat\varphi_c-\widehat\varphi)`$ when the end point is approached. The two lines meet at an angle, so the solid region has a corner there.

## Claims

1. ($`\widehat\varphi_g=5.5`$, $`\gamma=0`$.) For $`7.454\le\widehat\varphi\le7.730`$ the entropy $`s(\Delta_r)`$ of the followed glass is finite at $`\Delta_r=0.35`$ and $`-\infty`$ at $`\Delta_r=3`$. By Theorem A of `proof.md` the glass, defined as the maximiser of $`s`$ behind the wall, jams at a strain $`\gamma_J\gt 0`$ with diverging pressure and cannot yield first. Corollary A1 extends this to every state followed behind the wall, so it does not need a single local maximum.
2. $`0.25\lt \gamma_J(7.49)\le0.34`$, $`0.20\lt \gamma_J(7.56)\le0.28`$, $`0\lt \gamma_J(7.68)\le0.17`$.
3. During the compression at $`\gamma=0`$ from $`5.5`$ to $`7.4549`$ the maximum of $`s`$ over $`\Delta_r\lt 3`$ exceeds $`s(3)`$ by more than $`0.018`$. So the maximiser of $`s`$ stays behind the barrier that later becomes the infinite wall of claim 1. That it is the same as the continuously compressed glass rests on the single local maximum seen numerically.
4. Jamming points exist at strain above $`0.30`$ ($`7.416\le\widehat\varphi\le7.442`$), and the same happens for $`\widehat\varphi_g=5.0`$ ($`7.339\le\widehat\varphi\le7.346`$).
5. (Numerical.) In the four-step solution the local maximum of the jamming density is present at strain $`0.4195`$ and absent at $`0.4245`$. The end point is at $`\gamma\simeq0.4221`$, $`\widehat\varphi\simeq7.3588`$.
6. (Numerical.) In the one-step solution the yielding pressure times $`(\widehat\varphi_c-\widehat\varphi)`$ is $`8.05`$ and $`8.47`$ at $`\widehat\varphi=7.30`$ and $`7.35`$.

Claims 1 to 4 combine the written proofs in `proof.md` with certificates. The line "PASS" means that the inequalities of the certificates hold with the stated error allowances. The theorems that turn them into statements on jamming (Theorems A, C, D) are proved in the text. Claims 5 and 6 recompute numerical values with separately written code. They are not bounds.

## How to reproduce

`cd out && python3 -I verify.py` (numpy and scipy, about 2 to 3 minutes on one core). It reads `certificate.json`, prints one line per claim, runs four negative controls, and exits with 0 only if everything passes. Saved output: `check_output.txt`.
Search and line-tracing programs are in `src/`. They are not needed for the check. Compile with `g++ -O3 -march=native -fno-math-errno -shared -fPIC -o libfrsb.so frsb.cpp` (and the same for `pol.cpp`). Raw results are in `runs/`.

## Closest earlier results and what is new

- Urbani and Zamponi (arXiv:1610.06804) found the shear jamming line, the yielding line and their critical point in the replica symmetric solution, with the map shown for well annealed glasses. They state that with symmetry breaking the lines merge where $`\Delta(1)=0`$ and $`\lambda_L=0`$, and that they "did not solve the resulting equations numerically". The merger condition used here is theirs.
- Altieri and Zamponi (arXiv:1907.05513) found that in the replica symmetric solution the jamming line is lost for poorly annealed glasses, $`\widehat\varphi_g=5.5`$ among them, and asked for the effect of symmetry breaking.
- New here: the proof that the branch exists at $`\widehat\varphi_g=5.5`$ within the full replica-symmetry-breaking solution, the trap theorem behind it, certified bounds on the jamming strain, and the position of the end point and of the yielding line.

## What stays open

- Everything is a statement about the replica solution of state following in infinite dimension. Its derivation from the particle system is not proved here, and nothing is said about finite dimension.
- The ends of the density range, the end point and the yielding line are numerical values. Their errors are estimated from the convergence in the number of steps.
- During the compression from 5.5 to 7.454 the glass is defined as the maximiser of $`s`$ at $`\Delta_r\lt 3`$. That there is only one local maximum there is seen numerically, not proved. Under shear behind the infinite wall this is not needed.
- The certificates use floating-point numbers with explicit allowances. The accuracy of the library functions behind the allowances is tested against high precision, not proved.
- The isotropic jamming density for a glass prepared at $`\widehat\varphi_d`$ comes out as $`7.26`$. Rainone and Urbani (arXiv:1512.00341, Eq. (139)) estimate $`\simeq7.30`$. The values here decrease with the number of steps and each is an upper bound, up to quadrature error, so $`7.30`$ is not the exact value of this functional. Where the 0.5 percent in their estimate comes from is not known.
