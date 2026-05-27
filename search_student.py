from add_student import students

def search_student():

    sid=input("Enter ID:")

    for s in students:

        if s["ID"]==sid:

            print("Found")
            print(s)
            return

    print("Student Not Found")