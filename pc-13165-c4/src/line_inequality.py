# exact test of the noise version on tori: nz levels, L1 x L2 columns
import numpy as np, itertools, math
rng=np.random.default_rng(5)
def run(nz,L1,L2,beta,s,trials=12,fake=False):
    cols=np.array(list(itertools.product([1,-1],repeat=nz))); n=len(cols)
    V=2/math.tanh(2*beta)+2; g2=1/(1+V); g=0.95 if fake else math.sqrt(g2)
    k=np.exp(beta*cols@cols.T)
    P=np.ones((n,n))
    for i in range(nz): P*= (1+g*np.outer(cols[:,i],cols[:,i]))/2
    vert=(cols[:,:-1]*cols[:,1:]).sum(1)-cols[:,-1]*cols[:,0]
    tau=np.array([-1]*(nz//2)+[1]*(nz-nz//2)); w=np.exp(beta*vert+.05*cols@tau)
    idx=np.array(list(itertools.product(range(n),repeat=L2)))
    K=np.ones((len(idx),)*2)
    for j in range(L2): K*=k[np.ix_(idx[:,j],idx[:,j])]
    W=np.ones(len(idx))
    for j in range(L2):
        W*=w[idx[:,j]]
        if L2>1: W*=k[idx[:,j],idx[:,(j+1)%L2]]
    r=np.sqrt(W); T=r[:,None]*K*r[None]; T/=np.linalg.norm(T,2)
    def ltr(M,p):
        M2=np.linalg.matrix_power(M@M,p//2); return math.log(np.trace(M2))
    base=ltr(T,L1); worst=-9
    for t in range(trials):
        F=rng.normal(size=n)*rng.choice([.3,1,3]) if t%3 else rng.choice([-1,1],size=n)*2.
        h=np.exp(-s*F); G=P@h; Q=(P@(h*h))/G**2
        # entry bound
        b=G[:,None]*k/G[None]; e=b.T@np.linalg.inv(k)@b
        ok=np.all(np.abs(e)<=k*np.sqrt(np.outer(Q,Q))*(1+1e-9))
        GL=G[idx].prod(1); QL=np.sqrt(Q[idx].prod(1))
        B=GL[:,None]*T/GL[None]
        lhs=math.log(np.trace(np.linalg.matrix_power(B.T@B,L1//2)))-base
        rhs=.5*(ltr(QL[:,None]*T*QL[None],L1)-base)
        worst=max(worst,lhs-rhs)
        if not fake: assert ok
    print(nz,L1,L2,beta,s,'max lhs-rhs %.3e lhs %.3f rhs %.3f entries %s'%(worst,lhs,rhs,ok))
for a in [(4,4,1,.3,.3),(4,6,1,.25,1.),(3,4,3,.3,.5),(4,4,2,.4,1.),(2,6,4,.23,2.),(5,4,1,.6,.7)]: run(*a)
print('control'); run(4,4,1,.3,1.,fake=True); run(3,4,2,.1,2.,fake=True)
