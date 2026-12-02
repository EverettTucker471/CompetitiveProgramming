with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

prog = lines[0]
m = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
order = {'r': 0, 'o': 5, 'y': 4, 'g': 3, 'b': 2, 'v': 1}

# Sorting prog
prog_list = list(prog)
prog_list.sort(key=lambda x: order[x], reverse=False)
prog = "".join(prog_list)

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