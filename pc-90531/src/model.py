import numpy as np
from two import *
def tri(v):
    M=np.zeros((4,4)); M[np.triu_indices(4)]=v; return M+np.triu(M,1).T
U=tri([-6,-8,-12,-16,10,0,12,10,4,-14]); V=tri([-12,8,4,-12,-4,4,4,-12,8,28])
U-=np.trace(U)/4*np.eye(4); V-=np.trace(V)/4*np.eye(4)
def modelA(kinv): return (np.eye(4)/4,(U-2*V)/kinv,(2*U+V)/kinv)
def two_copy(A,p,w,a0=None,B=B0):
    S=sectors2(B,A); S=[(nm,m*(1-p)**i*p**j,s) for nm,i,j,m,s in S]; sw=np.array([1,np.sqrt(w)]); st={}
    def F(a,st):
        r=-np.diag(sw); mn=9; new={}
        for nm,c,(R,D1,D2) in S:
            x=st.get(nm)
            if x is None:
                x=None
                for e in np.linspace(.2,1,5):
                    prev=x; x=solve(a[0,0]*D1+a[0,1]*D2,e*(a[1,0]*D1+a[1,1]*D2),R,None if x is None else (x[0],x[1]*e/(e-.2),x[2]*e/(e-.2)))[2]
            ok,m,x=solve(a[0,0]*D1+a[0,1]*D2,a[1,0]*D1+a[1,1]*D2,R,x); new[nm]=x; mn=min(mn,m)
            r=r+c*np.array([[np.sum(D1*x[0]),np.sum(D2*x[0])],[np.sum(D1*x[1]),np.sum(D2*x[1])]])
        return r,mn,new
    a=np.diag(sw/np.array([2,.78])) if a0 is None else a0
    for k in range(12):
        r,mn,st=F(a,st)
        if abs(r).max()<1e-12: break
        J=np.zeros((4,4))
        for q in range(4):
            h=np.zeros(4); h[q]=1e-6; J[:,q]=(F(a+h.reshape(2,2),st)[0]-r).ravel()/1e-6
        a=a-np.linalg.solve(J,r.ravel()).reshape(2,2)
    ms={nm:solve(a[0,0]*D1+a[0,1]*D2,a[1,0]*D1+a[1,1]*D2,R,st[nm])[:2] for nm,c,(R,D1,D2) in S}
    return abs(r).max(),a,np.trace(a@np.diag(sw)),ms,st
