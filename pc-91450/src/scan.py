import numpy as np
from scipy.optimize import minimize
s=lambda x: np.sinc(x/np.pi)
def sp(x):
    x=np.asarray(x,float); return np.where(np.abs(x)<1e-3,-x/3,(x*np.cos(x)-np.sin(x))/np.where(x==0,1,x)**2)
G=lambda x:s(x)**2+3*sp(x)**2
H=lambda x:2*s(x)**2/(1+s(2*x))
def Q(x,y):
    r=s(x-y); return (s(x)**2+s(y)**2-2*r*s(x)*s(y))/(1-r*r)
# suffix maxima on a fine 1-D grid
h=0.01; N=12000
x=h*np.arange(1,N+1)
g1=np.maximum(G(x),H(x)); M1=np.maximum.accumulate(g1[::-1])[::-1]
# Q suffix max over |x|,|y|>=d: for pair (i,j), relevant d up to min(xi,|yj|)
best=np.zeros(N); arg=np.zeros((N,2))
for sg in (1,-1):
    for i in range(N):
        y=sg*x[i:min(N,i+4000)]
        with np.errstate(all='ignore'):
            q=Q(x[i],y)
        close=np.abs(x[i]-y)<0.03
        q=np.where(close,0,q)
        k=int(np.argmax(q))
        if q[k]>best[i]: best[i]=q[k]; arg[i]=(x[i],y[k])
# best[i]: max over pairs with min |.|=x_i
M2=best.copy(); am=np.arange(N)
for i in range(N-2,-1,-1):
    if M2[i+1]>M2[i]: M2[i]=M2[i+1]; am[i]=am[i+1]
gap=(M2-M1)/M1
print("max rel gap",gap.max(),"at d",x[gap.argmax()])
pos=gap>1e-6
# contiguous intervals
idx=np.where(pos)[0]
if len(idx):
    sp_=np.split(idx,np.where(np.diff(idx)>1)[0]+1)
    print(len(sp_),"intervals")
    for z in sp_[:40]:
        m=z[np.argmax(gap[z])]
        print("d in [%.2f,%.2f] maxgap %.3e at d=%.2f pair"%(x[z[0]],x[z[-1]],gap[m],x[m]),arg[am[m]],"M2 %.8f M1 %.8f"%(M2[m],M1[m]))
