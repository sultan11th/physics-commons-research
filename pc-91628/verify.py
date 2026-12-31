#!/usr/bin/env python3
# Checker for: extrapolation length for quantum exit with rare position tracking.
# Run: python3 -I verify.py   (numpy, mpmath, sympy). See proof.md for the theorem and the meaning of each part.
# Part 1 (interval arithmetic) certifies the printed digits of ell. Parts 2 to 4 are floating point tests of written proofs.
import sys,time,random,numpy as np
import mpmath
from mpmath import iv, mp, mpf
T0=time.time(); ok_all=True
def claim(n,ok,text):
    global ok_all; ok_all&=bool(ok); print("CLAIM %s: %s %s"%(n,"PASS" if ok else "FAIL",text),flush=True)
def note(*a): print("   ",*a,flush=True)
# ---------------------------------------------------------------- Part 1: certified enclosure of ell (proof.md, Section 9)
from math import comb
iv.prec=90; mp.prec=120
def I(a,b=None): return iv.mpf(a if b is None else [a,b])
PI=iv.pi
MZ=40; r=I(4)/(PI*PI)          # (4/(2 pi))^2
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
    # discrete measure (masses, positions). returns lower and upper bounds of sum m_i phi_i, phi = 1 + K phi (residual test)
    m,v=meas.T; n=len(m); A=0.5/(v[:,None]+v[None])*m; phi=np.linalg.solve(np.eye(n)-A,np.ones(n))
    assert phi.min()>0 and m.min()>=0
    err=4*(n+20)*2.3e-16*(1+2*phi.max()); eps=np.abs(1+A@phi-phi).max()+err; S=m@phi
    return S*(1-2*eps-1e-15*n),S*(1+2*eps+1e-15*n),eps,phi.max()

ELL_LO,ELL_HI="2.32481022","2.32481023"
def enclosure(n):
    lo,U,Gm,mf=cells(n); a=F(lo); b=F(U); sup2=(6.5**2/2)*(1+1e-12)      # sup of phi^2 is at most (13/2)^2/2, Lemma 8.4
    e0=1+2/PI; L=e0+I(a[0])/2; H=e0+I(b[1])/2+I(sup2)*I(mf)/2
    return L,H,Gm,max(a[2],b[2]),lo,U
def direct_chi(E):
    m=lambda z:2/(z+mp.sqrt(z*z-4))
    return mp.nsum(lambda n:m(2*mp.pi*n-E)-m(2*mp.pi*n+E),[1,mp.inf])
def test_enclosures():
    mp.dps=50; rng=random.Random(5); good=True; pts=[mpf(10)**-6,mpf(10)**-3]+[mpf(rng.uniform(0.01,1.57)) for _ in range(6)]+[mp.pi/2-mpf(10)**-9]
    inside=lambda x,J:mpf(J.a)<=x<=mpf(J.b)
    for k in pts:
        s=mp.sin(k); c=mp.cos(k); ch=direct_chi(2*c); Lk=mp.quad(lambda t:mp.log(mp.cot(t/2)),[0,k/1000,k/30,k/3,k])
        G=(s+mpf(1)/2)**2+(ch-c)**2; w=2*s*(1+s)*mp.exp(2/mp.pi*Lk)*(1-2*s/G)
        kk=iv.mpf([k-mpf(10)**-20,k+mpf(10)**-20]); J=jet(kk,Lval(kk)); good&=inside(w,J[0]) and inside(G,J[4]) and inside(ch,chi3(2*iv.cos(kk))[0])
        # second derivatives by finite differences at 50 digits, compared with a small box
        h=mpf(10)**-12*max(k,mpf(10)**-3)
        def om(x):
            s=mp.sin(x);c=mp.cos(x); Lx=Lk+mp.quad(lambda t:mp.log(mp.cot(t/2)),[k,x])
            return 2*s*(1+s)*mp.exp(2/mp.pi*Lx)*(1-2*s/((s+mpf(1)/2)**2+(direct_chi(2*c)-c)**2))
        if 0.01<k<1.5:
            f=[om(k-h),w,om(k+h)]; d2=(f[0]-2*f[1]+f[2])/h**2; g=[f[0]*2*mp.sin(k-h),f[1]*2*s,f[2]*2*mp.sin(k+h)]; e2=(g[0]-2*g[1]+g[2])/h**2
            box=iv.mpf([k-mpf(10)**-6,k+mpf(10)**-6]); B=jet(box,Lval(box)); good&=inside(d2,B[1]) and inside(e2,B[3])
    mp.prec=120
    return good
