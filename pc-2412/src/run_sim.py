# Build: gcc -O3 -o nls_sim nls_sim.c -lm   Run in this folder: python3 -I run_sim.py H A delta dt T det   (det=1 tuned, det=0 not tuned, W=0)
# runs/sim_tuned.log: 5 0.3 0.015 0.0005 600 1.   runs/sim_untuned.log: the same with det 0.
# Columns: t, |amplitude|/delta of z1 z2 z3 y2 y3, | background amplitude, leaked mass/delta^2
import subprocess,sys
# J=3 chain: kappa=2,(1,2): z1=(1,2),y2=(-2,1),z2=(-1,3),y3=(2,2/3),z3=(1,11/3) times 3
r=2**-.5
P=[(3,6,1j*r),(-3,9,-r),(3,11,0),(-6,3,r),(6,2,1.0)]
kap=18
H,A,d,dt,T=map(float,sys.argv[1:6]); det=float(sys.argv[6])
e=A*A/(2*kap)*det   # A^2 = 2 kappa e
inp="".join(f"{a} {b} {complex(c).real} {complex(c).imag}\n" for a,b,c in P)
print(subprocess.run(["./nls_sim","64",str(H),repr(e),str(A),str(d),str(dt),str(T),"12"],input=inp,capture_output=True,text=True).stdout)
