import re

filename = "data/day4.txt"

with open(filename) as f:
    barcodes = f.read().splitlines()

part2 = True
if part2:
    barcodes = ["".join(barcodes)]

def check_ith_match(barcode, i):
    n = len(barcode)
    
    for start in range(0, i):
        start_letter = barcode[start]
        for j in range(start + i, n, i):
            if start_letter == '?':
                start_letter = barcode[j]
            if barcode[j] == start_letter or barcode[j] == '?':
                continue
            return False
    
    return True

ans = 0
for barcode in barcodes:
    n = len(barcode)
    for i in range(1, n+1):
        if check_ith_match(barcode, i):
            ans += i
            break
print(ans)
