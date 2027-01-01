import sys
o=[]
for l in list(open('all_frozen.txt'))+list(open('ext_frozen.txt'))+list(open('dry.txt')):
    f=l.split()
    if f[0]=='FAIL':continue
    r,i,j,ni,nj=map(int,f[:5]);rx,rt,rz=map(float,f[5:8]);nx,nt,nz=map(int,f[8:11]);st=int(f[-1]);assert rx==rt and nx==nt
    o.append((r,i,j,ni,nj,rx,rz,nx,nz,(32,38,42)[st],st+1))
for l in open('tail.txt'):
    f=l.split();assert f[0]!='FAIL'
    o.append((31,*map(int,f[:4]),float(f[4]),0,int(f[5]),0,40,2))
o.sort();open(sys.argv[1],'w').write('# band i j ni nj rho_x rho_z n_x n_z order kmax\n'+''.join('%d %d %d %d %d %g %g %d %d %d %d\n'%q for q in o));print(len(o))
