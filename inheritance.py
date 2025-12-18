class Car:
    color="blue"
    @staticmethod
    def start():
        print("Car started")
    @staticmethod
    def stop():
        print("Car stopped")

class XUV(Car):
    def __init__(self,name):
        self.name=name
car1=XUV("XUV400")
car1.start()
print(car1.color)
