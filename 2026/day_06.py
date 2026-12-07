from collections import defaultdict

data = open('./2026/input/day_06.txt').read().splitlines()

G, M, S = defaultdict(set), {}, []

for row in data:
    c, nbs = row.split('-')
    for n in nbs.split(','):
        G[c].add(n), G[n].add(c)

corner = current = {n for n in G if len(G[n]) == 2}.pop()
coord = 0+0j

while len(G) != len(M) + 1:
    M[current] = coord
    coord += 1
    current, *candidate = sorted([x for x in G[current] if x not in M], key=lambda x : (not x in S, len(G[x] - set(M))))
    S += candidate
    if not candidate and current not in S:
        S += [current]
        current = S[0 + int((coord.real)*coord.imag)]
        coord = coord - coord.real + 1j

print([x for x in M if M[x] == coord/2][0])

one_coord = 47+30j
two_coord = 29+59j

weight = one_coord - M['1']
if M['2'] + weight == two_coord:
    print((M['2026'] + weight))