import z3

data  = [[*map(int, x.strip().replace("@", ',').split(','))] for x in open('input/day_24.txt')]
solver = z3.Solver()

x1, y1, z1, vx1, vy1, vz1 = z3.Reals('x1 y1 z1 vx1 vy1 zy1')

for i, v in enumerate(data):
    x2, y2, z2, vx2, vy2, vz2 = v
    t = z3.Real(f'T_{i}')
    eqx = x1+t*vx1 == x2+t*vx2
    eqy = y1+t*vy1 == y2+t*vy2
    eqz = z1+t*vz1 == z2+t*vz2
    solver.add(eqx, eqy, eqz)

solver.check()
m = solver.model()
print(int(m[z1].as_decimal(1)) + int(m[y1].as_decimal(1)) + int(m[x1].as_decimal(1)))