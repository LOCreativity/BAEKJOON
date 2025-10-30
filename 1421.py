n, c, w = map(int, input().split())
woods = list() # 원래 나무
cut_woods = list() # 자른 나무 개수
cut_count = list() # 자른 횟수
sum_price = list() # 가격 모음

for i in range(n):
    woods.append(int(input()))
    cut_woods.append(0)
    cut_count.append(0)

for i in range(1, max(woods) + 1):
    sum_price.append(0)
    for j in range(n):
        if woods[j] % i == 0: cut_count[j] = woods[j] // i - 1
        else: cut_count[j] = woods[j] // i
        cut_woods[j] = woods[j] // i
        if cut_woods[j] * i * w - c * cut_count[j] < 0:
            cut_woods[j] = 0
            cut_count[j] = 0
    sum_price[i-1] = sum(cut_woods) * i * w - c * sum(cut_count)

print(max(sum_price))