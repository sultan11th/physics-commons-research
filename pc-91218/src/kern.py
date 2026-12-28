"""exact facial kernel over Q(sqrt5) by computing mod p with both signs of sqrt5"""
import sys;sys.path.insert(0,sys.argv[1]);from ex3 import *
def isprime(n):
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
P=(1<<100)//60*60+1
while not isprime(P): P+=60
def gen(P):
    # element of order 60
    for g in range(2,100):
        z=pow(g,(P-1)//60,P)
        if pow(z,30,P)!=1 and pow(z,20,P)!=1 and pow(z,12,P)!=1: return z
z=gen(P);I4=pow(z,15,P);om=pow(z,20,P);z5=pow(z,12,P);r5p=(1+2*(z5+pow(z5,4,P)))%P;assert r5p*r5p%P==5
r3=(om-om*om)*pow(I4,-1,P)%P;assert r3*r3%P==3;inv=lambda a:pow(a,-1,P)
def strings():
    B=[np.eye(3,dtype=object).astype(object)];w=[1,om,om*om%P]
    B=[[[int(i==j) for i in range(3)] for j in range(3)]]+[[[w[(b*r*r+a*r)%3]*inv(r3)%P for r in range(3)] for a in range(3)] for b in range(3)]
    Bb=[[[int(i==j) for i in range(3)] for j in range(3)]]+[[[w[-(b*r*r+a*r)%3]*inv(r3)%P for r in range(3)] for a in range(3)] for b in range(3)]
    V=[];W=[]
    for j in itertools.product(range(3),repeat=4):
        for p in itertools.permutations(range(4)):
            if p not in [(0,1,2,3),(1,0,2,3),(1,2,3,0),(0,2,1,3),(3,1,2,0),(0,1,3,2)]: continue
            v=[[B[p[x]][j[p[x]]][r] for x in range(4)] for r in range(3)];u=[[Bb[p[x]][j[p[x]]][r] for x in range(4)] for r in range(3)]
            V+=[v,u];W+=[u,v]
    return np.array(V,object),np.array(W,object)
def evp(typ,cb,V,W):
    G=sum(W[:,r,:,None]*V[:,r,None,:] for r in range(3))%P;val={}
    eps=[(p,psgn(p)) for p in itertools.permutations(range(3))]
    def one(g):
        k,E=g;c=np.array([1]*len(V),object)
        for i in range(4):
            for j in range(4):
                for _ in range(E[4*i+j]): c=c*G[:,i,j]%P
        if typ==1: return (V[:,:,k]*c[:,None]%P)[:,:,None]
        a,b,tr=k;M=np.zeros((len(V),3,3),object);w=[W[:,:,j] for j in tr]
        for p,s in eps:
            if a<0 and b<0: M[:,p[0],p[1]]+=s*w[0][:,p[2]]
            elif a<0: M[:,p[0],:]+=(s*w[0][:,p[1]]*w[1][:,p[2]]%P)[:,None]*V[:,:,b]
            elif b<0: M[:,:,p[0]]+=(s*w[0][:,p[1]]*w[1][:,p[2]]%P)[:,None]*V[:,:,a]
            else: M+=(s*w[0][:,p[0]]*w[1][:,p[1]]%P*w[2][:,p[2]]%P)[:,None,None]*(V[:,:,a][:,:,None]*V[:,:,b][:,None,:])
        return M*c[:,None,None]%P
    out=[]
    for co in cb: out.append(sum(e*one(g) for e,g in co)%P)
    return out
def rref(M):
    M=[list(r) for r in M];r=0;piv=[]
    for c in range(len(M[0])):
        k=next((i for i in range(r,len(M)) if M[i][c]),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r];x=inv(M[r][c]);M[r]=[a*x%P for a in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: f=M[i][c];M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
        piv.append(c);r+=1
        if r==len(M): break
    return M[:r],piv
def ratrec(a):
    B=int((P//2)**.5);r0,r1,s0,s1=P,a%P,0,1
    while r1>B: q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
    return Fr(r1,s1)
def kernel(kind,typ,cb,order):
    V,W=strings();n=len(cb);X=evp(typ,cb,V,W);S=sum((V[:,:,x][:,:,None]*W[:,:,x][:,None,:]) for x in range(4))%P
    det=0
    for p,s in P3: det=det+s*S[:,0,p[0]]*S[:,1,p[1]]%P*S[:,2,p[2]]
    top=(det%P)==1;assert all((det%P==0)|top);rng=np.random.default_rng(5);res=[]
    for sg in (1,-1):
        L=(3+sg*r5p)*inv(2)%P;rows=[]
        for x in X:
            if kind=='F':
                Y=sum(S[:,:,k][:,:,None]*x[:,k][:,None,:] for k in range(3))-L*x;Y=np.where(top[:,None,None],Y,x)
            else: Y=sum(W[:,k,0][:,None,None]*x[:,k][:,None,:] for k in range(3))
            rows.append((Y%P).reshape(-1))
        C=np.array(rows,object).T[:, order];nr=n+12;Rn=rng.integers(1,1<<30,size=(nr,C.shape[0])).astype(object);res.append(rref((Rn@C)%P))
    (A,pa),(B,pb)=res;assert pa==pb,'pivots';fr=[j for j in range(n) if j not in pa];N=[[(Fr(0),Fr(0))]*len(fr) for _ in range(n)];h=0
    for b,f in enumerate(fr):
        N[order[f]][b]=(Fr(1),Fr(0))
        for a,j in enumerate(pa):
            x,y=-A[a][f]%P,-B[a][f]%P
            if x or y: q=(ratrec((x+y)*inv(2)%P),ratrec((x-y)*inv(2*r5p)%P));N[order[j]][b]=q;h=max(h,*[abs(t.numerator) for t in q],*[t.denominator for t in q])
    return N,h,len(pa)
def basis(i):
    kind,typ,c,s,sg=BL[i];cb=combos(typ,c,s,sg);V=samples(90,np.random.default_rng(8));X=evc(typ,cb,V)
    nz=[j for j in range(len(cb)) if np.linalg.norm(X[j])>1e-9];cb=[cb[j] for j in nz];X=X[nz]
    kp=indep(X,[sum(co[0][1][1])+(0 if typ==1 else len(co[0][1][0][2])) for co in cb]);return [cb[j] for j in kp]
def job(i):
    cb=basis(i);n=len(cb);N,h,r=kernel(BL[i][0],BL[i][1],cb,list(range(n))[::-1]);return i,n,r,h,N
if __name__=='__main__':
    t=time.time()
    with mp.get_context('fork').Pool(5) as p:
        for i,n,r,h,N in p.imap(job,range(5)): 
            Nf=np.array([[float(a)+float(b)*5**.5 for a,b in x] for x in N]);print(BL[i],'n',n,'codim',r,'height',h,'max|N| %.1f'%abs(Nf).max(),'dens',len({q.denominator for x in N for y in x for q in y}),'%.0fs'%(time.time()-t),flush=True)
