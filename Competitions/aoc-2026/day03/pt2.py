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
            for i_new in range(i + 1):
                for j_new in range(j + 1, n):
                    if grid[i_new][j_new] == '#':
                        # Checking squares above and to the right
                        offset = (i - i_new, j_new - j)  # Should be non-negative
            
                        sq = True

                        temp_i = i_new + offset[1]
                        temp_j = j_new + offset[0]

                        if not inRange(temp_i, temp_j):
                            sq = False

                        temp_i += offset[0]
                        temp_j -= offset[1]

                        if not inRange(temp_i, temp_j):
                            sq = False

                        if sq:
                            squares += 1

print(squares)