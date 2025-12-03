user = {
    "nishan": "nishan",
    "shanti": "shanti",
    "alex": "alex"
}

balance = {
    "nishan": 5000,
    "shanti": 6000,
    "alex": 7000
}

print("--------- Checking into system ----------")

while True:
    username = input("Enter the Name of account holder: ")
    password = input("Enter the Password of account holder: ")

    if username in user and user[username] == password:
        print(f"\nThe user '{username}' is valid.")
        print("Login Successful!")
        break
    else:
        print("Invalid username or password. Please try again.\n")

while True:
    print("\nWhat would you like to do?")
    print("1. Check Balance")
    print("2. Add Balance")
    print("3. Withdraw Balance")
    print("4. Logout")

    choice = input("Enter your choice (1/2/3/4): ")

    if choice == "1":
        print(f"The balance of {username} is {balance[username]}")
        break

    elif choice == "2":
        amount = float(input("Enter amount to add: "))
        balance[username] += amount
        print(f"You added Rs {amount}")
        print(f"Your updated balance is Rs {balance[username]}")
        break

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= balance[username]:
            balance[username] -= amount
            print(f"You withdrew Rs {amount}")
            print(f"Remaining balance: Rs {balance[username]}")
        else:
            print("Insufficient balance!")
            break

    elif choice == "4":
        print("Successfully logged out. Goodbye!")
        break

    else:
        print("Invalid option. Try again.")
