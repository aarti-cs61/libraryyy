from utils import books
def show():
    if len(books)==0:   print("Book is not available")
    else:
        for name in books:
            print(name)