print("Part 1: interval certificate")
t=time.time(); L,H,Gm,eps,lo_m,up_m=enclosure(6000)
note("cells 6000, residual bound %.2e, max |g|^2 over cells <= %.7f"%(eps,Gm),"time %.0f s"%(time.time()-t))
note("enclosure of ell, rounded outward: [%s, %s]"%(str(mp.floor(mpf(L.a)*10**11)/10**11)[:13],str(mp.ceil(mpf(H.b)*10**11)/10**11)[:13]))
c4=mpf(L.a)>mpf(I(ELL_LO).b) and mpf(H.b)<mpf(I(ELL_HI).a)
enc=test_enclosures(); note("enclosure functions contain 50 digit values, with second derivatives:",enc)
# controls: swapped roles of the two measures must not give an ordered enclosure, wrong digits must be refused
l2,u2=F(cells(200)[1])[0],F(cells(200)[0])[1]; swapped=l2<u2
wrong=mpf(L.a)>mpf("2.32481023") or mpf(H.b)<mpf("2.32481022")
note("negative controls: swapped lumping gives an ordered interval:",swapped,", shifted digits accepted:",wrong)
claim(4,c4 and enc and not swapped and not wrong,"certified "+ELL_LO+" < ell < "+ELL_HI+" for the ell of claim 3 (interval arithmetic plus Section 9)")

# ---------------------------------------------------------------- Part 2: reflection law and one-interval limit (float tests)
print("Part 2: one coherent interval at the detector")
def chi_f(E):
    return sum(float(mpf(co[l].a))*E**(2*l+1) for l in range(MZ))
def absorb(k):
    s=np.sin(k); c=np.cos(k); return 2*s/((.5+s)**2+(chi_f(2*c)-c)**2)
def semicircle_g(k,q):     # g = <0|(1-zU)^{-1}|0> on the half line by direct quadrature, without the formula for chi
    th=(np.arange(20000)+.5)*np.pi/20000      # semicircle law average of 1/(1-z e^{iE}), E=2 cos th
    z=np.sqrt(q)*np.exp(-2j*np.cos(k)); return np.mean(2*np.sin(th)**2/(1-z*np.exp(2j*np.cos(th))))
dev=0
for k in (.4,1.,1.5,2.2):
    r=[2*np.sin(k)/abs(semicircle_g(k,1-e))**2 for e in (.004,.002)]; dev=max(dev,abs(2*r[1]-r[0]-absorb(np.array(k))))
note("A(k) against the resolvent on the half line, extrapolated to |z|=1, max deviation %.1e"%dev)
def chain(N,Li,tol=1e-10):   # exact finite chain, even and odd sectors. Python loop over the coherent steps
    p=1/Li; q=1-p; i=np.arange(1,N+2); V=np.sqrt(2/(N+2))*np.sin(np.pi*np.outer(i,i)/(N+2)); e=2*np.cos(np.pi*i/(N+2))
    U=(V*np.exp(1j*e))@V.T; S=U[1:N,1:N]; b=U[N,1:N]; n=N-1; h=n//2; r=2**-.5; J=S[:,::-1]
    # N even: middle site h. sectors through folding
    E=(S[:h,:h]+J[:h,:h]); O=(S[:h,:h]-J[:h,:h]); m=S[h,h]; col=S[:h,h]
    SE=np.zeros((h+1,h+1),complex); SE[:h,:h]=E; SE[:h,h]=col*2**.5; SE[h,:h]=col*2**.5; SE[h,h]=m
    be=np.append((b[:h]+b[::-1][:h])*r,b[h]); bo=(b[:h]-b[::-1][:h])*r
    XE=np.eye(h+1,dtype=complex); XO=np.eye(h,dtype=complex); P1=np.zeros((h,h)); P2=P1.copy(); Pm=np.zeros(h); aR=Pm.copy(); aL=Pm.copy(); w=1.
    while w>tol:
        x=(be@XE)[:h]*r; y=(bo@XO)*r; aR+=w*abs(x+y)**2; aL+=w*abs(x-y)**2
        XE=SE@XE; XO=O@XO; D=XE[:h,:h]; P1+=p*w*abs((D+XO)/2)**2; P2+=p*w*abs((D-XO)/2)**2; Pm+=p*w*abs(XE[h,:h]*r)**2; w*=q
    x=np.arange(1,h+1); P1=P1.T; P2=P2.T; d=P1@x+P2@(N-x)+Pm*(N/2)+N*aR-x
    Fv=np.linalg.solve(np.eye(h)-P1+P2,p*d); return dict(p=p,N=N,x=x,F=Fv,d=d,aL=aL,aR=aR,P1=P1,P2=P2,Pm=Pm)
