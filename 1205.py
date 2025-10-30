import sys

n, score, p = map(int, input().split())
rank = n+1

if n == 0:
    print(1)
    sys.exit()
else:
    scores = list(map(int, input().split()))
    scores.sort(reverse = True)

    for i in range(n):
        if score >= scores[i]:
            scores.insert(i, score)
            rank = i + 1
            if len(scores) > p and score != scores[-1]:
                scores.pop()
                n += 1
            break

if n == len(scores): scores.append(score)

if p == len(scores): print(rank)
elif p < len(scores): print(-1)
else: print(rank)