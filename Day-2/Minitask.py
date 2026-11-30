contact={}


while(True):
    print("----------CONTACT BOOK----------")
    print("1)Add contact")
    print("2)Search the contact")
    print("3)Show all the contact")
    print("4)Exit")
    user=int(input("Enter your choice:"))
    if user==1:
        name=input("Enter the name:")
        num=int(input("Enter the number:"))
        contact[name]=num
    elif user==2:
        name=input("Enter the name:")
        for i,j in contact.items():
            if name.lower()==i.lower():
                print(f"Name:{i}\nNo.:{j}")
    elif user==3:
        for i,j in contact.items():
            print(f"Name:{i}\nNo.:{j}")
    elif user==4:
        break