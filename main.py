from utils import student_name,roll_number
from add_book import add
from issue_book import issue
from show_books import show
from return_book import return_book



def library():
    while True:
        print("Kindly pick any one option    ")
        print("\n1. Add Book")
        print("2. Show Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        
        if choice==1:   add()
        elif choice==2: show()
        elif choice==3: issue()
        elif choice==4: return_book()
        elif choice==5: 
            print("Thank you for visiting")
            break
        else:
            print("Invalid choice")
nm=input("Enter you name : ")
roll=input("Enter you roll no: ")
student_name.append(nm)
roll_number.append(roll)
print(" **********Welcome to the Digital Libraray",nm,"**********")         
library()