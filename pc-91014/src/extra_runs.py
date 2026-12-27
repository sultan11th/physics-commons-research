# Extra runs of the full scaled system (nu=kappa=1) with the solver of ../verify.py. Usage: python3 -I extra_runs.py ../verify.py M h L theta(1/0) Nx Ny dt T
import sys, importlib.util as u
s = u.spec_from_file_location('v', sys.argv[1]); v = u.module_from_spec(s); s.loader.exec_module(v)
M, h, L, th, Nx, Ny, dt, T = [float(q) for q in sys.argv[2:]]
d, g = v.full(M, h, L, th == 1, Nx=int(Nx), Ny=int(Ny), dt=dt, T=T)
print(f"M={M:g} h={h:g} L={L:g} temperature={'on' if th else 'off'} grid {int(Nx)}x{int(Ny)} dt={dt:g} s<={T:g}: delta={d:.5g} max E/delta={g:.4f}")
