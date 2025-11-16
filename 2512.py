def binary_search(m, regions):
    regions.sort()
    start = 0 # 최소 상한액
    end = regions[-1] # 최대 상한액

    if regions[0] > m: return m

    while start <= end:
        mid = (start + end) // 2
        total = 0
        for request in regions:
            if mid <= request: total += mid
            else: total += request
        if total > m: end = mid - 1
        else: start = mid + 1

    return min(start, end, mid)

n = int(input())
regions = list(map(int, input().split()))
m = int(input())

print(binary_search(m, regions))
