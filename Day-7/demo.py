""" #Math module
import math
print(math.sqrt(25))
print(math.ceil(12.5))
print(math.floor(12.5))
 """
""" #Random module
import random
num=random.randint(1,10)
guess=int(input("You guessed no.:"))
if guess==num:
    print("Your won!")
else:
    print("You loss!")
    print("The correct no. is",num)

fruits=["apple","orange","grapes"]
fruit=random.choice(fruits)
print(fruits)
random.shuffle(fruits)
print(fruits) """

""" import os
print(os.getcwd())
file=os.listdir("..")
for i in file:
    print(i)
os.rmdir("santhosh")
print(os.getcwd()) """
""" 
import datetime
today=datetime.date.today()
time=datetime.datetime.now()
formate=today.strftime("%d-%m-%Y-%B-%A")
print(today,"\n",time,"\n",formate) """

""" from collections import Counter
sentence="santhosh is the best software developer!".replace("s","a")
fruits=["apple","orange","grapes"]
print(Counter(fruits))
print(Counter(sentence)) """