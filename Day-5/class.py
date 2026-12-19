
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
user.withdraw(50)