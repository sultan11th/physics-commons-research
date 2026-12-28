# independent floating point test: a numerically computed pulse against the universal tail of Section 5 (p=3/2)
import sys, math
import numpy as np
p=1.5; n=int(sys.argv[1]) if len(sys.argv)>1 else 24; cells=8
xc=np.cos((np.arange(n)+.5)*np.pi/n)[::-1]; bw=(-1.0)**np.arange(n)*np.sin((np.arange(n)+.5)*np.pi/n)
xg,wg=np.polynomial.legendre.leggauss(40)
nodes=np.concatenate([j+(xc+1)/2 for j in range(cells)])
def interp_matrix(pts):
    M=np.zeros((len(pts),len(nodes)))
    for i,x in enumerate(pts):
        x=abs(x)
        if x>=cells: M[i]=np.nan; continue
        j=int(x); t=2*(x-j)-1; d=t-xc
        if np.any(d==0): r=(d==0)*1.0
        else: r=bw/d; r/=r.sum()
        M[i,j*n:(j+1)*n]=r
    return M
# quadrature split where x-s crosses an integer and at s=0
Ms=[];ws=[]
for x in nodes:
    br=sorted({-1.0,0.0,1.0}|{x-k for k in range(-2,cells+3) if -1<x-k<1})
    s=np.concatenate([(b+a)/2+(b-a)/2*xg for a,b in zip(br,br[1:])]); w=np.concatenate([(b-a)/2*wg for a,b in zip(br,br[1:])])
    Ms.append(interp_matrix(x-s)); ws.append(w*(1-abs(s)))
W=2*nodes**2
for it in range(400):
    new=np.zeros_like(W)
    for i in range(len(nodes)):
        v=Ms[i]@W; v=np.where(np.isnan(v),1e9,v); m=v.min()
        new[i]=p*m-math.log((ws[i]*np.exp(-p*(v-m))).sum())
    a=new[0]-W[0]
    new=new-a*p/(p-1)      # amplitude normalisation
    d=abs(new-W).max(); W=new
    if d<1e-13*60: break
print("iterations",it,"last change",d,"amplitude defect",a)
# asymptotic series h=sum c_k w^-k from h^{3/2}(w)=[h-2h'+h''+9(h'-h)/w+16h/w^2](pw)
K=14; c=[1.0]+[0.0]*K
def pw(c,q):
    r=[1.0]
    for k in range(1,len(c)): r.append(sum((q*j-(k-j))*c[j]*r[k-j] for j in range(1,k+1))/k)
    return r
for k in range(1,K+1):
    d1=lambda m: -(m-1)*c[m-1] if m>=1 else 0
    d2=lambda m: (m-2)*(m-1)*c[m-2] if m>=2 else 0
    known=-2*d1(k)+d2(k)+9*((d1(k-1) if k>=1 else 0)-c[k-1])+16*(c[k-2] if k>=2 else 0)
    t=pw(c[:k]+[0.0],1.5)[k]
    c[k]=(known*p**-k-t)/(1.5-p**-k)
print("h coefficients",[round(x,3) for x in c[:6]])
L=math.log(p); logC=2*(6*L+2*math.log(L))
def Wpred(x,cc):
    w=cc*p**x; h=0
    for k in range(K+1):
        t=c[k]*w**-k
        h+=t
    return w-4*math.log(w)-logC-math.log(h), abs(c[K]*w**-K)
i0=np.argmin(abs(nodes-6.5)); lo,hi=5.0,9.0
for _ in range(80):
    m=(lo+hi)/2
    if Wpred(nodes[i0],m)[0]<W[i0]: lo=m
    else: hi=m
print("c",lo)
for t in (4.0,4.5,5.0,5.4,5.8,6.2,6.5,6.8,7.2):
    i=np.argmin(abs(nodes-t)); q=Wpred(nodes[i],lo); print("x=%.4f W=%.10f W-pred=%.2e last term %.1e"%(nodes[i],W[i],W[i]-q[0],q[1]))
# size of the modulation of L: p^-x (W-pred) relative to the fitted constant, on 6<=x<=7
z=[(p**-nodes[i]*(W[i]-Wpred(nodes[i],lo)[0])) for i in range(len(nodes)) if 6<=nodes[i]<=7]
print("n=%d modulation peak to trough on [6,7]: %.3e"%(n,max(z)-min(z)))
