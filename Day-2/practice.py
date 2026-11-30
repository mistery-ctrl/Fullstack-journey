#Warm-up 1  (Reverse the string)
a="programming"
rev=""
for i in a:
    rev=i+rev
print(rev)

#Warm-up 2  (Largest number in the list)
a=[1,2,32,12,21,4,2,42,42,12,5,23,]
max=a[0]
for i in a:
    if max<i:
        max=i

print(f"Maximum no. in the list is {max}")
