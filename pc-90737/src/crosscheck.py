"""Floating-point cross-check of the certificate with separate code: random points, midpoint rule, brute-force supremum.
Usage: python3 -I crosscheck.py certificate.json"""
import json, sys, numpy as np
from fractions import Fraction as Q
C=json.load(open(sys.argv[1])); cells=[[float(Q(x)) for x in c[:6]] for c in C['cells']]; rng=np.random.default_rng(5); t=.1
n=24; g=(np.arange(n)+.5)*np.pi/n; p=np.array(np.meshgrid(g,g,g)).reshape(3,-1); p=p[:,(p[0]<=p[1])&(p[1]<=p[2])]
wt=np.where((p[0]==p[1])&(p[1]==p[2]),1,np.where((p[0]==p[1])|(p[1]==p[2]),3,6))/n**3
A=np.concatenate([[0],np.geomspace(1e-5,300,700)])[:,None]; worst=9; bad=0
for trial in range(150):
    r0,r1,f0,f1,k,l=cells[rng.integers(len(cells))]; rho=rng.uniform(r0,r1); f=min(rng.uniform(f0,f1),1.0115); tau=t*rho**2*rng.random()
    y=np.arccos(max(-1,1-3/k))/np.pi; q=p*y; W=(np.sin(q)**2).sum(0); gam=np.cos(q).mean(0)
    dh=f*rho**2; G=rho*(1-rho)+dh; D=1-2*rho; M=6*D*D*(1-gam)+12*G+12*D*dh**.5+24*G*G*abs(gam); th=np.maximum(0,1-k*(1-gam))
    s=(A*th-l*W*A**2*(A+D)/(M+2*A*tau)).max(0)      # thermal supremum itself, without the splitting lemma
    F=(wt*s).sum()*y**3+k*(rho**2-dh+tau*np.log(2)/6)+.75*l*(G-tau*np.log(2)/6)
    T=1+3*max(0,1-2*k/3)+3*max(0,1-4*k/3)+max(0,1-2*k); c=(1-F/rho)/T; worst=min(worst,c); bad+=c<.02
print('150 random points, violations of (rho-F)/Theta >= rho/50:',bad,' smallest (1-F/rho)/Theta: %.4f'%worst)
