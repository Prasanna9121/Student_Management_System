from add_student import students

def view_students():

    if len(students)==0:
        print("No Records Found")

    else:

        for s in students:

            print("\n-------------")
            print("ID:",s["ID"])
            print("Name:",s["Name"])
            print("Department:",s["Department"])
            print("Age:",s["Age"])
            print("Marks:",s["Marks"])