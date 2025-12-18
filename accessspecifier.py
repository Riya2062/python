class Person:
    __name="anonymous"

    def __hello(self):   #private method

        print("Hello")
    def welcome(self):
        self.__hello()

p1=Person()
print(p1.welcome())
    
