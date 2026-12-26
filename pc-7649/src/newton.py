"""Numerical run of the Newton scheme of the proof (double precision). Test of formulas, not part of the proof.
usage: python3 -I newton.py SRC_DIR P Q n eps steps order_of_series grid_points [difference_step]"""
import sys, numpy as np
sys.path.insert(0,sys.argv[1]); import cyc as X
P0,Q0,m=map(int,sys.argv[2:5]); eps=float(sys.argv[5]); steps=int(sys.argv[6]); N0=int(sys.argv[7]); M=int(sys.argv[8])
pi=np.pi; mu=pi*P0/Q0; X.F.init(P0,Q0)
Ainv=np.array([[sum(np.cos(2*pi*r*(i-j)/Q0)/(2*np.sin(mu)*np.sin(pi*r/Q0)**2) for r in range(1,Q0))/Q0 for j in range(Q0)] for i in range(Q0)])
m0=abs(m); K=m0*np.arange(-(M//2)+1,M//2)   # m-fold symmetric functions
grid=2*pi*np.arange(M)/M/m0
def coef(v): return (np.exp(-1j*np.outer(K,grid))@v)/M
def ev(c,x): return np.exp(1j*np.outer(x,K))@c      # works for complex x
hs=X.formal(m,N0); L,gm=X.gamma_series(hs); chi,om=X.conj(gm)
def num(ser,dl=0):
    c=np.zeros(len(K),complex); c1=c.copy()
    for k,p in enumerate(ser.c):
        for j,v in p.items():
            c[(j-K[0])//m0]+=X.fnum(v)*eps**k; c1[(j-K[0])//m0]+=k*X.fnum(v)*eps**(k-1) if k else 0
    return (c,c1)
hc,zc=num(hs); cc_,_=num(chi); w=pi+2*mu+sum(X.fnum(o).real*eps**k for k,o in enumerate(om) if k)
def solve_x(c,th):
    d=1j*K*c; x=np.zeros((Q0,len(th)),complex)
    for it in range(100):
        S1=[];S2=[]
        for i in range(Q0):
            x0=x[i];x1=x[(i+1)%Q0]; q=th+2*mu*i+mu+(x0+x1)/2; dd=mu+(x1-x0)/2
            E=np.exp(1j*np.outer(q,K)); hq=E@c; hd=E@d
            S2.append(hd*np.sin(dd)+hq*np.cos(dd)); S1.append(hd*np.sin(dd)-hq*np.cos(dd))
        G=np.array([S2[i-1]+S1[i] for i in range(Q0)]); P=Ainv@G; x=x+P
        if abs(P).max()<1e-14: break
    return x
def Lam(c,th):
    x=solve_x(c,th); s=0
    for i in range(Q0):
        x0=x[i];x1=x[(i+1)%Q0]; s=s+2*ev(c,th+2*mu*i+mu+(x0+x1)/2)*np.sin(mu+(x1-x0)/2)
    return s
def Psi(c,th):
    x=solve_x(c,th); return th+mu+(x[0]+x[1])/2, 2*np.sin(mu+(x[1]-x[0])/2)
def Psinv(c,q):
    t=q-mu+0j
    for _ in range(30):
        p,_c=Psi(c,t); r=q-p; t=t+r
        if abs(r).max()<1e-14: break
    return t
def gam(c,q): return Psi(c,Psinv(c,q)+2*mu)[0]+pi
FD=float(sys.argv[9]) if len(sys.argv)>9 else 1e-6      # step of the central difference
def dgam(c,z,q): return (gam(c+FD*z,q)-gam(c-FD*z,q))/(2*FD)
def chat(c,q): return Psi(c,Psinv(c,q))[1]
def coh(cf):   # u - u o R_w = f
    u=np.zeros_like(cf); nz=K!=0; u[nz]=cf[nz]/(1-np.exp(1j*K[nz]*w)); return u
shift=np.exp(1j*K*w)
def state_errors(hc,ch,ze):
    E1=Lam(hc,grid).real; E1-=E1.mean()
    H=grid+pi/2+ev(ch,grid).real; H1=grid+w+pi/2+ev(ch,grid+w).real
    E2=(gam(hc,H).real-H1)
    s=1e-5; E3=((Lam(hc+s*ze,grid)-Lam(hc-s*ze,grid))/(2*s)).real; E3-=E3.mean()
    return E1,E2,E3,H
def right_inverse(hc,ch,f):
    """eta with DLambda[eta] = f + const"""
    H=grid+pi/2+ev(ch,grid).real
    b=coef(np.log(chat(hc,H+pi)/chat(hc,H))); bt=coh(b*shift); B=ev(bt,grid).real
    Fv=ev(coef(f),Psinv(hc,H)).real/Q0
    e=np.exp(-B); a=-(e*Fv).mean()/e.mean()
    r=coh(coef(e*(Fv+a))); pt=coef(np.exp(B)*ev(r,grid).real)      # p o H
    # p at q: invert H
    def p(q):
        t=q-pi/2+0j
        for _ in range(40):
            rr=q-(t+pi/2+ev(ch,t)); t=t+rr
            if abs(rr).max()<1e-14: break
        return ev(pt,t).real
    eta=p(grid)/chat(hc,grid).real-p(grid+pi)/chat(hc,grid+pi).real
    ec=coef(eta); return (ec+ec[::-1])/2, abs(B).max()
ze=zc.copy(); ch=cc_.copy()
for n in range(steps+1):
    E1,E2,E3,H=state_errors(hc,ch,ze)
    print("step",n,"E1 %.2e E2 %.2e E3 %.2e"%(abs(E1).max(),abs(E2).max(),abs(E3).max()),end=" ")
    if n==steps: print(); break
    d1,Bm=right_inverse(hc,ch,-E1)
    H1p=1+ev(1j*K*ch,grid+w).real
    R=(E2+dgam(hc,d1,H).real)/H1p; Tz=dgam(hc,ze,H).real/H1p
    a=-R.mean()/Tz.mean(); xi=coh(coef(-(R+a*Tz))); xi=(xi-xi[::-1])/2
    dH=coef((1+ev(1j*K*ch,grid).real)*ev(xi,grid).real)
    print("|B| %.3f T %.5f (2a2 eps %.5f) a %.2e |dh| %.2e |dH| %.2e"%(Bm,Tz.mean(),2*X.fnum(om[2]).real*eps,a,abs(ev(d1+a*ze,grid)).max(),abs(ev(dH,grid)).max()))
    hc=hc+d1+a*ze; ch=ch+dH
    _,_,E3,_=state_errors(hc,ch,ze); dz,_=right_inverse(hc,ch,-E3); ze=ze+dz
print("h modes",{int(k):float("%.12g"%(2*v.real)) for k,v in zip(K,hc) if k>=0 and abs(v)>1e-13})
print("width defect",max(abs(hc[(K%2==0)&(K!=0)])))
