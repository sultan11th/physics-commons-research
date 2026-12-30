"""Least-squares fit of the trial function V*. Writes certificate.json. Usage: python3 -I src/fit.py  (from inside out/).
The fit is not part of the proof. verify.py checks its result."""
import sys, os, json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import numpy as np, time
from verify import *
np.seterr(all='ignore')
def fit(o,per=3,fac=2.5,al=1e-3,ordr=4,rc=1e-13,digits=9):
    s1,s2=halfangle(o,True),halfangle(o,False); m=o['m']; N=o['N']; h=o['h']
    # nodes on the s circle: (chart, local)
    pts=[]
    for q in (s1,s2):
        u=q['U'][0].mid(); 
        for p,v in zip(q['pi'],u):
            c=int(p)
            if abs(v)>1: c,v=1-c,-1/v
            pts.append((c*np.pi+2*np.arctan(v) if c else 2*np.arctan(v),c,v))
    ang=np.array([p[0] for p in pts]); 
    key=sorted(range(len(pts)),key=lambda i:((pts[i][1] if pts[i][1]==1 else (0 if pts[i][2]>=0 else 2)),pts[i][2]))
    pts=[pts[i] for i in key]; n=len(pts); J=[int(i) for i in np.arange(0,n,per)]; pol=[]
    for a in range(len(J)):
        c,v=pts[J[a]][1:]; L=pts[J[a-1]]; Rr=pts[J[(a+1)%len(J)]]
        to=lambda q: q[2] if q[1]==c else -1/q[2]
        d=abs(to(Rr)-to(L))/2; 
        pol.append((c,v,min(fac*d,1.)))
    # float jets
    W=[np.zeros((N,len(pol)),complex) for _ in range(ordr)]; D=[np.zeros(N) for _ in range(ordr)]
    for q in (s1,s2):
        U=[x.mid() for x in q['U'][:ordr]]; C=q['pi'].astype(int)
        pc=np.array([p[0] for p in pol]); p0=np.array([p[1]+1j*p[2] for p in pol]); b=np.array([p[2] for p in pol])
        for ch in (0,1):
            idx=np.where(C==ch)[0]
            if not len(idx): continue
            p=np.where(pc==ch,p0,-1/p0); r=np.where(pc==ch,b,b/p0**2)
            z=1/(U[0][idx][:,None]-p); H=[r*(-1)**k*z**(k+1) for k in range(ordr)]; H[0]=H[0]-r/(-1j-p)
            u=[x[idx][:,None] for x in U]
            res=[H[ordr-1]]+[0*H[0]]*(ordr-1)
            for k in range(ordr-2,-1,-1): res=[H[k]]+[sum(u[i]*res[j-i] for i in range(1,j+1)) for j in range(1,ordr)]
            for k in range(ordr): W[k][idx]+=res[k]
        z=1/(U[0]-1j); H=[0*U[0]]+[2*(-1)**(k-1)/k*(z**k).imag for k in range(1,ordr)]
        res=[H[ordr-1]]+[0*H[0]]*(ordr-1)
        for k in range(ordr-2,-1,-1): res=[H[k]]+[sum(U[i]*res[j-i] for i in range(1,j+1)) for j in range(1,ordr)]
        for k in range(1,ordr): D[k]+=res[k]
    a1,a2=2*np.arctan(s1['U'][0].mid()),2*np.arctan(s2['U'][0].mid())
    s=np.where(s1['pi'],a1+np.pi,a1); t=np.where(s2['pi'],-a2,np.where(np.arange(N)<o['i1'],-a2-np.pi,-a2+np.pi)); D[0]=s-t
    ds=(s1['dhi']+s2['dhi'])*h; dsi=(1/s1['dlo']+1/s2['dlo'])/h
    w0=np.sqrt(ds)+1e-3; w1=al*np.sqrt(dsi)+1e-3
    rows=[];rhs=[]
    for k in range(ordr):
        w=(w0 if k==0 else w1)*h**k; rows.append(np.hstack([W[k],-np.ones((N,1)) if k==0 else np.zeros((N,1))])*w[:,None]); rhs.append(-D[k]*w)
    M=np.vstack(rows); y=np.concatenate(rhs).astype(complex)
    x=np.linalg.lstsq(M,y,rcond=rc)[0]; c=x[-1]; rd=lambda v:float('%.*e'%(digits,v))
    pol=[(p[0],rd(p[1]),rd(p[2]),rd(v.real),rd(v.imag)) for p,v in zip(pol,x[:-1])]
    return pol,(round(c.real,9),round(c.imag,9))
if __name__=='__main__':
    T={}
    for name,al,be,k,m,per,fac in (('neg','3.65e-13','3.65e-14',.08,14,6,3.),('pos','3.75e-13','3.75e-14',.08,14,6,3.),('strong','1e-14','1e-15',.08,14,6,3.),('zero','3.6970650525e-13','3.6970650525e-14',.08,14,6,3.)):
        o=geometry(al,be,'1e-10',k,m); pol,c=fit(o,per,fac,1e-3); T[name]=dict(alpha=al,beta=be,gamma='1e-10',k=k,m=m,c=[float(v) for v in c],poles=[[int(p[0])]+[float(v) for v in p[1:]] for p in pol])
        r=certificate(o,pol,c); print(name,al,'cells',o['N'],'poles',len(pol),'c',c,'error %.2e'%r['err'])
    json.dump(dict(format='poles: [chart, a, b, Re c, Im c]. V* = sum b c [1/(u-a-ib) - 1/(-i-a-ib)], u=tan(s/2) in chart 0, u=tan((s-pi)/2) in chart 1',tanks=T),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','certificate.json'),'w'),separators=(',',':'))
