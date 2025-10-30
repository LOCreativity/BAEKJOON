n = int(input())
a = [int(x) for x in input().split()]
b = a[:n]
print(min(b), max(b))