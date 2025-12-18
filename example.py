class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("Hy",self.name,"Your Average is:",sum/3)

s1=Student("abc",[96,81,75])
s1.avg()

s1.name="xyz"
s1.avg()
