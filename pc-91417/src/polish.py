"""Newton polish of a finite radius certificate in high precision (proposal step only, the checker verifies the result).
usage: polish.py in.json out.json"""
import json,sys
from mpmath import mp,mpf,matrix,lu_solve
mp.dps=60; c=json.load(open(sys.argv[1])); r=mpf(c['r']); L,U=mp.pi/3,2*mp.pi/3
def merge(xs,ws,tol):
    out=[]
    for x,w in sorted(zip(map(mpf,xs),map(mpf,ws))):
        if out and x-out[-1][0]<tol and w*out[-1][1]>0: X,W=out[-1]; out[-1]=((X*W+x*w)/(W+w),W+w)
        else: out.append((x,w))
    return [x for x,_ in out],[w for _,w in out]
x,p=merge(c['x'],c['p'],mpf('.2')); t,y=merge(c['t'],c['y'],mpf('.004'))
xi=[i for i in range(len(x)) if 1e-6<x[i]<r-mpf('1e-6')]; ti=[j for j in range(len(t)) if L+mpf('1e-7')<t[j]<U-mpf('1e-7')]
for i in range(len(x)):
    if i not in xi: x[i]=mpf(0) if x[i]<1 else r
for j in range(len(t)):
    if j not in ti: t[j]=L if t[j]<1.5 else U
sg=[1 if v>0 else -1 for v in y]; nx,nt=len(x),len(t); n=len(xi)+nx+len(ti)+nt+2
E1=sum(b*mp.cos(a*t[0]) for a,b in zip(x,p))*sg[0]; E2=E1
for it in range(12):
    J=matrix(n,n); f=matrix(n,1); oP=len(xi); oT=oP+nx; oY=oT+len(ti); e1,e2=n-2,n-1; k=0
    C=[[mp.cos(x[i]*t[j]) for j in range(nt)] for i in range(nx)]; S=[[mp.sin(x[i]*t[j]) for j in range(nt)] for i in range(nx)]
    for j in range(nt):                                  # F(t_j)=sg E1
        f[k]=sum(p[i]*C[i][j] for i in range(nx))-sg[j]*E1
        for a,i in enumerate(xi): J[k,a]=-p[i]*t[j]*S[i][j]
        for i in range(nx): J[k,oP+i]=C[i][j]
        if j in ti: J[k,oT+ti.index(j)]=-sum(p[i]*x[i]*S[i][j] for i in range(nx))
        J[k,e1]=-sg[j]; k+=1
    for b,j in enumerate(ti):                            # F'(t_j)=0
        f[k]=-sum(p[i]*x[i]*S[i][j] for i in range(nx))
        for a,i in enumerate(xi): J[k,a]=-p[i]*(S[i][j]+x[i]*t[j]*C[i][j])
        for i in range(nx): J[k,oP+i]=-x[i]*S[i][j]
        J[k,oT+b]=-sum(p[i]*x[i]**2*C[i][j] for i in range(nx)); k+=1
    for i in range(nx):                                  # G(x_i)=E2
        f[k]=sum(y[j]*C[i][j] for j in range(nt))-E2
        for b,j in enumerate(ti): J[k,oT+b]=-y[j]*x[i]*S[i][j]
        for j in range(nt): J[k,oY+j]=C[i][j]
        if i in xi: J[k,xi.index(i)]=-sum(y[j]*t[j]*S[i][j] for j in range(nt))
        J[k,e2]=-1; k+=1
    for a,i in enumerate(xi):                            # G'(x_i)=0
        f[k]=-sum(y[j]*t[j]*S[i][j] for j in range(nt))
        for b,j in enumerate(ti): J[k,oT+b]=-y[j]*(S[i][j]+x[i]*t[j]*C[i][j])
        for j in range(nt): J[k,oY+j]=-t[j]*S[i][j]
        J[k,a]=-sum(y[j]*t[j]**2*C[i][j] for j in range(nt)); k+=1
    f[k]=sum(p)-1
    for i in range(nx): J[k,oP+i]=1
    k+=1; f[k]=sum(s*v for s,v in zip(sg,y))-1
    for j in range(nt): J[k,oY+j]=sg[j]
    d=lu_solve(J,-f)
    for a,i in enumerate(xi): x[i]+=d[a]
    for i in range(nx): p[i]+=d[oP+i]
    for b,j in enumerate(ti): t[j]+=d[oT+b]
    for j in range(nt): y[j]+=d[oY+j]
    E1+=d[e1]; E2+=d[e2]; s=max(abs(v) for v in d)
    if s<mpf(10)**-45: break
ch=mp.cosh(mp.acosh(2)*r); print(c['r'],'atoms',nx,'contacts',nt,'steps',it,'last step',mp.nstr(s,3),'C',mp.nstr(E1*ch,16),mp.nstr(E2*ch,16),'min p',mp.nstr(min(p),3))
n30=lambda v:mp.nstr(v,36)
eps=mpf(10)**-33
json.dump(dict(r=c['r'],x=[n30(v) for v in x],p=[n30(v) for v in p],t=[n30(min(max(v,L+eps),U-eps)) for v in t],y=[n30(v) for v in y]),open(sys.argv[2],'w'))
