with open("input.txt") as file:
    text = file.read()

system = {"o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5, "r" : 0}

def distance(p1 : str, p2 : str):
    if system[p2] - system[p1] > 0:
        return system[p2] - system[p1]
    else:
        return system[p2] - system[p1] + 6


path = text
start = "r"
idx = -1
dist = 0
while idx < len(path):
    if idx == -1:
        dist += distance(start, path[idx + 1])
        idx+=2 
    if idx > 0:
        dist += distance(path[idx - 1], path[idx])
        idx += 1
    






        






