# Floating point finite element check of the four half-chain forms and of A (independent of verify.py). usage: python3 -I fe_check.py N
import numpy as np, sys
from scipy.optimize import brentq, fsolve
from scipy.integrate import quad
from scipy.linalg import null_space, eigh
d=lambda a,t: np.sqrt(1-a*np.sin(t)**2)
fb=lambda m: np.pi-np.arcsin(1/np.sqrt(2*m))
m=brentq(lambda m: quad(lambda t:(1-2*m*np.sin(t)**2)/d(m,t),0,fb(m),epsabs=1e-13)[0],.67,.95,xtol=1e-14)
h=brentq(lambda a: quad(lambda t:np.cos(2*t)/d(a,t),-np.pi/4,5*np.pi/4,epsabs=1e-13)[0],.3,.99,xtol=1e-14)
b=fb(m);C=np.sqrt((2-h)/(2*m-1));mu=2*(2*m-1);k=np.sqrt(mu);f=2-2*h/C**2
uR,tR=1.36781036,1.44481276
n=int(sys.argv[1])
x,w=np.polynomial.legendre.leggauss(5)
br=[(0,uR,0),(uR,b,0),(-np.pi/4,tR,1),(tR,np.pi/2,1)]
el=[]
for a,c,A in br:
    g=np.linspace(a,c,n+1); el+=[(g[i],g[i+1],A,len(el)//n) for i in range(n)]
el=[(p,q,A,j//n) for j,(p,q,A,_) in enumerate(el)]
N=len(el)+1
S=np.zeros((N,N));Mv=S.copy();Mq=S.copy();Mp=S.copy()
F={z:np.zeros(N) for z in ('T1','H1','p0','p1','p2','p3','tx','ty','Ttx','Tty','Hty','ka','one')}
for i,(p,q,A,pc) in enumerate(el):
    v=(q-p)/2*x+(p+q)/2; sp=d(m,v) if A==0 else d(h,v)/C; ds=w*(q-p)/2/sp; he=ds.sum()
    # s fraction approx: use param fraction (P1 in param) - fine for float test
    N0=np.array([(1-x)/2,(1+x)/2]);D=np.array([-1,1])[:,None]/(q-p)*sp
    if A==0: tx,ty,ka=1-2*m*np.sin(v)**2,2*np.sqrt(m)*np.sin(v)*sp,2*np.sqrt(m)*np.cos(v)
    else: tx,ty,ka=np.cos(2*v),-np.sin(2*v),-2*sp
    I=np.ix_([i,i+1],[i,i+1])
    S[I]+=(D*ds)@D.T;Mv[I]+=(N0*ds)@N0.T;Mq[I]+=(N0*ds*(3*ka**2-mu)/2)@N0.T;Mp[I]+=(N0*ds*(ka**2-mu)/2)@N0.T
    def ad(z,g): F[z][i:i+2]+=N0@(ds*g)
    o=np.ones(5);ad('p%d'%pc,o);ad('one',o);ad('tx',tx);ad('ty',ty);ad('ka',ka)
    if A==0: ad('T1',o);ad('Ttx',tx);ad('Tty',ty)
    else: ad('H1',o);ad('Hty',ty)
j=2*n; e=np.eye(N); fre=e; dirr=e[:,1:-1]
def eig(K,cons,base,nm):
    c=np.array(cons)@base; Z=base@null_space(c); ev=eigh(Z.T@K@Z,Z.T@Mv@Z,eigvals_only=True)[:3]; print("constrained form, lowest eigenvalues:",nm,ev)
    # penalty version
eig(S-Mq,[F['T1'],F['H1'],F['p0']-F['p2'],F['tx']],fre,'VE'); eig(S-Mq,[F['T1'],F['H1'],F['p0']-F['p2']],fre,'VE nogauge')
eig(S-Mq,[F['p1']+F['p2'],F['ty']],dirr,'VO')
KE=S-Mp+f/2*(np.outer(e[j],F['Ttx'])+np.outer(F['Ttx'],e[j]))+f*k/2*np.outer(F['Ttx'],F['Ttx'])
eig(KE,[F['tx'],F['one'],F['ka']],fre,'IE');eig(KE,[F['tx']],fre,'IE nogauge')
KO=S-Mp-f/(2*k)*np.outer(e[j],e[j]); eig(KO,[F['Tty'],F['Hty']],dirr,'IO')
print("Penalty runs. They approach the constrained eigenvalue from below as the penalty grows and are not estimates of it at a fixed penalty.")
def pen(K,cons,base,nm):
    for M in (1,3,10,30):
        A=K+M*sum(np.outer(c,c)/(c@np.linalg.solve(Mv,c)) for c in cons); A=base.T@A@base; print("  penalty",M,nm,eigh(A,base.T@Mv@base,eigvals_only=True)[:2])
pen(S-Mq,[F['T1'],F['H1'],F['p0']-F['p2'],F['tx']],fre,'VE');pen(S-Mq,[F['p1']+F['p2'],F['ty']],dirr,'VO');pen(KE,[F['tx'],F['one'],F['ka']],fre,'IE');pen(KO,[F['Tty'],F['Hty']],dirr,'IO')
# A constant
K=S-Mq;cs=np.array([F['T1'],F['H1'],F['p0']-F['p2'],F['tx'],e[j]]);KK=np.block([[K,cs.T],[cs,np.zeros((5,5))]]);r=np.zeros(N+5);r[-1]=.5
s=np.linalg.solve(KK,r)[:N];print("A=",2*s@K@s, "J*",2*np.sqrt(f*f+4*k*f*2*(s@K@s)),"f",f,"k",k)
