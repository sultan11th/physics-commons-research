"""Independent checks of single lemmas at 20-30 digits (mpmath)."""
import mpmath as mp, random
mp.mp.dps=25
a=lambda x: mp.atan(mp.log(x)/mp.pi)
def D(z): # integral definition, x=1+v
    return -(1-z)/mp.pi*mp.quad(lambda y:(lambda v:a(1+v)/(v*(v+1-z))*v)(mp.exp(y)),[-60,-20,-8,-3,-1,0,1,3,8,20,60])
Lam=mp.log(8*mp.pi)+mp.euler-1+mp.nsum(lambda k: mp.log(1+1/k)/(2*k+1),[1,mp.inf])
random.seed(5)
print("Lemma 3.1 errors")
for _ in range(4):
    z=mp.mpc(random.uniform(-2,2),random.uniform(.3,2)); L=mp.log(-z)
    print(mp.nstr(abs(mp.exp(D(z)+D(1/z))-2/mp.pi*(L/2)/mp.sinh(L/2)),3))
lam=(Lam+mp.digamma(1.5))/mp.pi**2-mp.mpf(1)/4
print("Lemma 3.2: (D - expansion)/(s^2 log(1/|s|))")
for ph in (0,2.3,-1.5):
    for m in (1e-2,1e-4,1e-6):
        s=m*mp.expj(ph); print(ph,m,mp.nstr((D(1-s)-s*mp.log(s)/mp.pi**2+lam*s)/(s**2*mp.log(1/m)),4))
print("Lemma 4.2 errors")
S=lambda t:(t**-.5-t**-1.5*(Lam+mp.log(t))/(2*mp.pi**2))/(2*mp.pi)
S1=lambda t:-t**-1.5*(Lam+mp.log(t))/(4*mp.pi**3)
for N,t in ((16,mp.mpf('.5')),(16,mp.mpf('6.3')),(40,mp.mpf('11.5')),(40,mp.mpf('33.1'))):
    c=-(Lam+mp.log(N))/(2*mp.pi**2)
    def u1(x): r=mp.sqrt(x*(1-x)); return (mp.log((1-x)/x)/(4*mp.pi**3)-c/mp.pi*(x-.5))/r**3
    U=lambda s:-(s/N-.5)/(mp.pi*mp.sqrt(s/N*(1-s/N)))+u1(s/N)/N
    def G(s):
        v=mp.mpf(0)
        if 0<s<N: v+=U(s)
        if s>0: v-=mp.sqrt(N)*S(s)
        if s<N: v+=mp.sqrt(N)*S(N-s)
        return v
    e=min(t,N-t)/2
    pv=mp.quad(lambda w:(G(t-w)-G(t+w))/w,[0,e/2,e])
    f=lambda s:G(s)/(t-s)
    ins=0
    # substitution s=q^2 at the integrable ends
    mp.mp.dps=40
    ins+=mp.quad(lambda q:2*q*f(q*q),[mp.mpf(10)**-9,.05,.3,mp.sqrt(t-e)])
    ins+=mp.quad(lambda q:2*q*f(N-q*q),[mp.mpf(10)**-9,.05,.3,mp.sqrt(N-t-e)])
    ins+=mp.quad(lambda q:2/q**3*f(-1/q**2+1),[mp.mpf(10)**-12,.01,.1,.5,1]) 
    ins+=mp.quad(lambda q:2/q**3*f(N+1/q**2-1),[mp.mpf(10)**-12,.01,.1,.5,1])
    mp.mp.dps=25
    rhs=1+mp.diff(lambda s:u1(s/N)/N-mp.sqrt(N)*S1(s),t)-mp.sqrt(N)*mp.diff(S1,N-t)
    print(N,t,mp.nstr(pv+ins+mp.diff(G,t)-rhs,3),"value",mp.nstr(rhs,8))
print("Lemma 6.2: regular part test")
for N,d in ((40,.5),(64,.13)):
    c=-(Lam+mp.log(N))/(2*mp.pi**2); p=mp.mpf(N*d); d=mp.mpf(d)
    def u1(x): r=mp.sqrt(x*(1-x)); return (mp.log((1-x)/x)/(4*mp.pi**3)-c/mp.pi*(x-.5))/r**3
    U=lambda s:-(s/N-.5)/(mp.pi*mp.sqrt(s/N*(1-s/N)))+u1(s/N)/N
    P=((mp.mpf(4)/3)*p**1.5+2/mp.pi**2*mp.sqrt(p)*(Lam+mp.log(p)))/(2*mp.pi)
    mp.mp.dps=40
    I=mp.quad(lambda q:2*q*(p-q*q)*(U(q*q)-mp.sqrt(N)*S(q*q)),[mp.mpf(10)**-9,.05,.3,1,mp.sqrt(p)])
    mp.mp.dps=25
    A=2*mp.asin(mp.sqrt(d))/(mp.pi**3*mp.sqrt(d)); C=2/mp.pi*mp.quad(lambda q:2*q*q*mp.sqrt(1-d*q*q),[0,1])
    B=A*(Lam-mp.log(d))-2/mp.pi**3*mp.sqrt(1-d)*mp.log((1-d)/d)
    print(N,d,mp.nstr(2/mp.sqrt(N*p)*(I+mp.sqrt(N)*P)-p*C-A*mp.log(p)-B,3))
