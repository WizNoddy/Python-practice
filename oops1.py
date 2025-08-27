# class student:
    
#     def __init__(self, fullname, marks):
#         self.name = fullname
#         self.marks = marks
#     print("adding new student in the database ")

# s1 = student("Shubham", "50")
# print(s1.name)
# print(s1.marks)
class student:
   
    def __init__(self, name, subject1, subject2, subject3):
        self.name = name
        self.subject1 = subject1
        self.subject2 = subject2
        self.subject3 = subject3

    def avg(self):
        average = (self.subject1+self.subject2+self.subject3)/3
        print(average)
        # return average

s1 = student("Shubham", 20, 30,20)
print(s1.name)
s1.avg()


    