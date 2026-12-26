"""Independent floating point test (not part of the proof). Own primal-dual pair of bounds with a different
parametrisation: Hermitian variables X_a (27), Y_1,Y_2 (18), Y_3 = y I, barrier method.
usage: independent_test.py SEED N OUT.  Prints min of eta over random pairs, over pairs near the optimum, and after local descent."""
import sys, numpy as np
E=[]
for i in range(3):
    m=np.zeros((3,3),complex);m[i,i]=1;E.append(m)
for i in range(3):
    for j in range(i+1,3):
        for z in (1,1j):
            m=np.zeros((3,3),complex);m[i,j]=z/2**.5;m[j,i]=np.conj(z)/2**.5;E.append(m)
E=np.array(E);tr=np.einsum('kii->k',E).real
M=np.zeros((54,46));M[:45,:45]=np.eye(45);M[45:,45]=tr
def dual(U,end=1e-9):
    """value of a strictly feasible dual point: a lower bound of R, gap about 27*end"""
    A=np.array([np.outer(e,e) for e in np.eye(3)]);B=np.einsum('ib,jb->bij',U,U.conj());c=M.T@np.concatenate([np.einsum('kij,aji->ak',E,A).real.ravel(),np.einsum('kij,bji->bk',E,B).real.ravel()])
    z=np.zeros(46);z[:45]=np.tile(.1*tr,5);z[45]=.1;mu=.1
    while True:
        for _ in range(40):
            W=(M@z).reshape(6,9);Z=np.einsum('sk,kij->sij',W,E);Fi=np.linalg.inv(Z[:3,None]+Z[None,3:]);FE=np.einsum('abij,kjl->abkil',Fi,E)
            g=np.einsum('abkii->abk',FE).real;h=np.einsum('abkij,ablji->abkl',FE,FE).real;s=.5-W@tr
            G=np.concatenate([-g.sum(1),-g.sum(0)])+tr[None]/s[:,None];HH=np.zeros((6,9,6,9))
            for a in range(3):
                HH[a,:,a]+=h[a].sum(0);HH[3+a,:,3+a]+=h[:,a].sum(0)
                for b in range(3):HH[a,:,3+b]=h[a,b];HH[3+b,:,a]=h[a,b].T
            for t in range(6):HH[t,:,t]+=np.outer(tr,tr)/s[t]**2
            q=c/mu+M.T@G.ravel();d=-np.linalg.solve(M.T@HH.reshape(54,54)@M,q);dec=max(0,-q@d)**.5;z=z+d*(1 if dec<.25 else 1/(1+dec))
            if dec<.25:break
        if mu<=end:return -c@z
        mu=max(end,mu*.15)
def ru(r):
    q,t=np.linalg.qr(r.normal(size=(3,3))+1j*r.normal(size=(3,3)));return q*(np.diag(t)/abs(np.diag(t)))
def rot(r,s):
    K=r.normal(size=(3,3))+1j*r.normal(size=(3,3));K=K+K.conj().T;w,V=np.linalg.eigh(K/np.linalg.norm(K)*s);return (V*np.exp(1j*w))@V.conj().T
h=.5**.5;P=np.array([[h,.5,.5],[h,-.5,-.5],[0,-h,h]])
if __name__=='__main__':
    r=np.random.default_rng(int(sys.argv[1]));n=int(sys.argv[2]);eta=lambda R:1/(1+R)
    a=max(dual(ru(r)) for _ in range(n));b=max(dual(rot(r,10**r.uniform(-2,0))@P) for _ in range(n))
    best=0
    for _ in range(max(1,n//150)):                 # crude random local ascent of R
        U=ru(r);v=dual(U,1e-6);s=.4
        for _ in range(250):
            W=rot(r,s)@U;x=dual(W,1e-6)
            if x>v:U,v=W,x;s*=1.3
            else:s*=.93
        best=max(best,dual(U))
    open(sys.argv[3],'w').write(f"{eta(a):.10f} {eta(b):.10f} {eta(best):.10f} {eta(dual(P)):.10f}\n")
