def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! division by zero."
    return a / b


def calculator():
    print("Welcome to the simple calculator")
    print("1.Addition")
    print("2.Subtract")
    print("3.Multiplication")
    print("4.Divison")
    choice = input("Enter choice (1/2/3/4):")
    if choice in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Enter first number:"))
            num2 = float(input("Enter the second number:"))
            if choice == "1":
                print("Result:", add(num1, num2))
            elif choice == "2":
                print("Result:", subtract(num1, num2))
            elif choice == "3":
                print("Result:", multiply(num1, num2))
            elif choice == "4":
                print("Result:", divide(num1, num2))
        except ValueError:
            print("Invalid input! Please enter number only.")
        else:
            print("Invalid choice! please select from 1` to 4")


calculator()
