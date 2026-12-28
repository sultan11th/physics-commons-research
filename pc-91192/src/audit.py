# independent recomputation at 50 digits (mpmath), sharing no code with verify.py
import mpmath as mp, random
mp.mp.dps=50
p=mp.mpf(3)/2; P=p**6
# G from (12) by grid of exponents in units 1/2^12 with real arithmetic up to L=14
from fractions import Fraction as Fr
L=14; q=Fr(3,2)
S=[Fr(0)]; seen={Fr(0)}
i=0
while i<len(S):
    x=S[i]; i+=1
    for y in [q*x,q*x+Fr(3,4),q*q*x+Fr(15,8)]+[x+z for z in list(S)]:
        if y<=L and y not in seen: seen.add(y); S.append(y)
S.sort(); b={S[0]:mp.mpf(1)}; lg={}; a={S[0]:mp.mpf(1)}
f=lambda x: mp.mpf(x.numerator)/x.denominator
for m in S[1:]:
    b[m]=a.get(m/q,0)*(1+f(m/q))**2+2*P*b.get((m-Fr(3,4))/q,0)-P**2*b.get((m-Fr(15,8))/q**2,0)
    # log-derivative route: lg = coefficients of G'/G, then g'/g = (2/3) G'/G
    lg[m]=-f(m)*b[m]-sum(lg[n]*b[m-n] for n in S[1:] if n<m and m-n in b)
    a[m]=-(mp.mpf(2)/3*(lg[m]+sum(lg[n]*a[m-n] for n in S[1:] if n<m and m-n in a)))/f(m)
w=mp.mpc('4.0795753826','3.8224233671')
def G(w,k=0):
    ser=lambda c,w,d: mp.fsum(c[m]*(-f(m))**d*mp.exp(-f(m)*w) for m in S)
    return ser(a,p*w,0)-2*ser(a,p*w,1)+ser(a,p*w,2)+2*P*mp.exp(-3*w/4)*ser(b,p*w,0)-P**2*mp.exp(-15*w/8)*ser(b,p*p*w,0)
print("G(w0)",mp.nstr(G(w),8),"G'",mp.nstr(mp.diff(G,w),10),"G''",mp.nstr(mp.diff(G,w,2),8))
print("max |G''| sampled on the circle",mp.nstr(max(abs(mp.diff(G,w+mp.mpf('.05')*mp.expjpi(2*mp.mpf(j)/12),2)) for j in range(12)),6))
ln=[mp.arg(G(w+mp.mpf('.05')*mp.expjpi(2*mp.mpf(j+1)/48))/G(w+mp.mpf('.05')*mp.expjpi(2*mp.mpf(j)/48))) for j in range(48)]
print("winding number",mp.nstr(sum(ln)/(2*mp.pi),12))
s=mp.mpf('5.4'); be=mp.mpf('0.7')
Psi=(mp.mpf(7)/4)**2*mp.exp(-3*s/8)*(1-(1-be)**(1/p))+2*P*mp.exp(-3*s/4)*(1+mp.exp(-3*s/8)*be)+P**2*mp.exp(-15*s/8)*(1+mp.exp(-15*s/16)*be)
print("Psi(0.7)",mp.nstr(Psi,10))
R=mp.mpf(37)/16*mp.mpf(125)/8*mp.mpf(28)**-1.5+mp.mpf(3)/10*mp.mpf(28)**-.75+mp.mpf(27)/40*mp.mpf(28)**-1.5
print("Section 10 remainder",mp.nstr(R,10))
bad=0
for _ in range(20000):
    r=random.uniform(.01,1); r1=r*random.uniform(.5,.99999); k=random.choice([1,2,3,5,10,100,1000,10**4])
    if k*k*mp.mpf(r1)**(k-1)/mp.mpf(r)**k>2*r/(r-r1)**2: bad+=1
print("violations of the factor in (N4):",bad)
print("max of the convolution constant:",max((k+1)**2*sum(1/((i+1)**2*(k-i+1)**2) for i in range(1,k)) for k in range(2,600)))
# Lemma 10 directly for a few p: ratio |R|/(1/2) on the circle, with the leading terms of the series
for pp in (2.5,3.0,3.7,5.0,8.0):
    pp=mp.mpf(pp); al=2/(pp-1); PP=pp**(al*pp); g1=pp*pp-pp; g2=(pp+1)*g1; m=0
    B1=2*PP; A1=B1/pp
    for j in range(48):
        xi=-1+mp.expjpi(2*mp.mpf(j)/48)/2; w=(-mp.log(-xi/(2*PP))+1j*mp.pi)/g1
        R=A1*(1+g1)**2*mp.exp(-pp*g1*w)+xi*B1*mp.exp(-g1*pp*w)-PP**2*mp.exp(-g2*w); m=max(m,abs(R))
    print("p",mp.nstr(pp,3),"max |R| leading terms",mp.nstr(m,5))
