"""Mean and standard error of slope*sqrt(u) in runs/front5.log (argument: path of the log)."""
import sys, re, collections, statistics as st
d = collections.defaultdict(list)
for line in open(sys.argv[1]):
    g = re.match(r"u=(\S+) W=(\d+) X=(\d+) .*slope\*sqrt\(u\)=(\S+)", line)
    if g: d[(g[1], g[2], g[3])].append(float(g[4]))
for k, v in sorted(d.items(), reverse=True):
    print("u=%s W=%s X=%s samples=%d mean=%.3f se=%.3f sd=%.3f" % (*k, len(v), st.mean(v), st.stdev(v)/len(v)**.5, st.stdev(v)))
