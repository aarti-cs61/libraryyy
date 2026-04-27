from utils import books

def add():
    book_name = input("Enter the Book name to add: ").upper()
    books.update({book_name : None})
    print(f" {book_name} book added succesfully")