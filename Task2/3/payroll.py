class Employee:
    def __init__(self,name,basic):
        self.name=name
        self.basic=basic
    def salary(self):
        return self.basic

class Manager(Employee):
    def salary(self):
        return self.basic+self.basic*0.2

class Developer(Employee):
    def salary(self):
        return self.basic+self.basic*0.1

class Intern(Employee):
    def salary(self):
        return self.basic-self.basic*0.05

m=Manager("Femi",5000)
d=Developer("Hiba",4000)
i=Intern("Nili",2000)

print(m.name,"Salary:",m.salary())
print(d.name,"Salary:",d.salary())
print(i.name,"Salary:",i.salary())
