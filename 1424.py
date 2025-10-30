import math

def exponent_of_13(n):
    exp = 0
    while n % 13 == 0 and n > 1:
        n //= 13
        exp += 1
    return exp if n == 1 else 1

n = int(input())  # 노래 개수
l = int(input())  # 노래 길이 (초 단위)
c = int(input())  # CD 용량 (초 단위)

max_cd = (c + 1) // (l + 1)
sum = 0
count = 1

for i in range(n - 1):
    if count == max_cd:
        sum += 1
        count = 1
        continue
    count += 1

if count % 13 == 0 and count != 0:
    if sum == 0 or max_cd - count <= 1: sum += exponent_of_13(n) + 1
    else: sum += 1
else: sum += 1

print(sum)




"""
if l > c:
    print(0)
    sys.exit()

total = 0
sum = 0
count = 0

for i in range(n):
    sum += l
    count += 1
    if sum == c or c - sum == 1 or sum + l + 1 >= c:
        total += 1
        sum = 0
        count = 0
        continue
    sum += 1

if sum != 0: total += 1
if count % 13 == 0 and count != 0: total += 1
"""
# print(total)