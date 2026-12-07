from z3 import *

data = open('./2026/input/day_07.txt').read().splitlines()

s = Solver()

for row in data:
    id, *command = row.split()
    x0, y0 = Reals(f'{id}x {id}y')

    if 'at' in command:
        _, _, n = command
        ix, iy = map(int, n.split(','))
        s.add(x0 == ix, y0 == iy)

    elif 'from' in command:
        _, n, _, idd = command
        x1, y1 = Reals(f'{idd}x {idd}y')
        dx, dy = map(int, n.split(','))
        s.add(x1 + dx == x0, y1 + dy == y0)

    else:
        _, _, idx, _, idy = command
        x1, y1, x2, y2 = Reals(f'{idx}x {idx}y {idy}x {idy}y')
        s.add(x0 == (x1 + x2) / 2, y0 == (y1 + y2) / 2)


if s.check() == sat:
    m = s.model()

    x, y = Reals(f'SHOVELx SHOVELy')
    print(f"{m[x]},{m[y]}")

    x, y = Reals(f'Xx Xy')
    print(f"{m[x]},{m[y]}")

