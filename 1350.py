n = int(input())
files = map(int, input().split())
cluster = int(input())
space = 0

for i in files:
    if i != 0:
        if i <= cluster: space += cluster
        elif i % cluster != 0: space += cluster * (i // cluster) + cluster
        else: space += cluster * (i // cluster)

print(space)
