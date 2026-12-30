# Search for the amplitude profile of the upper bound. Writes a rational certificate. Not part of the proof.
import numpy as np, json, sys
from fractions import Fraction as Fr
from math import pi, acos, asin, sqrt, log, exp, floor
ncell=int(sys.argv[1]); Y=int(sys.argv[2]); out=sys.argv[3]
K=Fr(8660255,10**7)
base=[Fr(x).limit_denominator(60) for x in np.exp(np.linspace(0,log(Y),ncell+1))]
sp=[Fr(1),Fr(1055,1000),Fr(Y)]+[Fr(a,b) for a in range(3,24,2) for b in range(1,a,2) if Fr(a,b)<=5]
b=sorted(set(sp)); 
for q in base:
    if min(abs(float(q-r)) for r in b)>0.012*float(q): b.append(q)
b=sorted(set(b)); nc=len(b)-1; bf=np.array([float(q) for q in b])
var=[(c,0) for c in range(nc)]+[(c,1) for c in range(nc) if b[c]**2>=Fr(10,9)]
ix={v:i for i,v in enumerate(var)}
xs=sorted({q/n for q in b for n in range(1,Y+1,2) if q/n>=1}|{q*3/n for q in b for n in range(1,3*Y+1,2) if q*3/n>=1})
rows=[]
for i,x in enumerate(xs):
    m=float(x+xs[i+1])/2 if i+1<len(xs) else float(x)*1.001
    r=np.zeros(len(var)+1); n=1
    while n*m<Y or n*m/3<Y:
        if n*m<Y:
            c=np.searchsorted(bf,n*m,side='right')-1; r[ix[c,0]]+=1/n
            if (c,1) in ix: r[ix[c,1]]+=float(K)/n
        if n%3 and 1<=n*m/3<Y:
            c=np.searchsorted(bf,n*m/3,side='right')-1
            if (c,1) in ix: r[ix[c,1]]+=1/(2*n)
        n+=2
    n0=1
    while n0*float(x)<Y-1e-12: n0+=2
    s=pi*pi/8-sum(1/j**2 for j in range(1,n0,2))
    r[-1]=min(s*1.0000001 if n0==1 else 1/(2*(n0-1)), 1.24)*Y/float(x)
    rows.append(r)
G=np.unique(np.round(np.array(rows),12),axis=0)
A=np.zeros((nc+1,len(var)+1))
for i,(c,p) in enumerate(var): A[c,i]=1
A[-1,-1]=1
q=np.array([(2/pi)*(acos(1/bf[c+1])-acos(1/bf[c])) for c in range(nc)]+[(2/pi)*asin(1/Y)])
w=np.full(len(var)+1,.2/G.sum(1).max()); mu=1.
f=lambda w: -(q@np.log(A@w))-mu*(np.log(1-G@w).sum()+np.log(w).sum())
for it in range(500):
    a=A@w; s=1-G@w
    g=-A.T@(q/a)+mu*(G.T@(1/s))-mu/w
    H=(A.T*(q/a**2))@A+mu*(G.T*(1/s**2))@G+np.diag(mu/w**2)
    d=-np.linalg.solve(H,g); dec=-g@d; t=1.
    while (w+t*d).min()<=0 or (1-G@(w+t*d)).min()<=0: t*=.5
    f0=f(w)
    while f(w+t*d)>f0-1e-4*t*dec and t>1e-12: t*=.5
    w=w+t*d
    if dec<1e-3*mu:
        if mu*(len(G)+len(w))<1e-5: break
        mu*=.3
D=10**6; fl=lambda v:int(floor(v*D))
a0=[fl(w[ix[c,0]]) for c in range(nc)]; b0=[fl(w[ix[c,1]]) if (c,1) in ix else 0 for c in range(nc)]
json.dump({"about":"piecewise constant profile, cell i is [y_i,y_{i+1}), values A_i=a_i/den, B_i=b_i/den, tail amplitude T*Y/y for y>=Y","den":D,"y":[str(v) for v in b],"a":a0,"b":b0,"T":fl(w[-1])},open(out,"w"))
val=4/pi*exp(-(q@np.log(A@w))+ (2/pi)*0)
from scipy.integrate import quad
ct=quad(lambda s:-log(1/np.sin(s)/Y),0,asin(1/Y))[0]*2/pi
print(ncell,Y,"cells",nc,"rows",len(G),"value",val*exp(-ct))
