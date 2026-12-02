from functools import cache

DAY = 256

@cache
def get_fish(n, d=0):
    if d == DAY:
        return 1
    elif n == 0:
        return get_fish(6, d+1) + get_fish(8, d+1)
    else:
        return get_fish(n-1, d+1)

fish = [*map(int, open('input/day_06.txt').read().split(','))]
print(sum(get_fish(x) for x in fish))