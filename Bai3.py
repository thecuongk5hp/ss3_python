def factorial(n):
    result = 1
    i = 1
    while i <= n:
        result *= i
        i += 1
    return result


n = int(input("Nhap so nguyen duong: "))
if n < 0:
    print("Vui long nhap so nguyen duong.")
else:
    print(f"{n}! = ", factorial(n))

