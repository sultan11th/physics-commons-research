# independent dense test: operators built as 16x16 matrices and permutations, formula (151),(152) literally, with projector Pi_abc
import numpy as np, json, itertools
R=json.load(open('out/lax_entries.json')); D=lambda u,z:(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z*z-1)**3)
P=np.diag([1.,0]);N=np.diag([0.,1]);sm=np.array([[0,0],[1.,0]]);sp=sm.T;I=np.eye(2);X=sm+sp;Y=np.array([[0,-1j],[1j,0]])
def kr(*m):
    r=np.eye(1)
    for x in m: r=np.kron(r,x)
    return r
OPS={'PPNP<PPPP':kr(P,P,sm,P),'PNPP<PPPP':kr(P,sm,P,P),'PPPN<PPPN':kr(P,P,P,N),'PNPN<PPPN':kr(P,sm,P,N),'PNPP<PPNP':kr(P,sm,sp,P),'PPPP<PNPP':kr(P,sp,P,P),'PNPP<PNPP':kr(P,N,P,P),'PPPN<PNPN':kr(P,sp,P,N),'PNPN<PNPN':kr(P,N,P,N)}
def h(z):
    a=2*z*z/(1-z*z);b=-(1+z*z)/z;c=(1-7*z**4+2*z**6)/(z*z*(z*z-1))
    return kr(P,X,X,P)/2+kr(P,Y,Y,P)/2+z*(kr(P,X,P,P)+kr(P,P,X,P))+a*kr(P,P,P,P)+kr(P,b*X+(z*z-1)*P+c*N,P,I)
def Lax(u,z):
    s=np.sqrt(complex(D(u,z))); O=np.zeros((16,16),complex); H=h(z)
    base=np.eye(16)+u*H
    for k,(A,B) in R.items():   # O_total = 1+u h + sum_k: replace the nine entries by closed form minus zeroth and first order
        o,i=[int(x.replace('P','0').replace('N','1'),2) for x in k.split('<')]
        O=O+OPS[k]*(eval(A)+eval(B)*s-base[o,i])
    def perm(p,q):
        M=np.zeros((16,16))
        for n in range(16):
            b=[n>>3&1,n>>2&1,n>>1&1,n&1]; b[p],b[q]=b[q],b[p]; M[b[0]*8+b[1]*4+b[2]*2+b[3],n]=1
        return M
    Pi=np.diag([0. if (n>>3&1 and n>>2&1) or (n>>2&1 and n>>1&1) else 1. for n in range(16)])
    return Pi@perm(0,3)@perm(1,3)@perm(2,3)@(base+O)
def t(u,z,L):
    T=Lax(u,z).reshape(8,2,8,2); W=np.eye(8).reshape(8,1,8,1)
    for _ in range(L):
        W=np.einsum('aibj,bkcl->akicjl',T,W); a,k,i,c,j,l=W.shape; W=W.transpose(0,1,2,3,5,4).reshape(a,k*i,c,l*j)
    m=np.einsum('aiaj->ij',W); ok=[n for n in range(2**L) if not n&((n<<1|n>>(L-1))&(2**L-1))]
    lk=np.abs(np.delete(m,ok,0)[:,ok]).max(); return m[np.ix_(ok,ok)],lk
def Q2(z,L):
    H=np.zeros((2**L,)*2,complex); H1=np.kron(h(z),np.eye(2**(L-4)))
    S=np.zeros((2**L,)*2)
    for n in range(2**L): S[(n<<1|n>>(L-1))&(2**L-1),n]=1
    for _ in range(L): H+=H1; H1=S@H1@S.T
    ok=[n for n in range(2**L) if not n&((n<<1|n>>(L-1))&(2**L-1))]; return H[np.ix_(ok,ok)]
c=lambda A,B:np.abs(A@B-B@A).max()/np.abs(A@B).max()
g=(1+5**.5)/2; rng=np.random.default_rng(5); bad=0
for z in (g**1.5,g**-.5,-1.37,0.45,3.3,0.7j,complex(*rng.normal(size=2)),complex(*rng.normal(size=2))):
    for L in (4,5,8,9):
        r=.05*min(abs(z)**2,abs(z*z-1),1); u,v=r*rng.normal(),r*rng.normal()*(1+.5j); A,l1=t(u,z,L);B,l2=t(v,z,L); t0=t(0,z,L)[0]; e=1e-5*r; H=np.linalg.inv(t0)@(t(e,z,L)[0]-t(-e,z,L)[0])/(2*e); q=Q2(z,L)
        x=(c(A,B),c(q,A),np.abs(H-q).max()/np.abs(q).max(),max(l1,l2)); bad=max(bad,x[0],x[1],x[3]); print('z=%s L=%d [t,t] %.0e [Q2,t] %.0e |t0^-1 t0prime-Q2| %.0e leak %.0e'%((np.round(z,4),L)+x))
print('worst commutator',bad)
