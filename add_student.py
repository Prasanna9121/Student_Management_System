students=[]

def add_student():

    sid=input("Student ID: ")
    name=input("Student Name: ")
    dept=input("Department: ")
    age=input("Age: ")
    marks=input("Marks: ")

    students.append({
        "ID":sid,
        "Name":name,
        "Department":dept,
        "Age":age,
        "Marks":marks
    })

    print("Student Added Successfully")