def is_leap_year(year):
    if (year % 400 == 0 and year % 100 == 0) or (year % 4 == 0):
        return True
    else:
        return False


year = int(input("Nhap nam: "))
if year < 0:
    print("Vui long nhap nam khong am.")
else:
    print(f"{year} : ", {is_leap_year(year)})