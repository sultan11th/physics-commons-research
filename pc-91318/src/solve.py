"""Make the certificate: piecewise polynomials for W and for the landing point zhat on [0,X].
Not part of the proof. usage: solve.py X pieces_per_unit degree out.json"""
import sys, json, mpmath as mp
mp.mp.dps = 36
X=int(sys.argv[1]); m=int(sys.argv[2]); deg=int(sys.argv[3]); S=110
half=mp.mpf(1)/(2*m); n=X*m
T=lambda z:-mp.log(z)/2-1/(8*z**4)+mp.mpf(5)/(16*z**8)
dT=lambda z:-1/(2*z)+1/(2*z**5)-mp.mpf(5)/(2*z**9)
ddT=lambda z:1/(2*z*z)-mp.mpf(5)/(2*z**6)+mp.mpf(45)/(2*z**10)
def pv(c,t):
    s=mp.mpf(0)
    for a in reversed(c): s=s*t+a
    return s
der=lambda c:[k*c[k] for k in range(1,len(c))]
N=deg  # W has degree deg, its derivative and zhat have degree deg-1
nodes=[mp.cos(mp.pi*(2*k+1)/(2*N)) for k in range(N)]
V=mp.matrix(N,N)
for i in range(N):
    for j in range(N): V[i,j]=nodes[i]**j
VI=V**-1
fit=lambda vals:[mp.fsum(VI[i,j]*vals[j] for j in range(N)) for i in range(N)]
W=[None]*n; D1=[None]*n; D2=[None]*n; Z=[None]*n
def look(z):
    if z>=X: return T(z),dT(z),ddT(z)
    j=min(int(z*m),n-1); t=(z-(2*j+1)*half)/half
    return pv(W[j],t),pv(D1[j],t)/half,pv(D2[j],t)/half**2
def setp(j,c): W[j]=c; D1[j]=der(c); D2[j]=der(D1[j])
wb,pb=T(mp.mpf(X)),dT(mp.mpf(X)); zg=mp.mpf(X)+mp.mpf(2)/X**3
for j in range(n-1,-1,-1):
    mid=(2*j+1)*half; b=mid+half
    setp(j,[wb-pb*half,pb*half]+[mp.mpf(0)]*(deg-1))
    zs=[max(mid+half*t+ (zg-b),mid+half*t) for t in nodes]; old=None
    for it in range(60):
        vals=[]
        for k,t in enumerate(nodes):
            x=mid+half*t; w,p,_=look(x); z=zs[k]
            for _ in range(6 if it<3 else 3):
                a,b1,b2=look(z); g=p+b1+z*(z*z-x*x)/4; dz=g/(b2+(3*z*z-x*x)/4); z=max(z-dz,x)
            zs[k]=z; a=look(z)[0]; vals.append((w-a-(z*z-x*x)**2/16-1)/(x+z))
        c=fit(vals)
        C=[mp.mpf(0)]+[half*c[k]/(k+1) for k in range(deg)]
        C[0]=wb-mp.fsum(C); setp(j,C)
        if old is not None and max(abs(u-v) for u,v in zip(vals,old))<mp.mpf(10)**-30: break
        old=vals
    Z[j]=fit(zs); zg=pv(Z[j],mp.mpf(-1))
    # exact dyadic rounding, C^1 across the right end of the piece
    ci=[int(mp.nint(v*2**S)) for v in C]
    if j<n-1:
        r=Wi[0]; val=sum(v*(-1)**k for k,v in enumerate(r)); d=sum(k*v*(-1)**(k-1) for k,v in enumerate(r) if k)
        ci[1]+=d-sum(k*v for k,v in enumerate(ci)); ci[0]+=val-sum(ci)
        Wi.insert(0,ci)
    else: Wi=[ci]
    setp(j,[mp.mpf(v)/2**S for v in ci]); wb=pv(W[j],-1); pb=pv(D1[j],-1)/half
    if j%16==0: print(j,it,mp.nstr(wb,18),mp.nstr(pb,15),mp.nstr(zg,15),flush=True)
print('W(0)',mp.nstr(wb,25),'R',mp.nstr(mp.exp(8*wb-1)/8,22))
json.dump({'X':X,'per_unit':m,'scale_bits':S,'W':[[str(v) for v in c] for c in Wi],'z':[[str(int(mp.nint(v*2**60))) for v in c] for c in Z],'z_bits':60},open(sys.argv[4],'w'))
