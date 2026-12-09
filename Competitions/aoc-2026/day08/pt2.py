import sys
import math

with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

seed = lines[0].split(': ')[-1]
start = int(lines[1].split(': ')[-1])
pass_len = int(lines[2].split(': ')[-1])

def traceIdx(n, i, start_len):
    """Traces index i at current step n"""
    if n == 0:
        return i

    cur_len = start_len + (n * (n + 1)) // 2
    prev_len = cur_len - n
    if i < prev_len:
        return traceIdx(n - 1, i, start_len)
    else:
        offset = cur_len - i - 1
        return traceIdx(n - 1, n - 1 + offset, start_len)

seed_len = len(seed)
start += 100000000000000
max_n = 2 * int(math.sqrt(start))
sys.setrecursionlimit(max_n + 10)

indices = [traceIdx(max_n, start + i - 1, seed_len) for i in range(pass_len)]
print("".join(seed[idx] for idx in indices))