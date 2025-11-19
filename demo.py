# Ham khong co tham so truyen vao
def printHello():
    print("Hello, World!")


# Ham co tham so truyen vao
def total(a=10, b=20):
    """_summary_

    Args:
        a (_int_): _description_
        b (_int_): _description_

    Returns:
        _int: _tong cua 2 so nguyen
    """
    print(f"a + b : {a}  {b}")
    return a + b


# Type hints:
def getName(name: str) -> str:
    return name


# Ham lambda5t -xuw
# transferNumber = lambda a, b: a * b
# print(transferNumber(2, 3))


printHello()
print(total())
print(total(30))
print(f"getName: {getName("Nam")}")


