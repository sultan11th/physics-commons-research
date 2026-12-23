# lambda-integrated profile G(t), window self value A(s), low value L(s), constants; pulse units; grid step 1/m
import sys,numpy as np
a=np.pi/2; m=20
x,w=np.polynomial.legendre.leggauss(24); t=(x+1)/2; w=w/2
H=lambda z:np.sin(a*z)+np.cos(a*z)-1
def green(l,x,T): return (np.exp(-l*x)+np.exp(-l*(T-x)))/(2*l*(1-np.exp(-l*T)))
def dgreen(l,x,T): return (-np.exp(-l*x)+np.exp(-l*(T-x)))/(2*(1-np.exp(-l*T)))
ls=np.linspace(-9,9,500); dl=ls[1]-ls[0]
f=open(sys.argv[1],'w')
for T in map(float,sys.argv[2:]):
    B=T-1; R=2*m # fine points on [0,1/2]: quad at Gauss nodes of each cell
    P=np.arange(m//2+1)/m
    cells=[(i/(m),(i+1)/(m)) for i in range(m//2)]
    xs,ws=np.polynomial.legendre.leggauss(5)
    Tq=np.concatenate([lo+(hi-lo)*(xs+1)/2 for lo,hi in cells]); Wq=np.tile(ws/2/m,len(cells))
    allp=np.concatenate([P,Tq])
    y1=allp[:,None]*t; y2=allp[:,None]+(1-allp[:,None])*t
    G=np.zeros(len(P)); pl=0.; Ah=np.zeros(m//2+1); con=np.zeros(4); 
    LL=np.zeros(int(8*m)+1); sl=np.arange(len(LL))/m
    for s in ls:
        l=np.exp(s); jw=l*dl
        c=(w*H(t)*green(l,t,T)).sum(); C=l*l*c
        v=allp*((w*H(y1)*green(l,allp[:,None]-y1,T)).sum(1))+(1-allp)*((w*H(y2)*green(l,y2-allp[:,None],T)).sum(1))-c
        dv=allp*((w*H(y1)*dgreen(l,allp[:,None]-y1,T)).sum(1))-(1-allp)*((w*H(y2)*dgreen(l,y2-allp[:,None],T)).sum(1))
        G+=v[:len(P)]*jw; vq=v[len(P):]; dq=dv[len(P):]
        e=(2*(1-C)*vq-dq**2-l*l*vq**2)*Wq
        Ah[1:]+=np.cumsum(e.reshape(-1,5).sum(1))*jw
        M=v[len(P)-1]; pl+=(2*(1-C)*M-l*l*M*M)*jw
        p=l*B/2; be=(C/l*np.tanh(p))**2; S=2*C*C/l**3*(np.tanh(p)-p/np.cosh(min(p,300))**2)
        ga=2*(Wq*a*(np.cos(a*Tq)+np.sin(a*Tq))*vq).sum(); J=2*(Wq*(H(Tq)-C)*vq).sum()
        con+=np.array([be,ga,S,be+ga-J])*jw
        LL+=C*C/l**2*np.maximum(sl-2/l*np.tanh(l*sl/2),0)*jw
    print("T=%g beta %.4f gamma %.4f S %.4f K %.4f M %.4f plateauslope %.4f alpha %.4f"%(T,*con,G[-1],pl,con[0]+con[1]))
    # tail costs 4*int r W, and W=M
    print("   4 int r W = %.4f  4M rho=%.4f   K+S=%.4f"%(4*np.trapezoid([(1-np.sin(a*i/m))*G[min(i,m//2)] for i in range(m+1)],dx=1/m),4*G[-1]*(1-2/np.pi),con[2]+con[3]))
    f.write("%.10g %d\n"%(T,len(LL))+" ".join("%.10g"%z for z in con)+" %.10g\n"%pl)
    for arr in (G,Ah*2,LL): f.write(" ".join("%.10g"%z for z in arr)+"\n")
