# class calculator:
#     def __init__(self, num1, num2):
#         self.num1 = num1
#         self.num2 = num2

#     def add(self):
#         sum = self.num1 + self.num2
#         print(sum)
#     def sub(self):
#         diff = self.num1 - self.num2
#         print(diff)
#     def mul(self):
#         multiply = self.num1 * self.num2
#         print(multiply)
#     def div(self):
#         division = self.num1 = self.num2
#         print(division)
# s1 = calculator(12,4)
# s1.add()
# s1.sub()
# s1.mul()
# s1.div()

class Account:
    def _init_(self, account, balance):
        self.account = account
        self.balance = balance
    
    def credit(self , amount):
        self.balance += amount
        return self.balance
    
    def debit(self , amount):
        self.balance -= amount
        return self.balance
    
    def bal(self): 
        return self.balance
    
a = Account(123, 800)
print(a.credit(200))