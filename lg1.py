correct_username = "dd_admin"
correct_password = "dd@2025"

username = input("Enter Username: ")
password = input("Enter Password: ")

if username == correct_username and password == correct_password:
    print("Login Successful")
else:
    print("Access Denied")
input("\nPress Enter to exit...")