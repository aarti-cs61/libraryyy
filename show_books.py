from utils import books
def show():
    if len(books)==0:   print("Book is not available")
    else:
        for _ in books:
            print(_)