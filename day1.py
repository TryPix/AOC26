
filename = "data/day1.txt"

with open(filename) as f:
    lines = f.readlines()

nums = []
for i in range(len(lines)):
    val = int(lines[i])
    nums.append(val)
    
hash = {}
for i in range(len(nums)):
    if nums[i] in hash:
        hash[nums[i]] += 1
    else:
        hash[nums[i]] = 1

sorted_nums = dict(sorted(hash.items(), key=lambda item: item[1]))
lst = list(sorted_nums.keys())
ans = lst[-1] * lst[-2] * lst[-3] 

print(ans)

ans2 = lst[0] * lst[1] * lst[2]

print(ans2)

