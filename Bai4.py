def circle_area(radius):
    pi = 3.14159
    return pi * radius * radius


radius = float(input("Nhap ban kinh hinh tron: "))
if radius < 0:
    print("Vui long nhap so ban kinh khong am.")
else:
    print("Dien tich hinh tron la: ", circle_area(radius))