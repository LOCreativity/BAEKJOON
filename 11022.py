t = int(input())
a = []
b = []
result = []

for i in range(t):
    aNum, bNum = map(int, input().split())
    a.append(aNum)
    b.append(bNum)
    result.append(aNum + bNum)

for i in range(t):
    print("Case #" + str(i + 1) + ": " + str(a[i]) + " + " + str(b[i]) + " = " + str(result[i]))