import sys;sys.path.insert(0,sys.argv[1]);from ex3 import *;import json
sys.set_int_max_str_digits(0)
Z=pickle.load(open('ex3.pkl','rb'));A=pickle.load(open('ex5a.pkl','rb'));S=pickle.load(open('ex6.pkl','rb'))
def ed(E): # 16 -> list of edges 1-based
    return [[i+1,j+1,E[4*i+j]] for i in range(4) for j in range(4) if E[4*i+j]]
out=dict(format=1,scale=10**10,pivot_denominator=str(S['D']*A['dd']),blocks=[])
for i,r in enumerate(Z['R']):
    kind,typ,c,s,sg=BL[i];gens=[]
    for co in r['cb']:
        g=[]
        for e,(k,E) in co: g.append(dict(sign=int(e),ket=(k+1 if typ==1 else [k[0]+1,k[1]+1,[x+1 for x in k[2]]]),edges=ed(E)))
        gens.append(g)
    N=[[a,b,str(x[0]),str(x[1])] for a,row in enumerate(r['N']) for b,x in enumerate(row) if x[0] or x[1]]
    k=len(r['N'][0]);Y=A['Yi'][i];piv=[]
    for (l,a,b),x,y,g in zip(A['J'],S['X'],S['Y'],S['cg']):
        if l==i: piv.append([int(max(a,b)),int(min(a,b)),str(x),str(y),str(g)])
    out['blocks'].append(dict(name=['A','B','C','D','E'][i],role='parent' if kind=='F' else 'residual',type=typ,charge=list(c),swap=[x+1 for x in s],swap_sign=sg,size=k,generators=gens,N=N,Y=[[int(Y[a,b]) for b in range(a+1)] for a in range(k)],pivots=piv))
json.dump(out,open('../out/certificate.json','w'),separators=(',',':'))
