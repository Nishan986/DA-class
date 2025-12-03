# Make a login system using registration using function

users = {}   # Empty dictionary to store username and password


def register():
    print("\n--- Registration ---")
    username = input("Enter new username: ")
    password = input("Enter new password: ")

    if username in users:
        print("Username already exists! Try another one.")
    else:
        users[username] = password
        print("Registration successful!")


def login():
    print("\n--- Login ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("Login successful! Welcome,", username)
    else:
        print("Invalid username or password!")


def exit():
    print("The exit is successful.")


def main():
    while True:
        print("\nChoose an option:")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            exit()
            break
        else:
            print("Invalid choice! Try again.")

main()





