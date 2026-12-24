"""Outward-rounded upper bound for F/rho on a parameter cell. Floats with nextafter after each operation."""
import numpy as np
from fractions import Fraction as Q
from math import isqrt
S=10**40
PLO=Q(31415926535897932384626433832795028841971,10**40); PHI=PLO+Q(1,10**40)
up=lambda x:np.nextafter(x,np.inf)
dn=lambda x:np.nextafter(x,-np.inf)
def fup(q):
    f=float(q)
    while Q(f)<q: f=float(np.nextafter(f,np.inf))
    return f
def fdn(q): return -fup(-q)
def cos_taylor(x,hi):          # x rational in [0,1.6], alternating series, terms decrease after the first
    x2=Q(int(x*x*S)+(0 if hi else 1),S)  # x2 rounded down for an upper bound of cos, up for a lower bound
    s=Q(1); term=Q(1); k=0
    while True:
        k+=1; term=term*x2/((2*k-1)*(2*k)); term=Q(int(term*S),S)  # truncation error below is added at the end
        s+=term if k%2==0 else -term
        if term<Q(1,10**30): break
    err=Q(1,10**29)
    return s+err if hi else s-err
def cospi(t):                  # rational enclosure of cos(pi t), 0<=t<=1
    if t>Q(1,2):
        a,b=cospi(1-t); return -b,-a
    if t==Q(1,2): return Q(0),Q(0)
    if t==0: return Q(1),Q(1)
    return max(Q(-1),cos_taylor(PHI*t,False)),min(Q(1),cos_taylor(PLO*t,True))
def rsqrt_up(q): return Q(isqrt(int(q*S*S))+1,S) if q>0 else Q(0)
_nodes={}
def nodes(tm,N):
    if (tm,N) not in _nodes:
        c=[cospi(tm*i/N) for i in range(N+1)]
        s2=[max(Q(0),1-max(a*a,b*b)) for a,b in c]
        _nodes[tm,N]=(np.array([fup(b) for a,b in c]),np.array([fdn(a) for a,b in c]),np.array([fdn(x) if x>0 else 0. for x in s2]))
    return _nodes[tm,N]
_tri={}
def tri(N):
    if N not in _tri:
        i,j,k=np.meshgrid(*[np.arange(N,dtype=np.int32)]*3,indexing='ij'); m=(i<=j)&(j<=k); i,j,k=i[m],j[m],k[m]
        _tri[N]=(i,j,k,np.where((i==j)&(j==k),1.,np.where((i==j)|(j==k),3.,6.)))
    return _tri[N]
def tmax(ka):                  # rational t with theta_+ = 0 as soon as one coordinate exceeds pi t
    if 3/ka>=2: return Q(1)
    c=1-3/ka
    lo,hi=0,4096
    while hi-lo>1:
        mid=(lo+hi)//2
        if cospi(Q(mid,4096))[1]<=c: hi=mid
        else: lo=mid
    return Q(hi,4096)
def sup_cubic(th,r,D):         # upper bound of sup_{a>=0} th a - r a^2 (a+D), th>=0, r>0, D>=0 arrays
    q=up(th/r); ql=np.maximum(dn(th/r),0)
    roothi=up(np.sqrt(up(up(D*D)+up(3*q)))); rootlo=np.maximum(dn(np.sqrt(np.maximum(dn(dn(D*D)+dn(3*ql)),0))),0)
    den=dn(rootlo+D)
    ahi=np.where(th>0,up(q/np.where(den>0,den,1)),0.); alo=np.maximum(dn(ql/up(roothi+D)),0)
    ahi=np.where((th>0)&(den<=0),np.inf,ahi)
    m=np.maximum(dn(dn(r*D)*alo),0)
    return up(up(ahi*up(2*th-m))/3)
def cell_integrals(r0,r1,f0,f1,ka,la,N):
    """upper bounds (rational) of I=avg s_0 and J=avg theta_+^2/w, valid for rho in [r0,r1], f in [f0,f1]"""
    Dh,Dl=1-2*r0,1-2*r1; G=r1*(1-r1)+f1*r1*r1
    C0=6*Dh*Dh; C1=12*G+12*Dh*r1*rsqrt_up(f1); C2=24*G*G
    tm=tmax(ka); ch,cl,s2=nodes(tm,N); i,j,k,mu=tri(N)
    gh=up(up(up(ch[i]+ch[j])+ch[k])/3); gl=dn(dn(dn(cl[i+1]+cl[j+1])+cl[k+1])/3)
    s2c=np.minimum(s2[:-1],s2[1:]); w=np.maximum(dn(dn(s2c[i]+s2c[j])+s2c[k]),0)
    kl,ku=fdn(ka),fup(ka)
    th=np.maximum(up(1-dn(kl*np.maximum(dn(1-gh),0))),0)
    keep=th>0; i,j,k,mu,gh,gl,w,th=[z[keep] for z in (i,j,k,mu,gh,gl,w,th)]
    c0,c1,c2=fup(C0),fup(C1),fup(C2)
    Mf=lambda g:up(up(up(c0*up(1-g))+c1)+up(c2*np.abs(g)))
    M=np.maximum(Mf(gh),Mf(gl))
    corner=w<=0
    assert all(np.all((z[corner]==0)|(z[corner]==N-1)) for z in (i,j,k))
    n=~corner; ll=fdn(la)
    s=np.zeros_like(w); J=np.zeros_like(w)
    s[n]=sup_cubic(th[n],dn(dn(ll*w[n])/M[n]),fdn(Dl)); J[n]=up(up(th[n]*th[n])/w[n])
    # corner cubes: sin x >= x sin(h)/h, int_{[0,h]^3} dq/|q| <= 3 pi h^2/4, int dq/|q|^2 <= sqrt3 pi h/2
    # averages over the unit cell volume (1/N^3 of the box, box side tm): multiply by N^3/tm^3 to use common weight
    t1=tm/N; ratio=PHI*t1/rsqrt_dn(1-max(x*x for x in cospi(t1)))
    K1=Q(3,4)*t1*t1*ratio/(t1**3); K2=Q(86603,50000)*t1*ratio*ratio/(2*PLO)/(t1**3)
    if corner.any():
        z=corner; k1=fup(Q(38491,100000)*K1)     # 2/(3 sqrt3) < 0.38491
        s[z]=up(up(k1*up(th[z]*up(np.sqrt(th[z]))))*up(np.sqrt(up(M[z]/ll)))); J[z]=up(up(th[z]*th[z])*fup(K2))
    vol=t1**3
    tot=lambda x:Q(float(np.sum(up(x*mu))))*(1+Q(len(x)+2,2**52))*vol
    return tot(s),tot(J)
def rsqrt_dn(q): return Q(isqrt(int(q*S*S)),S)
L2HI=Q(69314718056,10**11)
def bound(cell,t):
    r0,r1,f0,f1,ka,la,N=cell
    I,J=cell_integrals(r0,r1,f0,f1,ka,la,N)
    F=I/r0+ka*r1*max(Q(0),1-f0)+ka*t*r1*L2HI/6+Q(3,4)*la*(1-r0*max(Q(0),1-f1) if f1<=1 else 1+r1*(f1-1))+t*r1*J/(2*la)
    pos=lambda x:max(Q(0),x)
    Th=1+3*pos(1-2*ka/3)+3*pos(1-4*ka/3)+pos(1-2*ka)
    return F,(1-F)/Th
