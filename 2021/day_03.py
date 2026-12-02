data = open('input/day_03.txt').read().splitlines()
tdata = map(list, zip(*data))

gamma = epsilon = ''
for p in tdata:
    ones, zeros = p.count('1'), p.count('0')
    if ones < zeros:
        gamma += '0'
        epsilon += '1'
    else:
        gamma += '1'
        epsilon += '0'

print(int(gamma,2) * int(epsilon,2))

def get_mc_lc(l):
    return ('1', '0') if l.count('1') >= l.count('0') else ('0', '1') 

mcc = open('input/day_03.txt').read().splitlines()
lcc = open('input/day_03.txt').read().splitlines()
for i in range(len(data[0])):
    mcd = list(map(list, zip(*mcc)))
    lcd = list(map(list, zip(*lcc)))
    mc, _ = get_mc_lc(mcd[i])
    _, lc = get_mc_lc(lcd[i])

    mcc = [x for x in mcc if x[i] == mc] if len(mcc) > 1 else mcc
    lcc = [x for x in lcc if x[i] == lc] if len(lcc) > 1 else lcc

print(int(mcc[0],2) * int(lcc[0],2))
