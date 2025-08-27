class complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img
    
    def shownumber(self):
        print(f"{self.real}i+ {self.img}j")
    
    def complexadd(self, num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal,newimg)

num1 = complex(1,3)
num2 = complex(4,5)
num1.shownumber()
num2.shownumber()

num3 = num1.complexadd(num2)
num3.shownumber()