import numpy as np

with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]


adj = {}
for line in lines:
    a, verts = line.split('-')
    verts = [int(x) for x in verts.split(',')]
    a = int(a)

    for v in verts:
        if a in adj:
            adj[a].append(v)
        else:
            adj[a] = [v]

        if v in adj:
            adj[v].append(a)
        else:
            adj[v] = [a]

# This is like making a puzzle!
n = int(len(adj) ** 0.5)
grid = [[0 for _ in range(n)] for __ in range(n)]
corners = [x for x in adj.keys() if len(adj[x]) == 2]

# WLOG
grid[0][0] = corners[0]
used = set()
used.add(grid[0][0])

# First row
for j in range(1, n):
    for v in adj[grid[0][j - 1]]:
        if v not in used and len(adj[v]) < 4:
            grid[0][j] = v
            used.add(grid[0][j])
            break

# subsequent rows
for i in range(1, n):
    for j in range(0, n):
        for v in adj[grid[i - 1][j]]:
            if v not in used:
                grid[i][j] = v
                used.add(grid[i][j])

g = np.array(grid)
g = np.rot90(g, k=2)
grid = g.tolist()
one_pos = [(i, j) for i in range(n) for j in range(n) if grid[i][j] == 1][0]
two_pos = [(i, j) for i in range(n) for j in range(n) if grid[i][j] == 2][0]
thr_pos = [(i, j) for i in range(n) for j in range(n) if grid[i][j] == 3][0]

print(one_pos)
print(two_pos)
print(thr_pos)
poses = [one_pos, two_pos, thr_pos]

coords = [(47,30), (29,59), (56,35)]
offset = (-20, -26)

spec_pos = [(i, j) for i in range(n) for j in range(n) if grid[i][j] == 2026][0]
print(spec_pos[0] - offset[0], spec_pos[1] - offset[1])


# Visually aligning
# coords = [tuple(map(sum, zip(x, offset))) for x in coords]
# print(coords)

# for i in range(n):
#     for j in range(n):
#         for k, c in enumerate(coords):
#             if (i, j) == c:
#                 grid[i][j] = str(k + 3)
#                 break

#         for k, pos in enumerate(poses):
#             if (i, j) == pos:
#                 grid[i][j] = str(k)
#                 break

#         if isinstance(grid[i][j], int):
#             grid[i][j] = '.'

#     print(" ".join(grid[i]))
