
# Task 1 :To find username or not 
usernames = ["nishan", "alex", "lily", "james", "admin", "guest"]
user = input("Enter a username: ")

if user in usernames:
    print(f"The user name is {user}")
else:
    print("There is no user name")


# Task 2: Create a dictionary of usernames and passwords
user = {
    "nishan": "12345",
    "alex": "abcde",
    "lily": "pass123",
    "james": "qwerty",
    "admin": "admin123"
}
name= list(user)
usernames= input("Enter a username: ")
if usernames in name:
    print("The user exist")
else:
    print("The user doesnot exist")


#Task 3: To find greater or small

a= int(input("Enter the number: "))
b= int(input("Enter  second number: "))
c = int(input("Enter third number: "))

if (a>b) and (a>c):
    print("The a is greater b and c")
elif(b>a) and (b>c):
    print("The b is greater then a and c")

else:
    print("The c is greater then a nad b")

# Task 4: To make calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Select operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1/2/3/4): ")

if choice == "1":
    print(f"The sum of given numbers is: {num1 + num2}")

elif choice == "2":
    print(f"The subtraction of given numbers is: {num1 - num2}")

elif choice == "3":
    print(f"The multiplication of given numbers is: {num1 * num2}")

elif choice == "4":
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print(f"The division of given numbers is: {num1 / num2}")

else:
    print("Invalid choice!")



 # Dictionary of usernames and passwords
login = {
    "nishan": "12345",
    "alex": "abcde",
    "lily": "pass123",
    "admin": "admin123"
}

username = input("Enter username: ")
password = input("Enter password: ")

if username in login:

    if login[username] == password:
        print("Login successful!")
    else:
        print("Incorrect password!")
else:
    print("Username not found!")