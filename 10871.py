n, x = map(int, input().split())
a = list(map(int, input().split()))
result = []

for i in range(n):
    if a[i] < x: result.append(a[i])

for i in range(len(result) - 1):
    print(result[i], end=" ")

print(result[-1])