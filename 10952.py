a = []
b = []
result = []

while(True):
    aNum, bNum = map(int, input().split())
    if aNum == 0 and bNum == 0: break
    a.append(aNum)
    b.append(bNum)
    result.append(aNum + bNum)

for i in result:
    print(i)
