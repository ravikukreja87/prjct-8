num1 = int(input("Enter the first number: "))                                     
num2 = int(input("Enter the second number: " ))
num3 = int(input("Enter the third number: "))

print(f"\nBefore swap: a = {num1}, b = {num2}, c = {num3}")

    
num1, num2, num3 = num2,num3,num1

print(f"After swap: a = {num1}, b = {num2}, c = {num3}")