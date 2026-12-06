#contack book with using the def functions
import json
contact={}
filename="contact.json"
def add_contact(): 
    name=input("Enter the name:")
    num=int(input("Enter the number:"))
    with open(filename,"w")as file:
        contact[name]=name
        contact[num]=num
        
    
    contact[name]=num
def search_contact():
    name=input("Enter the name:")
    for i,j in contact.items():
        if name.lower()==i.lower():
            print(f"Name:{i}\nNo.:{j}")
def show_all():
    for i,j in contact.items():
        print(f"Name:{i}\nNo.:{j}")
while(True):
    print("----------CONTACT BOOK----------")
    print("1)Add contact")
    print("2)Search the contact")
    print("3)Show all the contact")
    print("4)Exit")
    user=int(input("Enter your choice:"))
    if user==1:
        add_contact()
    elif user==2:
        search_contact()
    elif user ==3:
        show_all()
    else:
        break