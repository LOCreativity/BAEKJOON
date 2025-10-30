hour, minute = input().split()

hour = int(hour)
minute = int(minute)

if (minute - 45 < 0):
    minute = minute - 45 + 60
    hour = hour - 1
else:
    minute = minute - 45

if hour < 0: hour = hour + 24

print(hour, minute)