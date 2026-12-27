# 40 digit test of Lemmas 6, 7 and 11 at very large d, where double precision is too noisy. Independent code (mpmath, scalar).
# Run from the folder of verify.py: python3 -I src/test_large_d.py
import mpmath as mp
mp.mp.dps=40;l=mp.log;pi=mp.pi
def conv(a,b,n): return mp.fdot((a[k],b[n-k]) for k in range(n+1))
def D_exact(d,b):
    e=mp.mpf(1)/d;lam=1-2*e;mu=2*e/lam;m=1+mu;X=2+mu;n0=(1-e)/2;s=mp.mpf(-64);Y=mp.mpf(1);N=70
    while s<-1.3:                                             # y''=q y'+q (n0 b x^(2e)-2(X-1)a^2) y, start error decays like exp(-64)
        H=min(-s*mp.mpf('0.33'),-mp.mpf('1.25')-s);x=mp.exp(s);q=[1/(1-x)];a=[x/(X-x)];p=[mp.exp(2*e*s)]
        for n in range(N): q.append((conv(q,q,n)-q[n])/(n+1));a.append((conv(a,a,n)+a[n])/(n+1));p.append(p[n]*2*e/(n+1))
        r=[n0*b*p[n]-2*(X-1)*conv(a,a,n) for n in range(N)];T=[conv(q,r,n) for n in range(N)];y=[mp.mpf(1),Y];dy=[Y]
        for n in range(N): z=(conv(q,dy,n)+conv(T,y,n))/(n+1);dy.append(z);y.append(z/(n+2))
        Y=mp.polyval(dy[::-1],H)/mp.polyval(y[::-1],H);s+=H
    x=mp.exp(s);v=n0*b*mp.exp(-lam*s)/((1/x-1)*(Y-2*x*m/((x+mu)*(X-x))))-2*x*m/((x+mu)*(X-x));M=95
    a=[1/m]
    for n in range(M): a.append((a[n]-conv(a,a,n))/(n+1))
    f=[mp.mpf(1)/mp.factorial(k+1) for k in range(M+1)];i=[mp.mpf(1)]
    for n in range(1,M): i.append(-mp.fdot((f[k],i[n-k]) for k in range(1,n+1)))
    p=[(2*e)**k/mp.factorial(k) for k in range(M)];K=[n0*b*conv(i,p,n)+2*n*a[n] for n in range(M)];c=[mp.mpf(0),mp.mpf(1)];A=[mp.mpf(1),mp.mpf(0)]
    for n in range(1,M): c.append(-(lam*n*c[n]+conv(K,c,n))/(n*(n+1)));A.append(-(lam*n*A[n]+conv(K,A,n)-n0*b*((2*n+1)*c[n+1]+lam*c[n]))/(n*(n+1)))
    def ev(s):
        P=lambda t:mp.polyval(t[::-1],s);dc=[n*c[n] for n in range(1,M+1)];dA=[n*A[n] for n in range(1,M+1)];L=l(abs(s));return P(c),P(dc),P(A)-n0*b*L*P(c),P(dA)-n0*b*(L*P(dc)+P(c)/s)
    f1,d1,g1,h1=ev(s);t=(h1-v*g1)/(v*f1-d1);f1,d1,g1,h1=ev(l(X));q=lam*X**(1+lam)/(2*n0*b);return q*q*((g1+t*f1)**2+(pi*n0*b*f1)**2)
def D_low(d,b):
    e=mp.mpf(1)/d;mu=2*e/(1-2*e);m=1+mu;X=2+mu;n0=(1-e)/2;w=b/2;LX=l(X/m);L2=LX/X;L3=(1/m-LX)/(2*X);Li=pi**2/12-l(2)**2/2;Ms=mp.mpf('0.5823');L1=Li-mp.mpf('1.3863')*mu/(2*X)-m*L2;g=2*e+2*w
    S=m*m*(w*w*(LX-1/X-2*w*L1+2*Ms*w*w)+mu*(1/(2*m*m*X)-2*w*L3+mp.mpf('0.111')*w*w)+b*n0*(1/(m*X)-g*L2+g*g*Ms/2))
    N=1-w*(1-m*LX)+m*w*w*(LX-Li)-mp.mpf('0.0901')/2*m*w**3-mu*(1+w)/X+m*mu*(1+w)*(w*L2-Ms/2*w*w)-b*n0*m*(LX/m+mp.mpf('0.9635')*mu)
    T=4/X-b*n0*(pi**2/6+4*mp.zeta(3)*mu+pi**2/3*mu**2)+N*N/S;r=n0*m*X**(2*e);G=1-b*r*(1-l(2));K=2-l(m)-b*r*(4-2*l(2)-pi**2/6);assert min(N,T,G,K)>0;return (K+T*G)**2+(pi*G)**2
ex=D_exact(mp.mpf(46),mp.mpf(1));print('d=46, u=1: D = %s'%mp.nstr(ex,14));bad=False;w1=w2=mp.mpf(100);n=0
for d in (401,5000,20000,10**5,10**6):
    d=mp.mpf(d);e=1/d
    for b in [mp.mpf(c)/d for c in ('0.05','1','8','60')]+[mp.mpf('0.000025'),mp.mpf('0.01'),mp.mpf('0.2'),mp.mpf(1)]:
        D=D_exact(d,b);h=e/2+b/4;app=(1+2*e+b*l(2)-2*e*e/h)/h**2;x1=D-D_low(d,b);x2=D-app;w1=min(w1,x1);w2=min(w2,x2);n+=1;bad|=bool(x1<0 or x2<-17)
print('%d points, d from 401 to 10^6: min(D-D_low) = %s (must be >= 0), min(D-D_app) = %s (must be >= -17)'%(n,mp.nstr(w1,5),mp.nstr(w2,6)))
print('FAIL' if bad else 'PASS')
