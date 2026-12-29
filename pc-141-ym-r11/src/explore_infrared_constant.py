import numpy as np
def kap(k):
    c=np.abs(np.cos(k/2)); 
    with np.errstate(divide='ignore'): return np.where(c<=.5,1.,1/(4*c*(1-c)))
n=200000; k0=(np.arange(n)+.5)*np.pi/n; K0=np.sort(kap(k0)); cs=np.concatenate([[0],np.cumsum(K0)])
def I(v): # mean over k0 of min(kap(k0),v)
    i=np.searchsorted(K0,v); return (cs[i]+(n-i)*v)/n
for N in (2,3,4,5,6,7,8,12,16,32,64,128,256,1024):
    f=N/(N-1) if N>2 else 1.
    kj=np.concatenate([[1e300],f*kap(2*np.pi*np.arange(1,N)/N)])
    A=np.minimum.outer(kj,kj).ravel()[1:]; G=I(A).sum()/N**2
    ax=2*I(kj[1:]).sum()/N**2
    x=np.log(1+2/G)/2
    out=[]
    for c in (2.25,2.5,3):
        b=c*N; M=((1+2/b)**N-1)/8; m=.25-M*G; out.append((c,round(M,4),round(m,4),round(M/m,3) if m>0 else None, round((1-M/m/N/N),4) if m>0 else None))
    print(N,'G %.4f axis %.4f'%(G,ax),out)
m=2000;k=(np.arange(m)+.5)*np.pi/m;kk=kap(k);print('Ginf',I(np.minimum.outer(kk,kk).ravel()).mean())
