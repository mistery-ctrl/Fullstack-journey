#Palindrome program 
def is_palindrome(name):
    rev=""
    for i in name:
        rev=i+rev
    if rev==name:
        print("This is palidrome")
    else:
        print("This is not palidrome")

is_palindrome("santhosh")
is_palindrome("madam")

def count_vowels(vowelname):
    count=0
    for i in vowelname:
        
        if i in "aeiou":
            count+=1
    print(count)
count_vowels("abcdefghijklmnopqrstuvwxyz")

def find_max(numlist):
    max=numlist[0]
    for i in numlist:
        if i>max:
            max=i
    print("Largest number in the list is",max)
a=[1,2,3,4,5,6,7,8]
find_max(a)

def is_prime(n):
    if n<=1:
        print("Prime")
    elif n==2:
        print("Prime")
    else:
        for i in range(2,n):
            if n%i==0:
                print("Not prime")
                break
            else:
                print("prime")

is_prime(2)
is_prime(1)
is_prime(3)

def fizzbuzz(n):
    for i in range(1,n+1):
        if i%3==0 and i%5==0:
            print("FizzBuzz")
        elif i%5==0:
            print("Buzz")
        elif i%3==0:
            print("Fizz")
        else:
            print(i)
fizzbuzz(15)
#count_vowels,find_max(list),is_prime,fizzbuzz(n)