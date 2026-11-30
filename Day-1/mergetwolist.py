list1=[1,2,3,4,5]
list2=[3,4,5,6,7]
merge=[]
for i in list1+list2:
    if i not in merge:
        merge.append(i)
for i in range(len(merge)):
    for j in range(i+1,len(merge)):
        if merge[i]>merge[j]:
            temp=merge[i]
            merge[i]=merge[j]
            merge[j]=temp
print(merge)
