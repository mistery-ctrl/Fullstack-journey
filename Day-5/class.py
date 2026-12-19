""" 
class car:
    def __init__(self,brand,color,year):
        self.brand=brand
        self.color=color
        self.year=year
    def display(self):
        print("Brand:",self.brand)
        print("color:",self.brand)
        print("year",self.year)
car1=car("BMW","Black",2020)
car1.display()

class student:
    name="santhosh" 
    marks=90
    def show(self):
        print("Student:",self.name)
        print("Mark:",self.marks)
s1=student()
s1.show()

class bankaccount:
    balance=100
    def deposit(self,amount):
        self.balance+=amount
        print("Your Bank Balance is",self.balance)
    def withdraw(self,amount):
        self.balance-=amount
        print("Your Bank Balance is",self.balance)
    def bankbalance(self):
        print("Your Bank Balance is",self.balance)
user=bankaccount()
user.bankbalance()
user.deposit(100)
user.withdraw(50) """

""" class person:
    def __init__(self,name):
        self.name=name
class student(person):
    def __init__(self, name):
        super().__init__(name)
    course="BCA"
    def display(self):
        print("Name:",self.name)
        print("course:",self.course)
s1=student("Santhosh")
s1.display() """

""" class person:
    name="santhosh"
    age=20
    def introduce(self):
        print("I am",self.name)
        print("My age is",self.age)
class student(person):
    marks=90
    def introduce(self):
        super().introduce()
        print("My marks is ",self.marks)
class teacher(person):
    subject="Python"
    def introduce(self):
        super().introduce()
        print("My subject is",self.subject)

p=person()
s=student()
t=teacher()
p.introduce()
s.introduce()
t.introduce()
 """

""" class employee:
    name="santhosh"
    _age=20
    _salary=200000
    def get_salary(self):
        print("Salary is",self._salary)
    def set_salary(self,amount):
        self._salary=amount
class student(employee):
    def display(self):
        print(self._age)
    def display1(self):
        print(self._salary)

e=employee()
s=student()

print(e.name)
e.get_salary()
e.set_salary(300000)
e.get_salary()
s.display()
s.display1()
     """

""" class bankaccount:
    __balance=100
    def deposit(self,amount):
        self.__balance+=amount
        print("Your Bank Balance is",self.__balance)
    def withdraw(self,amount):
        self.__balance-=amount
        print("Your Bank Balance is",self.__balance)
    def bankbalance(self):
        print("Your Bank Balance is",self.__balance)
user=bankaccount()
user.bankbalance()
user.deposit(100)
user.withdraw(50)
print(user.__balance) """

""" class dog:
    def speak(self):
        print("Dog barks")
class cat:
    def speak(self):
        print("Cat meows")
class cow:
    def speak(self):
        print("cow maaa")
d=dog()
p=cat()
c=cow()
list=[d,p,c]
for i in list:
    i.speak()
 """

class student:
    def __init__(self):
        self.name="santhosh"
        self.age=20
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"
    def __repr__(self):
        return f"{self.name,self.age}"
s=student()
print(str(s))
print(repr(s))