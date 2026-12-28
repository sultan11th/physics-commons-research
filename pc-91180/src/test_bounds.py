# tests of the bounding functions of the checker against mpmath (50 digits) and of the inequalities quoted in the proof
import importlib.util,sys,random
import numpy as np, mpmath as mp
sp=importlib.util.spec_from_file_location('V',sys.argv[1]); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
mp.mp.dps=50; rnd=random.Random(5); bad=0
def rpt(n,ok,x=''):
    global bad; bad+=not ok; print(('ok   ' if ok else 'BAD  ')+n,x,flush=True)
I=V.I; m=mp.mpf
# 1 interval class
w=True
for k in range(4000):
    e=rnd.choice([0,0,1,-1,5,-5,100,-100]); a=rnd.uniform(-1,1)*10.**e; b=a+abs(rnd.uniform(0,1))*10.**e*rnd.choice([0,1e-12,1]); c=rnd.uniform(-1,1)*10.**rnd.choice([0,3,-3]); d=c+rnd.uniform(0,1)
    X,Y=I(a,b),I(c,d); u=min(max(m(a)+(m(b)-m(a))*m(rnd.random()),m(a)),m(b)); v=min(max(m(c)+(m(d)-m(c))*m(rnd.random()),m(c)),m(d)); inn=lambda Z,z: m(float(Z.a))<=z<=m(float(Z.b))
    w&=inn(X+Y,u+v)and inn(X-Y,u-v)and inn(X*Y,u*v)and inn(X.sq(),u*u)and inn(-X,-u)and inn(2.-X,2-u)
    if c>0 or d<0: w&=inn(X/Y,u/v)
    if a>=0: w&=inn(X.sqrt(),mp.sqrt(u))
    p=1+abs(u)%1000; w&=inn(I(float(p)*(1-1e-15) if p>1.001 else 1.,float(p)*(1+1e-15)).powneg(1.3),p**m(-1.3))
rpt('interval class, 4000 random cases',bool(w))
# 2 Hn norms and inner products
w=0;wi=0;tight=0
for k in range(60):
    n=rnd.randint(2,9); ex=np.array([10.**rnd.uniform(-.5,17 if k%2 else 4) for _ in range(n)]); G=V.Hn(ex); A=np.array([[rnd.gauss(0,1)*x**rnd.choice([0,.5]) for x in ex] for _ in range(2)])
    if k%3==0: A[0]-=A[0].mean()
    f=lambda a,b: sum(m(a[i])*m(b[j])/(m(ex[i])+m(ex[j])) for i in range(n) for j in range(n))
    t=mp.sqrt(f(A[0],A[0])); u=G.nm(A[:1])[0]; w=max(w,float(t/m(u))); tight=max(tight,float((m(u)-t)/mp.sqrt(sum(m(A[0,i])**2/ex[i] for i in range(n))))); v,e=G.ip(A[:1],A[1:]); wi=max(wi,float(abs(m(v[0])-f(A[0],A[1]))/m(e[0])))
rpt('H norm upper bounds',w<=1,'max true/bound %.15f, excess %.1e'%(w,tight)); rpt('H inner products',wi<=1,'max error/allowance %.2e'%wi)
# 3 cells for r_l
lo,hi=1,1; w=True
ta=np.array([-1,-.9999,-.98,-.5,-.38,-.001,.3,.97,.9985]); te=ta+np.array([4e-5,1e-4,1e-3,2e-3,3e-3,1e-3,4e-3,1e-3,5e-4]); L,H,b0,b1=V.rcells(ta,te,1500,None)
for i in range(len(ta)):
    for l in [1,2,3,4,5,6,7,9,15,30,61,100,333,1001,1500]:
        for z in [ta[i],te[i]]+[rnd.uniform(ta[i],te[i]) for _ in range(4)]:
            r=1-mp.legendre(l,m(z)) if abs(z)<1 else m(1)-m(z)**l; w&=m(L[i,l])<=r+m(10)**-40 and r<=m(H[i,l])+m(10)**-40
rpt('enclosures of r_l on cells',bool(w))
B=V.bern(np.arange(1501.),.42); w=True
for l in [1,2,3,8,20,77,400,1500]:
    for z in [0,.42,-.42]+[rnd.uniform(-.42,.42) for _ in range(12)]:
        z=m(z);P=mp.legendre(l,z);Q=mp.legendre(l-1,z);P1=l*(Q-z*P)/(1-z*z);P2=(2*z*P1-l*(l+1)*P)/(1-z*z); w&=abs(P)<=B[0][l]*(1+1e-14) and abs(P1)<=B[1][l]*(1+1e-14) and abs(P2)<=B[2][l]*(1+1e-14)
