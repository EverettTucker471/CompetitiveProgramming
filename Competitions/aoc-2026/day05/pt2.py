with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

buttons = lines[0]

def toOctal(x):
    digits = []
    while x > 0:
        digits.append(x % 8)
        x //= 8

    rtn = 0
    for d in digits[::-1]:
        rtn *= 10
        rtn += d

    return rtn

ops = {
    '': [],
    '*': [],
    '/': [],
    '->': [],
    'oct': [],
    'bksp': [],
}

for o in buttons.split():
    o = o.strip('[').strip(']')

    if o == 'bksp' or o == 'oct':
        ops[o] = [True]  # Placeholder
    elif '*' in o:
        x = o.strip('*')
        ops['*'].append(int(x))
    elif '/' in o:
        x = o.strip('/')
        ops['/'].append(int(x))
    elif '->' in o:
        x, y = o.split('->')
        ops['->'].append((x, y))  # Leaving as strings
    else:
        ops[''].append(int(o))

cur_set = set()
cur_set.add(0)

def canAdd(s, x):
    if x < 10000:
        s.add(x)

update = True
while update:
    next_set = set()

    for x in cur_set:
        if ops['bksp']:
            canAdd(next_set, x // 10)
        if ops['oct']:
            canAdd(next_set, toOctal(x))
        for num in ops['*']:
            canAdd(next_set, x * num)
        for num in ops['/']:
            canAdd(next_set, x // num)
        for num in ops['']:
            canAdd(next_set, x * 10 + num)
        for pair in ops['->']:
            a, b = pair
            canAdd(next_set, int(str(x).replace(a, b)))

    update = False
    for x in next_set:
        if x not in cur_set:
            update = True
            cur_set.add(x)

sum = 0
for x in cur_set:
    sum += x
print(sum)