runs={Li:chain(N,Li) for Li,N in ((8,480),(16,640),(32,1120))}
note("chains done, time %.0f s, total probability defect %.1e"%(time.time()-T0,max(np.abs(R["P1"].sum(1)+R["P2"].sum(1)+R["Pm"]+R["aL"]+R["aR"]-1).max() for R in runs.values())))
kq=(np.arange(20000)+.5)*np.pi/20000; vq=2*np.sin(kq); Aq=absorb(kq)
def kin(xi):
    return .5*np.mean(Aq*np.exp(-xi/vq)),.5*np.mean((2-Aq)*vq*np.exp(-xi/vq))
def cum(xi,eta):   # integral of K(xi,.) over (0,eta)
    f=np.exp(-abs(xi-eta)/vq); g=(1-Aq)*(np.exp(-xi/vq)-np.exp(-(xi+eta)/vq))
    return .5*np.mean((f-np.exp(-xi/vq) if eta<xi else 2-f-np.exp(-xi/vq))+g)
tab=[]
for Li,R in runs.items():
    e=[]
    for xi in (.5,1.,2.):
        x=int(xi*Li); a,D=kin(xi); cells_y=np.arange(0,8*Li+1); cu=np.array([cum(xi,(y+.5)/Li) for y in cells_y]); cu[0]=0
        e.append((abs(R["aL"][x-1]-a),abs(R["p"]*R["d"][x-1]-D),np.abs(R["P1"][x-1,:8*Li]-np.diff(cu)).sum()))
    tab.append(np.max(e,axis=0)); note("1/p=%d: absorption error %.4f, scaled drift error %.4f, L1 error of the one-interval kernel %.4f"%(Li,*tab[-1]))
ratio=tab[-1]/tab[0]
claim(2,dev<2e-4 and np.all(ratio<.62) and np.all(tab[-1]<[.02,.06,.25]),"numerical test only (the law A(k) and the one-interval limit are proved in Sections 4 and 5)")

# ---------------------------------------------------------------- Part 3: the formula for ell by unrelated discretisations
print("Part 3: formula for ell")
def formula(M,Rf):
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; k=np.pi/2*t**3; W=w/2*3*t**2; v=2*np.sin(k)
    L=np.array([float(mpf(Lval(iv.mpf(float(a))).a)) for a in k]); H=np.sqrt(1+np.sin(k))*np.exp(L/np.pi)
    om=W*v*H*H*Rf(k); T=.5/(v[:,None]+v[None])*om; phi=np.linalg.solve(np.eye(M)-T,np.ones(M))
    it=np.ones(M); part=[]
    for j in range(60): part.append(1+2/np.pi+.5*om@it); it=1+T@it
    return 1+2/np.pi+.5*om@phi,part,.5*W@H,.5*W@(v*H)
