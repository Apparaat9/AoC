from collections import defaultdict

M = defaultdict(set)

for pair in open('input/day_12.txt'):
    n1, n2 = pair.strip().split('-')
    M[n1].add(n2)
    M[n2].add(n1)

def do_walk(c, s, b):
    if c in s and c.islower():
        if b or c == 'start':
            return 0
        b = True
    if c == 'end':
        return 1
    return sum(do_walk(n, s.copy() | {c}, b) for n in M[c])

print(do_walk('start', set(), False))