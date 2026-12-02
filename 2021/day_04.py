data = open('input/day_04.txt').read().split('\n\n')
rules = list(map(int, data[0].split(',')))

boards = [*map(lambda y: [set(map(int, n.split())) for n in y], [x.split('\n') for x in data[1:]])]
boards_flipped = [[*map(set, map(list, zip(*x)))] for x in boards]

seen = set()
winners = set()
for r in rules:
    seen.add(r)
    for x in range(len(boards)):
        if any(y.issubset(seen) for y in boards[x]) or any(y.issubset(seen) for y in boards_flipped[x]):
            winners.add(x)
            if len(winners) == len(boards):
                print(r * sum(set(b for y in boards[x] for b in y).difference(seen)))
                exit()
    