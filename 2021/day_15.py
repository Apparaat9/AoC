from heapq import heappush, heappop

M = {complex(x,y) : int(i) for x, r in enumerate(open('input/day_15.txt')) for y, i in enumerate(r.strip())}

Mo, Mx, My = list(M.keys()), max(x.real for x in M)+1, max(x.imag for x in M)+1 
for idx, x in enumerate([Mx*x for x in range(5)]):
    for idy, y in enumerate([My*x for x in range(5)]):
        M |= {k + complex(x,y) : (M[k]+idx+idy) % 9 if (M[k]+idx+idy) % 9 else 9 for k in Mo}


S = {k : 1e10 for k in M}

start, counter = [[0, 0, 0]], 0
while start:
    s, _, c = heappop(start)
    for d in [1, -1, 1j, -1j]:
        if c+d in M and S[c+d] > s + M[c+d]:
            S[c+d] = s + M[c+d]
            heappush(start, [s + M[c+d], counter := counter + 1, c+d])
print(S[complex(Mx*5-1, My*5-1)])


