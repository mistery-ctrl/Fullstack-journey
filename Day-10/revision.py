#Generators revision
##Task 1
def count_up(n):
    for i in range(1,n+1):
        yield i
for i in count_up(10):
    print(i)
##Task 2
def even_numbers(limit):
    for i in range(1,limit+1):
        if i%2==0:
            yield i
for i in even_numbers(10):
    print(i)

#loganalyzer revision
from collections import Counter
file="log.txt"
count=[]
with open(file,"r")as f:
    data=f.readlines()
for i in data:
    level=i.split(":")[0]
    count.append(level)
    if level=="ERROR":
        print(i.strip())
counts=Counter(count)
print("INFO MESSAGES:",counts["INFO"])
print("WARNING MESSAGES:",counts["WARNING"])
print("ERROR MESSAGES:",counts["ERROR"])