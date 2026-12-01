
#Sum of two number
def sum(a,b):
    return(a+b)
print(sum(2,3))
#Return the odd or even
def is_even(a):
    if a%2==0:
        return True
    else:
        return False
print(is_even(23))

#Greeting with a default argument
def greet(name,greeting="hello"):
    print(greeting ,name)
greet("santhosh","Hii")

#*args
def total(*num):
    totalnum=0
    for i in num:
        totalnum=totalnum+i
    print(totalnum)
total(12,12,12,12)

#factorial
def fact(n):
    factorial=1
    for i in range(1,n+1):
        factorial*=i
    print(factorial)
fact(5)