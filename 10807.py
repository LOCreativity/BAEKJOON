n = int(input())
num = [int(x) for x in input().split()]
nums = []

for i in range(n):
    nums.append(num[i])

v = int(input())
print(nums.count(v))


