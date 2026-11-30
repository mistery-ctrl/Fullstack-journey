a="I am software developer"
frequency={}
for i in a:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
for i,j in frequency.items():
    print(f"{i}:{j}")