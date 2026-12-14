import math


while True:
    op = input("Enter operator(+,-,*,/,**,%,sqrt,quit):")
    if op == "sqrt":
            a = float(input("Enter number: "))
            if a < 0:
                print("Cannot find root of a negative number")
            else:
                print(math.sqrt(a))
            continue
    if op=="quit":
        print("goodbye")
        break
    a=float(input("Enter first number:"))
    b=float(input("Enter second number:"))  
    if op=="+":
        print(a+b)
    elif op=="-":
        print(a-b)
    elif op=="*":
        print(a*b)
    elif op=="/":
        if b==0:
            print("infinity")
        else:
            print(a/b)
    elif op=="**":
        print(a**b)
    elif op=="%":
        print(a%b)
    
    else:
        print("invalid operator")
         