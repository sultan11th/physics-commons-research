# usage: python3 -I hf_dt.py files...   Time step dependence of phase/2pi - n (1/G extrapolation in omega, see hf_stats.py).
# Per parameter set and beta: value (standard error over seeds) at each dt, then three fits in dt^2 to dt = 0:
# linear in the three smallest steps, linear in the two smallest, and quadratic in all steps with the listed statistical error.
import sys, numpy as np
from collections import defaultdict
q=lambda f:(15*f[0]-10*f[1]+3*f[2])/8; R=defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        t=l.split()
        if t[0]=='done': continue
        e,U,D,b=map(float,t[:4]); L=int(t[4]); S=np.array([complex(float(t[i]),float(t[i+1])) for i in (9,12,15)]); z=1-2j*D/q(2j*D/(1-S)); n=float(t[7])
        R[e,b,round(b/L,4)].append((n,(np.angle(z)/2/np.pi)%1-n,abs(z)))
for (e,b) in sorted({k[:2] for k in R}):
    dts=sorted({k[2] for k in R if k[:2]==(e,b)}); m={d:np.mean(R[e,b,d],0) for d in dts}; s={d:np.std(R[e,b,d],0,ddof=1)/np.sqrt(len(R[e,b,d])) for d in dts}
    print('eps=%g beta=%g'%(e,b),' '.join(f'dt={d}: {m[d][1]:+.5f}({s[d][1]:.5f})' for d in dts))
    x=np.array(dts)**2; y=np.array([m[d][1] for d in dts]); w=np.array([s[d][1] for d in dts])
    for name,X in (('lin3',np.polyfit(x[:3],y[:3],1)[1]),('two smallest',(x[1]*y[0]-x[0]*y[1])/(x[1]-x[0])),('quad',np.polyfit(x,y,2)[2])): print('    ',name,'%+.5f'%X,end='')
    A=np.linalg.pinv(np.vander(x,3,increasing=True))[0]; print('  quad stat err %.5f'%np.sqrt(np.sum((A*w)**2)))
