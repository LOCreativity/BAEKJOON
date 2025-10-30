import sys

n = int(input())
nums = list(map(int, input().split()))

if n == 1:
    print("A")
    sys.exit()

if n == 2:
    if nums[0] == nums[1]: print(nums[0])
    else: print("A")
    sys.exit()

if all(x == nums[0] for x in nums):
    print(nums[0])
    sys.exit()

if nums[1] - nums[0] == 0:
    print("B")
    sys.exit()

a = (nums[2] - nums[1]) / (nums[1] - nums[0])

if int(a) != a:
    print("B")
    sys.exit()

a = int(a)
b = nums[1] - nums[0] * a

for i in range(n - 1):
    if nums[i + 1] != nums[i] * a + b:
        print("B")
        sys.exit()

print(nums[-1] * a + b)

