def login():

    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "123":
        return True

    print("Invalid Login")
    return False