from add_student import students

def update_student():

    sid=input("Enter ID:")

    for s in students:

        if s["ID"]==sid:

            s["Name"]=input("New Name:")
            s["Department"]=input("New Department:")
            s["Age"]=input("New Age:")
            s["Marks"]=input("New Marks:")

            print("Updated Successfully")
            return

    print("Student Not Found")