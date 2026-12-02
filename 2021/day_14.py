from functools import cache
from collections import Counter

start, m = open('input/day_14.txt').read().split("\n\n")
m = {x : f'{x[0]}{y}' for x, y in [b.split(' -> ') for b in m.splitlines()]}

@cache
def tcheck(t, d=0):
    if d == D:
        return t, Counter(t[0])
    if t in m:
        lt, ls = tcheck(m[t], d+1)
        rt, rs = tcheck(lt[-1] + t[-1], d+1)
        return rt, ls + rs
    return t, Counter(t[0])

D = 40
s = Counter(start[-1])

for i in range(len(start) - 1):
    _, sn = tcheck(start[i] + start[i+1])
    s += sn

print(max(s.values()) - min(s.values()))
