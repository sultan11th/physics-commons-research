"""End to end floating point test. Random launches from rest on a true ellipse, many revolutions.
Symplectic kick-drift in time with exact drift, nodes graded around periapsis. Shares no code with verify.py.
usage: random_launches.py e revolutions nodes seed
Prints the highest apoapsis spin seen, log P/b, and the heuristic value (log P+1.5 loglog P)/b."""
import numpy as np, math, sys
e=float(sys.argv[1]);R=int(sys.argv[2]);N=int(sys.argv[3]);rng=np.random.default_rng(int(sys.argv[4]))
eps=1-e;s=eps**-1.5;P=2*math.pi*s;b=4*math.sqrt(2)/3
U=math.asinh(math.pi/math.sqrt(eps)); u=(np.arange(N)+.5)/N*2*U-U
E=math.sqrt(eps)*np.sinh(u);dE=math.sqrt(eps)*np.cosh(u)*2*U/N
r=(1-e*np.cos(E))/eps;t=s*(E-e*np.sin(E));w=s*(1-e*np.cos(E))*dE
f=2*np.arctan2(math.sqrt((1+e)/(1-e))*np.sin(E/2),np.cos(E/2))
kick=.3*r**-3*w;ph=2*f
def run(th,p,i0,tm):
    for i in range(i0,N):
        th=th+p*(t[i]-tm);tm=t[i];p=p+kick[i]*np.sin(ph[i]-2*th)
    return (th+p*(P/2-tm))%math.pi,p
th=rng.random(1500)*math.pi;p=np.zeros_like(th)
th,p=run(th,p,N//2,0.0);best=[p.max()];top=p.max()
for j in range(R):
    th,p=run(th,p,0,-P/2);top=max(top,p.max())
    if j+1 in (R//100,R//10,R): best.append(top)
L=math.log(P)
print("e=%g P=%.1f nodes %d: highest spin after launch, %d, %d, %d revolutions: %s | log P/b = %.3f, heuristic %.3f"%(e,P,N,R//100,R//10,R," ".join("%.3f"%x for x in best),L/b,(L+1.5*math.log(L))/b))
