
M = {complex(xi, yi) : int(y) for xi, x in enumerate(open('input/day_11.txt')) for yi, y in enumerate(x.strip())}
F = [1-1j, 1, 1+1j, 1j, -1+1j, -1, -1-1j, -1j]

def increment(todo, flashed):
    flash = flashed.copy()
    for k in todo:
        if k in set(M) - flashed:
            M[k] += 1
            if M[k] > 9:
                flashed.add(k)
                M[k] = 0
    return flashed - flash

f = 0
for i in range(10_000):
    new_flashed = flashed = increment(M, set())
    while new_flashed := increment([n + i for n in new_flashed for i in F], flashed):
        flashed |= new_flashed
    f += len(flashed)
    if i == 99:
        print(f)
    if flashed == set(M):
        print(i+1)
        break
