import numpy as np
from mpmath import mp, mpf
import mpmath as m
mp.dps=30
def cell(c):
    y=m.sqrt(1-c*c); t=m.acos(-c); d=(2*c*c+1)/(4*c-1); s=2*(d-c)/y; h=m.sqrt(d*d-1); be=m.acosh(d)/(s+t)
    p=y/(2*h); q=2*c*y/h; a=(y-s*c/2)/h; b=(4*c*y-2*s*(2*c*c-1))/h; w=(q-be)/(q-p)
    return dict(c=c,t=t,d=d,s=s,B=be,w=w,G=w*a+(1-w)*b-be)
c=m.findroot(lambda c:cell(c)['G'],(mpf('0.39'),mpf('0.41')),solver='anderson',tol=1e-50)
C=cell(c); S,T,B,w=C['s'],C['t'],C['B'],C['w']; W=[w,1-w]
if __name__=="__main__":
    print({k:m.nstr(v,18) for k,v in C.items()})
za=[];pa=[]
for j in (1,2):
    cj,sj=m.cos(j*T),m.sin(j*T); M=m.matrix([[cj,sj],[-sj,cj]])*m.matrix([[1,j*S],[0,1]])
    tr=(M[0,0]+M[1,1])/2; lam=tr+m.sign(tr)*m.sqrt(tr*tr-1)
    # expanding right vector (x,1): M21 x + M22 = lam
    x=(lam-M[1,1])/M[1,0]
    # left vector (p,q): p*M12+q*M22=lam q -> p = (lam-M22) q/M12
    p=(lam-M[1,1])/M[0,1]; n=p*x+1; za.append(x); pa.append((p/n,1/n))
zb=[za[0]+S,za[1]+2*S]
a2=pa[1][0]  # p2 v2 with v=1
hp=W[1]*a2
qa2=pa[1][1]; kp=W[1]*(qa2*za[1]-a2)
if __name__=="__main__":
    print('za',[m.nstr(v,15) for v in za],'zb',[m.nstr(v,15) for v in zb])
    print('theta a',[float(m.acot(v))%np.pi for v in za],'theta b',[float(m.acot(v))%np.pi for v in zb])
    print("w1a1+2w2a2-B",m.nstr(W[0]*pa[0][0]+2*W[1]*a2-B,5),"h'",m.nstr(hp,15))
    print("k'",m.nstr(kp,15), 'check', m.nstr(W[0]*(pa[0][1]*za[0]-pa[0][0])+B+2*kp,5))
