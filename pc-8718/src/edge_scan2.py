import numpy as np
L=np.sqrt(np.log(2))
for v in (.5,.51,.52):
    g=1/(1-v*v)
    z=np.concatenate([np.linspace(L,5,130),np.linspace(5.1,12,40)])
    comp=np.sqrt(-np.log1p(-np.exp(-z*z)))
    for d in (.05,.02,.01,.003,.001,1e-4):
        u0=np.sqrt(np.log(1/d));best=9;bb=None
        for u in np.linspace(u0,u0+6,61):
            for w in np.linspace(u0,u0+6,61):
                if w<u: continue
                la=np.maximum(-g*(comp+v*u)**2,np.log(np.maximum(-np.expm1(-g*np.maximum(z-v*u,0)**2),1e-300)))-u*u
                lb=np.maximum(-g*(comp+v*w)**2,np.log(np.maximum(-np.expm1(-g*np.maximum(z-v*w,0)**2),1e-300)))-w*w
                p00=-max(u*u+g*max(w-v*u,0)**2, w*w+g*max(u-v*w,0)**2)
                A,B=z[:,None],z[None,:]
                p11=-g*(A*A+B*B+2*v*A*B)
                r=np.exp(np.minimum(la-p00,50))[None,:]+np.exp(np.minimum(lb-p00,50))[:,None]+np.exp(np.minimum(p11-p00,50))
                if r.min()<best: best=r.min();k=np.unravel_index(r.argmin(),r.shape);bb=(u,w,z[k[0]],z[k[1]])
        print(v,d,"min ratio %.4f at u,w,A1,B1="%best,np.round(bb,2),flush=True)
