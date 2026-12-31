"""R in quotient coordinates; generic arithmetic (works for floats/arrays/jets). returns nested lists R[s][i][j], s=0 even, 1 odd"""
import numpy as np
def geom(x,t,sqrt=np.sqrt,K=np.sqrt(3.)):
    r=sqrt(1+x*x);b=K+t*(x+r-K);h=sqrt(1+b*b);d=b-x
    mt=2*b*d*d*(b+K)*(h*h+2*h+4)/((h+2)*8*h*h*h)*(r*r*r)/(r*r+r*d+d*d)*t   # m*(1-t)
    n=2*x*d*d*(1/(r*r*r)-.125)/(1-d*d*d/(h*h*h))
    return r,b,h,d,mt,n
def Rq(x,t,sqrt=np.sqrt,K=np.sqrt(3.)):
    r,b,h,d,mt,n=geom(x,t,sqrt,K);l=1-t   # multiply numerator and denominator by (1-t)
    r2=r*r;h2=h*h;r3=1/(r2*r);h3=1/(h2*h);d3=1/(d*d*d);nl=n*l
    inv=1/(mt*r3+nl*h3+l*.25);out=[]
    for s in (1,-1):
        c=.5+1.5*s;px=(x*x-1)/r2;pb=(b*b-1)/h2
        R00=1+inv*(nl*d3*c+l*(1+3*s*px)*r3+mt*r3*(.5+1.5*s*px-3*s*x*x/r2))
        R01=inv*nl*(h3*(.5+1.5*s*pb-3*s*b*x/h2)-d3*c)
        R10=inv*mt*(r3*(.5+1.5*s*px-3*s*x*b/r2)-d3*c)
        R11=1+inv*(mt*d3*c+l*(1+3*s*pb)*h3+nl*h3*(.5+1.5*s*pb-3*s*b*b/h2))
        out.append([[R00,R01],[R10,R11]])
    return out
def Rmat(x,t):
    x=np.asarray(x,float);t=np.asarray(t,float);o=Rq(x,t);R=np.zeros(np.broadcast(x,t).shape+(4,4))
    for s in (0,1):
        for i in (0,1):
            for j in (0,1):R[...,2*s+i,2*s+j]=o[s][i][j]
    return R
if __name__=="__main__":
    import sys;sys.path.insert(0,sys.argv[1])
    from kite import stiff
    rng=np.random.default_rng(1);x=rng.uniform(.1,1.6,2000);t=rng.uniform(.001,.999,2000)
    g,A,B,_=stiff(x,t);R=Rmat(x,t)
    print(abs(np.trace(R[:,:2,:2],axis1=1,axis2=2)-np.trace(A,axis1=1,axis2=2)).max(),abs(np.linalg.det(R[:,:2,:2])-np.linalg.det(A)).max(),abs(np.linalg.det(R[:,2:,2:])-np.linalg.det(B)).max(),
     abs(np.trace(R[:,:2,:2]@R[:,2:,2:],axis1=1,axis2=2)-np.trace(A@B,axis1=1,axis2=2)).max())
    print(Rmat(1/np.sqrt(3),.3)); print(Rmat(.5,0.))
