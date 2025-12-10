import hashlib
from database import connect

conn = connect()
cursor = conn.cursor()

def hash_password(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

def register():
    username = input("Choose username: ")
    password = hash_password(input("Choose password: "))
    cursor.execute("INSERT INTO users(username, password) VALUES (?,?)", (username, password))
    conn.commit()
    print("Registration successful!")

def login():
    username = input("Username: ")
    password = hash_password(input("Password: "))
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    if cursor.fetchone():
        print("Login successful!")
    else:
        print("Invalid credentials")

print("1. Register")
print("2. Login")
choice = input("Choose: ")

register() if choice == "1" else login()
