from login import login
from add_student import add_student
from view_students import view_students
from search_student import search_student
from update_student import update_student
from delete_student import delete_student

if login():

    while True:

        print("\n===== MENU =====")
        print("1.Add Student")
        print("2.View Students")
        print("3.Search Student")
        print("4.Update Student")
        print("5.Delete Student")
        print("6.Logout")

        choice=input("Enter Choice:")

        if choice=="1":
            add_student()

        elif choice=="2":
            view_students()

        elif choice=="3":
            search_student()

        elif choice=="4":
            update_student()

        elif choice=="5":
            delete_student()

        elif choice=="6":
            print("Logout Successful")
            break

        else:
            print("Invalid Choice")