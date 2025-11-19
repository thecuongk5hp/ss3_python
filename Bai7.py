def handleReverseTheNumber(n):
    negative = False 

    if n < 0:    
        negative = True
        n = abs(n)  

    reversed_number = 0

    while n > 0:      
        last_digit = n % 10
        reversed_number = reversed_number * 10 + last_digit
        n //= 10

    if negative == True: 
        return -reversed_number
    else:
        return reversed_number


n = int(input("Nhập một số nguyên: "))
print(handleReverseTheNumber(n))
