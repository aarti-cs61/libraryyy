from datetime import datetime,timedelta
from utils import books,issue_books,student_name,roll_number


def issue():
    book_name = input("Enter book name: ").upper()
    if book_name in books: 
        td=datetime.now()
        ret=td + timedelta(days=7)
        details={"student":student_name,"issue_date":td,"due_date":ret,"rl":roll_number}
        issue_books[book_name]=details
        books.pop(book_name)
        print(f"Book is assigned successfully to {student_name[0]},{roll_number[0]} on {td.date()} for 7 days" )
        print("Please return by : ",ret.date())
        print("  Notice : Late returns will be charged as : ")
        print("1st week : 10rs/day")
        print("2st week : 20rs/day")
        print("3st week : 60rs/day (and so on)")
    else:
        print("Book is  not available")