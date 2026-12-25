# PC-3471: the L(n,1) black lens moduli equations and the rod signature

## Result

The setting is the unbalanced $`L(n,1)`$ black lens of arXiv:2012.00381, Section 2.1, with positive rod lengths and the six residue sign conditions.

* **Part (i), equivalence.** Symmetry of $`F_1`$ always implies the four equations. The converse is true for $`|n|\le 2`$ and false for every $`|n|\ge 3`$. The failure set is exactly one explicit branch, $`d+nq=0`$, $`u(u-np)=1`$, $`h+pA=0`$. No admissible point of this branch has symmetric $`F_1`$. The converse stays false for every $`|n|\ge3`$ under the full signature conditions on whole rods.
* **Part (ii), signs.** The length and residue conditions with the four equations imply $`w_1,w_3,w_4\gt 0`$ and $`w_2\lt 0`$ on the whole open rods. This holds for every integer $`n`$, on both branches.

So the conjecture is false as stated because of (i), and its sign half (ii) is a theorem. Part (i) becomes true for all $`n`$ if one adds the requirement that the point is not on the branch above. A different exact repair was already public (see below).

## Claims

1. Exact relation between the four equations and symmetry. Symmetry implies the equations. If $`h,d\gt 0`$, the equations imply symmetry or the exceptional branch. (`proof.md` Section 1, exact identities in `verify.py`.)
2. If $`F_1`$ is symmetric, the residue signs imply all signs on the whole rods. This is proved for every finite rod list with exactly one horizon and mass coefficient $`\ge0`$. (`proof.md` Section 2. The proof is by hand. For the lens, `verify.py` checks its rank one statements and its sum rules as exact polynomial identities in all parameters. For general rod lists the program only tests the theorem, on 36 exact static lens points and on 340 rotating points with 4 to 6 rods in floating point.)
3. On the exceptional branch the residue signs also imply all signs on the whole rods. (`proof.md` Section 3, exact identities in `verify.py`.)
4. The exceptional branch has admissible points if and only if $`|n|\ge3`$, and $`F_1`$ is never symmetric at them. The range is already public (J. Brofos, see below) and is proved again here by one argument. The asymmetry at every admissible point is new. (`proof.md` Section 4, exact identities in `verify.py`.)
5. Exact rational counterexamples to the converse of (i) with the full signature, for $`n=3,-3,4,5,50`$. The public $`n=3`$ point has the full signature too, which is checked exactly. For $`|n|\le2`$ a float search finds 300 admissible solutions and all are symmetric.

Example for $`n=3`$: $`(a,b,u,v,d,p,q)=(19487/20000,\,-13/10000,\,39/40,\,-2479/4680,\,34937/1600000,\,-79/4680,\,-34937/4800000)`$.

## How to reproduce

`cd out && python3 -I verify.py` (about 20 seconds, one core, Python 3 with sympy and numpy). The output of a run is in `check_output.txt`. The file `certificates.json` holds the cofactors for claim 1.

Two more programs are optional. `python3 -I src/multirod.py SEED SECONDS` is a longer float test of claim 2 (logs in `runs/`). `python3 -I src/independent_check.py` evaluates the formulas of the problem entry with 60 digits and shares no code with `verify.py`.

## Closest earlier result and what is new

All of this is in J. Brofos, github.com/JamesBrofos/5d-vacuum-black-holes (November 2026).

* `notes/exceptions-nonzero.md`: an exact $`n=3`$ point with the four equations, the six residue signs and $`F_1\neq F_1^T`$. So the bare failure of (i) is not new. The note also has the exceptional branch, the chart used here, the absence of admissible points for $`|n|=1,2`$ and an admissible family for every $`|n|\ge3`$. So the range in claim 4 is not new either. The note states endpoint signs only, but its $`n=3`$ point does have the full signature.
* `notes/inverse-symmetry-lower-gauges.md`: a different exact equivalence, for arbitrary rod lists. $`F_1`$ is symmetric if and only if two lower-gauge equations hold on every finite rod, the horizon included. For the lens the two equations of rod $`D`$ are $`E_3=0`$ and $`E_4=0`$. The two horizon equations stand in place of $`E_1=0`$ and $`E_2=0`$ and are not equivalent to them. At the $`n=3`$ example above the four $`E_i`$ vanish and both horizon equations fail. So that note changes two of the four equations, while claim 1 keeps the four equations of the problem and determines exactly when they fail to give symmetry.
* `notes/residues.md` lists the equivalence for the four equations and the interior signs as open.

The direction from symmetry to the equations for finite rods was stated in arXiv:2008.12761.

New here:
* the theorem that nothing except this branch breaks the equivalence of the four equations with symmetry, and that no admissible point on the branch is symmetric,
* the complete proof of (ii), on both branches,
* a sign theorem for every rod list with one horizon,
* the proof that every admissible point of the branch has the full signature, so that (i) fails in the full signature form for every $`|n|\ge3`$.

The idea to pair rows that belong to different rods comes from `notes/general-index-form.md` in the same repository, where it serves another purpose.

## What stays open

Nothing in the stated question. Outside it: rod lists with several horizons, and the analogue of claim 1 for other rod lists. Conical balance is not discussed.
