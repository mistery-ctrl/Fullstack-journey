a=[1,22,12,2,23,23,23,22,22,22]
frequency={}
for i in a:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print(frequency)
highest=0
number=0
for i,j in frequency.items():
    if highest<j:
        highest=j
        number=i
print(highest,":",j)