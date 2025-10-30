# a + b < c
import sys
a, b, c = map(int, input().split())

if b >= c:
    print(-1)
    sys.exit()

c -= b
print(a//c + 1)
