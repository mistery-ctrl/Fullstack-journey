#TO CREATE THE CONTACT BOOK USING PYTHON AND ADD THE JSON FILE TO SAVE
#THIS CONTACT BOOK HAVE TO ADD THE CONTACT,LOAD THE CONTACT,SEARCH THE CONTACT,DELETE THE CONTACT.

#IMPORT THE MODULES
import os,json

file="contacts.json"

#RETRIVE THE DATA FROM THE FILE
def load_contact():
    
    if os.path.exists(file):
        with open(file,"r")as f:
            contacts=json.load(f)
            return contacts
    else:
        return []

#SAVE THE NEW CONTACT
def save_contact():
    contacts=load_contact()
    name=input("Enter the name:")
    phone=input("Enter the number:")

    contact={
        "name":name,
        "phone":phone
    }
    contacts.append(contact)

    with open(file,"w")as f:
        json.dump(contacts,f,indent=4)
def search_contact():
    contacts=load_contact()
    search_name=input("Enter the name:")
    for contact in contacts:
        if contact["name"]==search_name:
            print("Contact found!")
            print("Name:",contact["name"])
            print("Phone:",contact["phone"])
            break
        else:
            print("Contact not found")
            break

def delete_contact():
    contacts=load_contact()
    name=input("Enter the name to delete:")
    for contact in contacts:
        if contact==name:
            print("Name:",contact["name"])
            print("Phone:",contact["phone"])
            del contact
            print("Contact deleted!")
            break
    




print("1)Add the number\n2)Show the contacts\n3)Search the contact")
while(True):
    user=int(input("Enter the number:"))
    if user==1:
        save_contact()
    elif user==2:
        contacts=load_contact()
        for i in contacts:
            print(i)
    elif user==3:
        search_contact()
    else:
        print("Invalid input!")
