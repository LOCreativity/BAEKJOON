n = int(input())
a, b, c, d, e, f = map(int, input().split())
num = pow(n, 2) * 5
one = min(a, b, c, d, e, f)
two = min(a + b, a + c, a + d, a + e, f + b, f + c, f + d, f + e, b + c, b + d, e + c, e + d)
three = min(c, d) + min(a + b, b + f, f + e, e + a)
total = three * 4 + two * 4 * (2 * n - 3) + one * (num - 12 - 8 * (2 * n - 3))

if n > 1: print(total)
else: print(sum([a, b, c, d, e, f]) - max(a, b, c, d, e, f))