import sys,glob,numpy as np
def rnd(y,b=11):
    m,e=np.frexp(y);return np.ldexp(np.round(m*2**b)/2**b,e).astype(np.float32)
lo=float(sys.argv[1]);out=sys.argv[2];L=[]
for f in glob.glob('work/cert/w_*.npz'):
    z=np.load(f);L.append((float(z['r'][0]),float(z['r'][1]),f))
# chain from 1 downwards, choosing the longest step
best={1.0:(0,None)}
for t in sorted(L,key=lambda t:-t[1]):
    if t[1] in best:
        n=len(np.load(t[2])['tau']);c=best[t[1]][0]+(n/9.)**4
        if t[0] not in best or c<best[t[0]][0]: best[t[0]]=(c,t)
x=lo;ch=[]
if x not in best: print('not reached',lo,'lowest',min(best));sys.exit(1)
while x!=1.0: ch.append(best[x][1]);x=best[x][1][1]
ch=ch[::-1];x=lo
o={'count':np.array(len(ch))}
for k,t in enumerate(ch[::-1]):
    z=np.load(t[2]);s='%03d'%k;i8=lambda a:a.astype(np.int8)
    P=[z['P%d'%i] for i in range(6)];S=[z['S%d'%i] for i in range(6)]
    q=np.lexsort(tuple(P[3].T)+tuple(P[2].T)+(P[0],));P=[a[q] for a in P];q=np.lexsort(tuple(S[3].T)+tuple(S[2].T)+(S[0],));S=[a[q] for a in S]
    o.update({'Pk'+s:i8(P[0]),'Pp'+s:i8(P[1]),'Pc'+s:i8(P[2]),'Pt'+s:i8(P[3]),'PV'+s:P[4],'PW'+s:P[5],'Sk'+s:i8(S[0]),'Sc'+s:i8(S[2]),'St'+s:i8(S[3]),'SV'+s:rnd(S[4]),'SW'+s:rnd(S[5]),'r'+s:z['r'],'tau'+s:z['tau']})
np.savez_compressed(out,**o);import os;print(len(ch),'windows from',x,'size',os.path.getsize(out)/1e6)
