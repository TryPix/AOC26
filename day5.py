import numpy as np

filename = "data/day5.txt"

with open(filename) as f:
    buttons = f.read().replace('\n', '').replace('[', '').replace(']', '').split(' ')

nb = len(buttons)

def append(val, button):
    return int(str(val) + button[0])

def mult(val, button):
    return val * int(button[1])

def div(val, button):
    return int(np.floor(float(val) / float(button[1])))

def replace(val, button):
    str_val = list(str(val))
    for i in range(len(str_val)):
        if str_val[i] == button[0]:
            str_val[i] = button[3]
    return int("".join(str_val))

def to_octal(val):
    return int(oct(val)[2:])

def bksp(val):
    str_val = str(val)
    if len(str_val) == 1:
        return 0
    return int(str(val)[:-1])

def apply_op(val, button):
    if '-' in button:
        return replace(val, button)
    if '*' in button:
        return mult(val, button)
    if '/' in button:
        return div(val, button)
    if 'o' in button:
        return to_octal(val)
    if 'b' in button:
        return bksp(val)
    return append(val, button)

reachable = set()
for i in range(nb):
    for j in range(nb):
        for k in range(nb):
            b1, b2, b3 = buttons[i], buttons[j], buttons[k]
            val = apply_op(0, b1)
            reachable.add(val)
            val = apply_op(val, b2)
            reachable.add(val)
            val = apply_op(val, b3)
            reachable.add(val)

ans = sum(reachable)
print(ans)

reachable = {0}
old_reachable = set() 

# until convergence
while reachable != old_reachable:
    old_reachable = reachable.copy()
    for button in buttons:
        for val in old_reachable:
            if apply_op(val, button) > 9999:
                continue
            else: 
                reachable.add(apply_op(val, button))

print(sum(reachable))
