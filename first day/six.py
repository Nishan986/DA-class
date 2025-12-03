# creating table multiplication
num = int(input("Enter a number: "))

print(f"Multiplication Table of {num}")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")



#Check if the given number is even or odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is an Even number.")
else:
    print(f"{num} is an Odd number.")




#Check if a given number is palindrome or not
n = input("Enter a number: ")

if n == num[::-1]:    # : start from beginning  , : end , -1 reverse direction
    print(f"{n} is a Palindrome number.")
else:
    print(f"{n} is Not a Palindrome number.")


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
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")




