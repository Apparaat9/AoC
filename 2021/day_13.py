m, f = open('input/day_13.txt').read().split('\n\n')

M = [[*map(int, x.split(','))] for x in m.splitlines()]

for fold in f.splitlines():
    axis, n = fold.split()[-1].split('=')
    n = int(n)
    if axis == 'y':
        for m in M:
            if m[1] > n:
                m[1] = n - (m[1] - n)
        M = [x for x in M if x[1] != n]
    if axis == 'x':
        for m in M:
            if m[0] > n:
                m[0] = n - (m[0] - n)
        M = [x for x in M if x[0] != n]

for y in range(max(M, key=lambda x : x[1])[1] + 1):
    for x in range(max(M, key=lambda x : x[0])[0] + 1):
        if [x, y] in M:
            print('0', end='', flush=True)
        else:
            print(' ', end='', flush=True)
    print('')


