import sys

t = int(sys.stdin.readline().rstrip())
result = []

for i in range(t):
    a, b = map(int, sys.stdin.readline().rstrip().split())
    result.append(a + b)

for i in result:
    print(i)
