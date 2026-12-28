# Floating point stress test of the two delicate estimates, Lemma 3 (ii) and inequality (9) in Lemma 6 (p=3/2).
# Not part of the proof. Norms are truncated at order ORD. Functions are Taylor jets f[k]=f^(k)(x)/k!.
# Lemma 3 (ii) is tested without the exact pulse: W is given on [x,x+2] and W(.+1) is DEFINED by (4).
# Reported: the smallest constant C0 that makes the inequality true, also in the stricter form with y(x) in place of the supremum. It must stay bounded as x grows and r varies.
import math, random
import numpy as np
p=1.5; Lam=math.log(p); c=6.69627; ORD=14
fac=np.array([math.factorial(k) for k in range(ORD+3)],float)
def mul(f,g):
    n=min(f.shape[0],g.shape[0]); return np.array([sum(f[j]*g[k-j] for j in range(k+1)) for k in range(n)])
def jexp(f):
    g=[np.exp(f[0])]
    for k in range(1,f.shape[0]): g.append(sum(j*f[j]*g[k-j] for j in range(1,k+1))/k)
    return np.array(g)
def jlog(f):
    g=[np.log(f[0])]
    for k in range(1,f.shape[0]): g.append((f[k]-sum(j*g[j]*f[k-j] for j in range(1,k))/k)/f[0])
    return np.array(g)
def der(f): return np.array([(k+1)*f[k+1] for k in range(f.shape[0]-1)])
def norm(f,r,start=0): return sum(r**k/fac[k]*abs(f[k]) for k in range(start,min(ORD,f.shape[0])))
class Tail:
    """W = w - 4 log w + eps p^x cos(2 pi m x + ph) on the scale of the tail, exact jets"""
    def __init__(s,eps,m,ph): s.e,s.m,s.ph=eps,m,ph
    def jet(s,x):
        x=np.asarray(x,float); n=ORD+3; w=c*p**x; z=Lam+2j*math.pi*s.m
        J=[w*Lam**k/fac[k]+(s.e*p**x*np.exp(1j*(2*math.pi*s.m*x+s.ph))*z**k).real/fac[k] for k in range(n)]
        J[0]=J[0]-4*(math.log(c)+Lam*x); J[1]=J[1]-4*Lam
        return np.array(J)
xg,wg=np.polynomial.legendre.leggauss(60)
def step_test(T,x,r):
    h=p**-x; cuts=[0]+[v for v in (.3*h,h,3*h,8*h,20*h,60*h) if v<.5]+[.5,1,2]
    s=np.concatenate([(a+b)/2+(b-a)/2*xg for a,b in zip(cuts,cuts[1:])]); q=np.concatenate([(b-a)/2*wg for a,b in zip(cuts,cuts[1:])])
    k=np.minimum(s,2-s); W0=T.jet(x); Ws=T.jet(x+s)
    g=p*(Ws-W0[:,None]); E=jexp(-g); Q=(E*(k*q)[None,:]).sum(1)
    Wn=p*W0-jlog(Q); Vn=der(Wn)
    y1=p**-(x+1)*norm(Vn,r,1)
    grid=np.linspace(0,.5,41); Js=T.jet(x+grid)
    Y=max(p**-(x+t)*norm(der(Js[:,i]),r,1) for i,t in enumerate(grid))
    y0=p**-x*norm(der(W0),r,1)
    # stricter than (ii): |y(x+1)-y(x)| at the same point, against Y(Y+p^-x)+r p^-x
    den=Y*(Y+p**-x)+r*p**-x
    # control: V(.+1)=pV without the logarithmic term but with a wrong factor p+0.05 must need an unbounded constant
    yw=p**-(x+1)*norm((p+.05)*der(W0),r,1)
    return max((y1/Y-1)*Y/den,abs(y1-y0)/den),Y,abs(yw-y0)/den
def nine_test(Tu,Tv,x,r):
    def B(T):
        J=T.jet(x); J1=T.jet(x+1); V=der(J); n=ORD+1
        return p**(-2*x)*(mul(V,V)[:n]-der(V)[:n]+2*jexp(-(p-1)*J)[:n]-jexp(J-p*J1)[:n])
    bu,bv=B(Tu),B(Tv); lhs=norm(jlog(bv)-jlog(bu),r)
    D=Tv.jet(x)-Tu.jet(x); D1=Tv.jet(x+1)-Tu.jet(x+1)
    rhs=p**-x*norm(der(D),r)+p**(-2*x)*norm(der(der(D)),r)+math.exp(-.1*p**x)*(norm(D,r)+norm(D1,r))
    return lhs/rhs
rng=random.Random(5); bad=False; ctls=[]
for x in (6,8,10,12,14,17,20):
    a=[];b=[]; Ym=ctl=0
    for _ in range(40):
        m=rng.choice([1,2,3,5]); eps=10**rng.uniform(-6,-2.5)/(2*math.pi*m)**2; r=10**rng.uniform(-4,-.8)
        T=Tail(eps,m,rng.uniform(0,6.28)); T2=Tail(eps*rng.uniform(-1,1),rng.choice([1,2,3,5]),rng.uniform(0,6.28))
        v,Y,w=step_test(T,x,r); ctl=max(ctl,w)
        a.append(v); Ym=max(Ym,Y); b.append(nine_test(T,T2,x,r))
    print("x=%2d  Lemma 3(ii): needed C0 <= %.3f (max Y %.2f)   (9): needed C <= %.3f   control %.1f"%(x,max(a),Ym,max(b),ctl)); ctls.append(ctl)
    bad|=max(a)>10 or max(b)>10 or not np.isfinite(max(a)+max(b))
# the wrong factor gives an error of order Y against Y(Y+p^-x), so the control should grow roughly like p^x while Y is small
print("growth of the control from x=6 to x=20: %.0f (p^14 = %.0f)"%(ctls[-1]/ctls[0],p**14))
print("bounded constants, control grows as it must" if not bad and ctls[-1]>30*ctls[0] else "PROBLEM")
