"""Length of the preimage of circles around a point near the collapse point, on trial maps with and without folds.
Run from out/: python3 src/levels.py . MODE EPS N  with MODE plain, levc, lev3 (level curves) or three (carrying cells)."""
import sys, random, math
sys.path.insert(0, sys.argv[1]); sys.dont_write_bytecode=True
import verify as v
mode,eps,N=sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
K=v.Hexagon(0.,1.,1.); base=v.Trial(K,eps); vtx=K.V[0]; f=v.fold
if mode in('three','lev3'): n=f(f(f(base,0.1+0j,.09,.5),vtx,.08,.5),-0.2-0.15j,.07,.6)
elif mode=='levc': n=f(base,vtx,.09,.5)
else: n=base
M=v.Mesh(n,N)
if mode=='three':
    rng=random.Random(4); k=0
    while k<3:
        R=v.rot(rng); s,m=v.cube_cell(R,(0.,0.,-1.),2)
        if m<.25: continue
        k+=1; rk=M.ranks([v.cube_cell(R,q,2)[0] for q in M.val])
        print(mode,eps,N,'margin %.2f'%m,'carriers',sum(x==2 for x in rk.values()),'rank1',sum(x==1 for x in rk.values()),'south',rk[s])
else:
    # length of {dist(n,p)=s} by marching triangles, p tilted away from the pole by 0.05
    p=(math.sin(.05),0.,-math.cos(.05)); rho=[math.acos(max(-1,min(1,sum(a*b for a,b in zip(p,q))))) for q in M.val]
    P=[(0,0),(1,0),(1,1),(0,1)]
    for s in (1.0,.7,.5,.35,.25):
        L=0.;A=0
        for j in range(N):
            for i in range(N):
                r=[rho[((j+b)%N)*N+(i+a)%N]-s for a,b in P]; A+=r[0]<0
                for t in ((0,1,2),(0,2,3)):
                    c=[]
                    for x,y in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
                        if (r[x]<0)!=(r[y]<0):
                            u=r[x]/(r[x]-r[y]); c.append((P[x][0]+u*(P[y][0]-P[x][0]),P[x][1]+u*(P[y][1]-P[x][1])))
                    if len(c)==2: L+=math.dist(*c)/N
        print(mode,eps,N,'s=%.2f area=%.4f length=%.4f 2S=%.4f'%(s,A/N**2,L,2*K.S))
