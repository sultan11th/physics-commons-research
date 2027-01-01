"""Independent test of e_1 and e_2 at small beta (run: python3 -I src/deep_test.py verify.py [number of shapes]).
The function xpoint of verify.py is compared with a direct integration that shares only the matrix R with it.
Other variables: theta, then w = log tan(theta/2), then the eccentric anomaly E. Other unknowns: y and its derivative in the
current variable. Other integrator: DOP853. K = N^-1 comes from backward integration, not from the metric. The second
exterior power is integrated directly (X' = M X + X M^T for the antisymmetric matrices X), so e_2 has no cancellation of large minors."""
import sys,time,importlib.util
import numpy as np
from scipy.integrate import solve_ivp
sp=importlib.util.spec_from_file_location("v",sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
J=np.kron(np.array([[0.,-1.],[1.,0.]]),np.eye(2));I4=np.eye(4);O4=np.zeros((4,4));PP=[0,1,6,7]
PAIRS=[(PP[i],PP[j]) for i in range(4) for j in range(i+1,4)]
def cat(a,b,c,d):return np.block([[a,b],[c,d]])
def parts(R,B):
    """(matrix of the system for (y,y'), start, end) for the three parts, and the matrices that join them"""
    L=-np.log(B);B2=B*B
    def m1(th):
        s=np.tan(th/2);return cat(O4,I4,R*(1+B2)*(1+s*s)/(2*(1+B2*s*s)),-2*J)
    def m2(w):
        s=np.exp(w);sn=2*s/(1+s*s);cs=(1-s*s)/(1+s*s);return cat(O4,I4,R*2*s*s*(1+B2)/((1+s*s)*(1+B2*s*s)),cs*I4-2*sn*J)
    def m3(E):
        D=B2*np.cos(E/2)**2+np.sin(E/2)**2;return cat(O4,I4,R*(1+B2)/(2*D),-2*B/D*J-(1-B2)*np.sin(E)/(2*D)*I4)
    c0=cat(I4,O4,-J,I4)                                   # (y,p) -> (y,y_theta) at theta=0, p = y_theta + J y
    c1=I4                                                  # sin(theta)=1 at theta=pi/2
    sL=2*B/(1+B2);tE=B/((B2+1)/2)                          # at beta*tan(theta/2)=1, E=pi/2: y_w = sin(theta) y_theta, y_E = theta_E y_theta
    c2=np.diag([1.]*4+[tE/sL]*4)
    c3=cat(I4,O4,B*J,I4)                                   # at E=pi: beta p = y_E + beta J y
    return [(m1,0,np.pi/2),(m2,0,L),(m3,np.pi/2,np.pi)],[c0,np.eye(8),c2,c3]
def flow(R,B,back):
    P,C=parts(R,B)
    ops=[('c',C[0]),('i',P[0]),('c',C[1]),('i',P[1]),('c',C[2]),('i',P[2]),('c',C[3])]
    if back:ops=[(k,np.linalg.inv(o)) if k=='c' else (k,(o[0],o[2],o[1])) for k,o in ops[::-1]]
    X=np.zeros((10,8,8))                                   # 0..3: columns of PP (stored in column 0), 4..9: pairs
    for i,a in enumerate(PP):X[i,a,0]=1
    for i,(a,b) in enumerate(PAIRS):X[4+i,a,b]=1;X[4+i,b,a]=-1
    ls=np.zeros(10)
    for k,o in ops:
        if k=='c':Y=o@X;X=np.concatenate([Y[:4],Y[4:]@o.T])
        else:
            f,a,b=o;n=max(1,int(np.ceil(abs(b-a)/2)));g=np.linspace(a,b,n+1)
            for a_,b_ in zip(g[:-1],g[1:]):
                def rhs(z,u):
                    U=u.reshape(10,8,8);M=f(z);Y=M@U;Y[4:]+=U[4:]@M.T;return Y.ravel()
                X=solve_ivp(rhs,(a_,b_),X.ravel(),method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1].reshape(10,8,8)
                q=abs(X).max((1,2));X/=q[:,None,None];ls+=np.log(q)
    N=np.array([X[i,PP,0]*np.exp(ls[i]) for i in range(4)]).T
    W=np.array([[X[4+j,a,b]*np.exp(ls[4+j]) for j in range(6)] for a,b in PAIRS]);return N,W
def main():
    ns=int(sys.argv[2]) if len(sys.argv)>2 else 2;rng=np.random.default_rng(7);t0=time.time()
    C=[c for c in v.readcert() if c[0]<v.TAIL];worst=np.zeros(2)
    for L in (3.,7.5,10.,14.,19.,24.,29.,36.,45.):
        S=[c for c in C if v.EDGE[c[0]]<=L<v.EDGE[c[0]+1]]
        for n in rng.choice(len(S),ns,replace=False):
            c=S[n];x=.25+(c[1]+c[3]*rng.random())/1024;t=.86+(c[2]+c[4]*rng.random())*.00025;B=np.exp(-L)
            N,W=flow(v.Rmat(x,t),B,False);K,Z=flow(v.Rmat(x,t),B,True)
            e=np.array([np.trace(N@K),np.trace(W@Z)]);size=np.array([(abs(N)*abs(K).T).sum(),(abs(W)*abs(Z).T).sum()])
            o=np.real(v.xpoint(x,t,B,B**.5,B**.5,v.XBox(x,t,1e-9,1e-9))[0][:2]);d=abs(e-o)/size;worst=np.maximum(worst,d)
            print("-log beta %5.1f x %.5f t %.5f  e1 % .6e  e2 % .6e  relative differences %.1e %.1e"%(L,x,t,e[0],e[1],*d),flush=True)
    print("largest relative differences %.1e %.1e, %.0f s"%(*worst,time.time()-t0));return 0 if worst.max()<1e-6 else 1
if __name__=="__main__":sys.exit(main())
