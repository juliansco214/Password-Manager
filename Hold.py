
from cryptography.fernet import Fernet
import os
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Create key once and save it
key_file = "secret.key"

# Load or create key
if os.path.exists(key_file):
    with open(key_file, "rb") as f:
        key = f.read()
else:
    key = Fernet.generate_key()
    with open(key_file, "wb") as f:
        f.write(key)

fernet = Fernet(key)

print("Welcome to the Password Manager")

#User Login or Signup
username = input("Enter your username: ")
users_file = "users.txt"

# Load existing users and their master passwords
users = {}

if os.path.exists(users_file):
    with open(users_file, "r") as file:
        for line in file:
            if ":" in line:
                user, pw = line.strip().split(":", 1)
                users[user] = pw

# Check if user is new or returning
if username in users:
    # Existing user asks for their personal master password
    for _ in range(3):
        master_password = input("Enter your master password: ")
        hashed_password = hash_password(master_password)

        if hashed_password == users[username]:
            print(f"Welcome back, {username}!")
            break
        else:
            print("Incorrect password. Try again.")
    else:
        print("Too many failed attempts. Exiting.")
        exit()
else:
    # New user sets a master password
    master_password = input("You're new here! Set your master password: ")
    hashed_password = hash_password(master_password)
    users[username] = master_password

    with open(users_file, "a") as file:
        file.write(f"{username}:{hashed_password}\n")

    print(f"Account created for {username}.")

#User's personal password file
user_file = f"{username}_passwords.txt"

# main loop
while True:
 unit = input("Please enter whether you wish to submit or receive a password; when finished, enter 'Done': ")

 if unit == "submit":
    website = input("Please enter the website: ")
    user_password = input("Please enter your password: ")
    encrypted_password = fernet.encrypt(user_password.encode()).decode()

    with open(user_file, "a") as file:
        file.write(f"{website}:{encrypted_password}\n")

    print("Password has been received as '" + user_password + "' for " + website)

 elif unit == "receive":
    website = input("Please enter the website: ")
    found = False
    try:
        with open(user_file, "r") as file:
            for line in file:
                site, enc_pw = line.strip().split(":", 1)
                if site == website:
                    decrypted_password = fernet.decrypt(enc_pw.encode()).decode()
                    print(f"Password for {website}: {decrypted_password}")
                    found = True
                    break

        if not found:
            print("No password found for that website")
    except FileNotFoundError:
        print("You have not saved any passwords yet")

 elif unit == "Done":
     print("Have a nice day!")
     break
 else:
     print("Failed to specify whether to submit or receive a password")