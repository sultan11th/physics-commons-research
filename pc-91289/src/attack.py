import sys,numpy as np; sys.path.insert(0,'src'); from quad import *
rng=np.random.default_rng(int(sys.argv[1])); c=np.array([0,.4016,.3778,.0556,-.8338]); lam=.0175
o=hmax(c,lam,60,rng); print('max h',o[0][0],'gamma 12.7508678341','bound from local max',Fbound(o[0][0],c,lam))
# direct attack on rank<=3 X: maximise g(X) - cos^2 G - sin^2 (1/lam+cmax) , cos^2=|TrX|^2/3
G=12.7508678341/48; k=1/lam+c.max(); d=c/16.; d=d.copy(); d0=-(G-k)/3
def fgx(x):
    Z=(x[:96]+1j*x[96:]).reshape(2,16,3); X=Z[0]@Z[1].conj().T; n=np.sum(abs(X)**2); vv=Wc@X.ravel(); cw=c[wt]/16+(wt==0)*d0; q=np.sum(cw*abs(vv)**2)
    g=2*(((cw*vv)@W).reshape(16,16)-q/n*X)/n; a=g@Z[1]; b=g.conj().T@Z[0]; w=np.stack([a,b]); return -q/n,-np.concatenate([w.real.ravel(),w.imag.ravel()])
best=-9
for i in range(40):
    if i<20: q=o[i][1]; z=(q[:48]+1j*q[48:]).reshape(16,3); z=np.stack([z,z])+1e-2*(rng.normal(size=(2,16,3))+1j*rng.normal(size=(2,16,3))); x0=np.concatenate([z.real.ravel(),z.imag.ravel()])
    else: x0=rng.normal(size=192)
    r=minimize(fgx,x0,jac=True,method='L-BFGS-B',options=dict(maxiter=1500,ftol=1e-16,gtol=1e-10)); best=max(best,-r.fun)
print('sup over X of g-cos^2 Gam-sin^2 k =',best-k,'must be <=0')
