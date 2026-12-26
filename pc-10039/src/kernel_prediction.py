import sys; sys.path.insert(0,sys.argv[1])
from flows import *
from scipy.linalg import eigh
from scipy.optimize import brentq
PP=np.polynomial.polynomial
eps=float(sys.argv[2]); N=int(sys.argv[3]); a0,a1=float(sys.argv[4]),float(sys.argv[5]); B=Basis(N)
st={'v':solve(B,start(B,.1),eps,al=.4)[0]}
def geo(R,T,v):
    na,nb=len(B.mx),len(B.my); a,b=v[:na],v[na:na+nb]; mx=B.tab(R,T,B.mx,0); my=B.tab(R,T,B.my,1)
    return (mx['r']@a,mx['t']@a/R,eps*(my['r']@b),eps*(my['t']@b)/R,mx,my,a,b)
def form(v,M):
    g,w=np.polynomial.legendre.leggauss(M+N//2+8); r=(g+1)/2; w=w/2; nt=M+N//2+12; t=(np.arange(nt)+.5)*np.pi/nt
    R,T=np.meshgrid(r,t,indexing='ij'); Wt=(w[:,None]*R*np.pi/nt).ravel(); R=R.ravel();T=T.ravel()
    xr,xt,yr,yt,mx,my,a,b=geo(R,T,v); det=xr*yt-xt*yr
    wv=((mx['rt']@a)*xt-(mx['tt']@a)*xr/R+eps*(my['rt']@b)*yt-eps*(my['tt']@b)*yr/R)
    c=PP.polyfit(r**2,wv.reshape(len(r),nt).mean(1),N//2-1); Fp=2*PP.polyval(R**2,PP.polyder(c))/(eps*v[-2])**2
    V=[];Vr=[];Vt=[];md=[]
    for m in range(1,M+1,2):
        v0,d0=rad(m,m,R)
        for n in range(m+2,M+1,2):
            f,d=rad(n,m,R); f=f-v0; d=d-d0; V.append(f*np.cos(m*T));Vr.append(d*np.cos(m*T));Vt.append(-m*f*np.sin(m*T)/R); md.append((n,m))
    V=np.array(V);Vr=np.array(Vr);Vt=np.array(Vt); E=xt**2+yt**2; G=xr**2+yr**2; F=xr*xt+yr*yt
    A=(Vr*(Wt*E/det))@Vr.T+(Vt*(Wt*G/det))@Vt.T-(Vr*(Wt*F/det))@Vt.T-(Vt*(Wt*F/det))@Vr.T+(V*(Wt*det*Fp))@V.T
    w_,U=eigh(A,(V*(Wt*det))@V.T,subset_by_index=[0,1]); return w_,U[:,0],md
def lam(al): st['v']=solve(B,st['v'],eps,al=al)[0]; st['e']=form(st['v'],M); return st['e'][0][0]
M=N
al=brentq(lam,a0,a1,xtol=1e-7); w_,u,md=st['e']; v=st['v']
print(eps,N,'crossing al %.7f'%al,w_,'coef',['%.0e'%max(abs(u[i])/abs(u).max() for i,(n,m) in enumerate(md) if n==k) for k in range(3,M+1,4)])
# H=sum u sin(m t)/m f ; displacement (dr = H_t/r, r dth = -H_r) ; psi=(1-r^2)/2 -> phi = r*dr up to sign
def disp(R,T):
    Ht=0;Hr=0
    for c,(n,m) in zip(u,md):
        f,d=rad(n,m,R); f0,d0=rad(m,m,R); Ht=Ht+c*(f-f0)*np.cos(m*T); Hr=Hr+c*(d-d0)*np.sin(m*T)/m
    xr,xt,yr,yt,*_=geo(R,T,v); return xr*Ht/R-xt*Hr,(yr*Ht/R-yt*Hr)/eps
dx,dy=disp(B.R,B.T); w=np.sqrt(B.R)
ca,ra=np.linalg.lstsq(B.X['v']*w[:,None],dx*w,rcond=None)[:2]; cb,rb=np.linalg.lstsq(B.Y['v']*w[:,None],dy*w,rcond=None)[:2]
s0=B.X0@ca; print('fit err',ra,rb,'offset',s0); ca/=s0; cb/=s0
print('pred dx/s by degree',['%.0e'%max(abs(ca[i]) for i,(n,m) in enumerate(B.mx) if n==k) for k in range(0,N+1,2)])
# residual of linearised equations for the predicted displacement
h=1e-5; na=len(ca)
def resid(z):
    a,b,j,A=z[:na],z[na:-2],z[-2],z[-1]; x={q:B.X[q]@a for q in B.X}; y={q:B.Y[q]@b for q in B.Y}; r=B.R
    g=lambda e:(e['rtt']*e['t']-e['ttt']*e['r'])/r
    return (x['r']*y['t']-x['t']*y['r'])/r-j, g(x)+eps**2*g(y), (B.Yb@b)**2-wall(B.Xb@a,A)[0]
d=np.concatenate([ca,cb,[0,0]])*h
for nm,p,q in zip(('jac','vort','wall'),resid(v+d),resid(v-d)): z=(p-q)/(2*h); print('  lin resid',nm,'max %.1e rms %.1e'%(abs(z).max(),np.sqrt((z**2).mean())))