rpt('bounds of P_l and its first two derivatives on [-T,T]',bool(w))
# 4 constants c_l, (2.1)-(2.2) type inequalities
from scipy.special import gammaln
l=np.arange(0,200001.); P=np.empty(200001); P[0]=1; P[1]=V.TC
for i in range(1,200000): P[i+1]=((2*i+1)*V.TC*P[i]-i*P[i-1])/(i+1)
c3=V.beck3(l[:20001]); b=np.minimum(np.abs(P[:20001])+1.12e-5*V.bern(l[:20001],.3824)[1],V.bern(l[:20001],.3824)[0]); rpt('c_l(3) P_l(t0)^2<=1',np.max(c3*b*b)<=1+2e-9,'max for l>=1 %.4f'%np.max((c3*b*b)[1:]))
# asymptotically c_l b_l^2 ~ l^(2/3-1) decreasing
rpt('Kershaw c_l(3)',np.all(c3<=1.5165*(l[:20001]+.63)**(2/3)*(1+1e-9))); c5=V.beck(l[:20001],2.5); rpt('Kershaw c_l(5/2)',np.all(c5<=1.2684*(l[:20001]+.63)**.4*(1+2e-9)),'%.6f %.6f'%(np.max(c3/(l[:20001]+.63)**(2/3)),np.max(c5/(l[:20001]+.63)**.4)))
# 5 norms of eps_l by quadrature of the double integral
w=True
for q in [2,3,7,20,45]:
    f=lambda y:(m(1)/4+y*y)/mp.cosh(mp.pi*y)*2/((1+y*y/(q-m(1)/2)**2)*(1+y*y/(q+m(3)/2)**2))
    fac=m(2*q+1)/(16*(q-m(1)/2)**2*(q+m(3)/2)**2); ex=fac*2*mp.quad(f,[0,1,2,4,8,20])
    # direct: |eps_l|^2=(2l+1)/4 int int P_l(u)P_l(v) uv/(u+v)
    if q<=7:
        mp.mp.dps=20; di=(2*q+1)*m(1)/4*2*mp.quad(lambda u: mp.quad(lambda s: mp.legendre(q,u)*mp.legendre(q,u*s)*u*u*s/(1+s),[0,1]),[0,1]); mp.mp.dps=50; w&=abs(di/ex-1)<1e-9
    w&=1-1.6/(q-.5)**2<=ex/fac<=1
rpt('norm of eps_l, formula (4.1)',bool(w))
# 6 Hoelder lemma numbers
from scipy.integrate import quad
t=V.TC; c=np.sqrt(1-t*t); W=lambda v:abs(v)**-.5*(1-v*v)**-.25
def KW(mu):   # substitution on both sides of nu=0
    g=[t*mu-c*np.sqrt(1-mu*mu),0,t*mu+c*np.sqrt(1-mu*mu)]; tot=0
    for a,b in zip(g[:-1],g[1:]): th=(np.arange(20000)+.5)*np.pi/20000; v=(a+b)/2-(b-a)/2*np.cos(th); tot+=np.sum(W(v)/np.sqrt((v-g[0])*(g[2]-v))*(b-a)/2*np.sin(th))/20000
    return tot
mus=np.r_[0,np.geomspace(1e-4,.5,40)]; kw=np.array([KW(z) for z in mus]); rpt('KW<=6.3 on [0,1/2]',kw.max()<6.3,'max %.3f, KW(0)/2=%.4f'%(kw.max(),kw[0]/2))
def dif(mu):  # int W|kappa_mu-kappa_0|
    ka=lambda v,z:(1/np.pi)/np.sqrt(np.maximum(1-t*t-z*z-v*v+2*t*z*v,1e-300))*((1-t*t-z*z-v*v+2*t*z*v)>0)
    g=np.sort(np.r_[[s*c for s in(-1,1)],[t*mu+s*c*np.sqrt(1-mu*mu) for s in(-1,1)],0,mu/(2*t),-.5,.5]); tot=0
    for a,b in zip(g[:-1],g[1:]):
        if b>a: th=(np.arange(4000)+.5)*np.pi/4000; v=(a+b)/2-(b-a)/2*np.cos(th); tot+=np.sum(W(v)*abs(ka(v,mu)-ka(v,0))*(b-a)/2*np.sin(th))*np.pi/4000
    return tot
h=np.array([dif(z)/np.sqrt(z) for z in mus[1:]]); rpt('Hoelder constant 30',h.max()<30,'largest quotient found %.3f'%h.max())
# 7 analytic continuation bounds of K eps
def MM(mu,der):
    r2=lambda z:(1-t*t)*(1-mu*mu)-(z-t*mu)**2
    # path: 0 -> circle radius .4 about .924: segment [0,.524], circle; twice the segment
    a=.924-.4; x,wg=np.polynomial.legendre.leggauss(400); s=(x+1)/2; z=a*s*s; wz=wg/2*2*s*a; nrm=lambda z:(1/np.sqrt(2*z.real) if der else abs(z)/np.sqrt(2*z.real)); z=z+0j
    seg=2*np.sum(wz*nrm(z)/np.sqrt(abs(r2(z)))); ph=np.pi*(np.arange(2000)+.5)/1000-np.pi; zc=.924+.4*np.exp(1j*ph); cir=np.sum(nrm(zc)/np.sqrt(abs(r2(zc))))*np.pi/1000*.4
    return (seg+cir)/(2*np.pi)
v=[max(MM(c0+.25*np.exp(1j*p),d) for c0 in np.linspace(-.13,.13,9) for p in np.linspace(0,2*np.pi,33)) for d in(1,0)]; rpt('contour bound of K eps_x and K eps',v[0]<1.4 and v[1]<1.4,'%.3f %.3f'%tuple(v))
print('Cauchy: Laplacian %.1f, gradient of Laplacian of eps %.1f'%(2*v[0]/.0625+.26*v[0]/.25,6*v[1]/.25**3+4*.13*2*v[1]/.0625+2*v[1]/.25+2*v[1]/.25*0))
print('failures',bad); sys.exit(bad>0)
