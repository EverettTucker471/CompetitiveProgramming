with open("input.txt", "r") as f:
    lines = [l.strip() for l in f.readlines()]

nums = [int(x) for x in lines]

m = {}
for num in nums:
    if num in m:
        m[num] += 1
    else:
        m[num] = 1

nums = list(set(nums))
nums.sort(key=lambda x: m[x], reverse=True)
print(nums[0] * nums[1] * nums[2])