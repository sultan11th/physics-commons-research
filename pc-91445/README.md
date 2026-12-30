# The metric cost of flattening Berry curvature in a two-band Chern insulator

**Result.** For smooth degree-one maps $`n`$ from the square Brillouin torus to the sphere, with $`V(n)=\int(J-1)^2`$, $`M(n)=\int\operatorname{tr}g`$ and $`m(\varepsilon)=\inf\{M:V\le\varepsilon\}`$, the limit asked for exists and

```math
\lim_{\varepsilon\to0}\frac{m(\varepsilon)}{\log(1/\varepsilon)}=2+\sqrt3 .
```

So a single collapsing hexagon is asymptotically optimal. For every flat torus of area one the same limit is $`S(\Lambda)^2`$, the squared length of the shortest spine of the torus.

This settles the whole question. The limit rests on the written proof in `proof.md`. An internal review read the proof line by line and found no gap. No outside referee has read it, and the program does not certify the lower bound.

## Claims

1. **Square torus.** The limit exists and equals $`2+\sqrt3`$. The lower bound holds for all smooth degree-one maps, with folds and sign changes allowed.
2. **All lattices.** For a lattice $`\Lambda`$ of covolume one with a non-obtuse superbase $`v_0,v_1,v_2`$ the limit is $`S(\Lambda)^2=\sqrt3+\frac12(|v_0|^2+|v_1|^2+|v_2|^2)`$. It is at least $`2\sqrt3`$, with equality only for the hexagonal lattice.
3. **Perimeter lemma.** Closed discs embedded in the torus whose area tends to one have boundary length at least $`2S(\Lambda)-o(1)`$.
4. **Localisation lemma.** If $`V(n)\le\varepsilon`$ is small and $`M(n)=O(\log(1/\varepsilon))`$, some cell of a fine grid on the sphere has a preimage whose complement is a single disc, up to small discs. This rules out any gain from several collapse points, slits or folds.
5. **Upper bound.** Every star-shaped fundamental polygon $`K`$ gives, for each $`\delta\gt 0`$, explicit Lipschitz maps with $`V=2\varepsilon/15`$ and $`M\le(\frac14\operatorname{Per}(K)^2+\delta)\log(1/\varepsilon)+C_\delta`$. Mollifying them gives smooth degree-one maps with $`V\lt \varepsilon`$ and $`M`$ as close as wanted to the same value. These smooth maps are the ones admitted in $`m(\varepsilon)`$.

All five are proved in `proof.md`. The program checks the exact algebra of claims 1, 2 and 5 and tests claims 3 and 5 numerically on examples. Its test of claim 4 is only an illustration. It uses five maps at $`\varepsilon=0.15`$ and a coarse grid of 24 cells on the sphere, far from the small $`\varepsilon`$ of the lemma. The mesh, $`\varepsilon`$ and two of the folded maps of this test were changed after a first run failed on a mesh that was too coarse. The first versions of the two maps that had failed were run again on finer meshes and gave one carrying cell each time from 330 points per side on (see `log.md`).

## Idea of the lower bound

The set where the map folds has area at most $`8\varepsilon`$. On a grid of cells of size $`\sqrt\varepsilon\log^2(1/\varepsilon)`$ the main preimage curves of the cell boundaries lift to the plane, and their signed areas cancel. An integer count then gives a cell whose preimage carries the topology of the torus. Circles around it, at every larger scale, have preimages that bound discs of almost full area. Such a curve has length at least $`2S-o(1)`$. The coarea formula and Cauchy-Schwarz on annuli give $`S^2\log(1/\varepsilon)`$.

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, about half a minute on one core. `python3 -I verify.py 4` runs claim 4 alone. The saved output is `check_output.txt`.

## What is new and what is known

- Known before: $`\pi/729\le\liminf\le\limsup\le2+\sqrt3`$, from the note of the proposers (X. Zhang and Z. Cui, https://github.com/DelicateNorman/berry-curvature-cost). This is the closest earlier result. The upper bound $`2+\sqrt3`$ is theirs.
- Known before: the least perimeter of a fundamental domain (Choe 1989) and the length of the shortest spine (Martelli, Novaga, Pluda, Riolo, arXiv:1511.02367). `proof.md` contains its own proof of the version for discs of almost full area.
- New: the sharp lower bound, hence the limit, and the result for all flat tori.

## What stays open

- No rate. The perimeter lemma uses compactness, so $`m(\varepsilon)-(2+\sqrt3)\log(1/\varepsilon)`$ is not shown to be bounded below.
- Maps of degree two or more (higher Chern number).
