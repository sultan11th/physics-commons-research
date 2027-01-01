# Random test of Lemma 5 (a), (b), (c) at the limits of (S1) to (S3), finite differences of K in mpmath.
# Usage: python3 -I lemma5_random.py SEED   (stops after about 45 s)
# 40 digits, and 90 digits when an amplitude is below 1e-15, where 40 digits lose the finite difference.
import mpmath as mp, random, sys, time
T0=time.time(); seed=int(sys.argv[1]); cnt=0
mp.mp.dps=50
f=lambda t: mp.e**(-1/t) if t>0 else mp.mpf(0)
def b(s):
    u=(mp.mpf(s)-mp.mpf(1)/4)/(mp.mpf(3)/4)
    return mp.mpf(1) if u<=0 else mp.mpf(0) if u>=1 else f(1-u)/(f(u)+f(1-u))
if seed==0: print("max|b'| approx",max(abs(mp.diff(b,mp.mpf(k)/400)) for k in range(104,397,3)), "m",mp.quad(b,[0,.25,.6,1]))
print("pi encl", mp.mpf('3.14159265')<mp.pi<mp.mpf('3.14159266'))
random.seed(seed); mp.mp.dps=40; bad=0; lo=9; hi=0; sd=9; Dm=0
while time.time()-T0<45:
    cnt+=1
    n=random.randint(1,4); rho=mp.mpf(10)**random.uniform(-6,1); h0=mp.mpf(10)**random.uniform(-3,2)
    eps=1/(100*(h0+9*rho+1)); d=min(rho/2,mp.mpf(1)/(800*n),eps*rho/(88*n)); eta=eps/(4*(24+2*mp.pi*rho))
    typ=[random.choice((1,-1,0)) for _ in range(n)]; k0=1+eps*h0*random.choice((-1,1,0)); sg=sum(typ)
    m=mp.mpf('0.625'); g=(mp.pi*k0-eps)/(1+mp.pi*d*m*sg)
    G=lambda I: mp.mpf(0) if I>=d else -d*mp.quad(b,[I/d,max(I/d,mp.mpf(1)/4),1])
    th=random.random()
    def K(z):
        I=[(x*x+y*y)/2 for x,y in z]; t=sum(I); r=mp.mpf(k0)
        for j,s in enumerate(typ):
            if s==0: r+=eps*(z[j][0]**2-z[j][1]**2)/2
            else: r+=s*eps*I[j]+(s*g*G(I[j])*b((t-I[j])/rho) if I[j]<d else 0)+eta*b(t/rho)*mp.re(mp.expjpi(-2*s*th)*mp.mpc(*z[j])**2)
        return r
    w=[random.random()**random.choice((1,8)) for _ in range(n)]; tot=sum(w); R=rho*random.choice((.3,.7,1,1.5,4))
    I=[R*x/tot for x in w]
    for j in range(n):
        if random.random()<.5: I[j]=d*random.random()
    mp.mp.dps=90 if min(I)<1e-15 else 40
    z=[]
    for x in I:
        a=random.uniform(0,6.2832); z.append((mp.sqrt(2*x)*mp.cos(a),mp.sqrt(2*x)*mp.sin(a)))
    D=K(z); rates=[]
    for j in range(n):
        h=mp.mpf(10)**-18*mp.sqrt(I[j])
        def part(k,s): y=[list(q) for q in z]; y[j][k]+=s*h; return K(y)
        kx,ky=[(part(k,1)-part(k,-1))/(2*h) for k in (0,1)]; x,y=z[j]; D-=(x*kx+y*ky)/2
        h2=mp.mpf(10)**-18; t0=th; th=t0+h2; kp=K(z); th=t0-h2; km=K(z); th=t0; kt=(kp-km)/(2*h2)
        rates.append((typ[j],(typ[j]*(x*kx+y*ky) if typ[j] else x*kx-y*ky+x*y*kt)/(2*I[j])))
    Dm=max(Dm,abs(D-1))
    for s,r in rates:
        if s: lo=min(lo,r/eps); hi=max(hi,r/D); bad+=not(r>=eps/4 and r/D<3.4)
        else: sd=min(sd,r/eps); bad+=not r>=eps/4
    bad+=Dm>.02
print("trials",cnt,"violations",bad,"min ell rate/eps",mp.nstr(lo,5),"max angle",mp.nstr(hi,5),"min saddle/eps",mp.nstr(sd,5),"max|D-1|",mp.nstr(Dm,5))
