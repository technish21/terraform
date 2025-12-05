def calculator():
    print("Simple Python Calculator")
    print("Operations: +, -, *, /")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue
                result = num1 / num2
            else:
                print("Invalid operator. Please try again.")
                continue

            print(f"Result: {result}")

        except ValueError:
            print("Invalid input. Please enter numbers only.")

        # Option to exit
        choice = input("Do you want to calculate again? (yes/no): ").lower()
        if choice != 'yes':
            print("Goodbye!")
            break


# Run the calculator
calculator()