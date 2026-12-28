import sys
src=open(sys.argv[1]).read().split("want = set(")[0]; exec(src)
print('large |E| modes (residual*n^.2, norm, mean)')
for n in (64000,512000):
    L=np.log(8*n); al=n*VP
    for E0 in (-8,-6,0.0,6,8):
        j=np.round((E0*L+phi(E0)+al)/(2*np.pi)); E=solve(L,al,j); q=mode(n,E); print(n,round(float(E),3),*(f'{x*n**.2:.3f}' for x in q[:3]))
print('sum of weights -1 (|E|<14):',[f"{np.sum(2*np.pi*rho(E)/(np.log(8*n)+dphi(E)))-1:.1e}" for n in (100,10**4,10**6,10**9) for E in [rulesum(np.log(8*n),n*VP%(2*np.pi),np.linspace(0,1,4))[0]]])
mp.mp.dps=50; I=mp.mpc(0,1); w=0; wa=0
rng=np.random.default_rng(5)
for _ in range(60):
    a=rng.uniform(-3,3); x=rng.uniform(-6,6); V,V1=weberU(a,np.array([x])); ex=mp.pcfu(I*a,x*mp.exp(-I*mp.pi/4)); w=max(w,abs(complex(ex)-V[0])/abs(complex(ex)))
    xi=abs(x)+5; ex=mp.pcfu(I*a,xi*mp.exp(-I*mp.pi/4)); vp=mp.exp(I*xi**2/4)*(mp.exp(I*mp.pi/4)/xi)**(mp.mpf(.5)+I*a); wa=max(wa,float(abs(ex/vp-1))*xi**2/(1+a*a))
print('Taylor vs mpmath 50 digits rel err',w,' Lemma3a const',wa)
# (6.5): I_m against the Airy term, (7.2) R_1 against stationary phase, by direct quadrature
s0=0.4
for m in (1e3,1e4,1e5):
    E=np.linspace(-12,12,int(4e6)+1); h=E[1]-E[0]; Lb=m+np.log(8)+b
    La=b*E-phi(E); base=rho(E)*h
    Im=np.sum(base*np.cos(-m*La-d*m**(1/3)*s0*E)); r1=np.sum(base*np.cos((Lb-d*m**(1/3)*s0)*E-(m+1)*La))*m**.5
    Y=(Lb-d*m**(1/3)*s0)/(m+1); from scipy.optimize import brentq
    e=brentq(lambda x:b-dphi(x)-Y,.1,5); u=np.arange(200000)+.5; dp=np.sum(e/2*u/(u*u+e*e/4)**2)
    st=2*rho(e)*np.sqrt(2*np.pi/dp)*np.cos((m+1)*(Y*e-(b*e-phi(e)))-np.pi/4)
    print(f'm={m:.0f} (I_m-Airy)*m^.75={(Im-np.pi/d*m**(-1/3)*airy(s0)[0])*m**.75:.4f}  R_1={r1:.5f} stationary phase {st:.5f}')
