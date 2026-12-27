# tests of Lemma 6 with mpmath at random mu and b. Run from out: python3 -I src/test_trial_function.py
import mpmath as mp,random
mp.mp.dps=20;random.seed(3);q=lambda f:mp.quad(f,[0,1e-3,.05,.5,.95,.999,1]);l=mp.log
print('M',q(lambda x:l(x)**2/(2-x)**2),'M3',q(lambda x:x*l(x)**2/(2-x)**3),q(lambda x:x*l(x)**2/(2-x)**2),q(lambda x:-l(1-x)/(x*(2-x)**2)))
print(q(lambda t:l(t)**2/(1+t)**2)-mp.pi**2/6,q(lambda x:l(1-x)**2/x)-2*mp.zeta(3),q(lambda x:l(1-x)**2/x**2)-mp.pi**2/3)
k0=lambda z:-l(z-1)+4-4/z
print('CK',mp.quad(lambda z:k0(z)*(k0(z)-2)/(2-z)**2,[1,1.001,1.1,1.5,1.9,1.99])-(4-2*l(2)-mp.pi**2/6),'(cut at 1.99)')
for _ in range(6):
    mu=mp.mpf(random.choice([random.uniform(0,1),random.uniform(0,.01)]));b=mp.mpf(random.uniform(0,1));be=b/2;m=1+mu;X=2+mu;ep=mu/(2*m);n0=(1-ep)/2;LX=l(X/m);L2=LX/X;L3=(1/m-LX)/(2*X);LI=mp.pi**2/12-l(2)**2/2;L1=LI-1.3863*mu/(2*X)-m*L2
    p=lambda x:(1-x)*((x+mu)/(X-x))**2;Q=lambda x:n0*x**(2*ep-2)*((x+mu)/(X-x))**2;kk=lambda x:m*x**(1+be)/(x+mu);dk=lambda x:m*x**be*(be*x+mu*(1+be))/(x+mu)**2
    S=q(lambda x:p(x)*dk(x)**2+b*Q(x)*kk(x)**2);S2=m*m*q(lambda x:be**2*x**(2*be)*(1-x)/(X-x)**2+mu*x**(1+2*be)/(X-x)**3+b*n0*x**(2*ep+2*be)/(X-x)**2)
    N=1-q(lambda x:((x+mu)/(X-x))**2*dk(x))-b*q(lambda x:-Q(x)*l(1-x)*kk(x));Qll=q(lambda x:Q(x)*l(1-x)**2)
    c=2*ep+2*be;Sh=m*m*(be*be*(LX-1/X-2*be*L1+2*.5823*be*be)+mu*(1/(2*m*m*X)-2*be*L3+2*.0555*be*be)+b*n0*(1/(m*X)-c*L2+c*c*.5823/2))
    Nl=1-be*(1-m*LX)+m*be*be*(LX-LI)-m*be**3*.5*.0901-mu*(1+be)/X+m*mu*(1+be)*(be*L2-be*be*.5823/2)-b*n0*m*(LX/m+mu*.9635)
    print('mu %.4f b %.4f'%(mu,b),'S id %.1e'%abs(S/S2-1),'S<=up',S<=Sh*(1+1e-9),'N>=low',N>=Nl-1e-9,'slack %.2e %.2e'%(Sh/S-1,N-Nl),'Qll ok',Qll<=n0*(mp.pi**2/6+4*mp.zeta(3)*mu+mu*mu*mp.pi**2/3)*(1+1e-12))
