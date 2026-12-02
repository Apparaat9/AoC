from collections import defaultdict
from operator import itemgetter
from functools import reduce

d = {complex(ix, iy) : int(y) 
     for ix, x in enumerate(open('input/day_09.txt')) 
     for iy, y in enumerate(x.strip()) if int(y) != 9}

def do_walk(p):
    c = min([(d[k+p], k+p) for k in [-1, 1, -1j, 1j] if k+p in d], key=itemgetter(0))
    return p if d[p] < c[0] else do_walk(c[1])

l = defaultdict(int)
for k in d: 
    l[do_walk(k)] += 1

print(sum(d[k] + 1 for k in l))
print(reduce(lambda x, y : x*y, sorted(l.values())[-3:]))