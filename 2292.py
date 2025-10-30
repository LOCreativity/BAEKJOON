n = int(input())
count = 1

while 3 * count * (count - 1) + 1 < n: count += 1

print(count)