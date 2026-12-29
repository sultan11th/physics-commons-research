import math,sys
def ball(j): return {(a,i) for i in range(-j,j+1) for a in range(-(j-abs(i)),2+(j-abs(i)))}
def edges(S): return {(v,(v[0]+1,v[1])) for v in S if (v[0]+1,v[1]) in S}|{(v,(v[0],v[1]+1)) for v in S if (v[0],v[1]+1) in S}
def core(j):
    B=ball(j); B-={(-j,0),(j+1,0)}; return edges(B)
MM=40
def walks(j,mmax=MM):
    sh=core(j)-edges(ball(j-1)); n={}
    for a,b in sh: n[a]=n.get(a,0)+1; n[b]=n.get(b,0)+1
    cur={(0,0):1,(1,0):1}; out=[]
    for m in range(mmax):
        out.append(sum(c*n.get(z,0) for z,c in cur.items()))
        nx={}
        for (a,b),c in cur.items():
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                k=(a+d[0],b+d[1]); nx[k]=nx.get(k,0)+c
        cur=nx
    return out
WK={j:walks(j) for j in range(2,13)}
def sigma(j,b):
    h=.5-4*b; r=4*b/h
    if j in WK: return sum(w*b**m/h**(m+1) for m,w in enumerate(WK[j]))+8*r**MM/h/(1-r)
    return 8*r**(j-1)/h/(1-r)
def delta3(N,b):
    bp=b*N*N/(N*N-1); h=.5-4*b
    if N==2: op=1;h1=1;l2=3; 
    else:
        x=N*N/(2*(N*N-4)); op=2*(1-1/N) ; h1=3*x+.5
        dG=1+op; l2=.5*(x*(2*(dG+op)+2*(dG+1)+2*(dG+1))+.5*2*(dG+1))
    return 48*op*bp**3+bp*(12*b*bp*h1+4*l2*b*b/h)
def run(c,N,j0=3,J=30,K=400,pr=True):
    b=c/math.sqrt(N); pi=math.pi
    q={j0:4*pi*N*N*b*delta3(N,b)}
    for j in range(j0+1,J+1): q[j]=4*pi*N*N*b*b*sigma(j,b)
    eta={j:4*(16*j-4)*4**j*q[j] for j in q}
    # series f in z^(4j-1)
    import numpy as np
    f=np.zeros(K+1)
    def mul(a,b): return np.convolve(a,b)[:K+1]
    def powr(g,e):
        r=np.zeros(K+1); r[0]=1
        while e:
            if e&1: r=mul(r,g)
            g=mul(g,g); e>>=1
        return r
    for it in range(60):
        g=f.copy(); g[0]+=1; nf=np.zeros(K+1)
        p4=powr(g,16); cur=powr(g,16*j0-4)
        for j in range(j0,J+1):
            s=4*j-1
            if s<=K: nf[s:]+=eta[j]*cur[:K+1-s]
            cur=mul(cur,p4)
        if abs(nf-f).max()<1e-18: f=nf;break
        f=nf
    n=np.arange(K+1.); a=f.sum(); Vmin=16*j0-4
    I=np.where(n>=2,(n-2)**2/2,0)
    M11=(f*I).sum(); M12=(f*4*n).sum(); M21=(f*I*I).sum()/Vmin; M=np.array([[M11,M12],[M21,M11]])
    rho=max(abs(np.linalg.eigvals(M)))
    g=f.copy(); g[0]+=1
    G4=powr(g,4); u=np.array([(G4*n*n/2).sum(),(G4*(4+4*n)).sum()]); v=np.array([(1+a)**4,(1+a)**4-1])
    inv=np.linalg.inv(np.eye(2)-M)
    hh=2*((1+a)**8-1+u@inv@v)
    if pr: print('N',N,'c 1/%.0f'%(1/c),'d3/b^3 %.1f'%(delta3(N,b)/b**3),'q',['%.2e'%q[j] for j in range(j0,j0+4)],'eta3 %.4g a %.4g last %.1e'%(eta[j0],a,f[-1]),'rho %.3f'%rho,'M',M.round(4).tolist(),'C_hh %.3f'%hh,'N^2b %.5f'%(N*N*b))
    return rho,hh
if __name__=='__main__':
    print({j:WK[j][:j+3] for j in (2,3,4,5)})
    for c in (1/260,1/300,1/350,1/400):
        for N in (2,3,4,10): run(c,N)
