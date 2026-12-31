import numpy as np, sympy as sp, cmath, itertools
rng=np.random.default_rng(0)
beta=1e-3
# 1 trap: w in closed disc rho=.4, s in[.999,1.001], |eps|<=1e-3|w|^2
n=2000000
rp=.4*np.sqrt(rng.uniform(0,1,n)); rp[:n//4]=.4; rp[n//4:n//2]*=1e-2; th=rng.uniform(0,2*np.pi,n)
w=rp*(np.exp(1j*th)-1); s=rng.uniform(.999,1.001,n); eps=1e-3*abs(w)**2*np.exp(2j*np.pi*rng.uniform(0,1,n))
W=w*(s+w+eps); h=abs(W)**2+.8*W.real
print("trap max h/(rp(1-c))",(h/(rp*(1-np.cos(th)))).max())
# decrease of rho' for rho' in [.3,.4]
m=(rp>=.3); r2=abs(W[m])**2/(-2*W[m].real); print("rho ratio max",(r2/rp[m]).max())
# 2 periodic points by Newton on F^n with itinerary via inverse iteration
def F(z,w,l): return 70*z*z-35+l*w*w,(1+beta*z)*w+w*w
def percheck(l,n):
    out=[];mx=0
    for it in itertools.product([1,-1],repeat=n):
        found=[]
        for t in range(12*2**n):
            wl=rng.uniform(-2,1,n)+1j*rng.uniform(-1.5,1.5,n) 
            # Newton on 2n system
            z=np.array(it)*.7+0j; w=wl.copy(); ok=False
            for k in range(40):
                f=np.concatenate([70*z*z-35+l*w*w-np.roll(z,-1),(1+beta*z)*w+w*w-np.roll(w,-1)])
                J=np.zeros((2*n,2*n),complex); i=np.arange(n)
                J[i,i]=140*z; J[i,n+i]=2*l*w; J[n+i,i]=beta*w; J[n+i,n+i]=1+beta*z+2*w
                J[i,(i+1)%n]-=1; J[n+i,n+(i+1)%n]-=1
                try: d=np.linalg.solve(J,f)
                except Exception: break
                z=z-d[:n]; w=w-d[n:]
                if abs(d).max()<1e-13: ok=True;break
                if abs(w).max()>50: break
            if not ok or not all(np.sign(z.real)==np.array(it)): continue
            if any(abs(w-g[1]).max()<1e-7 for g in found): continue
            found.append((z,w))
            M=np.eye(2,dtype=complex)
            for i in range(n): M=np.array([[140*z[i],2*l*w[i]],[beta*w[i],1+beta*z[i]+2*w[i]]])@M
            ev=np.linalg.eigvals(M); ms=min(abs(ev))
            inD=(abs(w[0])**2+.8*w[0].real<0)
            out.append((it,abs(w[0]),inD,ms))
        assert len(found)<=2**n
        mx+=len(found)
    bad=[o for o in out if o[1]>1e-9 and ((o[2] and o[3]>=1) or (not o[2] and o[3]<=1))]
    nz=[o for o in out if o[1]>1e-9]
    print("n",n,"found",mx,"of",4**n,"bad",len(bad),"min |ms| outside D",min(o[3] for o in nz if not o[2]),"max inside",max([o[3] for o in nz if o[2]],default=None))
for n in (1,2,3): percheck(7e-4*cmath.exp(2.1j),n)
# derivative of the 2-cycle multiplier at lam=0 (exact)
b,P,B=sp.symbols('b Pi beta'); r=sp.sqrt((1+b)**2-4*(1+b)); 
w1=(-(1+b)+r)/2; w2=(-(1+b)-r)/2; s1=b+2*w1; s2=b+2*w2
t1=(P*w1**2+w2**2)/(1-P**2); t2=P*t1+w1**2
n1,n2,d1,d2=sp.symbols('n1 n2 d1 d2')
so=sp.solve([P*n1+2*w1-s1*n2,P*n2+2*w2-s2*n1],[n1,n2]); sd=sp.solve([s1*d1+B*t1*w1-d2,s2*d2+B*t2*w2-d1],[d1,d2])
D=(2*sd[d1]+B*t1+B*w1*so[n1])*s2+(2*sd[d2]+B*t2+B*w2*so[n2])*s1
D=sp.simplify(sp.expand(sp.simplify(D))); print("dmu/dlam=",sp.factor(D)); val=D.subs({b:sp.Rational(1401,1400),P:100,B:sp.Rational(1,1000)}); print(sp.nsimplify(sp.simplify(val)),sp.N(val)); print("b=1:",sp.factor(sp.simplify(D.subs(b,1))))
def mu2(l):
    z=np.array([5/7,5/7])+0j; w=np.array([-1+1j,-1-1j]);n=2
    for k in range(60):
        f=np.concatenate([70*z*z-35+l*w*w-np.roll(z,-1),(1+beta*z)*w+w*w-np.roll(w,-1)])
        J=np.zeros((4,4),complex)
        for i in range(2):
            J[i,i]=140*z[i];J[i,2+i]=2*l*w[i];J[2+i,i]=beta*w[i];J[2+i,2+i]=1+beta*z[i]+2*w[i];J[i,(i+1)%2]-=1;J[2+i,2+(i+1)%2]-=1
        d=np.linalg.solve(J,f);z-=d[:2];w-=d[2:]
    M=np.eye(2)
    for i in range(2): M=np.array([[140*z[i],2*l*w[i]],[beta*w[i],1+beta*z[i]+2*w[i]]])@M
    return min(np.linalg.eigvals(M),key=abs)
print("numeric",(mu2(1e-1)-mu2(-1e-1))/2e-1, "mu(0)",mu2(0))
