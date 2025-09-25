# Simple login system
username = "admin"
password = "1234"
input_username = input("Enter username: ") 
input_password = input("Enter password: ")

if (input_username == username) & (input_password == password):
    print("Access granted")
else:
    print("Access denied")
       