import sys

n = int(input())
tmp = n

for i in range(5):
    if tmp % 5 == 0 and tmp >= 0:
        print((n - 3 * i) // 5 + i)
        sys.exit()
    tmp -= 3

print(-1)


