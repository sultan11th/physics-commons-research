import sys, importlib.util
s=importlib.util.spec_from_file_location("v",sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
rc=float(sys.argv[2])
for k in (10,20,40,80):
    o=[]
    for N in (50,70,90,120):
        M=v.Modes(1,1.05,rc,N); de,ta,res=M.solve(k); o.append('%.6f(%.0e)'%(-de.imag/M.kap,res))
    print(rc,k,*o,'eik %.6f'%(M.lam/2/M.kap))
