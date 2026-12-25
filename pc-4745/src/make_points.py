import json,numpy as np,sys
rng=np.random.default_rng(int(sys.argv[1])); P=rng.integers(-60,61,(18,3)).tolist()
json.dump({"what":"integer points P_a in R^3, a=0..5 sites A, 6..11 sites B^s, 12..17 sites B^t","points":P},open(sys.argv[2],"w"))