def ordinates(M,Rf):       # discrete ordinates for the kinetic half-line problem. No H-function. Exact modes of the discrete system
    x,w=np.polynomial.legendre.leggauss(M); t=(x+1)/2; k=np.pi/2*t**2; w=w/2*2*t; v=2*np.sin(k); R=Rf(k)
    u=np.sqrt(w/w.sum()); Q=np.linalg.qr(np.column_stack([u,np.eye(M)[:,:M-1]]))[0][:,1:]
    nu=np.sqrt(np.linalg.eigvalsh(Q.T@(Q/v[:,None]**2))); mat=np.empty((M,M)); mat[:,0]=1-R
    for j in range(M-1): mat[:,j+1]=1/(1-nu[j]*v)-R/(1+nu[j]*v)
    return np.linalg.solve(mat,v+R*v)[0]
true=lambda k:1-absorb(k); f,part,n0,n1=formula(60,true); o=ordinates(80,true)
note("formula %.10f, discrete ordinates %.10f, (1/2)mean H = %.10f, (1/2)mean vH = %.10f"%(f,o,n0,n1))
G2=2*mpmath.exp(2*mpmath.catalan/mpmath.pi); bound=[float(9*G2*(mpf(8)/9)**(n+1)) for n in range(60)]
okser=all(-1e-9<f-part[n]<=bound[n] for n in range(60)); note("partial sums n=0,1,2,5,10:",np.round([part[n] for n in (0,1,2,5,10)],8),"below ell and within the proved error bound:",okser)
ctl=[]
for Gam in (.4,1.,1.5,3.):
    l=Gam+1/Gam; R=lambda k:1-2*(2*np.sin(k))/(l+2*np.sin(k)); ctl.append(max(abs(formula(60,R)[0]-l),abs(ordinates(80,R)-l)))
note("exactly solvable walls A=2v/(l+v), l=Gamma+1/Gamma: max error %.1e"%max(ctl))
fA1=formula(60,lambda k:0*k)[0]; oA1=ordinates(80,lambda k:0*k); note("fully absorbing wall: 1+2/pi=%.10f, discrete ordinates %.10f"%(1+2/np.pi,oA1))
bad=abs(ordinates(80,lambda k:.9*true(k))-f)<1e-6; note("negative control, wrong reflection law accepted:",bad)
claim(3,abs(f-o)<1e-6 and okser and max(ctl)<1e-6 and abs(n0-1)<1e-9 and abs(n1-2**.5)<1e-9 and not bad,"numerical test only (the formula and its error bound are proved in Sections 7 and 8)")
claim(5,mpf(L.a)>mpf((1+2/PI).b)+mpf("0.68") and abs(oA1-1-2/np.pi)<1e-6,"certified ell - (1+2/pi) > 0.68. The value 1+2/pi for a wall that absorbs everything is known, is proved again in Section 8 and is tested here")

# ---------------------------------------------------------------- Part 4: the limit theorem against exact chains
print("Part 4: exact chains against the theorem")
pa=[];flux=[]
for Li,R in runs.items():
    p,N,x,Fv,d=R["p"],R["N"],R["x"],R["F"],R["d"]; s=1-2*x/N; bulk=x>=.25*N; f0=(Fv/s)[bulk&(x<.45*N)]
    B=p*p/(2-p)*np.sum((Fv+p*x)*d); a=f0/(1-2*f0/(p*N)); pa.append(a.mean()); flux.append(np.abs(f0-B).max())
    note("1/p=%d N=%d: bulk F/(1-2j/N) in [%.6f, %.6f], flux constant B %.6f, sup |F|=%.4f, p*a=%.6f, sup bulk |F-ell(1-2j/N)|=%.4f"%(Li,N,f0.min(),f0.max(),B,np.abs(Fv).max(),pa[-1],np.abs(Fv-f*s)[bulk].max()))
r=[f-x for x in pa]; ex=2*pa[2]-pa[1]; note("ell - p*a:",np.round(r,5),"ratios",np.round([r[1]/r[0],r[2]/r[1]],3),"first order extrapolation %.5f"%ex)
wrong1=abs(ex-(1+2/np.pi))<5e-3; note("negative control, the value 1+2/pi without reflection accepted:",wrong1)
claim(1,all(.4<b/a<.6 for a,b in zip(r,r[1:])) and abs(ex-f)<2e-3 and max(flux)<5e-3 and not wrong1,"consistency test only (the limit theorem is proved in Sections 2 to 6)")
note("total time %.0f s"%(time.time()-T0)); print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)
