
from itertools import permutations

filename = "data/day2.txt"

with open(filename) as f:
    inp = f.read()
    
inp = inp.strip('\n')
n = len(inp)

pattern = "roygbv"
waypoints = ""

many = 1000
for i in range(many):
    waypoints += pattern 

idx = 0
i = 0
ans = 0
for i in range(n):
    target = inp[i]
    for j in range(1, 7):
        if waypoints[idx + j] == target:
            ans += j
            idx = idx + j
            break

print(ans)



ideal = "rvbgyo"
counts = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
for i in range(n):
    counts[inp[i]] += 1

print(counts)
ans = 0
ans = sum([max(0, 6 * (v - 1)) for v in counts.values()]) + 6
ans += 5 + 5 + 5 + 4
print(ans)
