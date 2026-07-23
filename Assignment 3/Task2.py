from math import sqrt,log,sin

a = int(input("Enter a number: "))
if a < 0:
    print("The square root of a negative number is not defined.")   
else:
    print("Square root",sqrt(a))
    print("Logarithm :", log(a))
    print("Sine :", sin(a))