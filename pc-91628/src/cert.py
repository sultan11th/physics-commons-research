import sys,time,numpy as np
from math import comb
from mpmath import iv, mp, mpf, zeta
iv.prec=90; mp.prec=120
def I(a,b=None): return iv.mpf(a if b is None else [a,b])
PI=iv.pi
MZ=40; r=I(4)/(PI*PI)          # (4/(2 pi))^2
def zeta_iv(s):                # s>=2 even: partial sum + integral bounds
    N=60 if s<12 else 30
    S=I(0)
    for j in range(1,N+1): S+=I(1)/I(j)**s
    lo=I(1)/((s-1)*I(N+1)**(s-1)); hi=I(1)/((s-1)*I(N)**(s-1))
    return S+I(lo.a,hi.b)
def zeta_even(n):              # zeta(2n)=|B_2n|(2pi)^(2n)/(2 (2n)!)
    from sympy import bernoulli,factorial
    q=abs(bernoulli(2*n))/(2*factorial(2*n)); return I(int(q.p))/I(int(q.q))*(2*PI)**(2*n)
Z=[None]+[zeta_even(n) for n in range(1,MZ+1)]
cat=[comb(2*j,j)//(j+1) for j in range(MZ+1)]
co=[I(0) for _ in range(MZ)]   # chi(E)=sum_l co[l] E^(2l+1)
for m in range(1,MZ+1):
    f=2*Z[m]/(2*PI)**(2*m)
    for j in range(m): co[m-1-j]+=f*comb(2*m-1,2*j)*cat[j]
tm=MZ+1
tail=(16*tm*tm*r**tm).b        # covers value, first and second derivative tails
T=I(-tail,tail)
bn=[None]+[Z[n]*(1-I(2)/I(4)**n)/(n*PI**(2*n)) for n in range(1,MZ+1)]
def chi3(E):
    y=E*E; a=b=c=I(0)
    for l in range(MZ-1,-1,-1):
        a=a*y+co[l]; b=b*y+co[l]*(2*l+1)
        if l: c=c*y+co[l]*((2*l+1)*(2*l))
    return a*E+T,b+T,c*E+T
def Lval(k):
    y=k*k; a=I(0)
    for n in range(MZ,0,-1): a=(a*y)+bn[n]/(2*n+1)
    return k-k*iv.log(k/2)-a*y*k-I(0,(I(4)*k*(k*k/(PI*PI))**(MZ+1)).b)
def jet(k,L):
    s=iv.sin(k); c=iv.cos(k); x0,x1,x2=chi3(2*c); q=2/PI
    e0=iv.exp(q*L); l=iv.log((1+c)/s); e1=q*l*e0; e2=e0*(q*q*l*l-q/s)
    p0=2*s+2*s*s; p1=2*c+4*s*c; p2=-2*s+4*(c*c-s*s)
    J=x0-c; J1=s-2*s*x1; J2=c-2*c*x1+4*s*s*x2
    G=(s+I('0.5'))**2+J*J; G1=(1+2*s)*c+2*J*J1; G2=2*c*c-s-2*s*s+2*J1*J1+2*J*J2
    a0=1/G; a1=-G1*a0*a0; a2=-G2*a0*a0+2*G1*G1*a0**3
    R0=1-2*s*a0; R1=-2*(c*a0+s*a1); R2=-2*(-s*a0+2*c*a1+s*a2)
    u0=p0*e0; u1=p1*e0+p0*e1; u2=p2*e0+2*p1*e1+p0*e2
    w0=u0*R0; w1=u1*R0+u0*R1; w2=u2*R0+2*u1*R1+u0*R2
    v0=2*s; v1=2*c
    return w0,w2,w0*v0,w2*v0+2*w1*v1-w0*v0,G,R0
from mpmath.libmp import to_float
end=lambda x,j:to_float(iv.convert(x)._mpi_[j])
dn=lambda x:float(np.nextafter(end(x,0),-np.inf)); up=lambda x:float(np.nextafter(end(x,1),np.inf))
def cells(n,gam=2):
    ks=[(PI/2)*I(i)**gam/I(n)**gam for i in range(n+1)]; vs=[2*iv.sin(k) for k in ks]
    ks=[I(k.mid) for k in ks]; ks[-1]=PI/2   # exact (point) nodes, last one is pi/2
    vs=[2*iv.sin(k) for k in ks]; vs[-1]=I(2)
    lo=[];up_=[I(0)]*(n+1); Gm=0.0
    for i in range(1,n):
        h=ks[i+1]-ks[i]; mid=(ks[i]+ks[i+1])/2; box=I(ks[i].a,ks[i+1].b); Lm=Lval(mid)
        a=jet(mid,Lm); lb=iv.log(iv.cos(ks[i]/2)/iv.sin(ks[i]/2)); hh=(h/2*lb).b
        b=jet(box,Lm+I(-hh,hh)); Gm=max(Gm,up(b[4]))
        m0=(2/PI)*(h*a[0]+h**3/24*b[1]); m1=(2/PI)*(h*a[2]+h**3/24*b[3])
        lo.append((dn(m0),up(m1/m0)))
        D=vs[i+1]-vs[i]; M=up(m0); left=min(up((vs[i+1]*m0-m1)/D),M)   # shift share to the left point: upper bound
        up_[i]=up_[i]+I(left); up_[i+1]=up_[i+1]+(I(M)-I(left))
    k1=ks[1]; m_first=((2/PI)*k1*k1*(1+k1)*iv.exp((2/PI)*Lval(k1)))
    U=[(up(up_[i]),dn(vs[i])) for i in range(1,n+1)]
    return np.array(lo),np.array(U),Gm,up(m_first)
def F(meas):
    m,v=meas.T; n=len(m); A=0.5/(v[:,None]+v[None])*m; phi=np.linalg.solve(np.eye(n)-A,np.ones(n))
    assert phi.min()>0 and m.min()>=0
    err=4*(n+20)*2.3e-16*(1+2*phi.max()); eps=np.abs(1+A@phi-phi).max()+err; S=m@phi
    return S*(1-2*eps-1e-15*n),S*(1+2*eps+1e-15*n),eps,phi.max()
if __name__=="__main__":
    n=int(sys.argv[1]); t=time.time(); lo,U,Gm,mf=cells(n); t1=time.time()-t
    a=F(lo); b=F(U); sup=float((2+2*Gm)/2**.5)
    e0=1+2/np.pi
    print(n,"L %.12f U %.12f"%(e0+a[0]/2,e0+b[1]/2+sup**2*float(mf)/2),"Gmax",float(Gm),"mf",float(mf),"eps",a[2],b[2],"phi max",a[3],"t",t1,time.time()-t)
