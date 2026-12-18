""" """ """ #read the file
with open("data.txt","r") as f:
    data=f.read()
    print(data)
#read the first line of the file
with open("data.txt","r") as f:
    data1=f.readline()
    print(data1)
#write the file
with open("data.txt","w")as f:
    f.write("Modifed the text file...")
#append the detail to the existing file
with open("data.txt","a")as f:
    f.write("Adding some information to the existing file...") """


""" with open("data.txt","r")as f:
    data=f.read()
    print(data) """
#how many lines in the file
""" with open("data.txt","r")as f:
    data=f.readlines()
    print(len(data))
    print(data) """

""" #how many words in the file
with open("data.txt","r")as f:
    data=f.read()
    words=data.split()
    print(len(words))
a=input("Enter word")
if a.lower() in words:
    print("Word found!!!")
else:
    print("Word not found!!!") """

""" #BACKUP FILE CREATING
with open("data.txt","r")as f:
    data=f.read()
with open("backup.txt","w")as f:
    f.write(data)
with open("backup.txt","r")as f:
    data=f.read()
 """
""" #HANDLE INVALID INPUT WITHOUT CRASHING
try:
    a=int(input("Enter the number:"))
except ValueError:
    print("Invalid input!!!")
 """
""" #HANDLE DIVISION BY ZERO
def divide(a,b):
    try:
        print("Answer is",a/b)
    except:
        print("Not divide by zero")
    finally:
        print("Program excecutted...")
divide(10,0) """

""" #OPEN A FILE THAT DOESN'T EXIST AND PRINTT A FRIENDLY ERROR
try:
    with open("data.txt","r")as file:
        data=file.read()
        print(data)
except:
    print("File not found!!!") """


contact=[]
if contact==[]:
    print("Yes")