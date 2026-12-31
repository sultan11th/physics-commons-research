# Exact checks of the lemmas of proof.md. Run from out/: python3 -I src/lemma_checks.py verify.py
import sys,random
exec(compile(open(sys.argv[1]).read().split('def main')[0],'v','exec'))
rg=random.Random(5); one=F(1)
def cau(X,Y): return inverse_and_det([[1/(1+x*y) for y in Y] for x in X],one)[1] if X else one
bad=0
for n in range(2,8):
  for ale in (0,1):
    if ale and n<3: continue
    m=n-3 if ale else n-2; N=n+m
    for t in range(4):
        rho,z,mu,p,r=rational_point(rg,N); y=[x/rho for x in mu]; zi,ph=p[:n],p[n:]; h,D=h_D(zi,ph,one)
        C=rand_C(rg,n,1 if t==3 else 0); sg=[(1+c)/(1-c) for c in C]; be=rat(rg)*rg.choice([1,-1])
        al=[(1 if ale else -be)*s*a/d for s,a,d in zip(sg,h,D)]
        CC=C+[one]*m; A=[[(1-CC[i]*CC[j])/(1+y[i]*y[j]) for j in range(N)] for i in range(N)]
        S=lambda j: sum(al[k]*(y[k]**j-(-1/y[k])**j*y[k]**2)/(1+y[k]**2) for k in range(n))
        Rr=sum(a*b for a,b in zip(al,r)); T=rho*sum(a/b for a,b in zip(al,r)); Z=sum(a*(z-q)/b for a,q,b in zip(al,zi,r)); Q=sum(a*(z-q)*b for a,q,b in zip(al,zi,r)); L=T*T+Z*Z
        chk=[S(0)==Z,S(1)==T,S(2)==-Z,S(3)==2*Rr/rho-T,S(-1)==2*Rr/rho-T,S(4)==Z-4*Q/rho**2,S(-2)==4*Q/rho**2-Z]
        dA=inverse_and_det(A,one)[1]; pc=prod((1-c)**2 for c in C)
        if not ale:
            J=[y[0]]+y[n:]; K=y[1:n]
            chk.append(dA==pc*(-1)**(n-1)*(D[0]/(2*be*h[0]))**2*cau(J,K)**2*L)
        else:
            Jm=[y[0]]+y[n:]; K=y[2:n]; Om=Rr*(Rr*T/rho-L)
            c=F(1,4)*cau(Jm,K)**2*prod((y[1]-y[i])/(1+y[1]*y[i]) for i in range(N) if i!=1)/(1+y[1]**2)
            chk.append(dA==pc*c*r[1]*D[0]**2*D[1]/(h[0]**2*h[1]*(zi[0]-zi[1])**2)*Om)
        if not all(chk): bad+=1; print(n,ale,t,chk)
print('lemma failures',bad)
# Displayed formulas inside the proofs of Theorems 1 and 3: polynomials X, Y are built from K^-1 or A^-1 and compared.
def pmul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,q in enumerate(b): r[i+j]+=x*q
    return r
def pdiv(a,b):                                             # exact division, coefficients from low to high
    a=a[:]; q=[F(0)]*(len(a)-len(b)+1)
    for i in reversed(range(len(q))):
        q[i]=a[i+len(b)-1]/b[-1]
        for j,x in enumerate(b): a[i+j]-=q[i]*x
    assert all(x==0 for x in a); return q
