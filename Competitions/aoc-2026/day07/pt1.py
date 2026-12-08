with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

positions = {}
offsets = {}
betweens = {}

for line in lines:
    if "is at" in line:
        c, coords = line.split(" is at ")
        positions[c] = tuple(map(int, coords.split(',')))
    elif " is between " in line:
        c, coords = line.split(" is between ")
        betweens[c] = coords.split(" and ")
    else:
        a, sec = line.split(" is ")
        coords, b = sec.split(" from ")
        offsets[a] = (b, tuple(map(int, coords.split(','))))

update = True
while update:
    update = False
    for offset_key, offset_val in offsets.items():
        if offset_key not in positions and offset_val[0] in positions:
            positions[offset_key] = (
                offset_val[1][0] + positions[offset_val[0]][0],
                offset_val[1][1] + positions[offset_val[0]][1]   
            )
            update = True

    for b_key, b_val in betweens.items():
        if b_key not in positions and b_val[0] in positions and b_val[1] in positions:
            positions[b_key] = (
                (positions[b_val[0]][0] + positions[b_val[1]][0]) / 2,
                (positions[b_val[0]][1] + positions[b_val[1]][1]) / 2,
            )
            update = True

print(tuple(map(int, positions['SHOVEL'])))