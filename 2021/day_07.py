data = map(int, open('input/day_07.txt').read().split(","))
data = sorted([*data])
target = data[len(data)//2]
print(sum(abs(x-target) for x in data))

target = sum(data)//len(data)
print(sum(sum(range(1, abs(x-target)+1)) for x in data))



