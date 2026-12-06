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

print(grid[n // 2][n // 2])