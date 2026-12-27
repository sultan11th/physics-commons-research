"""Independent float test of the inequalities of Section 1 of proof.md at random parameters. Shares no code with verify.py except the final comparison of rho.
usage: test_part1.py VERIFY_DIR SEED COUNT"""
import sys, numpy as np
sys.path.insert(0,sys.argv[1]); import verify as V
pi=np.pi; J=4; rng=np.random.default_rng(int(sys.argv[2])); n=np.arange(1,40)[:,None]; bad=[]; tight={}
def note(k,lhs,rhs):
    m=float(np.max(lhs/rhs)); tight[k]=max(tight.get(k,-9),m)
    if m>1+1e-9: bad.append((k,m))
for it in range(int(sys.argv[3])):
    tau=float(np.exp(rng.uniform(np.log(.1),np.log(1.5)))); h=rng.uniform(8,16); x=rng.uniform(.01,.49); q=np.exp(-pi*tau); H=np.sqrt(h/pi); G=np.exp(-h); sg=np.sin(2*pi*x); qn=q**(n[:,0]**2.)
    th=lambda v,j=0:(1. if j==0 else 0)+2*np.tensordot(qn*(2*pi*n[:,0])**j,[np.cos,lambda z:-np.sin(z),lambda z:-np.cos(z)][j](2*pi*n[:,0].reshape((-1,)+(1,)*np.ndim(v))*v),1)
    S=lambda a:(n[:,0]**a*qn).sum(); T0=1+2*S(0); B={j:2*(2*pi)**j*S(j) for j in (1,2,3,4)}; A2,A4=4*pi*S(2),4*pi*S(4); M=160
    u=((np.arange(M)+.5)/M/2)[:,None]; v=(np.arange(2*M)+.5)/(2*M)-.5; ks=range(-4,5); g=lambda w:np.exp(-h*w*w)
    def all_(x):
        D=sum(g(k)*th(k*x) for k in ks); D1=sum(k*g(k)*th(k*x,1) for k in ks); D2=sum(k*k*g(k)*th(k*x,2) for k in ks)
        p=sum(g(u+k)*th(v-k*x) for k in ks); N=D1+sum(k*g(u+k)*th(v-k*x,1) for k in ks if k); Nx=D2-sum(k*k*g(u+k)*th(v-k*x,2) for k in ks if k)
        N1=2*G*th(x,1)+g(u+1)*th(v-x,1)-g(u-1)*th(v+x,1); N1x=2*G*th(x,2)-g(u+1)*th(v-x,2)-g(u-1)*th(v+x,2); R2=sum(k*k*(g(k)*th(k*x,2)-g(u+k)*th(v-k*x,2)) for k in ks if abs(k)>1); return D,D1,p,N,Nx,N1,N1x,R2    # R2 is Nx-N1x summed directly, a subtraction would lose all digits
    D,D1,p,N,Nx,N1,N1x,R2=all_(x); l=D-p; l0=T0-g(u)*th(v); th0=g(u)*th(v)/T0; W=th0**(J+1)/l0; U=u[:,0]
    s=[sum(j**a*(g(j-U)+g(j)) for j in range(1,6)) for a in range(5)]; z=[sum(j**a*(g(j-U)+g(j)) for j in range(2,6)) for a in range(5)]
    al=4*(1-np.exp(-h/4))*T0; be=16*q*g(U); den=T0*(1-g(U)); tay=lambda a,b,c,d,e,f:.5*(4*h*h*c*d/al+2*h*b*e/np.sqrt(al*be)+a*f/be)
    rd=np.minimum(tay(s[0],s[1],s[2],T0,B[1],B[2]),s[0]*T0/den); rN=np.minimum(tay(s[1],s[2],s[3],B[1],B[2],B[3]),2*B[1]*s[1]/den); rNx=np.minimum(tay(s[2],s[3],s[4],B[2],B[3],B[4]),2*B[2]*s[2]/den); r2=np.minimum(tay(z[2],z[3],z[4],B[2],B[3],B[4]),2*B[2]*z[2]/den)
    for k,a,b in (('r_d',l-l0,rd),('r_N',N,rN),('r_Nx',Nx,rNx),('r_2',R2,r2)): note(k,(abs(a)/l0).max(1),b)
    note('Nx-N1x against its direct sum',np.array(abs(Nx-N1x-R2).max()),np.array(1e-13*(1+B[2])))
    note('lambda0 lower bound',(al*u*u+be[:,None]*v*v),l0)
    P=g(U)+s[0]; ie=1/(1-rd); I=rNx*ie*((J+1)*P**J*s[0]+g(U)**(J+1)*rd)+r2*g(U)**(J+1)+rN*ie*((J+1)*P**J*s[1]*B[1]/T0*(1+P)+P**(J+1)*rN*ie)
    if (rd<1).all():
        P1=p/D; P1x=-(N-D1)/D-p*D1/D**2; Ep=Nx*P1**(J+1)/l+(J+1)*N*P1**J*P1x/l-N**2*P1**(J+1)/l**2-N1x*W; note('E derivative',abs(Ep).max(1),I)
        e=2*(N*P1**(J+1)/l-N1*W).mean()*.5; note('E',np.array(abs(e)),sg/4*I.mean())
    r0=2*G*A4*(2*g(U)**(J+1)/(den+4*q*g(U))).mean(); note('main part of R',np.array(-(N1*W).mean()),np.array(sg*r0))
    f=(N/l).mean(); mu=4*pi*sum((-1)**(k-1)*k*k*q**(2.*k*k) for k in range(1,30)); note('mu lower bound',V.mu_low(np.array(tau),np.array(tau)),np.array(mu)); L=float(V.mu_low(np.array(tau),np.array(tau)))*np.exp(-h/2)/(np.sqrt(2)*H*(T0*(1+2.001*G))**2)
    w=lambda i:np.exp(-2*(h-1))*2/np.e*(1+np.sqrt(2*pi*i))**(i-1)
    rho=(2*A2*(G+4*G**4)/T0*(1+J/(H*T0))+A2/(np.sqrt(2)*H*T0**2)*sum(j*j*np.exp(-h*j*j/2) for j in (2,3,4))+sum(A2/(np.sqrt(i)*H*T0)*w(i) for i in range(3,J+2))+r0+I.mean()/4)/L if (rd<1).all() else np.inf
    c=V.part1_ratio(np.array([h]),np.array([T0]),np.array([T0]),[np.array([S(a)]) for a in range(5)],np.array([q]),V.mu_low(np.array([tau]),np.array([tau])))[0]
    if np.isfinite(c): note('rho pointwise / rho in verify.py',np.array(rho),np.array(c)); note('F_x lower bound',np.array(sg*L*(1-rho)),np.array(abs(f)) if f>0 or rho<1 else np.array(sg*L*abs(1-rho)))
    if rho<1 and f<=0: bad.append(('sign',f))
print('instances',sys.argv[3],'violations',len(bad),bad[:4]); print('largest ratio left/right:',{k:round(v,3) for k,v in tight.items()})
