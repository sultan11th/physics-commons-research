# compact.py IN OUT k : adds k consecutive bins of the same walker (sums stay sums, mean square is averaged, maximum is kept, incomplete last group is kept)
import sys
W = {}
for line in open(sys.argv[1]):
    q = line.split()
    if len(q) == 11: W.setdefault(int(q[0]), []).append([float(x) for x in q[2:]])
k = int(sys.argv[3])
with open(sys.argv[2], 'w') as h:
    for w in sorted(W):
        for b in range(0, len(W[w]), k):
            g = W[w][b:b+k]; n = sum(r[0] for r in g)
            h.write('%d %d %d %.10g %.10g %.10g %.10g 0 %.6g %.6g %.1f\n' % (w, b//k, n, sum(r[1] for r in g), sum(r[2] for r in g), sum(r[3] for r in g), sum(r[4] for r in g), sum(r[6]*r[0] for r in g)/n, max(r[7] for r in g), g[-1][8]))
