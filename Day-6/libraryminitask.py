#Library system 
#That is add book,issue book,return book and show books

class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.is_issued=False
class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,title,author):

        if title.strip()=="" or author.strip()=="":
            print("Title and author name  cannot be empty!")
            return
        book=Book(title,author)
        self.books.append(book)
        print("Book added successfully!")
    def issue_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                if book.is_issued:
                    print("Book is already issued!")
                else:
                    book.is_issued=True
                    print("Book issued!")
                return
        print("Book is not found!")
    def return_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                if book.is_issued:
                    book.is_issued=False
                    print("Book is returned!")
                else:
                    print("This book is not issued!")
                return
        print("Book is not found!")
    def show_book(self):
        if not self.books:
            print("Library is empty!")
            return
        s_no=1
        print("--------------------------------------------------------------------------")
        print(f"{'S.No':<4} | {'Title':<10} | {'Author':<10} | {'Issed':<10}")
        print("--------------------------------------------------------------------------")
        for book in self.books:
            if book.is_issued:
                self.issued="Yes"
            else:
                self.issued="No"
            print(f"{s_no:<4} | {book.title:<10} | {book.author:<10} | {self.issued:<10}")
            s_no+=1
        

library=Library()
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