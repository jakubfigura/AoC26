from collections import Counter

with open("input.txt") as f:
    numbers = dict(Counter([int(line) for line in f.readlines()]))

three_least_represented = dict(sorted(numbers.items(), key=lambda x: x[1])[:3])
result = 1
for num in three_least_represented.keys():
    result *= num
print(result)
