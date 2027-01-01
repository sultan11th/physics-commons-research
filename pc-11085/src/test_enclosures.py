# enclosure functions against mpmath (50 digits), random and extreme arguments
import sys,math,random; sys.path.insert(0,'..'); import numpy as np, verify as v
from mpmath import mp,mpf,quad,ncdf,npdf,exp,log,sqrt,inf
mp.dps=30; random.seed(5); R=random.uniform
def Q(h,a,g):
    h,a,g=mpf(h),mpf(a),mpf(g); return 2*quad(lambda z:npdf(z)*ncdf((h+(a+g*g*z*z)/2)/sqrt(a+g*g*z*z)),[0,.5,1,2,3,4,6,9,14])
w=0
for i in range(60):
    g=R(.01,.45); a=R(.2*g*g,6) if i%3 else R(.191,.25)*g*g; h=R(-14,14) if i%2 else R(-1,1)
    e=abs(float(Q(h,a,g)-mpf(float(v.qgam(np.array([h]),a,g)[0])))); w=max(w,e/float(v.qerr(h)))
print('qgam: max error/qerr',w)
w=0
for i in range(300):
    x=R(-20,20); s=10**R(-2,.4); t=mpf(s)*npdf(mpf(x)/mpf(s))-mpf(x)*ncdf(-mpf(x)/mpf(s)); w=max(w,abs(float(t)-float(v.w_(x,s)))/(1e-15*(1+abs(x))))
print('w_: max abs error / 1e-15(1+|x|)',w)
# H of one- and two-step trials, upper bound property and tightness
def Hone(pg,Dr,g,eta,D0,x1):
    f=lambda h:log(ncdf(h/sqrt(mpf(D0)))+exp(-mpf(x1)*h*h/2/(1+x1*mpf(D0)))/sqrt(1+x1*mpf(D0))*ncdf(-h/sqrt(mpf(D0)*(1+x1*mpf(D0)))))/x1
    a=2*Dr-D0; I=quad(lambda h:exp(h+eta-mpf(D0)/2)*Q(h+eta-mpf(D0)/2,a,g)*f(h),[-25,-8,-4,-2,-1,0,1,2,4,8]); T=(log(1+x1*mpf(D0))/x1+(2*Dr-D0)/(1+x1*mpf(D0)))/2
    return float(1+mpf(pg)/2*I/T)
mp.dps=15
for i in range(5):
    Dr=R(.3,3); D0=R(.3,1.5)*Dr; x1=10**R(-1.5,0); g=R(.05,.4); eta=R(.25,.33); t=Hone(5.5,Dr,g,eta,D0,x1); u=v.trial_upper(5.5,Dr,Dr,g,eta,D0,x1,.002); u2=v.trial_upper(5.5,Dr*1.02,Dr*.98,g,eta,D0,x1,.002)
    print('trial_upper: true %.7f upper %.7f interval %.5f'%(t,u,u2), 'OK' if t<=u<=u2+1e-12 else 'BAD')
for i in range(3):
    g=R(.05,.4); eta=R(.25,.33); I=quad(lambda h:exp(h)*(h-eta)**2*Q(h,mpf(10)**-12,g),[-20,-4,-1,-.3,-.05,0]); print('small_dr: true(h\'<0 part) %.6f lower %.6f'%(5.5/4*float(I),v.small_dr(5.5,g,eta)))
