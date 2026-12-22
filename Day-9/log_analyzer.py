#log_analyzer
from collections import Counter
file="log.txt"

def read_lines(filename):
    with open(filename,"r")as f:
        data=f.readlines()
    for i in data:
        yield i
try:
    count=[]
    for line in read_lines(file):
        level=line.split(":")[0]
        count.append(level)
        if level=="ERROR":
            print(line.strip())
    counts=Counter(count)
    print("INFO MESSAGES:",counts["INFO"])
    print("WARNING MESSAGES:",counts["WARNING"])
    print("ERROR MESSAGES:",counts["ERROR"])
except FileNotFoundError:
    print("File not found!")

try:
    counts={}
    for line in read_lines(file):
        level=line.split(":")[0]
        if level in counts:
            counts[level]+=1
        else:
            count[level]=1
        if level=="ERROR":
            print(line)
    print("INFO MESSAGES:",counts["INFO"])
    print("WARNING MESSAGES:",counts["WARNING"])
    print("ERROR MESSAGES:",counts["ERROR"])
except FileNotFoundError:
    print("File not found!")