import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, scipy.sparse as sp, time
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import loc
from loc import *
# args: base refine r mode tag
def knots(base,peaks):
    # density 1+sum A*exp(-(x-p)^2/2s^2)
    x=np.linspace(0,pi,20001); d=np.ones_like(x)
    for p,A,s in peaks:
        for k in(-1,0,1): d+=A*np.exp(-(x-p+k*pi)**2/2/s**2)
    F=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2*np.diff(x))]); n=int(round(base*F[-1]/pi))
    return np.round(np.interp(np.arange(n)/n*F[-1],F,x)/pi*4096)/4096*pi
def bas(kn,x):
    # periodic cubic basis on knots kn (n), values & derivs; function i supported on [k_i,k_{i+4}]
    n=len(kn); K=np.concatenate([kn-pi,kn,kn+pi]); j=np.searchsorted(kn,x,side='right')-1+n
    k=3; N=[np.ones(len(x))]; 
    def tri(k):
        N=[np.ones(len(x))]
        for d in range(1,k+1):
            M=[0]*(d+1); 
            for r in range(d):
                den=K[j+r+1]-K[j+r+1-d]; t=N[r]/den
                M[r]=M[r]+(K[j+r+1]-x)*t; M[r+1]=M[r+1]+(x-K[j+r+1-d])*t
            N=M
        return N
    N3=tri(3);N2=tri(2)
    D=[]
    for r in range(4):  # basis index j-3+r
        a=0
        if r>0: a=a+3*N2[r-1]/(K[j+r]-K[j+r-3])
        if r<3: a=a-3*N2[r]/(K[j+r+1]-K[j+r-2])
        D.append(a)
    R=np.tile(np.arange(len(x)),4); Cc=np.concatenate([(j-3+r)%n for r in range(4)])
    return sp.csr_matrix((np.concatenate(N3),(R,Cc)),(len(x),n)),sp.csr_matrix((np.concatenate(D),(R,Cc)),(len(x),n))
LOFF=za[0]+.1*S; LON=tb[0]-.1
def offr(s,cfg): s=np.clip(s,0,1); q=cfg['off']; return -(q[0]+(q[1]-q[0])*s), q[2]+(q[3]-q[2])*s
def onr(s,cfg): s=np.clip(s,0,1); q=cfg['on']; return q[0]+(q[1]-q[0])*s
hl=lambda c: hp*(c-c0); kl=lambda e: kp*(e-e0)
def vloc(X1,X2,cfg):
    """lower linear local potential; near switches the min of both. pc: 1 on, 2 off, 3 near a, 4 near b"""
    V=np.full(X1.shape,np.inf); nn=np.full(X1.shape,np.nan); pc=np.zeros(X1.shape,int); tt=np.full(X1.shape,np.nan)
    z1=1/np.tan(X1); z2=1/np.tan(X2); c=z2-2*z1; s=(z1-za[0])/S; lo,hi=offr(s,cfg)
    inoff=(c-c0>=lo)&(c-c0<=hi); vo=V0(z1,c,hl(c))
    inon=np.zeros(X1.shape,bool); vn=np.zeros(X1.shape); th=np.full(X1.shape,np.nan); ee=np.zeros(X1.shape)
    for k in (0,1):
        a1=X1-k*pi
        for l in (0,1,2):
            e=X2-l*pi-2*a1; s2=(tb[0]-a1)/T; m=(a1>taL[0]-.11)&(a1<tb[0]+.11)&(abs(e-e0)<=onr(s2,cfg))
            inon|=m; vn[m]=V1(a1,e,kl(e))[m]; th[m]=a1[m]; ee[m]=(e-e0)[m]
    # position relative to strips (width .1 in th1)
    ta1=taL[0]+pi
    nA=abs(X1-ta1)<=.1; nB=abs(X1-tb[0])<=.1; mid=(X1<ta1-.1)&(X1>tb[0]+.1)
    m=inoff&mid; V[m]=vo[m]; pc[m]=2; nn[m]=(c-c0)[m]; tt[m]=s[m]
    m=inon&(th>taL[0]+.1)&(th<tb[0]-.1); V[m]=np.minimum(V,vn)[m]; pc[m]=1; nn[m]=ee[m]; tt[m]=((tb[0]-th)/T)[m]
    for q,p,at in ((nA,3,taL),(nB,4,tb)):
        m=q&inoff&inon&(abs(th-at[0])<=.1); V[m]=np.minimum(vo,vn)[m]; pc[m]=p; nn[m]=(c-c0)[m]; tt[m]=ee[m]
    return V,nn,pc,tt
def orbit(n=6000):
    t=np.linspace(0,S,n); a=np.array([np.arctan2(1,za[0]+t),np.arctan2(1,za[1]+2*t)]).T
    t=np.linspace(0,T,n); b=np.array([a[-1,0]-t,a[-1,1]-2*t]).T
    return np.vstack([a,b])%pi
G=orbit(); G3=np.vstack([G+[i*pi,j*pi] for i in(-1,0,1) for j in (-1,0,1)]); tree=cKDTree(G3)
