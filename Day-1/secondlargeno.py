a=[1,2,3,2,3,4,4,5,3,2,4,5,6,7,8,2]
b=[]
for i in a:
    if i not in b:
        b.append(i)
for i in range(len(b)):
    for j in range(i+1,len(b)):
        b[i],b[j]=b[j],b[i]
print(b[-2])