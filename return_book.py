from datetime import datetime
import math
from utils import issue_books, books

def return_book():
    book_name = input("Enter book name: ").upper()
    if book_name in issue_books:
        details=issue_books[book_name]
        due_date=details["due_date"]
        books[book_name]=None
        issue_books.pop(book_name)
        current=datetime.now()
        
        if current>due_date:
            extra=(current-due_date).day
            week=math.ceil(extra/7)
            charge=10*math.factorial(week)
            fine=extra*charge
            print(f"Late Return...!  You are {extra} days late")
            print(f"Fine Applied : {fine}rs")
        else:
            print("Book is  returned succesfully ")
    else:
        print("no such book is available ")