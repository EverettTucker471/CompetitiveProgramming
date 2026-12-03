with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

grid = lines
m = len(grid)
n = len(grid[0])

def inRange(i, j):
    return 0 <= i < m and 0 <= j < n and grid[i][j] == '#'

squares = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] == '#':
            for s in range(1, max(n, m)):
                if inRange(i, j + s) and inRange(i + s, j) and inRange(i + s, j + s):
                    squares += 1

print(squares)