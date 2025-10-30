n = [x for x in range(1, 31)]

for i in range(len(n) - 2):
    check = int(input())
    n.remove(check)

print(min(n))
print(max(n))