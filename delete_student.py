from add_student import students

def delete_student():

    sid=input("Enter ID:")

    for s in students:

        if s["ID"]==sid:

            students.remove(s)

            print("Deleted Successfully")
            return

    print("Student Not Found")