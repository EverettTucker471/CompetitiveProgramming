import numpy as np


with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

count = 0
idx_map = {}

# Stage 1, determining unique values
for line in lines:
    tokens = line.split()
    for tok in tokens:
        if tok.isupper():
            if tok not in idx_map: 
                idx_map[tok] = count
                count += 1

# 2 * idx_map[A] = Ax, 2 * idx_map[A] + 1 = Ay
mat = [[0 for _ in range(2 * count)] for __ in range(2 * len(lines))]
vec = [0 for _ in range(2 * len(lines))]

# Creating the system
for line_idx, line in enumerate(lines):
    if "is at" in line:
        c, coords = line.split(" is at ")
        x, y = tuple(map(int, coords.split(',')))
        # Assigning X
        mat[line_idx * 2][idx_map[c] * 2] = 1
        vec[line_idx * 2] = x
        # Assigning Y
        mat[line_idx * 2 + 1][idx_map[c] * 2 + 1] = 1
        vec[line_idx * 2 + 1] = y
    elif " is between " in line:
        a, coords = line.split(" is between ")
        b, c = coords.split(' and ')
        # Assigning X
        mat[line_idx * 2][idx_map[a] * 2] = 1
        mat[line_idx * 2][idx_map[b] * 2] = -0.5
        mat[line_idx * 2][idx_map[c] * 2] = -0.5
        # Assigning Y
        mat[line_idx * 2 + 1][idx_map[a] * 2 + 1] = 1
        mat[line_idx * 2 + 1][idx_map[b] * 2 + 1] = -0.5
        mat[line_idx * 2 + 1][idx_map[c] * 2 + 1] = -0.5
    else:
        a, sec = line.split(" is ")
        coords, b = sec.split(" from ")
        x, y = tuple(map(int, coords.split(',')))
        # Assigning X
        mat[line_idx * 2][idx_map[a] * 2] = 1
        mat[line_idx * 2][idx_map[b] * 2] = -1
        vec[line_idx * 2] = x
        # Assigning X
        mat[line_idx * 2 + 1][idx_map[a] * 2 + 1] = 1
        mat[line_idx * 2 + 1][idx_map[b] * 2 + 1] = -1
        vec[line_idx * 2 + 1] = y

m = np.array(mat, dtype=np.float32)
v = np.array(vec, dtype=np.float32)

sol, _, _, _ = np.linalg.lstsq(m, v, rcond=None)

# Fetching Answer
ans_idx = idx_map['X']
print(f'{int(sol[ans_idx * 2])},{int(sol[ans_idx * 2 + 1])}')