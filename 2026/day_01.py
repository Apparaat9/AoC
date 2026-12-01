from collections import Counter
import math

data = open('./2026/input/day_01.txt').read().splitlines()

print(math.prod([int(x[0]) for x in Counter(data).most_common(3)]))
print(math.prod([int(x[0]) for x in Counter(data).most_common()[-3:]]))