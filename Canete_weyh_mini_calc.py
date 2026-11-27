# Function for Addition
def add_numbers(num1, num2):
    return num1 + num2

# Function for Subtraction
def subtract_numbers(num1, num2):
    return num1 - num2

# Function for Multiplication
def multiply_numbers(num1, num2):
    return num1 * num2

# Function for Division
def divide_numbers(num1, num2):
    if num2 == 0:
        return "Error: Cannot divide by zero."
    return num1 / num2


# Main Program
print("===== MODULAR CALCULATOR =====")

# Ask the user to enter two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Display operation choices
print("\nChoose operation:")
print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")

# Ask the user to choose an operation
choice = input("Enter your choice (1-4): ")

# Call the correct function
if choice == "1":
    result = add_numbers(num1, num2)
    print("Result:", result)

elif choice == "2":
    result = subtract_numbers(num1, num2)
    print("Result:", result)

elif choice == "3":
    result = multiply_numbers(num1, num2)
    print("Result:", result)

elif choice == "4":
    result = divide_numbers(num1, num2)
    print("Result:", result)

else:
    print("Invalid operation choice.")
