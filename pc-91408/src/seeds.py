import sys,random,importlib.util
from mpmath import mp,mpf
sp=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)
for sd in range(int(sys.argv[2]),int(sys.argv[2])+3):
    r=random.Random(sd);print(sd,v.shell_test(r,120,mpf(0)),v.shell_test(r,120,mpf(1)/2000),v.shell_test(r,18,mpf(1)/20),[(o[0],o[2]) for o in(v.beam_test(r,d,mpf(1)/100,60) for d in(mpf('.9'),mpf('.05'),mpf('1e-12')))],
      'controls',v.beam_test(r,mpf('1e-3'),mpf(1)/4,40)[0],v.beam_test(r,mpf('1e-30'),mpf(1)/100,24,k=mpf(0),left=True)[0],flush=True)
