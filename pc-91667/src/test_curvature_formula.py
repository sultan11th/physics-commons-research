# run from the folder out/: compares formula (2.3) with the full curvature for an explicitly smoothed filling
import re,sys
src=open('src/test_filling_and_collar.py').read().split('rng=np.random')[0]
exec(src)
# exact formula (2.3) with derivative of the mollified eta computed from the kernel (no finite differences of eta')
d0=lambda r:0 if r<.25 else (5.2 if r<.5 else -.6)
def etap(r):  # exact derivative: split the kernel at the kinks
    if r>.6: return -.6
    f=lambda x:bp(x)/c*d0(r-d+d*x); pts=[p for p in ((.25-r+d)/d,(.5-r+d)/d) if -1<p<1]
    return quad(f,-1,1,points=pts or None,limit=200)[0]
def Rex(r,u):
    e,e1=eta(r),etap(r); ps,p1=sol.sol(r); F=2-r*r*e*u; Fr=-(2*r*e+r*r*e1)*u; Fp=-(2*e+r*e1*u)
    N=8*S(r)+4*Fr*p1/F+2*ps*(Fp/F-(Fr*Fr+4*r*r*e*e*u*(1-u))/(4*F*F)); return N/(F*ps**5)
r,ct=0.5021100557915971,0.23793588660396328
X=r*np.array([(1-ct*ct)**.5*.6,(1-ct*ct)**.5*.8,ct])
print("formula:",Rex(r,1-ct*ct),"eta,etap,S",eta(r),etap(r),S(r))
for h in (8e-4,4e-4,2e-4,1e-4,5e-5): print(h,Rsc(X,h))
# grid minimum of the exact formula for the mollified filling
m=min((Rex(r,u),r,u) for r in np.concatenate([np.linspace(.25,.27,60),np.linspace(.27,.48,60),np.linspace(.48,.53,150),np.linspace(.53,1,60)]) for u in np.linspace(0,1,41))
print("grid min of formula R:",m)
# random comparison formula vs full curvature with small step
rng=np.random.default_rng(11); w=0;lo=9
for r in np.concatenate([rng.uniform(.25,1,60),rng.uniform(.49,.52,60),rng.uniform(.249,.262,40)]):
    u=rng.normal(size=3);u/=np.linalg.norm(u); a=Rsc(r*u,8e-5); b=Rex(r,1-u[2]**2); w=max(w,abs(a-b)); lo=min(lo,a)
print("max |full - formula|, min full R:",w,lo)
