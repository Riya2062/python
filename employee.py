class Employee:
    def __init__(self,salary,role,department):
        self.role=role
        self.department=department
        self.salary=salary
    
    def showDetails(self):
        print("Role:",self.role)
        print("Department:",self.department)
        print("Salary:",self.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","IT","70,000")
en=Engineer("Alice",30)
en.showDetails()

    