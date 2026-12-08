import numpy as np

filename = "data/day8.txt"

with open(filename) as f:
    seed_str, start, length = f.read().splitlines()

seed = seed_str[6:]
start = int(start[16:])
length = int(length[17:])

pw = seed
N = 0
while(len(pw) < start + length):
    sub = pw[N:N+N+1][::-1]
    pw = pw + sub
    N += 1
    
print(pw[start-1: start + length - 1])

seed = seed_str[6:]
start = start + 100000000000000
length = length

# seed = "abcde"
# start = 60 + 100000000000000
# length = 8

total_length = start + length

# total_length * 2 = N^2 + N => N^2 + N - 2 * total_length = 0 
# N = (-1 +- sqrt(1 - 4 * 1 * -2 * total_length)) / 2

steps = int(np.ceil((-1 + np.sqrt(1 - 4 * 1 * -2 * total_length)) / 2))
full_length = int(steps * (steps + 1) / 2) + len(seed)

ans = ""
for idx in range(start-1, start-1 + length):
    N = steps
    l = full_length

    while idx >= len(seed):
        len_prev_step = l - N
        copied_chunk_start_idx = N
        copied_chunk_end_idx = 2 * (N - 1)
        
        # if it was copied in the previous step
        if idx >= len_prev_step:
            idx_in_reversed_sub = idx - len_prev_step
            idx = copied_chunk_end_idx - idx_in_reversed_sub # from the back as reverse
        
        l = len_prev_step
        N = N - 1

    ans = ans + seed[idx]
    print(ans)

print(ans)
