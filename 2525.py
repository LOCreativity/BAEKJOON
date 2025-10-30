hour, minute = map(int, input().split())
timer = int(input())

hour = (hour + (timer + minute) // 60) % 24
minute = (timer + minute) % 60

print(hour, minute)