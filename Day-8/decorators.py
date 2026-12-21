""" #Actual working procedure in the decorators
def decorators(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper
def hello():
    print("Hello world")
hello=decorators(hello)
hello()

#decorators syntax and example
def decorators(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper
@decorators
def hello():
    print("Hello world")
hello()
 """
""" def decorators_add(func):
    def wrapper(*args,**kwargs):
        result=func(*args,**kwargs)
        return result
    return wrapper
@decorators_add
def add(a,b):
    return a+b
print(add(1,2))

def name(func):
    def wrapper(*args,**kwargs):
        print("Before")
        func(*args,**kwargs)
        print("After")
    return wrapper
@name
def greet(name):
    print("Hello",name)
greet("santhosh") """

""" def decorator(func):
    def wrapper(*args,**kwrags):
        print("Welcome")
        result=func(*args,**kwrags)
        return result
    return wrapper
@decorator
def hello():
    print("Hello world!")
hello()
@decorator
def add(a,b):
    print(a+b)
    return a+b

print(add(1,2)) """

""" def decorators(func):
    count=1
    def wrapper():
        nonlocal count
        print(count)
        func()
        count+=1
    return wrapper
@decorators
def hello():
    pass
hello()
hello()
hello() """

""" def outer():
    print("Outer function")
    def inner():
        print("Inner function")
    inner()
outer()
 """

""" def outer():
    def inner():
        print("Hello from inner function")
    return inner
result=outer()
result() """

""" def my_decorator(func):
    def wrapper(*a,**b):
        print("Before")
        func(*a,**b)
        print("After")
    return wrapper
@my_decorator
def hello(name):
    print("Welcome to",name)
hello("santhosh") """
""" 
def decorators(func):
    def wrapper(*a,**b):
        print("Before")
        result=func(*a,**b)
        print("After")
        return result
    return wrapper
@decorators
def add(a,b):
    return a+b
print(add(1,2)) """
""" 

def decorators(func):
    count=0
    def wrapper():
        nonlocal count
        count+=1
        print("count",count)
        func()
    return wrapper
@decorators
def hello():
    print("Hello world!")
hello()
hello()
hello() """

""" def login_required(func):
    is_logged_in=False
    count=0
    def wrapper():
        nonlocal is_logged_in,count
        if count==2:
            is_logged_in=True
        if is_logged_in:
            func()
        else:
            print("Please login first!")
        count+=1
    return wrapper
@login_required
def dashboard():
    print("You successfully loged in")
dashboard()
dashboard()
dashboard()
dashboard()
dashboard() """

import time
def timer(func):
    def wrapper():
        start=time.perf_counter()
        print("Execution started")
        func()
        end=time.perf_counter()
        print("Execution stoped")
        print(start,end)
        print("Total time:",end-start)
    return wrapper
@timer
def hello():
    for i in range(100000):
        pass
hello()