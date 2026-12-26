import numpy as np

with open("input.txt") as f:
    text = f.readlines()

text = [line.replace("\n", "") for line in text]

## search within the matrix
n, m = len(text[0]), len(text)
matrix = np.full((n, m), 0)

for i, line in enumerate(text):
    for j, char in enumerate(line):
        matrix[i][j] = 1 if char == "#" else 0


counter = 0
for k in range(1, n):
    for i in range(n-k):
        for j in range(m-k):
            if matrix[i][j] == 1 and matrix[i+k][j] == 1 and matrix[i][j+k] == 1 and matrix[i+k][j+k] == 1:
                counter+=1

print(counter)
