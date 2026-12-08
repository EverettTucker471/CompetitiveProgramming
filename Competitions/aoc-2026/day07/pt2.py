with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

positions = {}
offsets = {}
betweens = {}

unique = set()
for line in lines:
    if "is at" in line:
        c, coords = line.split(" is at ")
        positions[c] = tuple(map(int, coords.split(',')))
        unique.add(c)
    elif " is between " in line:
        c, coords = line.split(" is between ")
        unique.add(c)
        if c in betweens:
            betweens[c].append(coords.split(" and "))
        else:
            betweens[c] = [coords.split(" and ")]
        unique.add(coords.split(" and ")[0])
        unique.add(coords.split(" and ")[1])
    else:
        a, sec = line.split(" is ")
        coords, b = sec.split(" from ")
        offset = tuple(map(int, coords.split(',')))
        unique.add(a)
        unique.add(b)
        if a in offsets:
            offsets[a].append((b, offset))
        else:
            offsets[a] = [(b, offset)]

        if b in offsets:
            offsets[b].append((a, (-offset[0], -offset[1])))  
        else:
            offsets[b] = [(a, (-offset[0], -offset[1]))]      

print(len(unique))

update = True
while update:
    update = False
    for offset_key, offset_list in offsets.items():
        if offset_key not in positions:
            for off_tuple in offset_list:
                if off_tuple[0] in positions:
                    positions[offset_key] = (
                        off_tuple[1][0] + positions[off_tuple[0]][0],
                        off_tuple[1][1] + positions[off_tuple[0]][1]   
                    )
                    update = True
                    break

    for b_key, b_list in betweens.items():
        if b_key not in positions:
            for b in b_list:
                if b[0] in positions and b[1] in positions:
                    positions[b_key] = (
                        (positions[b[0]][0] + positions[b[1]][0]) / 2,
                        (positions[b[0]][1] + positions[b[1]][1]) / 2,
                    )
                    update = True
                    break

        for b in b_list:
            if b[0] not in positions and b_key in positions and b[1] in positions:
                positions[b[0]] = (
                    (2 * positions[b_key][0] - positions[b[1]][0]),
                    (2 * positions[b_key][1] - positions[b[1]][1])
                )
                update = True
                break

        for b in b_list:
            if b[1] not in positions and b_key in positions and b[0] in positions:
                positions[b[1]] = (
                    (2 * positions[b_key][0] - positions[b[0]][0]),
                    (2 * positions[b_key][1] - positions[b[0]][1])
                )
                update = True
                break
        

    # for k1, v1_list in betweens.items():
    #     for k2, v2_list in betweens.items():
    #         if k1 == k2: continue

    #         for v1 in v1_list:
    #             for v2 in v2_list:
    #                 a1, b1 = v1
    #                 a2, b2 = v2

    #                 # At least one from each is known
    #                 if a1 in positions and b2 in positions:  # WLOG for symmetry
    #                     if k1 == a2 and k2 == b1:
    #                         positions[k1] = (
    #                             (2 * positions[a1][0] + positions[b2][0]) / 3,
    #                             (2 * positions[a1][1] + positions[b2][1]) / 3
    #                         )
    #                         positions[k2] = (
    #                             (positions[a1][0] + 2 * positions[b2][0]) / 3,
    #                             (positions[a1][1] + 2 * positions[b2][1]) / 3
    #                         )
    #                         update = True
                            
print(len(positions))
print(positions['X'])

print(positions['GWSHD'])