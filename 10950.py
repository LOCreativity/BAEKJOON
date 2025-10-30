caseNum = int(input())
result = []

for i in range(caseNum):
    a, b = map(int, input().split())
    result.append(a + b)

for i in result:
    print(i)
