n = int(input())
call = list(map(int, input().split()))
y = 0
m = 0

for i in range(n):
    y += call[i] // 30 * 10 + 10
    m += call[i] // 60 * 15 + 15

if y > m: print("M", m)
elif y < m: print("Y", y)
else: print("Y M", y)