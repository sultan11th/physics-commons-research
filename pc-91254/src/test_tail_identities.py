# independent test of the identities of Lemma 9
import sys; sys.path.insert(0,sys.path[0] or '.')
from independent_collocation import *
for L in (60.,400.):
    n=12;st=setup(L,n);x,W=st[1],st[2];N=len(x);K0=build(st,n,lambda s:(p(s),))[0];J=build(st,n,lambda s:(kern(s,0.)[1],))[0];I=np.eye(N)
    u=np.linalg.solve(I-K0,q(L-x));E=g(L)+W@(q(x)*u)
    wl=np.linalg.solve(I-K0,g(x));wr=np.linalg.solve(I-K0,g(L-x));B=W@(g(x)*wl);C=W@(g(x)*wr)
    z,w=leggauss(40);ed=np.concatenate([[0],np.geomspace(.05,1,8),np.geomspace(1,L,30)[1:]]);s=np.concatenate([(a+b)/2+(b-a)/2*z for a,b in zip(ed,ed[1:])]);ws=np.concatenate([(b-a)/2*w for a,b in zip(ed,ed[1:])])
    ed2=np.geomspace(L,1e7*L,60);s2=np.concatenate([(a+b)/2+(b-a)/2*z for a,b in zip(ed2,ed2[1:])]);w2=np.concatenate([(b-a)/2*w for a,b in zip(ed2,ed2[1:])])
    # F_v on [0,1] from F''=(1-t)cos(pi t)-sin(pi t)/pi : closed form by autocorrelation of sin(pi x)/pi
    Fv=lambda t:(1-((1-t)*np.cos(np.pi*t)+np.sin(np.pi*t)/np.pi))/np.pi**2
    Ff=lambda t:t*t-t**3/3
    Ef=L**3*(ws@(p(s)*Ff(s/L))+w2@(p(s2)*(s2/L-1/3)));Ev=L**3*(ws@(p(s)*Fv(s/L))+w2@p(s2)/np.pi**2)
    print("L",L,"L^2E",L*L*E,"E(f)-2B+2C",Ef-2*B+2*C)
    v=L/np.pi*np.sin(np.pi*x/L);Nn=L**3/2/np.pi**2;print("E(v) direct",(W*v)@(v-K0@v),Ev,"-dv",2*L/3-Ev,"<=",np.log(L)+2.78,"df<=0",Ef-4*L/3)
    uu=wl+wr;Ub=3.4+np.log(1+L/2);psi=1.7+.5*np.log1p(x);print("max wl/psi",(wl/psi).max(),"max u",uu.max(),"Ub",Ub,"min wl",wl.min())
    zz=v+uu;Ez=(W*zz)@(zz-K0@zz);Jz=(W*zz)@(J@zz);nz=W@(zz*zz);P=np.cos  # mu=1-P(pi/L)
    mu=2*(ws@(p(s)*2*np.sin(np.pi*s/2/L)**2)); 
    sf=np.linspace(L,400*L,2000001);mu+=2*np.trapezoid(p(sf)*2*np.sin(np.pi*sf/2/L)**2,sf)
    Y=2*B+2*C+mu*Nn-Ev+mu*(W@(uu*uu));e2=Y-(mu*nz-Ez);print("2e",e2,"bound",11.22*Ub/L,"Y",Y,"bound",4/3*Ub+np.log(L)+2.78+13.2*Ub**2/L)
    print("J1 loss",2*nz-Jz,"bound",(np.sqrt(L/2*(3.71+3*np.log(L)))+np.sqrt(100.02*4/3*Ub+3*L*Ub**2/1e4*1.0001))**2, "kappa",(nz-Nn)/Nn,8*Ub/L+2*np.pi**2*Ub**2/L**2)
    r=run((L,n));print("gamma",r[2],"<= trial",Ez/Jz)
