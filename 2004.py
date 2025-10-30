def count_num(n, p):
    count = 0
    div = p
    while (div <= n):
        count += n // div
        div *= p
    return count

n, m = map(int, input().split())

num_of_two = count_num(n, 2) - count_num(m, 2) - count_num(n - m, 2)
num_of_five = count_num(n, 5) - count_num(m, 5) - count_num(n - m, 5)

print(min(num_of_two, num_of_five))