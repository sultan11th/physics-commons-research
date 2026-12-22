# ---------------------------------------------------------------- floating-point consistency checks (not part of the proof)
def dense(beta,n,ring=False):
    P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
    H=np.zeros((2**n,2**n),complex)
    for i in range(n if ring else n-1):
        for p in P:
            o=np.eye(1)
            for j in range(n): o=np.kron(o,p if j in (i,(i+1)%n) else np.eye(2))
            H+=o/4
    w,U=np.linalg.eigh(H); return (U*np.exp(-beta*w))@U.conj().T
PAU=np.array([[[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def coeffs(M,n):
    X=M.reshape([2]*(2*n)).transpose([k for i in range(n) for k in (i,n+i)]).reshape([4]*n)
    T=PAU.conj().reshape(4,4)/2
    for i in range(n): X=np.moveaxis(np.tensordot(T,X,axes=(1,i)),0,i)
    return X.real
def oper(X):
    n=X.ndim; Y=X.astype(complex)
    for i in range(n): Y=np.moveaxis(np.tensordot(PAU.reshape(4,4).T,Y,axes=(1,i)),0,i)
    return Y.reshape([2]*(2*n)).transpose([2*i for i in range(n)]+[2*i+1 for i in range(n)]).reshape(2**n,2**n)
def min_ppt(M,n):
    T=M.reshape([2]*(2*n)); best=1e9
    for S in range(2**(n-1)):
        ax=list(range(2*n))
        for i in range(n):
            if S>>i&1: ax[i],ax[n+i]=ax[n+i],ax[i]
        best=min(best,np.linalg.eigvalsh(T.transpose(ax).reshape(2**n,2**n))[0])
    return best
def site_tensor(eta):
    T=np.zeros((7,4,7));T[0,0,0]=1
    for i in range(3):
        T[0,1+i,1+i]=T[1+i,1+i,0]=1;T[1+i,0,1+i]=eta
        for j in range(3):
            for k in range(3): T[1+i,1+k,4+j]+=eps(i,j,k);T[4+i,1+k,1+j]+=eps(j,i,k)
    return T
def ring_identity(beta,kap,z2,L):
    """Lemma 2 rebuilt by brute force: every bond subset, every run labelled string or remainder. Returns three residuals."""
    x=np.exp(beta);A=np.exp(-beta/4)*(3+x)/4;c=(x-1)/(x+3);T=site_tensor(1-kap*beta);W=np.r_[0,[-c]*3,[z2*c]*3];W1=W.copy();W1[0]=1
    X=[np.array(1.)]+[coeffs(dense(beta,n),n)/A**(n-1) for n in range(1,L+1)]
    one=np.array([1.,0,0,0]); full=2**L-1
    def runs(U):                                         # maximal cyclic runs of used bonds, bond i joins sites i and i+1
        return [(i,next(k for k in range(1,L) if not U>>((i+k)%L)&1)) for i in range(L) if U>>i&1 and not U>>((i-1)%L)&1]
    def place(parts):                                    # tensor product of (start site, operator), identity elsewhere
        op=np.array(1.);sites=[]
        for st,o in parts: op=np.multiply.outer(op,o);sites+=[(st+k)%L for k in range(o.ndim)]
        for s in range(L):
            if s not in sites: op=np.multiply.outer(op,one);sites.append(s)
        return np.moveaxis(op,list(range(L)),sites)
    def DX(V): return place([(i,X[m+1]) for i,m in runs(V)])
    # D of a run by the inclusion-exclusion definition on the ring, B of a run by direct contraction
    D={};B={}
    for m in range(1,L):
        U=2**m-1; d=sum((-1)**bin(U^V).count('1')*DX(V) for V in range(U+1)); D[m]=d[(slice(None),)*(m+1)+(0,)*(L-m-1)]
        v=T[0]
        for _ in range(m): v=np.tensordot(v*W,T,axes=(-1,0))
        B[m]=v[...,0]
    Xring=coeffs(dense(beta,L,True),L)/A**L
    Do=Xring+sum((-1)**(L-bin(V).count('1'))*DX(V) for V in range(full))
    v=T
    for _ in range(L-1): v=np.tensordot(v*W,T,axes=(-1,0))
    Bo=np.trace(v*W,axis1=0,axis2=L+1)
    C=Bo.copy();rods=0*C                                 # brute-force C_L and rod sum
    for U in range(full):
        rr=runs(U)
        for lab in range(2**len(rr)):
            op=place([(i,(D[m]-B[m]) if lab>>k&1 else B[m]) for k,(i,m) in enumerate(rr)])
            if any(lab>>k&1 and (L-1-i)%L<=m for k,(i,m) in enumerate(rr)): rods=rods+op
            else: C=C+op
    # the same two objects from the boundary operators and from (2.3)
    De={m:D[m]-B[m] for m in D}; CE=0*C
    for i in range(7):
        left=np.eye(7)[i]; Y=[None,np.tensordot(left,T,axes=(0,0))]
        for n in range(2,L):
            y=np.tensordot(Y[n-1]*W1,T,axes=(-1,0))
            for m in range(2,n): y[...,0]+=np.multiply.outer(Y[n-m-1][...,0],De[m]) if n-m-1>0 else left[0]*De[m]
            Y.append(y)
        for j in range(7): CE+=W1[i]*W1[j]*np.multiply.outer(Y[L-1][...,j],T[j,:,i])
    RE=0*C
    for m in range(2,L):
        for st in range(L-1-m,L): RE+=place([(st,De[m])]+([((st+m+1)%L,X[L-m-1])] if L-m-1 else []))
    return abs(C-CE).max(),abs(rods-RE).max(),abs(Xring-CE-RE-(Do-Bo)).max()
def moment_checks(b1,kap,z2,cert):
    """builds the measures V of (5.2) from the atoms with the orientation fixed in the proof, and those of (6.1); returns residuals"""
    P={k:float(F(v)) for k,v in cert['params'].items()}; x=np.exp(float(b1));c=float(up((expup(b1)-1)/(expup(b1)+3)));z=float(z2);S=PAU
    ez=np.array([0,0,1.]);worst=0.
    for key,(q,gq),(s,g),nu,RS in (('step2',(P['q'],P['gr']),(P['s2'],P['g2']),0.,0.),('step3',(P['s2'],P['g2']),(P['s'],P['g']),P['nu3'],P['RS3']),('steady',(P['s'],P['g']),(P['s'],P['g']),P['nu'],P['RS'])):
        RSb=2*RS/3
        for eta,atoms in zip((1-float(kap*b1),1.),cert[key]):
            for chi0 in (1,-1):
                amp={0:0.,1:0.};lst=[]
                for sg,pa,ps,v in atoms:
                    ca,sa=map(float,rat_angle(F(pa)));cp,sp=map(float,rat_angle(F(ps))); lst.append((sg,ca,sa,cp,sp,float(F(v)))); amp[sg]+=float(F(v))*sa*cp
                M0=np.zeros((2,2),complex);M1=np.zeros((3,2,2),complex);M2=M1.copy()
                for sg,ca,sa,cp,sp,v in lst:
                    chi=(1-2*sg)*chi0                    # chi_0=-1: exchange the labels chi and reflect delta
                    th=chi0*g+chi*z*s*q/gq; need=c/q*np.sqrt(1+th*th); kapa=np.arccos(min(1.,need/amp[sg]))
                    for d in (np.arctan(th)+kapa,np.arctan(th)-kapa):
                        for k in range(8):
                            u=np.array([np.cos(k*np.pi/4),np.sin(k*np.pi/4),0]);a=cp*u+sp*ez
                            w=-sa*(np.cos(d)*u+np.sin(d)*np.cross(u,ez))+ca*ez
                            V=v/16*(S[0]+np.tensordot(w,S[1:],axes=1)); M0+=V
                            M1+=q*a[:,None,None]*V;M2+=gq*chi*a[:,None,None]*V
                mass=sum(l[5] for l in lst); T0=mass*S[0]+s*(1-nu*RSb)*S[3]; E3=np.eye(3)
                T1=np.array([-c*(S[1+i]+eta*s*(i==2)*S[0]+chi0*g*np.tensordot(np.cross(E3[i],ez),S[1:],axes=1)) for i in range(3)])
                T2=np.array([z*c*s*np.tensordot(np.cross(ez,E3[i]),S[1:],axes=1) for i in range(3)])
                worst=max(worst,abs(M0-T0).max(),abs(M1-T1).max(),abs(M2-T2).max())
    # ring atoms of Lemma 8 at the corner (x,p,t), averaged over the 24 rotations of the cube (exact for these moments)
    q,g=P['q'],P['gr'];X=3*c/q;t=z*c*c/(q*g);p=3*c*c/q**2;m1=np.sqrt(2*(X-p)**2+36*t*t);th=np.arctan2(6*t,np.sqrt(2)*(X-p))
    R=[];import itertools
    for pm in itertools.permutations(range(3)):
        for sgn in itertools.product((1,-1),repeat=3):
            m=np.zeros((3,3))
            for i in range(3): m[i,pm[i]]=sgn[i]
            if np.linalg.det(m)>0: R.append(m)
    A0,B0=np.array([1.,0,0]),np.array([0,1.,0]); at=[]
    for chi in (1,-1): at.append((m1/2,A0,-chi,B0,chi,-np.cos(th)*(A0+B0)/np.sqrt(2)+chi*np.sin(th)*np.cross(A0,B0)))  # (mass,a,chi',a',chi,w)
    for ch1 in (1,-1):
        for ch in (1,-1): at.append((p/4,A0,ch1,A0,ch,-A0))
    mo={k:0 for k in ('a','b','xa','xb','ab','1ab','2ab','12ab')}
    for v,a,c1,b,c2,w in at:
        for r in R:
            a_,b_,w_=r@a,r@b,r@w; V=v/24*(S[0]+np.tensordot(w_,S[1:],axes=1)); ab=np.multiply.outer(np.outer(a_,b_),V)
            for k,val in (('a',np.multiply.outer(a_,V)),('b',np.multiply.outer(b_,V)),('xa',c2*np.multiply.outer(a_,V)),('xb',c1*np.multiply.outer(b_,V)),('ab',ab),('1ab',c1*ab),('2ab',c2*ab),('12ab',c1*c2*ab)): mo[k]=mo[k]+val
    ep=np.array([[[eps(i,j,k) for k in range(3)] for j in range(3)] for i in range(3)],float)
    sig=np.array([S[1+i] for i in range(3)]); cr=np.tensordot(ep,S[1:],axes=1)
    ring=max(abs(q*mo['a']+c*sig).max(),abs(q*mo['b']+c*sig).max(),abs(mo['xa']).max(),abs(mo['xb']).max(),abs(mo['12ab']).max(),
      abs(q*q*mo['ab']-c*c*np.multiply.outer(np.eye(3),S[0])).max(),abs(q*g*mo['1ab']+z*c*c*cr).max(),abs(q*g*mo['2ab']-z*c*c*cr).max())
    return worst,ring
def float_checks(b1,kap,z2,r,t,cert):
    P={k:float(F(v)) for k,v in cert['params'].items()}; ok=True; z=float(z2)
    rows=[]
    for beta in (float(b1)/2,float(b1)):
        x=np.exp(beta);A=np.exp(-beta/4)*(3+x)/4;c=(x-1)/(x+3);eta=1-float(kap)*beta;T=site_tensor(eta);W=np.r_[0,[-c]*3,[z*c]*3];W1=W.copy();W1[0]=1
        E=[None]+[coeffs(dense(beta,n),n)/A**(n-1) for n in range(1,8)];D={};base={}
        v=T[0]                                           # letters.., right index
        for m in range(1,7):
            v=np.tensordot(v*W,T,axes=(-1,0));base[m]=v[...,0]
            d=E[m+1]-np.multiply.outer(E[m],np.array([1.,0,0,0]))
            for k in range(1,m): d=d-np.multiply.outer(E[m-k],D[k])
            D[m]=d
        De={m:D[m]-base[m] for m in D}
        for m in range(3,7): ok&=abs(De[m]).sum()*A**m<=float(sum(r[m]))*(1+1e-9)
        rows.append("beta=%.3f: 1-norms m=3..6 "%beta+" ".join("%.3e"%(abs(De[m]).sum()*A**m) for m in range(3,7)))
        # boundary operators E_n[left field; right field] from the recursion, all indices kept
        def rec(left,N):
            Y=[None,np.tensordot(left,T,axes=(0,0))]
            for n in range(2,N+1):
                y=np.tensordot(Y[n-1]*W1,T,axes=(-1,0))
                for m in range(2,n):
                    y[...,0]+=np.multiply.outer(Y[n-m-1][...,0],De[m]) if n-m-1>0 else left[0]*De[m]
                Y.append(y)
            return Y
        Y=rec(np.eye(7)[0],6); ok&=all(abs(Y[n][...,0]-E[n]).max()<1e-12 for n in range(1,7))   # recursion gives exp(-beta H)
        rng=np.random.default_rng(1); worst=1e9
        for trial in range(6):
            u=rng.normal(size=(2,3));u/=np.linalg.norm(u,axis=1)[:,None];s1,s2=rng.choice([-1,1],2)
            for q0,g0,first in ((P['q'],P['gr'],(P['q'],P['gr'])),(0,0,(P['s'],P['g']))):
                Y=rec(np.r_[1,q0*u[0],s1*g0*u[0]],4)
                for n in range(1,5):
                    s,g=first if n==1 else (P['s2'],P['g2']) if n==2 and q0 else (P['s'],P['g'])
                    worst=min(worst,min_ppt(oper(Y[n]@np.r_[1,s*u[1],s2*g*u[1]]),n))
        led=ledger(F(int(c*10**12)+1,10**12),F(cert['params']['q']),F(cert['params']['s2']),F(cert['params']['s']),1-F(cert['params']['q']),t)['rho']
        wr=1e9; Y=rec(np.r_[1,P['q'],0,0,P['gr'],0,0],5)     # E_n[left;0]-rho_n E_{n-1}[left;0] x I
        for n in range(2,6): wr=min(wr,min_ppt(oper(Y[n][...,0]-float(led[n])*np.multiply.outer(Y[n-1][...,0],np.array([1.,0,0,0]))),n))
        ok&=wr>-1e-10; rows.append("   same for E_n - rho_n E_{n-1} x I, n<=5: %.4f"%wr)
        ok&=worst>-1e-10; rows.append("   smallest eigenvalue over partial transposes of boundary operators, n<=4: %.4f"%worst)
        # ring: closure of E_{L-1} + rods through site L + remainder = exp(-beta H_ring)
        for L in (4,5,6):
            full=coeffs(dense(beta,L,True),L)/A**L; tot=np.zeros([4]*L)
            yl=[rec(np.eye(7)[i],L-1)[L-1] for i in range(7)]
            for i in range(7):
                for j in range(7): tot+=W1[i]*W1[j]*np.multiply.outer(yl[i][...,j],T[j,:,i])
            for m in range(2,L):
                for start in range(L-1-m,L):              # rod on sites start..start+m (0-based, cyclic) containing site L-1
                    rest=L-m-1; op=np.multiply.outer(De[m],E[rest]) if rest else De[m]
                    tot+=np.moveaxis(op,list(range(L)),[(start+k)%L for k in range(L)])
            nr=abs(full-tot).sum(); ok&=nr*A**L<=float(t['ring'][L]); rows.append("   ring L=%d remainder %.3e, proved bound %.3e"%(L,nr*A**L,float(t['ring'][L])))
    for L in (4,5,6):
        res=ring_identity(float(b1),float(kap),z,L); ok&=max(res)<1e-12
        rows.append("ring decomposition (Lemma 2) L=%d, residuals against brute force: closure C_L %.1e, runs through site L %.1e, full identity %.1e"%((L,)+res))
    res=moment_checks(b1,kap,z2,cert); ok&=max(res)<1e-9
    rows.append("moment conditions rebuilt from atoms, residuals: chain (5.2) %.1e, ring (6.1) %.1e"%res)
    return ok,rows
# ---------------------------------------------------------------- main
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__)); cert=json.load(open(os.path.join(here,"certificate.json")))
    T0=time.time(); b1=F(cert['beta1']); kap,z2,MM=F(1,2),F(1,3),10; res={}
    print(f"beta_1 = {b1}, eta = 1-beta/2, chirality weight 1/3, exact range m <= {MM}")
    r=rbounds(b1,kap,z2,MM,log=print)
    res[1]=all(r[m][0]>0 for m in range(2,MM+1)) and sum(r[3])<F(1,300) and sum(r[MM])<F(2,10**7)
    print("CLAIM 1: "+("PASS" if res[1] else "FAIL")+f" remainder 1-norms bounded exactly for all beta in [0,{b1}], m=2..{MM} [{time.time()-T0:.0f}s]")
    t=tails(b1,z2,r,MM); res[2]=t['mu']<F(1,3) and t['nu']<F(1,4)
    print(f"  growth rates mu={float(t['mu'])}, nu={float(t['nu']):.4f}, r_11<={float(t['rI'][11]):.2e}, ring remainder L=4: {float(t['ring'][4]):.3e}, L=6: {float(t['ring'][6]):.3e}")
    print("CLAIM 2: "+("PASS" if res[2] else "FAIL")+" tail bounds for all m>10 and all ring lengths, rate mu<1/3")
    out=criterion(b1,kap,z2,r,MM,cert)
    open_ok=out is not None and all(out[k] is True or out[k]>=0 for k in ('start','step n=2','step n=3','steady step'))
    res[3]=open_ok; print("CLAIM 3: "+("PASS" if res[3] else "FAIL")+f" induction closes: every open chain is fully separable for 0<=beta<={b1}")
    res[4]=out is not None and out['ring']>=0
    print("CLAIM 4: "+("PASS" if res[4] else "FAIL")+f" ring inequality holds for every L>=4: every ring is fully separable for 0<=beta<={b1}")
    quiet=lambda *a:None
    bad=json.loads(json.dumps(cert)); at=bad['steady'][0][0]; at[3]=str(F(at[3])*F(99,100))
    c1=criterion(b1,kap,z2,r,MM,bad,quiet) is None
    c2=criterion(F(9,20),kap,z2,r,MM,cert,quiet) is None       # even with the smaller remainders of beta_1
    c3=criterion(b1,kap,z2,{**r,**rbounds(b1,kap,-z2,6)},MM,cert,quiet) is None
    def spin2(beta):                                      # separable states of four spins satisfy <S_tot^2> >= 2
        R=dense(beta,4,True); C=coeffs(R,4); v=3.0        # <S_tot^2> = 3L/4 + (1/2) sum_{i<j} <s_i.s_j>
        for i in range(4):
            for j in range(i): v+=sum(C[tuple(a if k in (i,j) else 0 for k in range(4))] for a in (1,2,3))/C[0,0,0,0]/2
        return v
    m7,m4=spin2(0.70),spin2(float(b1)); c4=m7<2<m4
    print(f"  negative controls rejected: altered atom {c1}, beta=0.45 {c2}, wrong chirality sign {c3}, four-site ring <S_tot^2> = {m4:.4f} at beta_1, {m7:.4f} at 0.70 (entangled below 2)")
    fo,rows=float_checks(b1,kap,z2,r,t,cert)
    for x in rows: print("  "+x)
    if not fo: print('  a floating-point check failed')
    res[5]=c1 and c2 and c3 and c4 and bool(fo)
    print("CLAIM 5: "+("PASS" if res[5] else "FAIL")+" consistency check only, not part of the proof: floating-point comparison with exact diagonalisation, and negative controls")
    print(f"total {time.time()-T0:.0f}s"); sys.exit(0 if all(res.values()) else 1)
