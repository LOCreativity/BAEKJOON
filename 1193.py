x = int(input())
count = 1
sum = count * (count + 1) / 2

while(sum < x):
    count += 1
    sum = count * (count + 1) // 2

start = (count - 1) * count // 2 + 1
a, b = 0, 0

i = x - start

if count % 2 != 0:
    a = count - i
    b = 1 + i
else:
    a = 1 + i
    b = count - i


print(a, b, sep="/")
