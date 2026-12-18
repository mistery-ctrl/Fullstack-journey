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



#save the contact
def save_contact():
    contacts=load_contact()
    name=input("Enter the name:")
    phone=input("Enter the phone no.:")
    contact={
        "name":name,
        "phone":phone
    }
    contacts.append(contact)
    with open(file,"w")as f:
        json.dump(contacts,f,indent=4)

#Show the contacts
def show_contacts():
    contacts=load_contact()

    number=1
    if contacts==[]:
        print("Contact is empty!")
    else:

        for contact in contacts:

            print(f"{number})Name:{contact["name"]}\n Phone:{contact["phone"]}")
            number+=1
    
        print("---End of the list---")


#Search the contact
def search_contact():
    contacts=load_contact()
    search_name=input("Enter the name:")
  
    for contact in contacts:
        if search_name.lower()==contact["name"].lower():
            print("Contact found!!!")
            print(f"Name:{contact["name"]}\nPhone:{contact["phone"]}")
            break
    else:            
        print(search_name,"does not match in the contact book.")
                    

#Delete the contact
def delete_contact(num):
    contacts=load_contact()
    if contacts==[]:
        print("Contact is empty!")
    else:
        del contacts[num-1]
        with open(file,"w")as f:
            json.dump(contacts,f,indent=4)
    


#Update the contact
def update_contact(num):
    contacts=load_contact()
    contacts[num-1]['name']=input("Enter the name:")
    contacts[num-1]['phone']=input("Enter the phone no.:")
    with open(file,"w")as f:
        json.dump(contacts,f,indent=4)
    




print("----------CONTACT BOOK----------")

while True:
    
    print("1)New contact")
    print("2)Show the contacts")
    print("3)Search the contact")
    print("4)Update the contact")
    print("5)Delete the contact")
    print("6)Exit")
    user=int(input("Enter your option:"))
    if user==1:
        save_contact()
    elif user==2:
        show_contacts()
    elif user==3:
        search_contact()
    elif user==4:
        num=int(input("Enter the serial no. to update:"))
        update_contact(num)
    elif user==5:
        num=int(input("Enter the serial no. to delete:"))
        delete_contact(num)
    elif user==6:
        break
    else:
        print("Invalid option!!!") 