def add(a,b):
    print("Addition:",a+b)
def is_prime(a):
    if a==1 or a==2:
        print("Prime number")
    elif a>2:
        for i in range(2,a):
            if a%i==0:
                print("Not prime number")
                break
        else:
            print("Prime number")

is_prime(7)


def factorial(a):
    fact=1
    for i in range(1,a+1):
        fact*=i
    print(fact)