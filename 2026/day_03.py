M = {complex(i, t) for i, x in enumerate(open('./2026/input/day_03.txt').read().split()) for t, y in enumerate(x) if y =='#'}

seen = 0+0j
for x0 in M:
    for x1 in M - {x0}:
        offset = 1j * (x0 - x1)
        if {x0 + offset, x1 + offset}.issubset(M):
            seen += complex(1, x0.real == x1.real)
print(seen.imag // 2, seen.real // 4)