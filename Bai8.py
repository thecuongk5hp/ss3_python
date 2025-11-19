def is_perfect_number(n):
    if n <= 1:
        return False

    total = 0
    for i in range(1, n // 2 + 1):
        if i % 2 == 0:
            pass
        if n % i == 0:
            total += i

    return total == n


num = int(input("Nhập một số nguyên: "))

if is_perfect_number(num):
    print(num, "là số hoàn hảo")
else:
    print(num, "không phải là số hoàn hảo")
