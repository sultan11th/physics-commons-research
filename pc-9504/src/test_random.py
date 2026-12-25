"""Independent float tests on random instances: (A) formula for the overlap matrix E from actual vectors in V_g,
(B) operators applied as explicit matrices, (C) error estimate (3) of the proof."""
import numpy as np
rng=np.random.default_rng(11); err=0; big=0
for d in range(5,14):
    w=np.exp(2j*np.pi/d); X=np.roll(np.eye(d),1,axis=0); Z=np.diag(w**np.arange(d)); z=0 if d==5 else np.exp(1j*np.pi/4)/2
    eps=1/(1000*np.sqrt(d)); j=np.arange(d); u=4*w**j+w**(2*j)+z*w**(3*j); n=(1+eps**2*abs(u)**2)**-.5
    G=np.array([[n[k]*(1+eps*u[k]),n[k]*w**k*(1-eps*u[k])] for k in range(d)])/np.sqrt(2)
    e=lambda k: w**(j*k)/np.sqrt(d)
    for _ in range(300):
        a,b,a2=rng.integers(d,size=3); U1=np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b); U2=np.linalg.matrix_power(X,a2)@np.linalg.matrix_power(Z,(b+2)%d)
        def rv():
            c=rng.normal(size=2)+1j*rng.normal(size=2); return c/np.linalg.norm(c)
        v=U1@G@rv(); v/=np.linalg.norm(v); y=U2@G@rv(); y/=np.linalg.norm(y)
        x0=[np.vdot(e(b+i),v) for i in (0,1)]; y0=[np.vdot(e(b+2+i),y) for i in (0,1)]
        c=np.conj(z)*w**(3*a)-(z*w**(-3*a2) if d==6 else 0)-(w**(-2*a2) if d==5 else 0)
        E=np.array([[w**(2*a),c],[-4*w**a,-w**(2*a)]])
        err=max(err,abs(np.vdot(v,y)/eps-np.conj(x0)@E@np.array(y0))/eps)
        big=max(big,np.linalg.norm(v-x0[0]*e(b)-x0[1]*e(b+1))/eps)
print(f"max |<v|v'>/eps - x^dag E y| / eps = {err:.2f} (should stay of order 22+16*2), max dist(v,E_b)/eps = {big:.2f} (proof: at most 4.8)")
