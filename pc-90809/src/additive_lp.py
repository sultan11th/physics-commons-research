# find additive functional: for all pure co-CP pieces: Tr( SCS + (G o tau)x1 )_- <= sum l_i tau_ii,  G_ii<=t, sum l_i <= sum (s_i s_j - t)_+
import sys,numpy as np,time,itertools
from scipy.optimize import minimize,linprog
np.seterr(all='ignore')
s=np.array([float(x) for x in sys.argv[1].split(',')]);t=float(sys.argv[2]);n=int(sys.argv[3]);T=float(sys.argv[4]);m=len(s);d=m*n
r=np.random.default_rng(1);t0=time.time();prs=list(itertools.combinations(range(m),2));bud=sum(max(s[i]*s[j]-t,0) for i,j in prs)
ss=np.repeat(s,n);pt=lambda M:M.reshape(m,n,m,n).transpose(0,3,2,1).reshape(d,d);N=len(prs)
def parts(x):
    A=(x[:d]+1j*x[d:]);A=A/np.linalg.norm(A)*np.sqrt(m);C=pt(np.outer(A,A.conj()));return C,np.einsum('iaja->ij',C.reshape(m,n,m,n))
def mat(z): G=np.diag(np.full(m,t)).astype(float);
def Gof(z):
    G=np.diag(np.full(m,t)).astype(float)
    for a,(i,j) in enumerate(prs): G[i,j]=G[j,i]=z[a]
    return G
def slack(x,z,P=False):
    C,tau=parts(x);M=ss[:,None]*C*ss[None]+np.kron(Gof(z)*tau,np.eye(n));l,U=np.linalg.eigh(M);v=z[N:N+m]@np.diag(tau).real-np.maximum(-l,0).sum()
    if not P: return v
    V=U[:,l<1e-9];Q=(V@V.conj().T).reshape(m,n,m,n);QA=np.einsum('iaja->ij',Q)   # Tr Q(H x1)=sum H_ij QA_ji
    row=np.zeros(N+m+1);row[N:N+m]=np.diag(tau).real
    for a,(i,j) in enumerate(prs): row[a]=2*(tau[i,j]*QA[j,i]).real
    c0=np.trace(Q.reshape(d,d)@(ss[:,None]*C*ss[None])).real+t*(np.diag(tau).real@np.diag(QA).real)
    return v,row,c0
cuts=[];rhs=[];z=np.concatenate([[min(t,s[i]*s[j]) for i,j in prs],np.zeros(m)]);X=[];hist=9
while time.time()-t0<T:
    w=9;new=[]
    st=[r.normal(size=2*d) for _ in range(5)]+[X[i]+.1*r.normal(size=2*d) for i in r.permutation(len(X))[:4]]
    for x0 in st:
        try: q=minimize(slack,x0,args=(z,),method='L-BFGS-B',options={'maxiter':40,'maxfun':40*(2*d+1)})
        except np.linalg.LinAlgError: continue
        if q.fun<-1e-7:
            v,row,c0=slack(q.x,z,True);row=-row;row[-1]=1;cuts.append(row);rhs.append(c0);X.append(q.x/np.linalg.norm(q.x)*3)
        w=min(w,q.fun)
    if cuts:
        c=np.zeros(N+m+1);c[-1]=-1
        res=linprog(c,A_ub=np.vstack([cuts,np.concatenate([np.zeros(N),np.ones(m),[0]])]),b_ub=rhs+[bud],bounds=[(-t,t)]*N+[(0,None)]*m+[(None,.0)],method='highs');z=res.x[:-1];ub=res.x[-1]
    else: ub=0
print('s',s,'t',t,'n',n,'cuts',len(cuts),'LP bound on slack',round(ub,5),'last found slack',round(w,5),'G/t',{(i+1,j+1):round(z[a]/t,3) for a,(i,j) in enumerate(prs)},'l',z[N:].round(3),flush=True)
