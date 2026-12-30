import numpy as np, sys
from numpy.polynomial import legendre as Lg
def leg01(n,x,scale):
    # Legendre on [0,1]-> values and derivs wrt physical coord
    s=2*x-1; V=Lg.legvander(s,n-1); D=np.zeros_like(V)
    for j in range(n):
        c=np.zeros(n); c[j]=1; D[:,j]=Lg.legval(s,Lg.legder(c))*2/scale if j else 0
    return V,D
def solve(N,Y0,nx,ny,l=0.64844062770003351741,verbose=False):
    gx,wx=Lg.leggauss(3*nx); gy,wy=Lg.leggauss(3*ny); xx=(gx+1)/2; yy=(gy+1)/2; WX=wx/2*N; WY=wy/2*Y0
    X=xx*N; Y=yy*Y0
    def bas(x,y):
        Vx,Dx=leg01(nx,x,N); Vy,Dy=leg01(ny,y,Y0)
        yp=(y*Y0)[:,None]; Vy2=yp*Vy; Dy2=Vy+yp*Dy
        xp=(x*N)[:,None]; Wx=xp*Vx; WDx=Vx+xp*Dx
        return Vx,Dx,Wx,WDx,Vy2,Dy2
    Vx,Dx,Wx,WDx,Vy,Dy=bas(xx,yy)
    T=bas(np.array([1.0]),np.array([1.0]))
    f=lambda X:X+l*(Y0/np.hypot(X,Y0))/(2*np.sqrt(np.hypot(X,Y0)-X))
    g=lambda Y:Y-l*np.sqrt(np.hypot(N,Y)-N)/(2*np.hypot(N,Y))
    n=nx*ny
    Mx=lambda A,B:A.T@(WX[:,None]*B); My=lambda A,B:A.T@(WY[:,None]*B)
    Kz=np.kron(Mx(Dx,Dx),My(Vy,Vy))+np.kron(Mx(Vx,Vx),My(Dy,Dy))
    Kw=np.kron(Mx(WDx,WDx),My(Vy,Vy))+np.kron(Mx(Wx,Wx),My(Dy,Dy))
    bz=np.kron(Vx.T@(WX*f(X)),T[4][0])+np.kron(T[0][0],Vy.T@(WY*g(Y)))
    bw=np.kron(Wx.T@(WX*f(X)),T[4][0])+np.kron(T[2][0],Vy.T@(WY*g(Y)))
    Fz=np.kron(Vx,Vy); Fw=np.kron(Wx,Vy); W=np.kron(WX,WY)
    XX=np.repeat(X,len(Y)); YY=np.tile(Y,len(X))
    # start: layer-like
    U=np.sqrt(YY)*np.sqrt(0.7+ (XX*np.sqrt(YY)*1.0+0.5)**2); V=np.sqrt(YY)*0.95*np.exp(-0.9*XX*np.sqrt(YY)-0.4*XX**2*YY)
    fit=lambda F,v:np.linalg.lstsq(F*np.sqrt(W)[:,None],v*np.sqrt(W),rcond=None)[0]
    cz=fit(Fz,U+V); cw=fit(Fw,U-V)
    def E(cz,cw):
        z=Fz@cz; w=Fw@cw
        return .25*cz@Kz@cz+.25*cw@Kw@cw+W@((z*z-w*w)**2)/32-.5*bz@cz-.5*bw@cw
    for it in range(60):
        z=Fz@cz; w=Fw@cw; P=(z*z-w*w)
        gr=np.r_[.5*Kz@cz+Fz.T@(W*P*z)/8-.5*bz, .5*Kw@cw-Fw.T@(W*P*w)/8-.5*bw]
        H=np.block([[.5*Kz+Fz.T@((W*(3*z*z-w*w)/8)[:,None]*Fz), -Fz.T@((W*z*w/4)[:,None]*Fw)],[-Fw.T@((W*z*w/4)[:,None]*Fz), .5*Kw+Fw.T@((W*(3*w*w-z*z)/8)[:,None]*Fw)]])
        # make safe
        d=-np.linalg.lstsq(H,gr,rcond=1e-14)[0]
        if gr@d>0: d=-np.linalg.lstsq(H+0.5*np.block([[Kz,0*Kz],[0*Kz,Kw]]),gr,rcond=1e-14)[0]
        s=1.;e0=E(cz,cw)
        while E(cz+s*d[:n],cw+s*d[n:])>e0+1e-13 and s>1e-6: s/=2
        cz=cz+s*d[:n]; cw=cw+s*d[n:]
        if verbose: print(it,E(cz,cw),s,abs(gr@d))
        if abs(gr@d)<1e-20: break
    # const
    as_=np.arcsinh
    C=4*l/15*Y0**2.5-l*l*Y0/2+l*l/4*(Y0*as_(N/Y0)+N*as_(Y0/N))+(N**3*Y0+N*Y0**3)/6
    C+=WX@(X*Y0*(f(X)-X))+WY@(N*Y*(g(Y)-Y))
    m=E(cz,cw)+C
    # residuals
    from numpy.polynomial import polynomial as Po
    def dd(nn,x,scale):
        s=2*x-1; D=np.zeros((len(x),nn))
        for j in range(2,nn):
            c=np.zeros(nn);c[j]=1; D[:,j]=Lg.legval(s,Lg.legder(c,2))*4/scale**2
        return D
    DDx=dd(nx,xx,N); DDy=dd(ny,yy,Y0); Py,Pd=leg01(ny,yy,Y0); Dy2=2*Pd+Y[:,None]*DDy; Wx2=2*Dx+X[:,None]*DDx
    z=Fz@cz; w=Fw@cw; uv=(z*z-w*w)/4
    Lz=(np.kron(DDx,Vy)+np.kron(Vx,Dy2))@cz; Lw=(np.kron(Wx2,Vy)+np.kron(Wx,Dy2))@cw
    rp=-Lz+uv*z; rq=-Lw-uv*w
    n2=lambda r:np.sqrt(W@(r*r))
    cz2=cz.reshape(nx,ny); cw2=cw.reshape(nx,ny)
    bt_p=Vx@cz2@T[5][0]-f(X); bt_q=Wx@cw2@T[5][0]-f(X)
    br_p=Vy@(T[1][0]@cz2)-g(Y); br_q=Vy@(T[3][0]@cw2)-g(Y)
    D0=leg01(nx,np.array([0.]),N)[1][0]; bl=-Vy@(D0@cz2)
    nX=lambda b:np.sqrt(WX@(b*b)); nY=lambda b:np.sqrt(WY@(b*b))
    cP=2*Y0/np.pi; cT=np.sqrt(Y0); cV=np.sqrt(cP**2/N+cP)
    Bp=cP*n2(rp)+cT*nX(bt_p)+cV*(nY(br_p)+nY(bl)); 
    mw=np.minimum(2*XX,cP); tw=np.where(X<=Y0,np.pi/2*X,Y0)
    q1=np.sqrt(W@((mw*rq)**2)); q2=np.sqrt(WX@(tw*bt_q**2)); q3=cV*nY(br_q); Bq=q1+q2+q3; print('   q parts',q1,q2,q3)
    UVg=uv.reshape(len(X),len(Y)); th=max(WX@(X[:,None]*np.maximum(UVg,0)))
    loss=Bp**2/4/(1-cP**2*max(0,-uv.min()))+Bq**2/4/(1-th)
    tail=0
    ys=np.linspace(0,1/np.sqrt(Y0),4001)[1:]; Ys=ys**-2; ep=Ys**-1.5; 
    x=l*ep/2; ser=(2*l/3)*(3/8*x**2+x**3/16+3/128*x**4+3/256*x**5)*Ys**1.5
    tail=np.trapezoid(ser*2*ys**-3,ys)
    print(f"N={N} Y0={Y0} nx={nx} ny={ny} m={m:.6f} Bp={Bp:.4f} Bq={Bq:.4f} [{n2(rp):.4f} {nX(bt_p):.4f} {nY(br_p):.4f} {nY(bl):.4f} | {n2(rq):.4f} {nX(bt_q):.4f} {nY(br_q):.4f}] th={th:.4f} uvmin={uv.min():.2e} loss={loss:.5f} tail={tail:.5f} LB={m-loss-tail:.5f}",flush=True)
    return cz2,cw2,m
if __name__=="__main__":
    for a in [(4,2,10,8),(4,3,10,10),(4,3,14,12),(6,3,14,10),(4,4,12,12),(4,4,16,14),(6,4,16,14)]: solve(*a)