bad2=0; count=0; sing=0
for n in range(2,8):
  for ale in (0,1):
    if ale and n<3: continue
    m=n-3 if ale else n-2; N=n+m
    for t in range(4):
        rho,z,mu,p,r=rational_point(rg,N); y=[x/rho for x in mu]; zi,ph=p[:n],p[n:]; h,D=h_D(zi,ph,one)
        minus=min(t,n-1) if t<3 else 0; C=rand_C(rg,n,minus)+[one]*m; be=F(0) if ale else rat(rg)*rg.choice([1,-1])
        al=[(1 if ale else -be)*(1+C[k])/(1-C[k])*h[k]/D[k] for k in range(n)]
        M=[[((1-C[i]*C[j]) if ale else (1+C[i]*C[j]*y[i]*y[j]))/(1+y[i]*y[j]) for j in range(N)] for i in range(N)]
        try: I,det=inverse_and_det(M,one)
        except ZeroDivisionError:                          # allowed only where W L = 0 (Lemma 6)
            Rr=sum(a*b for a,b in zip(al,r)); WL=(be+Rr)*(be*sum(a/b for a,b in zip(al,r))+sum(al[i]*al[j]*(zi[i]-zi[j])**2/(r[i]*r[j]) for i in range(n) for j in range(i)))
            count+=1; sing+=1; bad2+=WL!=0; continue
        rhs=[C[i]/y[i] if ale else C[i] for i in range(N)]
        x=[sum(I[i][j]*rhs[j] for j in range(N)) for i in range(N)]
        def part(l): return prod_poly([[one,y[i]] for i in range(N) if i!=l])
        def prod_poly(L):
            r_=[one]
            for q in L: r_=pmul(r_,q)
            return r_
        phi=[F(0)]*N; psi=[F(0)]*N; Pi=prod_poly([[one,q] for q in y])
        for l in range(N):
            q=part(l)
            for i in range(N): phi[i]+=x[l]*q[i]; psi[i]+=C[l]*(one if ale else y[l])*x[l]*q[i]
        U=[F(0)]+phi if ale else phi+[F(0)]; V=[a+(b if ale else -b) for a,b in zip(Pi,[F(0)]+psi)]
        X=[b-a for a,b in zip(U,V)]; Y=[b+a for a,b in zip(U,V)]
        H=prod_poly([[-one,1/q-q,one] for q in y[n:]]); X0=pdiv(X,H)
        R=sum(a*b for a,b in zip(al,r)); T=rho*sum(a/b for a,b in zip(al,r)); Z=sum(a*(z-q)/b for a,q,b in zip(al,zi,r))
        Q=sum(a*(z-q)*b for a,q,b in zip(al,zi,r)); L=T*T+Z*Z; w=-be-R; W=w*(1+w*T/(rho*L)); s0=sum(ph)-sum(zi)
        aa=2*be*z+Q-w*w*Z/L                                       # k1=1
        if not ale:
            x0,x1,x2=X0; d=x0-x2
            c=[d*Z+x1*T==0, d*T-x1*Z==2*x2*w/rho, d==2*x2*w*T/(rho*L), x1==-2*x2*w*Z/(rho*L),
               V[0]==1==(-1)**(n+1)*w*(x0+x2)/(2*be)==(-1)**(n+1)*x2*W/be, V[N]==x2,
               Y[0]==(-1)**n*(R*x0-x2*w)/be, U[N-1]==x2/(be*rho)*(aa+be*s0)]
        else:
            x0,x1,x2,x3=X0; b=x1-x3; cc=x2-x0; Rp=2*R/rho
            c=[b*Z+cc*T==-Rp*x0, b*T-cc*Z==-Rp*x3, 4*x0/rho**2==4*x0*Q/rho**2+Rp*(b+2*x3), x0*(1-aa)==-x3*rho*W,
               x0==(-1)**(n+1), V[0]==1, X[N]==x3, Y[N]==-x0*rho*W-x3*aa, V[N]==(x3*(1-aa)-x0*rho*W)/2, U[N]==(-x3*(1+aa)-x0*rho*W)/2]
        count+=1
        if not all(c): bad2+=1; print(n,ale,t,c)
print('displayed formulas: failures',bad2,'of',count,'(singular matrices with W L = 0:',sing,')')
# Determinant part of the proof of Theorem 3: formula (24), the coefficient of sigma_1^2 sigma_2, and the product identity after it.
bad3=0; count3=0
def det(M): return inverse_and_det(M,one)[1] if M else one
def minors(B):                                              # signed minors, cofactor signs of a column added at the end
    q=len(B); return [(-1)**(j+q-1)*det([B[i] for i in range(q) if i!=j]) if q>1 else one for j in range(q)]
for n in range(3,8):
    for t in range(4):
        m=n-3; N=2*n-3; rho,z,mu,p,r=rational_point(rg,N); y=[x/rho for x in mu]; zi,ph=p[:n],p[n:]; h,D=h_D(zi,ph,one)
        J=[0]+list(range(n,N))+[1]; K0=list(range(2,n)); g=lambda i,j:1/(1+y[i]*y[j])
        def hatA(s1,s2):
            sg=[s1,s2]+[F(0)]*(n-2)
            return [[(sg[i]+sg[j])/2*g(i,j) if i<n and j<n else (g(i,j) if min(i,j)<n else F(0)) for j in range(N)] for i in range(N)]
        def d(s1,s2):
            try: return det(hatA(F(s1),F(s2)))
            except ZeroDivisionError: return F(0)
        M=hatA(F(3),F(5)); B=[[M[i][k] for k in K0] for i in J]; pi=minors(B); cs=minors([[g(i,k) for k in K0] for i in J])
        full=(-1)**(n-2)*sum(pi[a]*M[J[a]][J[b]]*pi[b] for a in range(len(J)) for b in range(len(J)))
        # d = u s1^2 s2 + v s1 s2^2
        u=(4*d(1,1)-d(1,2))/2; v=d(1,1)-u
        cc=F(1,4)*cs[-1]**2*prod((y[1]-y[i])/(1+y[1]*y[i]) for i in range(N) if i!=1)/(1+y[1]**2)
        rhs=h[0]**2*h[1]/(D[0]**2*D[1])*(zi[0]-zi[1])**2/r[1]
        allR=prod((1+y[i]*y[j])**2 for i in range(N) for j in range(i))
        vK=prod((zi[k]-zi[l])**2 for k in range(2,n) for l in range(2,k))
        lhs=4*cc*allR; PiY=prod(y)
        c=[full==d(3,5), d(3,5)==u*45+v*75, u==cc,
           lhs==(2/rho)**(2*(n-2)**2-1)*PiY**(2*n-5)/r[1]*vand2(ph,one)*h[0]**2*vK*h[1]*D[1],
           D[0]**2*D[1]**2*vK/(zi[0]-zi[1])**2==vand2(zi,one), rhs!=0]
        count3+=1
        if not all(c): bad3+=1; print(n,t,c)
print('determinant part of Theorem 3: failures',bad3,'of',count3)
sys.exit(1 if bad or bad2 or bad3 else 0)
