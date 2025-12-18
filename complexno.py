class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def showNumber(self):
        print(self.real,"i +",self.img,"j")

    def __add__(self,num2):       ##dunder function
        real=self.real + num2.real
        img=self.img + num2.img
        return Complex(real,img)

    

c1=Complex(3,4)
c1.showNumber()

c2=Complex(5,6)
c2.showNumber()

c3=c1+c2              #bcz of dunder function
c3.showNumber()