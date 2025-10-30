x, y, d, t = map(int, input().split())

distance = (x**2 + y**2) ** 0.5
case = []

case.append(distance) # 걸어서만

if distance % d == 0: case.append(float(distance / d * t)) # 뛰어서만
elif distance > d: case.append(float(distance // d * t + t))
else: case.append(float(t * 2))

if distance < d: case.append(t + d - distance) # 뛰고 걷는 거
elif distance > d: case.append(distance // d * t + (distance - distance // d * d))

print(min(case))