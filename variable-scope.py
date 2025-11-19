# pham vi cua bien
x = 5


def getNumber():
    global x
    x = 10
    print(f"x trong = {id(x)}")      


getNumber()       
print(f"x ngoai = {id(x)}") 


# HOF - Higher Order Function
def outer():
    y = 10

    def inner():
        
        nonlocal y 
        y = 80

    inner()

    print(f"y = {y}")


outer() # y = 80


# try finally
