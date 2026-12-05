def operate(current, op):
    match list(op):
        case ['*', *_]:
            r = int(current) * int(op[1:])
        case ['/', *_]:
            r = int(current) // int(op[1:])
        case [_, '-', *_]:
            r = current.replace(*op.split('->'))
        case ['o', *_]:
            r = oct(int(current))[2:]
        case ['b', *_]:
            r = int(current) // 10
        case [_]:
            r = int(current + op)
    return str(r) if len(str(r)) <= 4 else current


operations = [x.strip('[]') for x in open('./2026/input/day_05.txt').read().split()]
final = candidates = {'0'}
presses = []

while candidates:
    candidates = {operate(c,o) for c in candidates for o in operations} - final
    final |= candidates
    presses.append(sum(map(int, final)))

print(presses[2], presses[-1])
 


