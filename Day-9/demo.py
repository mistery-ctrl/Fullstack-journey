""" def log_action(func):
    def wrapper(*a,**b):
        print(f"Action:{func.__name__}")
        
        return func(*a,**b)
    return wrapper
@log_action
def hello():
    print("Hello world!")
hello()

#Iterators
num=[1,3,4,5,5]
result=iter(num)

while True:
    try:
        print(next(result))
    except StopIteration:
        break
 """
""" #Generators
def count_up(n):
    for i in range(1,n+1):
        yield i
for i in count_up(10):
    print(i)
print("-----------------------------")
def even_numbers(limit):
    for i in range(1,limit+1):
        if i%2==0:
            yield i
for i in even_numbers(10):
    print(i) """
""" 
#fibanossi
print("fibanosi")
def fibonacci(n):
    seq=[0,1]
    if n<=0:
        yield 0
    elif n==1:
        yield 1
    else:
        for i in range(2,n):
            seq.append(seq[-1]+seq[-2])
        count=0
        for i in seq:
            count+=seq[i]
        return count
            

    
    
for i in fibonacci(10):
    print(i)
 """


""" #Context manager
class Context_manager:
    def __enter__(self):
        print("Start")
        return "santhosh"
    def __exit__(self, exc_type, exc, tb):
        print("End")

with Context_manager () as obj:
    print("santhosh is the best software developer!")
    print(obj) """
from collections import Counter
sentence="santhosh is the best software developer"
a=Counter(sentence.split())
print(a["santhosh"])
