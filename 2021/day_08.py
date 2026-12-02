#data = [*map(len, open('input/day_08.txt').read(). replace('|','').split())]
#data = [[*map(len, x.split('|')[1].split())] for x in open('input/day_08.txt').read().splitlines()]
#data = [x for y in data for x in y]
# r = sum(data.count(x) for x in [2,3,4,7])
# print(r)

# data = [x.split(' | ') for x in open('input/day_08.txt').read().splitlines()]

# rr = []
# for l in data:
#     s, o = [[*map(set, x.split())] for x in l]
#     sl = [*map(len,s)]
#     k = {1 : s[sl.index(2)], 4 :s[sl.index(4)], 7: s[sl.index(3)], 8 : s[sl.index(7)]}
#     k[3] = s[[len(x - k[1]) for x in s].index(3)]
#     k[6] = s[[len(x | k[1]) for x in s].index(7)]
#     s = [x for x in s if x not in k.values()]
#     k[5] = s[[len(x - k[6]) for x in s].index(0)]
#     k[0] = s[[len(k[5] - x) for x in s].index(1)]
#     k[9] = s[[len(x - k[5]) for x in s].index(1)]
#     k[2] = [x for x in s if x not in k.values()][0]

#     r = ''
#     for x in o:
#         for l, v in k.items():
#             if set(x) == v:
#                 r += str(l)
#     rr.append(int(r))

# print(sum(rr))


# exit()

rr = []
for l in data:
    s, o = [x.split() for x in l]
    sl = [*map(len,s)]
    one, seven, four, eight = [s[sl.index(x)] for x in [2,3,4,7]]
    nine = [x for x in s if len(set(x) - (set(four) | set(seven))) == 1 and len(x) == 6][0]
    six = [x for x in s if len(set(x) - (set(eight) - set(one))) == 1 and len(x) == 6][0]
    five = [x for x in s if len(set(six) - set(x)) == 1 and len(x) == 5][0]
    three = [x for x in s if len(set(nine) - set(x)) == 1 and len(x) == 5 and x != five][0]
    two = [x for x in s if len(set(x) - set(three)) == 1 and len(set(x) - set(nine)) == 1][0]
    zero = [x for x in s if len(set(x) - set(one)) == 4 and len(set(x) - set(nine)) == 1 and x != two][0]
    keys = {zero:0, one:1, two:2, three:3, four:4, five:5, six:6, seven:7, eight:8, nine:9}

    r = ''
    for x in o:
        for k, v in keys.items():
            if set(x) == set(k):
                r += str(v)
    rr.append(int(r))

print(sum(rr))



