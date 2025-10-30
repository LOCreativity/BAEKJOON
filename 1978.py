n = int(input())
nums = list(map(int, input().split()))
count = 0

for i in nums:
    check = 0
    for j in range(2, i//2 + 1):
        if i % j == 0:
            check = 1
            break
    if not check: count += 1

if 1 in nums: count -= 1
print(count)