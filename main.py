from books import *
from members import *
from borrow import *
from auth import *

if login():

    while True:

        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Add Member")
        print("4. View Members")
        print("5. Borrow Book")
        print("6. View Borrow Records")
        print("7. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            add_member()

        elif choice == "4":
            view_members()

        elif choice == "5":
            borrow_book()

        elif choice == "6":
            view_records()

        elif choice == "7":
            print("Goodbye")
            break

        else:
            print("Invalid Choice")