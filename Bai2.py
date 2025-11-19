def soNT(n):
    if n < 2:
        return False
    
    i = 2
    while i <= (n**0.5):
        if n % i == 0:
            return False
        i += 1
    return True


a = int(input("Nhap so nguyen: "))
if soNT(a):
    print(f"{a} la so nguyen to")
else:
    print(f"{a} khong phai so nguyen to")