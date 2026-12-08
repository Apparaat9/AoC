from math import sqrt

seed, pwd_s, pwd_l = [x.split()[-1] for x in open('./2026/input/day_08.txt').read().splitlines()]
pwd_s, pwd_l, L = int(pwd_s), int(pwd_l), len(seed)

def find_r(n):
    if n < L:
        return n
    answer = (sqrt(8*(n-L)+1) - 1) // 2
    ceiling = ((answer+1) * (answer + 2)) // 2
    return find_r(int((answer - 1) + abs(ceiling - (n - L))))

print(''.join([seed[find_r(i)] for i in range(pwd_s - 1, pwd_s-1+pwd_l)]))
pwd_s += 100000000000000
print(''.join([seed[find_r(i)] for i in range(pwd_s - 1, pwd_s-1+pwd_l)]))

## 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19    ##  True Index
## 0 1 2 3 4 0 2 1 4 3 2  2  0  4  3  4  1  2  0  4     ##  Cypher
##           1 2 2 3 3 3  4  4  4  4  5  5  5  5  5     ##  Sum Box