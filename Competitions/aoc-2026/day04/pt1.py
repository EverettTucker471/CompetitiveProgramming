with open("sample.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

codes = lines

rtn = 0
for code in codes:
    n = len(code)

    instructions = n
    for k in range(1, n + 1):
        assign = ['?'] * k

        valid = True
        for i, c in enumerate(code):
            if c != '?':
                if assign[i % k] == '?':
                    assign[i % k] = c
                elif assign[i % k] != c:
                    valid = False
                    break

        if valid:
            instructions = k
            break

    # print(instructions)
    rtn += instructions

print(rtn)