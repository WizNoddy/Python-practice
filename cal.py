"""def cal(a,b):
    operation = input("enter the operation you wan to perform(+,-,*,/,%): ")
    if(operation == "+"):
        print(a+b)
    elif(operation == "*"):
        print(a*b)
    elif(operation == "-"):
        print(a-b)
    elif(operation == "/"):
        print(a/b)
    elif(operation == "%"):
        print(a%b)
value1 = float(input("enter the value of number1: "))
value2 = float(input("enter the value of number2: "))
cal(value1,value2)"""

def factorial(fact):
    b = 1
    while(fact >= 1):
        b= fact * b
        fact-=1
    return b
a = int(input("enter the number to find the factorial: "))

print(factorial(a))