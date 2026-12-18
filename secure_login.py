
import hashlib
import hmac
import getpass
import os

USERNAME = "admin"
SALT = os.urandom(16)

def create_password_hash(password):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        SALT,
        600000
    )

def login():
    demo_password = getpass.getpass("Set demo password: ")
    stored_hash = create_password_hash(demo_password)

    entered_username = input("Enter username: ").strip()
    entered_password = getpass.getpass("Enter password: ")

    if not entered_username or not entered_password:
        print("Username and password are required.")
        return

    entered_hash = create_password_hash(entered_password)

    if entered_username == USERNAME and hmac.compare_digest(
        entered_hash, stored_hash
    ):
        print("Login Successful!")
    else:
        print("Invalid Username or Password")

login()