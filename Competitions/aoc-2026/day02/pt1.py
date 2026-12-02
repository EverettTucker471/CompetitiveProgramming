with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

prog = lines[0]
m = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

dist = 0
pos = 'r'
for c in prog:
    if c == pos:
        dist += 6
        continue
    elif m[pos] < m[c]:
        dist += m[c] - m[pos]
    else:
        dist += 6 - m[pos] + m[c]
    pos = c

print(dist)