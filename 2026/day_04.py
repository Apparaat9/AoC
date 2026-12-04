data = open('./2026/input/day_04.txt').read()

for d in data.splitlines(), [data.replace('\n','')]:
    s= 0
    for row in d:
        for i in range(1, len(row) + 1):
            p = [{idx % i for idx, c in enumerate(row) if c == ch} for ch in set(row) if ch != '?']
            k = [x for y in p for x in y]
            if len(k) == len(set(k)):
                break
        s += i
    print(s)
