import numpy as np
# crude two-variable reduction: if L01<P00 and L10<P00 then B1<be, A1<al, and we want P11(al,be)>=P00
for v in (.5,.505,.51):
    g=1/(1-v*v);res=[]
    for d in (1e-3,3e-4,1e-4,1e-5,1e-6,1e-8):
        u0=np.sqrt(np.log(1/d));x=np.linspace(u0,u0+10,2001);u,w=np.meshgrid(x,x)
        ea=np.exp(-g*np.maximum(w-v*u,0)**2);eb=np.exp(-g*np.maximum(u-v*w,0)**2)
        with np.errstate(all='ignore'):
            be=v*u+np.sqrt(-np.log(1-ea)/g);al=v*w+np.sqrt(-np.log(1-eb)/g)
        # complement: C(be) upper bound of C given B1<be is sqrt(ln2) ; keep
        L=np.sqrt(np.log(2));ok=(w<2*v*u+L)&(u<2*v*w+L)
        z=(u*u+w*w-2*v*u*w)-(al*al+be*be+2*v*al*be)
        z=np.where(ok,np.nan_to_num(z,nan=-9,neginf=-9),9);k=np.unravel_index(z.argmin(),z.shape)
        res.append("%.0e:%.3f@(%.2f,%.2f)"%(d,z.min(),u[k],w[k]))
    print(v,*res)
print("region max(u,w)>=W")
for v in (.5,.505,.51):
    g=1/(1-v*v);res=[];L=np.sqrt(np.log(2))
    x=np.linspace(L,14,3001);u,w=np.meshgrid(x,x)
    ea=np.exp(-g*np.maximum(w-v*u,0)**2);eb=np.exp(-g*np.maximum(u-v*w,0)**2)
    with np.errstate(all='ignore'):
        be=v*u+np.sqrt(-np.log(1-ea)/g);al=v*w+np.sqrt(-np.log(1-eb)/g)
    ok=(w<2*v*u+L)&(u<2*v*w+L)
    z0=(u*u+w*w-2*v*u*w)-(al*al+be*be+2*v*al*be)
    z0=np.where(ok,np.nan_to_num(z0,nan=-9,neginf=-9),9)
    for W in (3,3.2,3.4,3.7,4,4.3,4.6,5):
        z=np.where(np.maximum(u,w)>=W,z0,9);k=np.unravel_index(z.argmin(),z.shape)
        res.append("%.1f(%.0e):%.3f@(%.2f,%.2f)"%(W,np.exp(-W*W),z.min(),u[k],w[k]))
    print(v,*res)
