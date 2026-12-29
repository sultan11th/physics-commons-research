# Search code

These programs found the functionals. They are not needed to check them. They expect to be run from the parent folder with this folder named `work`, and they need numpy and scipy.

- `core.py`, `lpc.py`, `lpce.py`: floating-point tables and linear programs.
- `fit2.py`, `fit5.py`: linear program plus cutting planes from the failures of the rigorous checker.
- `drive2.py`, `drive6.py`, `c2.py`, `gh.py`: drivers for cells, for single cells and for the upper bounds of G(1/2).
- `build.py`: writes the certificate file.
- `vf2.py`: the checker functions as a library.
- `crosscheck.py`, `test_balls.py`: independent tests. Usage is in their first lines.
