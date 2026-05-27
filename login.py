# Multiple hard-coded users

users = {
    "prasanna": "prasanna123",
    "Sakthi": "sakthi123",
    "Admin": "admin123",
    "Kumar": "kumar123",
    "Ravi": "ravi123",
    "Arun": "arun123",
    "Vijay": "vijay123",
    "Ajith": "ajith123",
    "Karthik": "karthik123",
    "Hari": "hari123"
}

def login():

    print("===================================")
    print(" STUDENT MANAGEMENT SYSTEM LOGIN")
    print("===================================")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username in users and users[username] == password:
        print("\nLogin Successful")
        print("Welcome", username)
        return True

    else:
        print("\nInvalid Username or Password")
        return False