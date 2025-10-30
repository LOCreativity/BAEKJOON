xs, ys = map(int, input().split()) #정류장
xe, ye, dx, dy = map(int, input().split()) #현재 위치, 증가량

if dx == 0: dy = 1
elif dy == 0: dx = 1
else:
    for i in range(1, min(dx, dy) + 1):
        if dx % i == 0 and dy % i == 0 and not i == 1:
            dx //= i
            dy //= i
            break

ed = ((xs - xe) ** 2 + (ys - ye) ** 2) ** 0.5 # 현재 정류장에서와의 거리

while True:
    next = ((xs - (xe + dx)) ** 2 + (ys - (ye + dy)) ** 2) ** 0.5

    if ed <= next:
        break

    xe += dx
    ye += dy
    ed = next

print(xe, ye)
