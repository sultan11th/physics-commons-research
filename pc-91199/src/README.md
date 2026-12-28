# Search code (not needed for the check)

These programs found the data. `verify.py` does not use them.

- `core.py`: linear program over designs on a finite point set, with column generation.
- `lp.py`: all designs on a grid.
- `refine.py`: local refinement of a grid design. `exact_lower.py`: rational rounding and exact weights of the 31-rod design.
- `f0.py`: linear program with the rods D to the interior of [0,1]x[2,3] and H to the interior of [2,3]x[0,1] forbidden (grid values 4.021, 4.094, 4.127, the last run not converged).
- `cert6.py`: search for the quadratic certificate (arguments: folder of core.py, 7, 90, DH, 4.5, 32). It writes to a folder `runs`.
- `make_data.py`: writes `design.txt` and `certificate.txt`.
- `rigidity_lp.py`: floating point test of the rigidity lemma. Log in `../runs/rigidity_lp.log`.
