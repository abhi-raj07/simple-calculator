def calculator():
    print("Simple Calculator")
    print("Operations: +  -  *  /")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ").strip()
            num2 = float(input("Enter second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue
                result = num1 / num2
            else:
                print("Error: Invalid operator.")
                continue

            print(f"Result: {result}")

            if input("Calculate again? (yes/no): ").strip().lower() != "yes":
                break
        except ValueError:
            print("Error: Please enter valid numbers.")


calculator()
