#Library system 
#That is add book,issue book,return book and show books
import datetime

def log_action(func):
    def wrapper(*a,**b):
        print(f"Action:{func.__name__}")
        return func(*a,**b)
    return wrapper
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.is_issued=False
        self.issued_time="Not issued"

class Library:
    def __init__(self):
        self.books=[]
    @log_action
    def add_book(self,title,author):

        if title.strip()=="" or author.strip()=="":
            print("Title and author name  cannot be empty!")
            return
        
        book=Book(title,author)
        self.books.append(book)
        print("Book added successfully!")
    @log_action
    def issue_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                if book.is_issued:
                    print("Book is already issued!")
                else:
                    book.is_issued=True
                    today=datetime.datetime.now()
                    book.issued_time=today.strftime("%I:%M:%S")
                    #book.issued_time=today.strftime("%d-%m-%Y")
                    print("Book issued!")
                return
            
        print("Book is not found!")
    @log_action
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
    @log_action
    def show_book(self):
        if not self.books:
            print("Library is empty!")
            return
        s_no=1
        print("--------------------------------------------------------------------------")
        print(f"{'S.No':<4} | {'Title':<10} | {'Author':<10} | {'Issed':<10} | {'Issued Time':<10}") 
        print("--------------------------------------------------------------------------")
        for book in self.books:
            if book.is_issued:
                self.issued="Yes"
            else:
                self.issued="No"
            print(f"{s_no:<4} | {book.title:<10} | {book.author:<10} | {self.issued:<10} | {book.issued_time:<10}")
            s_no+=1
        
