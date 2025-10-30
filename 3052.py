n = []

for i in range(10):
    a = int(input())
    n.append(a%42)

b = set(n)
print(len(b))