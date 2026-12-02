from collections import Counter
data = open('input/day_05.txt').read().replace(' -> ',',').splitlines()

points = []
for d in data:
    x1, y1, x2, y2 = map(int, d.split(','))
    x = range(x1, x2+1) if x1 < x2 else reversed(range(x2, x1+1))
    y = range(y1, y2+1) if y1 < y2 else reversed(range(y2, y1+1))
    x, y = list(x), list(y)
    if x1 == x2:
        x = x * len(y)
    elif y1 == y2:
        y = y * len(x)
    # else:
    #     continue

    points += list(zip(x,y))


print(sum(x > 1 for x in Counter(points).values()))
