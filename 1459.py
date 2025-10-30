x, y, w, s = map(int,input().split())

total = 0

if w * 2 < s: total = (x + y) * w
elif w * 2 > s:
    if abs(x - y) % 2 == 0: total = min(x, y) * s + abs(x - y) * min(w ,s)
    else: total = min(x, y) * s + (abs(x - y) - 1) * min(w, s) + w
elif w * 2 == s: total = min(x, y) * s + abs(x - y) * w

print(total)

