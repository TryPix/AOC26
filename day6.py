import numpy as np
filename = "data/day6.txt"

with open(filename) as f:
    inp = f.read().splitlines()

adj = dict()
for pair in inp:
    sp = pair.split('-')
    u = int(sp[0])
    vs = sp[1].split(',')
    vs = set(int(v) for v in vs)
    
    if not u in adj:
        adj[u] = vs
    else:
        adj[u] = adj[u].union(vs)
    
    for v in vs:
        if not v in adj:
            adj[v] = {u}
        else:
            adj[v] = adj[v].union({u})

V = adj.keys()      
vs_sides = [v for v in V if len(adj[v]) == 3]
vs_corners = [v for v in V if len(adj[v]) == 2]

def print_grid(grid):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            print(grid[i][j], end=" ")
        print("\n")

def find_v_next_to_corner(side_vertices, corner_vertices, adj):
    for v in side_vertices:
        for c in corner_vertices:
            if c in adj[v]:
                return v
    raise Exception
        
def find_connected_component(root, vertices, adj):
    q = [root]
    explored = {v : False for v in vertices}
    explored[root] = True
    while len(q) != 0:
        u = q.pop(0)
        for v in adj[u]:
            if v not in vertices:
                continue
            if not explored[v]:
                explored[v] = True
                q.append(v)
    return [v for v in explored if explored[v] == True]

def order_side(side, vs_corners, adj):
    side_ordered = []
    done = False
    for v in side:
        for w in vs_corners:
            if w in adj[v]:
                side_ordered.append(w)
                side_ordered.append(v)
                done = True
                break
        if done:
            break

    v_left = side.copy()
    v_left.remove(v)
    while len(v_left) != 0:
        v = side_ordered[-1]
        for w in adj[v]:
            if w in side and w not in side_ordered:
                side_ordered.append(w)
                v_left.remove(w)
                break
    
    for w in adj[side_ordered[-1]]:
        if w in vs_corners:
            side_ordered.append(w)
            break
    return side_ordered

def build_grid(side, adj, vertices):
    n = len(side)
    grid = []
    
    q = list(side.copy())
    explored = {v : False for v in vertices}
    for u in side:
        explored[u] = True
    
    row = []
    while len(q) != 0:
        u = q.pop(0)
        if len(row) == n:
            grid.append(row.copy())
            row = []
        row.append(u)
        for v in adj[u]:
            if not explored[v]:
                explored[v] = True
                q.append(v)
    grid.append(row.copy())
    return grid

def find_middle(grid):
    n = len(grid)
    m = len(grid[0])
    return grid[n // 2][m // 2]

def find_rowcol_grid(v, grid):
    n = len(grid)
    m = len(grid[0])
    for i in range(n):
        for j in range(m):
            if grid[i][j] == v:
                # print("grid", grid[i][j], i, j)
                return i, j
    assert(False)

def check_plausible(i1, j1, i2, j2, i3, j3):
    return (i2 - i1) == (59 - 30) and (j2 - j1) == (29 - 47) and (i3 - i1) == (35 - 30) and (j3 - j1) == (56 - 47)

side_no_corners = find_connected_component(vs_sides[0], vs_sides, adj)
side = order_side(side_no_corners, vs_corners, adj)
grid = build_grid(side, adj, V)
ans = find_middle(grid)
# print_grid(grid)

grid = np.array(grid)
for _ in range(4):
    for i in range(2):
        row1, col1 = find_rowcol_grid(1, grid)
        row2, col2 = find_rowcol_grid(2, grid)
        row3, col3 = find_rowcol_grid(3, grid)

        plausible = check_plausible(row1, col1, row2, col2, row3, col3)
        if plausible:
            print("yay")
            break
        
        grid = np.flip(grid, i)
    
    grid = np.rot90(grid)
    
    #print(grid)
    #print('\n')

row1, col1 = find_rowcol_grid(1, grid)
row2026, col2026 = find_rowcol_grid(2026, grid)

print(row1, col1, row2026, col2026)
print(grid[row1][row2], grid[row2026][col2026])
# computed by hand lol
