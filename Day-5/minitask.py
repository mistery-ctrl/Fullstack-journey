#CREATE THE CONTACT BOOK USING PY TERMINAL AND THE JSON FILE SAVE IN LOCAL STORAGE
#SAVE THE CONTACT,UPDATE THE CONTACT,SEARCH CONTACT,DELETE CONTACT

#Importing the libraries
import os,json
file="contacts.json"

#Retriving the file from the storage
def load_contact():
    if os.path.exists(file):
        with open(file,"r")as f:
            contacts=json.load(f)
        return contacts
    else:
        return []
def write_contacts(contacts):
    
    with open(file,"w")as f:
        json.dump(contacts,f,indent=4)





#save the contact
def save_contact():
    contacts=load_contact()
    name=input("Enter the name:")
    phone=input("Enter the phone no.:")
    if(name.strip()=="" or phone.strip()==""):
        print("Name and Phone cannot be empty!")
        return
    contact={
        "name":name,
        "phone":phone
    }
    contacts.append(contact)
    write_contacts(contacts)

""" #Show the contacts
def show_contacts():
    contacts=load_contact()
    if contacts==[]:
        print("Contact not found!")
        return
    number=1
    for contact in contacts:
        print(f"{number})Name:{contact['name']}\n Phone:{contact['phone']}")
        number+=1
    print("End of list") """

def show_contacts():
    contacts=load_contact()
    if contacts==[]:
        print("Contact not found!")
        return        
    number=1
    print("---------------------------------------")
    print(f"{"S.No":<5} | {"Name":<15} | {"Phone:":<13}")
    print("---------------------------------------")
    for contact in contacts:
        print(f"{number:<5} | {contact['name']:<15} | {contact['phone']:<13}")
        number+=1


#Search the contact
def search_contact():
    contacts=load_contact()
    search_name=input("Enter the name:")
  
    for contact in contacts:
        if search_name.lower()==contact["name"].lower():
            print("Contact found!!!")
            print(f"Name:{contact['name']}\nPhone:{contact['phone']}")
            break
    else:            
        print(search_name,"does not match in the contact book.")
                    

#Delete the contact
def delete_contact(num):
    contacts=load_contact()
    if num<1 or num>len(contacts):
        print("Invalid serial number")
        return
    del contacts[num-1]
    write_contacts(contacts)
    


#Update the contact
def update_contact(num):
    contacts=load_contact()
    if num<1 or num>len(contacts):
        print("Invalid serial number.")
        return
    name=input("Enter the name:")
    phone=input("Enter the phone no.:")
    if(name.strip()=="" or phone.strip()==""):
            print("Name and Phone cannot be empty!")
            return
    contacts[num-1]['name']=name
    contacts[num-1]['phone']=phone
    write_contacts(contacts)
    




print("----------CONTACT BOOK----------")

while True:
    
    print("1)New contact")
    print("2)Show the contacts")
    print("3)Search the contact")
    print("4)Update the contact")
    print("5)Delete the contact")
    print("6)Exit")

    try:
        user=int(input("Enter your option:"))
    except(ValueError):
        print("Please Enter the number!")
        continue 
    if user==1:
        save_contact()
    elif user==2:
        show_contacts()
    elif user==3:
        search_contact()
    elif user==4:
        try:
            num=int(input("Enter the serial no. to update:"))
        except:
            print("Please Enter the number!")
            continue 
        update_contact(num)
    elif user==5:
        try:
            num=int(input("Enter the serial no. to delete:"))
        except(ValueError):
            print("Please Enter the number!")
            continue
        delete_contact(num)
    elif user==6:
        break
    else:
        print("Invalid option!!!") 
    print("---------------------------------------")