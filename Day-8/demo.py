#lambda
square=lambda n:n*n
print(square(2))

#Map()
a=[1,2,3,4,5]
square=list(map(lambda n:n*n,a))
print(square)

square=list(filter(lambda n:n%2==0,a))
print(square)

name=["santhosh","sathish","athiya",]
uppercase=list(filter(lambda n:n.upper().startswith("A"),name))
print(uppercase)

#Claude tasks
#1)A lambda that squares a number
square=lambda n: n**2
square(2)

#2)Use map to double every number in a list
num=[1,2,3,4,5]
square=list(map(lambda n:n**2,num))
print(square)

#3)Use filter to keep names longer that 4 letters
student=["santhosh","sathish","sathiya","subashini","a","b"]
longer_letter=list(filter(lambda n:len(n)>=4,student))
print(longer_letter)

#4)sort a list of students(dicts with name and marks) by marks,highest first
marks=[
    ("santhosh",80),
    ("sathiya",90)
]
sorted_marks=sorted(marks,key=lambda n:n[1],reverse=True)
print(sorted_marks)