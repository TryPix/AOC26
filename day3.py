filename = "data/day3.txt"

with open(filename) as f:
    grid = f.read().splitlines()

n = len(grid)
m = len(grid[0])


def in_bounds(i, j, n, m):
    return i < n and j < m

def squares_at(i, j, square_size, grid, n, m, shifting=True):
    
    ans = 0
    for shift in range(0, m-1):
        if shift >= square_size - 1:
            continue # can shift into another square
        if not (in_bounds(i, j + shift, n, m) and
                in_bounds(i + square_size - 1 - shift, j, n, m) and 
                in_bounds(i + shift, j + square_size - 1, n, m) and 
                in_bounds(i + square_size - 1, j + square_size - 1 - shift, n, m)):
            continue
        
        if ('#' == 
            grid[i][j + shift] == 
            grid[i + square_size - 1 - shift][j] == 
            grid[i + shift][j + square_size - 1] == 
            grid[i + square_size - 1][j + square_size - 1 - shift]):
            
            # print(f"({i}, {j}), square_size={square_size}, shift={shift}")
            ans += 1
    
    return ans

n_squares = 0
for square_size in range(2, m+1):
    # print(square_size)
    for i in range(n):
        for j in range(m):
            n_squares +=  squares_at(i, j, square_size, grid, n, m)

print(n_squares)
