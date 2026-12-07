from z3 import *

data = open('./2026/input/day_07.txt').read().splitlines()

s = Solver()

for row in data:
    id, *command = row.split()
    x0, y0 = Reals(f'{id}x {id}y')

    match command:
        case _, _, n:
            ix, iy = map(int, n.split(','))
            s.add(x0 == ix, y0 == iy)
        case _, n, _, idx:
            x1, y1 = Reals(f'{idx}x {idx}y')
            dx, dy = map(int, n.split(','))
            s.add(x1 + dx == x0, y1 + dy == y0)
        case _, _, idx, _, idy:
            x1, y1, x2, y2 = Reals(f'{idx}x {idx}y {idy}x {idy}y')
            s.add(x0 == (x1 + x2) / 2, y0 == (y1 + y2) / 2)

if s.check() == sat:
    m = s.model()

    x0, y0, x1, y1 = Reals(f'SHOVELx SHOVELy Xx Xy')
    print(f"{m[x0]},{m[y0]}")
    print(f"{m[x1]},{m[y1]}")

