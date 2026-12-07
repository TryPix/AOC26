import numpy as np
from z3 import Real, solve, eq, Solver

filename = "data/day7.txt"

with open(filename) as f:
    instructions = f.read().replace(' is', '').replace(' at', '').replace(' from', '').replace(' between', '').replace(' and', '').splitlines()

resolved = {}
relative = {}
between = {}

def variable(name):
    return Real(name + '_x'), Real(name + '_y')

s = Solver()

for instr in instructions:
    parts = instr.split(' ')
    
    if len(parts) == 2:
        location, coords_str = parts[0], parts[1].split(',')
        x, y = int(coords_str[0]), int(coords_str[1])
        
        vx, vy = variable(location)
        
        s.add(vx == x)
        s.add(vy == y)
        
        resolved[location] = (x, y)
        continue
    
    if parts[1][0] == '+' or parts[1][0] == '-':
        location, relative_coords_str, relative_to = parts[0], parts[1].split(','), parts[2]
        dx, dy = int(relative_coords_str[0]), int(relative_coords_str[1])
        relative[location] = ((dx, dy), relative_to)
        
        vx, vy = variable(location)
        vxto, vyto = variable(relative_to)
        s.add(vx == vxto + dx)
        s.add(vy == vyto + dy)
        
        continue
    
    location = parts[0]
    between[location] = (parts[1], parts[2])
    
    vx, vy = variable(location)
    vxlo, vylo = variable(parts[1])
    vxhi, vyhi = variable(parts[2])
    s.add(vx - vxlo == vxhi - vx)
    s.add(vy - vylo == vyhi - vy)

print(s.check())
m = s.model()
shovel_x, shovel_y = m.eval(Real('SHOVEL_x'), model_completion=True), m.eval(Real('SHOVEL_y'), model_completion=True)
print(shovel_x, shovel_y)
xx, xy = m.eval(Real('X_x'), model_completion=True), m.eval(Real('X_y'), model_completion=True)
print(xx, xy)
