list1=[1,2,3,4,5]
list2=[3,4,3,3,4,5,5,5,5,6,7]
common=[]
for i in list1:
    if i in common:
        continue
    elif i in list2:
        common.append(i)
print(common)