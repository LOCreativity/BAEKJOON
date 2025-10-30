n = int(input())
i = list(map(int, input().split()))
result = -1

for k in range(max(i) + 1):
    if i.count(k) == k: result = k

if len(i) == 1 and i[0] == 1: print(1)
else: print(result)
