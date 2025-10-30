a, b, c = map(int, input().split())

if a == b and b == c: print(10000 + a * 1000)
elif a == b or b == c or a == c:
    same = 0
    if a == b: same = a
    elif b == c: same = b
    elif c == a: same = c
    print(1000 + same * 100)
else: print(max(a, b, c) * 100)