import numpy as np, itertools, sys, time
sz=np.array([[1,0],[0,-1]],complex);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]])
T1=-(sz+1j*sx)/2;T2=-(sz+1j*sy)/2
def eA(L):
    k=2*np.pi*np.arange(L)/L;c=np.cos(k);return -np.sqrt(1+2*np.outer(1-c,1-c)).mean()
e=eA(400);t=np.pi*abs(e)/4;U=4;V=2*t+1;J=8.
def ham(L,torus):
    n=L*L;hc=np.zeros((2*n,2*n),complex);hd=np.zeros((2*n,2*n))
    I=lambda a,b:(a%L)*L+b%L
    bonds=[]
    for a in range(L):
        for b in range(L):
            x=I(a,b);hc[2*x:2*x+2,2*x:2*x+2]+=sz
            hd[2*x,2*x+1]-=t;hd[2*x+1,2*x]-=t
            y=I(a+1,b);hc[2*x:2*x+2,2*y:2*y+2]+=T1;hc[2*y:2*y+2,2*x:2*x+2]+=T1.conj().T;bonds.append((x,y,0))
            if torus or b<L-1:
                y=I(a,b+1);hc[2*x:2*x+2,2*y:2*y+2]+=T2;hc[2*y:2*y+2,2*x:2*x+2]+=T2.conj().T
                hd[2*x+1,2*y]+=t;hd[2*y,2*x+1]+=t;bonds.append((x,y,1))
    return hc,hd,bonds
def lnZ(h,b):
    w=np.linalg.eigvalsh(h);return np.logaddexp(0,-b*w).sum(-1)
if __name__=="__main__":
    print("eA",e,"t",t,"C",2+2*t+t*(1-2/np.pi),"pit/3",np.pi*t/3)
    for L in (3,4,5,6,8): print(L,L*L*(eA(L)-e))
    t0=time.time()
    for L in (3,4):
        hc,hd,bonds=ham(L,False);n=L*L
        S=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(float) # 1=B
        S2=np.repeat(S,2,axis=1)
        def many(h,D):
            out=[]
            for i in range(0,len(D),4096):
                d=D[i:i+4096];M=np.broadcast_to(h,(len(d),)+h.shape).copy();idx=np.arange(2*n);M[:,idx,idx]+=d
                out.append(np.linalg.eigvalsh(M))
            return np.concatenate(out)
        wc=many(hc,U*S2);wd=many(hd,V*(1-S2));W=sum(np.abs(S[:,x]-S[:,y]) for x,y,_ in bonds)
        for b in (0.5,1,2,5,10,30):
            lz=np.logaddexp(0,-b*wc).sum(1)+np.logaddexp(0,-b*wd).sum(1)+3*(S.sum(1)*np.log(2)+(n-S.sum(1))*np.log1p(np.exp(-b*V)))-b*J*W
            p=np.exp(lz-lz.max());p/=p.sum()
            # flip inequality
            nb=[[] for _ in range(n)]
            for x,y,v in bonds: nb[x].append((y,v));nb[y].append((x,v))
            worst=-1e9;C=2+2*t+t*(1-2/np.pi);kap=3*np.log(2)-7*np.log1p(np.exp(-b));cnt=0
            for s in range(2**n):
                rem=(~s)&(2**n-1)
                while rem:
                    r=(rem&-rem).bit_length()-1;D=1<<r;st=[r];w=0
                    while st:
                        x=st.pop()
                        for y,_ in nb[x]:
                            if s>>y&1: w+=1
                            elif not D>>y&1: D|=1<<y;st.append(y)
                    rem&=~D
                    F=sum(all(D>>(a*L+q)&1 for q in range(L)) for a in range(L))
                    rhs=-b*(J-C)*w+b*t*(1-2/np.pi)*F-kap*bin(D).count("1")
                    worst=max(worst,lz[s]-lz[s|D]-rhs);cnt+=1
            print("L",L,"b",b,"P(tau_0=0)",(p*(1-S[:,0])).sum(),"P(allB)",p[-1],"P(allA)",p[0],"flip lhs-rhs max",worst,cnt,round(time.time()-t0,1),flush=True)
