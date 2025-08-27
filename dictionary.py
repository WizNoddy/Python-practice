"""dict = {
    "Name" : "Vanshika",
    "Marks" : {                #nested dictionary
        "physics":24,
        "chemistry":22,
        "biology":21,
        "maths":19,
        "english":23},
    "Percentage" : 87.8

}"""
'''print(dict["Marks"]["physics"])
print(dict["Marks"].keys())'''
'''print(dict.values())
print(dict.items())
print(dict.get("Name"))'''
"""i=1
while (i<=100):
    if(i%3==0 and i%5==0):
        print("fizzbizz")
    elif(i%3 == 0):
        print("fizz")
    elif(i%5 == 0):
        print("bizz")
    else:
        print(i)
    i+=1"""
"""
#maximum of three numbers
a = int(input("enter the number1 : "))
b = int(input("enter the number2 : "))
c = int(input("enter the number3 : "))

if(a>b and a>c):
    print("a is maximum")
elif(b>c):
    print("b is maximum")
else:
    print("c is maximum")"""

#factorial of a number
"""fact = int(input("enter the number to find the factorial: "))
b = 1
while(fact >= 1):
    b= fact * b
    fact-=1
print(b)"""

"""physics = float(input("enter physics marks: "))
chemistry = float(input("enter chemistry marks: "))
maths = float(input("enter maths marks: "))

marks = {"Physics" : physics,
         "chemistry" : chemistry,
         "maths" : maths}
print(marks)"""

info = {}
i = 1
n = int(input("enter the number of subjects: "))
while i<=n:
    subject = str(input(f"enter the {i} subject: "))
    marks = float(input(f"enter the {i} marks: "))
    info.update({subject:marks})
    i += 1
print(info)