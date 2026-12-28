# Search programs (not needed for the check)

The first argument of each program is the folder of these files, followed by data files that are written by the earlier steps. The intermediate data (over 1 GB) are not included.

1. `base.py`, `blocks.py`, `build.py`, `build3.py`, `s2.py`, `s3.py`, `s4.py`: numerical semidefinite programs for parents of low degree, built from sampled values.
2. `mubtest.py`, `relax.py`: test at the four bases, and the relaxation on finite sets of 12 and 21 vectors.
3. `graph.py`, `gsdp.py`, `ipm.py`: amplitudes as graphs, the full semidefinite program, and the interior-point solver.
4. `face.py`, `var.py`, `drop.py`: restriction to the face fixed by equality at the bases, strict feasibility at c, and removal of blocks.
5. `ex1.py`, `ex2.py`, `kern.py`, `kern2.py`, `ex3.py`, `ex4.py`, `prune.py`: exact relations, elimination, exact ranges over Q(sqrt5), exact constraint tensors.
6. `ex5.py`, `dixon.py`, `ex6.py`, `export.py`: rounding, choice of the pivot entries, exact p-adic solution, and the certificate file.
