n, m = map(int, input().split())
basket = [x for x in range(1, n + 1)]

for i in range(m):
    a, b = map(int, input().split())
    basket = basket[0:a-1] + list(reversed(basket[a-1:b])) + basket[b:]
    print(*basket)
print(*basket)