#print the prime number 1 to 100
print("start")
def is_prime(n):
    if n<=1:
        print(n)
    elif n==2:
        print(n)
    else:
        for i in range(2,n):
            if n%i==0:
                break
        else:
            print(n)
for i in range(1,101):
    is_prime(i)