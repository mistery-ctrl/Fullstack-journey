a="programming"
frequency={}
for i in a:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print(frequency)