import libraryminitask
library=libraryminitask.Library()
print("---------------------------LIBRARY SYSTEM---------------------------------")
while True:
    print("1)Add book")
    print("2)Issue book")
    print("3)Return book")
    print("4)Show book")
    print("5)Exit")
    try:
        user=int(input("Enter the option:"))
    except(ValueError):
        print("Please enter the number")
        continue
    if user==1:
        title=input("Enter Book title:")
        author=input("Enter author name:")
        library.add_book(title,author)
    elif user==2:
        title=input("Enter the title:")
        library.issue_book(title)
    elif user==3:
        title=input("Enter the title:")
        library.return_book(title)
    elif user==4:
        library.show_book()
    elif user==5:
        break
    else:
        print("Invalid opition!")


    


print("--------------------------------------------------------------------------")