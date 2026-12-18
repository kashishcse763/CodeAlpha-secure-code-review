# Demo Login System - Initial Security Audit

username = "admin"
password = "admin123"

def login():
    entered_username = input("Enter username: ")
    entered_password = input("Enter password: ")

    if entered_username == username and entered_password == password:
        print("Login Successful!")
    else:
        print("Invalid Username or Password")

login()