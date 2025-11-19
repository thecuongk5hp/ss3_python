def tinhHieu(a, b):
    hieu = a - b
    print(f"Hieu cua {a} - {b} = {hieu}")


def tinhTich(a, b):
    return a * b


a = int(input("Nhap so a: "))
b = int(input("Nhap so b: "))

tinhHieu(a, b)
ketQuaTich = tinhTich(a, b)
print(f"Tich cua {a} * {b} = {ketQuaTich}")



