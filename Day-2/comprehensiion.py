#Task 1
a=[1,2,3,4,5,6 ,7]
b=[x*x for x in a ]
print(b)

c=[x for x in a if x%2==0]
print(c)
d={x:x*x*x for x in a }
print(d)