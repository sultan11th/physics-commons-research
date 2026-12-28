# Search code

These programs made the certificate. They are not needed to check it. Run them from the folder that holds `verify.py`, in this order. Intermediate files go to `runs/`. Set `OMP_NUM_THREADS=1` for the programs that use a process pool (`reduce1`, `reduce2`, `samp`, `kk`, `mkcert`).

1. `python3 src/reduce1.py` and `python3 src/reduce2.py`: numerical symmetry reduction into 38 blocks.
2. `python3 src/samp.py 1100` and `python3 src/kk.py`: values of the blocks and of the quadratic term at 1,100 projectors.
3. `python3 src/mkcert.py prep`: rounds the block bases to integers and evaluates again.
4. `python3 src/sos_r.py .4016,.3778,.0556,-.8338 .0175 7.5e-5 runs/S7.pkl 60 2.8e-8`: primal barrier method for the semidefinite program. The last number is a shift that keeps all eigenvalues of the certificate above it.
5. `python3 src/fstar2.py 1` (also 2, 3, 4) and `python3 src/lower.py`: rank-three seeds for the lower bound.
6. `python3 src/mkcert.py cert runs/S7.pkl`: writes `cert.npz` and `lower_bound.json`.

`core.py`, `sdp.py`, `ipm2.py`, `quad.py` and `sos_prof.py` are helper modules. `indep.py` compares the Gram matrices with a direct contraction and tests the invariances. `attack.py` looks for violations of the inequality by local maximisation.
