def calculate(a: float, operation: str, b: float) -> float:
    """
    Perform a calculation based on the given operation.

    Parameters:
    a (float): The first number.
    operation (str): The operation to perform ('+', '-', '*', '/').
    b (float): The second number.

    Returns:
    float: The result of the calculation.

    Raises:
    ValueError: If an invalid operation is provided or if division by zero is attempted.
    """
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError(f"Invalid operation '{operation}'. Supported operations are: +, -, *, /.")
    
def run_cli() -> None:
    """
    Run the command-line interface for the calculator.
    """
    print("Welcome to the Calculator!")
    print("Supported operations: +, -, *, /")

    while True:
        try:
            first = input("Enter the first number (or 'q' to quit): ").strip()
            if first.lower() == "q":
                print("Exiting the calculator. Goodbye!")
                break

            a = float(first)
            b = float(input("Enter the second number: "))
            operation = input("Enter the operation (+, -, *, /): ").strip()

            result = calculate(a, operation, b)
            print(f"The result of {a} {operation} {b} is: {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nExiting the calculator. Goodbye!")
            break

if __name__ == "__main__":
    run_cli()         