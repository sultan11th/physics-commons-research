# writes weights + spins + static elimination plan as flat binaries (own code)
import numpy as np, sys
base,name,nv,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
f=open(f'{base}/weights/{name}.eqx','rb'); L=[]
while True:
    try: L.append(np.load(f))
    except EOFError: break
emb=L[1][:,:,0,0]; C=emb.shape[0]; ws=[];bs=[];pos=2
nb=(len(L)-4+1)//4
for b in range(nb):
    ws.append(L[pos]);bs.append(L[pos+1][:,0,0]);ws.append(L[pos+2]);pos+=3
    if b<nb-1: bs.append(L[pos][:,0,0]);pos+=1
    else: bs.append(np.zeros(C,np.float32))
hw=L[pos][:,:,0,0];hb=L[pos+1][:,0,0]; assert pos+2==len(L)
with open(out+'.w','wb') as g:
    np.array([C,nb,hw.shape[0]],np.int32).tofile(g)
    for a in [emb.T,*[x for p in zip(ws,bs) for x in p],hw,hb]: np.ascontiguousarray(a,np.float32).tofile(g)
z=np.load(f'{base}/weights/{name}_spins.npz')['bits']
np.unpackbits(z,axis=1)[:,:512].astype(np.uint8).tofile(out+'.s')
# plan: site-major modes, legs up,left,phys,down,right
Lx=Ly=16;m=2+4*nv;N=256
off={'up':0,'left':nv,'phys':2*nv,'down':2*nv+2,'right':3*nv+2}
bonds=[]
for i in range(Lx):
    for j in range(Ly):
        s=i*Ly+j
        for t in range(nv):
            bonds.append((s*m+off['up']+t,(i*Ly+(j+1)%Ly)*m+off['down']+t))      # ket up -> down of j+1
            bonds.append((s*m+off['right']+t,(((i+1)%Lx)*Ly+j)*m+off['left']+t)) # ket right -> left of i+1
partner={}
for p,q in bonds: partner[p]=q;partner[q]=p
taken=set();fronts=[]
def split(S,ext):
    if len(S)<=2:
        own=[x for s in sorted(S) for x in range(s*m,s*m+m) if x not in taken];taken.update(own);fronts.append((own,[]));return len(fronts)-1
    d=0 if ext[0][1]>=ext[1][1] else 1
    st,ln,cl=ext[d];h=ln//2
    A={s for s in S if ((divmod(s,Ly)[d]-st)%16)<h};B=S-A
    sep=[x for s in sorted(A) for x in range(s*m,s*m+m) if x not in taken and x in partner and partner[x]//m in B and partner[x] not in taken]
    taken.update(sep);ea=list(ext);eb=list(ext);ea[d]=(st,h,False);eb[d]=((st+h)%16,ln-h,False)
    a=split(A,ea);b=split(B,eb);fronts.append((sep,[a,b]));return len(fronts)-1
split(set(range(N)),[(0,16,True),(0,16,True)])
owner=np.zeros(N*m,int)
for t,(o,_) in enumerate(fronts): owner[o]=t
adj=[set() for _ in range(N*m)]
for p,q in bonds: adj[p].add(q);adj[q].add(p)
for x in range(N*m): s=x//m; adj[x]|=set(range(s*m,s*m+m))-{x}
ups=[];ints=[N*m,m,len(fronts)]
ent=[[] for _ in fronts]
tri=[(i,j) for i in range(m) for j in range(i+1,m)]
for s in range(N):
    for k,(i,j) in enumerate(tri):
        p,q=s*m+i,s*m+j; ent[min(owner[p],owner[q])].append((p,q,s*len(tri)+k))
for p,q in bonds: ent[min(owner[p],owner[q])].append((p,q,-1))
for t,(o,ch) in enumerate(fronts):
    r=set()
    for x in o: r|=adj[x]
    for c in ch: r|=set(ups[c])
    u=sorted(x for x in r if owner[x]>t);ups.append(u)
    ints+=[len(o),len(u),len(ch),len(ent[t])]+list(o)+u+ch+[v for e in ent[t] for v in e]
np.array(ints,np.int32).tofile(out+'.p')
print(name,C,nb,len(fronts),'max front',max(len(o)+len(u) for (o,_),u in zip(fronts,ups)))
