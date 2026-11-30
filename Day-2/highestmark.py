#Find the highest mark in the dictionary
a={
    "santhosh":100,
    "sathish":100,
    "vijay":80,
    "Varshini":101
}

topper=0
toppername="" 
for i,j in a.items():
    if topper<j:
        topper=j
        toppername=i
print(f"Topper name is {toppername} and the mark is {topper}")