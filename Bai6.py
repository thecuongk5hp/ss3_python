def sum_digits(n):
    total = 0
    n = abs(n) 

    while n > 0:
        last_digit = n % 10
        total += last_digit
        n //= 10
    return total


n = int(input("Nhập một số nguyên: "))
print("Tổng các chữ số là:", sum_digits(n))
