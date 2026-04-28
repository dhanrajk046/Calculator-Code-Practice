def add(a,b):
    return a + b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        return "Error Division by Zero."
    return a/b

#Main Program
def calculator():
    print("Welcome To Simple Calculator")
    print("Select Operation")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter the choice (1/2/3/4): ")

    #check for valid choice
    if choice in ['1','2','3','4']:
        try:
            num1 = float(input("Enter First Number:  "))
            num2 = float(input("Enter Second Number:  "))

            if choice == '1':
                print("Result: ",add(num1,num2))
            if choice == '2':
                print("Result: ",subtract(num1,num2))
            if choice == '3':
                print("Result: ",multiply(num1,num2))
            if choice == '4':
                print("Result: ",divide(num1,num2))
            
        except ValueError:
            print("Invalid input! Please enter numbers only.")
    else:
        print("Invalid choice! Please enter from 1 to 4.")

#Run the calculator
calculator()
