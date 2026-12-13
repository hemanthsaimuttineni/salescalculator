import math


def calculate_scientific(operation, a, b=None):
    """
    Perform scientific mathematical calculations.
    """

    # Validate first number
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise ValueError("Input must be numeric.")

    if not math.isfinite(a):
        raise ValueError("Input must be a finite number.")

    # Square
    if operation == "square":
        result = a ** 2

    # Cube
    elif operation == "cube":
        result = a ** 3

    # Square root
    elif operation == "sqrt":
        if a < 0:
            raise ValueError("Square root of a negative number is not allowed.")
        result = math.sqrt(a)

    # Cube root
    elif operation == "cbrt":
        result = math.copysign(abs(a) ** (1 / 3), a)

    # Sine (degrees)
    elif operation == "sin":
        result = math.sin(math.radians(a))

    # Cosine (degrees)
    elif operation == "cos":
        result = math.cos(math.radians(a))

    # Tangent (degrees)
    elif operation == "tan":
        if math.isclose(a % 180, 90, abs_tol=1e-10):
            raise ValueError("Tangent is undefined at this angle.")
        result = math.tan(math.radians(a))

    # Natural logarithm
    elif operation == "ln":
        if a <= 0:
            raise ValueError("Natural logarithm requires a positive number.")
        result = math.log(a)

    # Logarithm base 10
    elif operation == "log":
        if a <= 0:
            raise ValueError("Logarithm requires a positive number.")
        result = math.log10(a)

    # Factorial
    elif operation == "factorial":
        if not a.is_integer() if isinstance(a, float) else False:
            raise ValueError("Factorial requires an integer.")

        if a < 0:
            raise ValueError("Factorial requires a non-negative integer.")

        if a > 170:
            raise ValueError("Input is too large for factorial.")

        result = math.factorial(int(a))

    # Absolute value
    elif operation == "abs":
        result = abs(a)

    # Round
    elif operation == "round":
        result = round(a)

    # Power
    elif operation == "power":
        if not isinstance(b, (int, float)) or isinstance(b, bool):
            raise ValueError("Second input must be numeric.")

        if not math.isfinite(b):
            raise ValueError("Second input must be finite.")

        result = a ** b

    else:
        raise ValueError("Unsupported scientific operation.")

    # Validate result
    if isinstance(result, complex) or not math.isfinite(result):
        raise ValueError("Calculation produced an invalid result.")

    return result