from functools import reduce

e1 = {'>':25137, '}':1197, ']':57, ')':3}
e2 = {'<':4, '{':3, '[':2, '(':1}
f1, f2, nw = 0, [], ''

for d in open('input/day_10.txt').read().splitlines():
    while nw != d:
        nw, d = d, reduce(lambda s, v: s.replace(v,''), ['()','[]','{}','<>'], d)
    if set(d) - set(e2):
        f1 += e1[[x for x in d if x in ')}]>'][0]]
    else:
        f2.append(reduce(lambda x, y: 5*x + y, [e2[x] for x in d[::-1]]))

print(f1)
print(sorted(f2)[len(f2)//2])