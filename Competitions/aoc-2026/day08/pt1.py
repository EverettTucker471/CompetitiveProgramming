with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

s = lines[0].split(': ')[-1]
start = int(lines[1].split(': ')[-1])
end = int(lines[2].split(': ')[-1])

i = 0
while len(s) < start + end:
    a = s[i:(2 * i + 1)]
    s += a[::-1]
    i += 1

print(s[(start-1):(start + end - 1)])