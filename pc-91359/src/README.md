Search programs for the certificates. They are not needed for the check. They expect to lie in a folder `work` below the current directory (`sys.path` entry in each file).
- `walk_lp.py`, `wcg.py`, `lp3.py`: walk tables, kernel on the grid, linear program with column generation (HiGHS through scipy).
- `gen.py`, `gen2.py`, `gen3.py`: spread base measure, exact integer pair weights, one window with two end points.
- `win.py`: the interval test used during the search (an earlier copy of the one in `verify.py`). `core.py` and `ver.py` are earlier versions of its parts, still imported by the generators.
- `genall.py`: loop over windows, for example `python3 work/genall.py .5 1 .08 9 .06 2500 200 2 .8` (range, relative width, cells, base weight, base size, seconds, processes, target).
- `bundle.py`: writes `certificates.npz`.
