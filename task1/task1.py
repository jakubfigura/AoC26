from collections import Counter

with open("input.txt") as f:
    numbers  = [tup[0] for tup in Counter([int(line) for line in f.readlines()]).most_common(3)]

result = 1 
for num in numbers:
    result *= num
print(result)

    



