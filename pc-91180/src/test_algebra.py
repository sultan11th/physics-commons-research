# Test of the identities of the proof in a model where they hold exactly: n discrete directions mu_i (a symmetric Gauss rule)
# instead of all mu, exponentials in x, and A_p = sum_l a_l phi_l phi_l^T W. The proofs of Lemmas 1, 2, 3, 7 and of (6.2) use only
# the symmetry mu -> -mu, the row relations and partial integration in x, so they apply word for word to this model.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); bad=0; worst=dict(L1=0.,L2=0.,L3=0.,E62=0.,sl=9.)
def leg(n,x):
    P=np.ones((n,len(x))); P[1]=x
    for l in range(1,n-1): P[l+1]=((2*l+1)*x*P[l]-l*P[l-1])/(l+1)
    return P
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
    n=int(rng.choice([8,12,16])); mu,w=np.polynomial.legendre.leggauss(n); w=w/2; L=np.arange(n); Ph=leg(n,mu)*np.sqrt(2*L+1)[:,None]; R=lambda f:f[::-1]
    op=lambda a:(Ph.T*a)@(Ph*w); r=lambda t:1-leg(n,np.array([t]))[:,0]; pos=mu>0; ov=L%2==1
    # functions of x are sums of exponentials: a pair (C,k) means sum_j C[:,j] exp(-k_j x), and k=0 is a constant
    add=lambda *F:(np.hstack([f[0]*c for c,f in F]),np.concatenate([f[1] for c,f in F])); D=lambda f:(-f[0]*f[1],f[1]); ap=lambda M,f:(M@f[0],f[1]); tr=lambda f:f[0].sum(1); par=lambda f,s:((f[0]+s*R(f[0]))/2,f[1]); Rf=lambda f:(R(f[0]),f[1])
    def ip(f,g):          # <f,g>, constants must cancel in the products used
        s=f[1][:,None]+g[1][None,:]; c=np.einsum('i,ij,ik->jk',w,f[0],g[0]); z=s==0; assert np.all(abs(c[z])<1e-9); return np.sum(np.where(z,0,c/np.where(z,1,s)))
    def solve(a):         # bounded solution of mu h_x+A h=0, h(0)=mu on mu>0
        k,V=np.linalg.eig(op(a)/mu[:,None]); k,V=k.real,V.real; o=np.argsort(k); g=o[n//2+1:]; E=np.c_[np.ones(n),V[:,g]]; c=np.linalg.solve(E[pos],mu[pos]); return E*c,np.r_[0,k[g]]
    J=lambda h:np.sum(2*w[pos]*mu[pos]**2*((tr(h)-R(tr(h)))/2)[pos])
    mm=lambda a:op(np.where(ov&(a>0),1/np.where(a>0,a,1),0)); Mx=np.diag(mu)
    def F(a,u): d=ap(Mx,D(u)); return np.sum(2*w[pos]*mu[pos]*(mu-tr(u))[pos]**2)+ip(ap(op(a),u),u)+ip(ap(mm(a),d),d)
    t0,t,s=rng.uniform(-.9,.8),rng.uniform(-.9,.8),rng.uniform(.9,.9999); tau=10.**rng.uniform(-3,.5); W=rng.uniform(.7,1.4)
    a0,ar=r(t0),W*r(t); as_=tau*r(s)/(1-s); a=ar+as_; h=solve(a0); hp=solve(a); q=rng.uniform(.2,1)
    # Lemma 1 with a random even trial c+w
    f=(rng.normal(size=(n,3)),rng.uniform(.5,5,3)); u=add((1,par(h,1)),(1,par(f,1))); dd=add((1,u),(-1,par(hp,1))); m=ap(Mx,D(dd))
    e=F(a,u)-J(hp)-np.sum(2*w[pos]*mu[pos]*(tr(u)-tr(par(hp,1)))[pos]**2)-ip(ap(op(a),dd),dd)-ip(ap(mm(a),m),m); worst['L1']=max(worst['L1'],abs(e)/F(a,u))
    # Lemma 3
    worst['L3']=max(worst['L3'],abs(ip(ap(op(a),hp),Rf(hp))))
    # Lemma 2: e has trace 1 on mu>0, eps=exp(-x/mu) on mu>0
    eps=(np.diag(pos*1.)[:,pos],1/mu[pos]); m1=np.where(pos,mu*rng.uniform(.8,1.5,n)+.1,1.); en=(np.c_[np.diag(pos*1.)[:,pos],np.where(pos,0,rng.uniform(0,1,n))[:,None]],np.r_[1/m1[pos],2.])
    dl=add((1,en),(-1,eps)); wf=add((1,ap(Mx,D(en))),(1,en)); K=np.eye(n)-op(a0); ht=add((1,h),(-q,dl)); res=add((1,ap(Mx,D(ht))),(1,ap(op(a),ht))); ro=par(res,-1); dA=op(a-a0)
    e2=F(a,par(ht,1))-J(h)-ip(ap(dA,ht),Rf(ht))-q*q*ip(add((1,wf),(-1,ap(K,dl))),Rf(dl))-ip(ap(mm(a),ro),ro); worst['L2']=max(worst['L2'],abs(e2)/F(a,par(ht,1)))
    # (6.2) before the analytic estimates: chi rhat=:c is any function with r*=c+zeta, phi any odd function
    c=(rng.normal(size=(n,2))*.3,np.array([1.,3.])); rs=add((1,h),(q,eps)); ze=add((1,rs),(-1,c)); ph=par((rng.normal(size=(n,1)),np.array([1.5])),-1); As=op(as_); psi=add((1,par(en,1)),(-1,ph)); eo=add((1,par(en,-1)),(-1,ph))
    co=lambda f:np.array([np.sqrt(max(ip((np.outer(np.ones(n),Ph[l]*w@f[0]),f[1]),(np.outer(np.ones(n),Ph[l]*w@f[0]),f[1])),0)) if l else 0 for l in range(n)]); x,d=co(h),co(dl); B=np.abs(ar-a0)
    x[1]=0
    gp=add((1,ap(As,par(c,-1))),(-q,par(wf,-1)),(-q,ap(As,ph)),(q,ap(K,par(dl,-1))),(-q,ap(op(ar-a0),par(dl,-1)))); G=co(gp); al=np.where(ar>0,ar,1); od=ov; ev=~ov&(L>0); ip2=lambda f,g:ip(ap(As,f),g)
    Psi=np.sum((ar*x*x)[ev])+np.sum((a0**2*x*x/al)[od])-2*np.sum((a0*x*x)[ev]); d0=abs(ip((np.outer(np.ones(n),w@dl[0]),dl[1]),(np.outer(np.ones(n),w@dl[0]),dl[1])))
    Et=np.sum(B*(2*q*x*d+q*q*d*d))+np.sum((G**2/al)[od])+2*np.sum((B/al*x*G)[od])
    rhs=Psi+ip2(c,Rf(c))-2*q*ip2(eps,Rf(c))+ip2(par(ze,1),par(ze,1))+2*ip2(c,Rf(ze))-2*q*ip2(c,Rf(dl))-2*q*ip2(psi,ze)+q*q*(ip2(en,Rf(en))+ip2(eo,eo)+ip(wf,Rf(dl))+np.sum(np.abs(1-a0)*np.r_[0,d[1:]]**2)+d0)+Et
    lhs=F(a,par(ht,1))-J(h); worst['E62']=max(worst['E62'],(lhs-rhs)/(abs(lhs)+abs(rhs))); worst['sl']=min(worst['sl'],(rhs-lhs)/(abs(lhs)+abs(rhs)))
for k,txt in (('L1','Lemma 1, relative error of the identity'),('L2','Lemma 2, relative error of the identity'),('L3','Lemma 3, <A h,R h>')): ok=worst[k]<1e-7; bad+=not ok; print('ok  ' if ok else 'BAD ',txt,'%.1e'%worst[k])
ok=worst['E62']<1e-9; bad+=not ok; print('ok  ' if ok else 'BAD ','(6.2) before the estimates of its terms: largest (left-right)/(|left|+|right|) %.2e, must be <= 0. Smallest relative slack %.1e'%(worst['E62'],worst['sl']))
print('failures',bad); sys.exit(bad>0)
