import math


def calculate(operation, a, b=None):
    """
    Perform standard mathematical calculations.
    """

    # Validate first number
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise ValueError("First number must be numeric.")

    if not math.isfinite(a):
        raise ValueError("First number must be finite.")

    # Unary operations
    if operation == "sqrt":
        if a < 0:
            raise ValueError("Cannot calculate square root of a negative number.")

        return math.sqrt(a)

    # Validate second number for binary operations
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise ValueError("Second number must be numeric.")

    if not math.isfinite(b):
        raise ValueError("Second number must be finite.")

    # Mathematical operations
    if operation == "add":
        result = a + b

    elif operation == "subtract":
        result = a - b

    elif operation == "multiply":
        result = a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        result = a / b

    elif operation == "modulus":
        if b == 0:
            raise ValueError("Modulus by zero is not allowed.")
        result = a % b

    elif operation == "power":
        result = a ** b

    elif operation == "percentage":
        result = (a * b) / 100

    else:
        raise ValueError("Unsupported mathematical operation.")

    if isinstance(result, complex) or not math.isfinite(result):
        raise ValueError("Calculation produced an invalid result.")

    return result