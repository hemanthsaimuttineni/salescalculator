import math
from calculator.validators import validate_number

def calculate_sales(operation, **kwargs):
    """
    Perform sales and business calculations.
    """

    # Sales Revenue
    if operation == "revenue":
        price = validate_number(kwargs.get("price"), "Price")
        quantity = validate_number(kwargs.get("quantity"), "Quantity")

        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity cannot be negative.")

        result = price * quantity

    # Total Cost
    elif operation == "cost":
        cost_price = validate_number(kwargs.get("cost_price"), "Cost price")
        quantity = validate_number(kwargs.get("quantity"), "Quantity")

        if cost_price < 0 or quantity < 0:
            raise ValueError("Cost price and quantity cannot be negative.")

        result = cost_price * quantity

    # Gross Profit
    elif operation == "profit":
        revenue = validate_number(kwargs.get("revenue"), "Revenue")
        cost = validate_number(kwargs.get("cost"), "Cost")

        result = revenue - cost

    # Profit Margin
    elif operation == "margin":
        profit = validate_number(kwargs.get("profit"), "Profit")
        revenue = validate_number(kwargs.get("revenue"), "Revenue")

        if revenue <= 0:
            raise ValueError("Revenue must be greater than zero.")

        result = (profit / revenue) * 100

    # Markup
    elif operation == "markup":
        profit = validate_number(kwargs.get("profit"), "Profit")
        cost = validate_number(kwargs.get("cost"), "Cost")

        if cost <= 0:
            raise ValueError("Cost must be greater than zero.")

        result = (profit / cost) * 100

    # Commission
    elif operation == "commission":
        sales_amount = validate_number(
            kwargs.get("sales_amount"), "Sales amount"
        )
        rate = validate_number(kwargs.get("rate"), "Commission rate")

        if sales_amount < 0 or rate < 0:
            raise ValueError("Sales amount and rate cannot be negative.")

        result = (sales_amount * rate) / 100

    # Single Discount
    elif operation == "discount":
        price = validate_number(kwargs.get("price"), "Price")
        rate = validate_number(kwargs.get("rate"), "Discount rate")

        if price < 0:
            raise ValueError("Price cannot be negative.")

        if not 0 <= rate <= 100:
            raise ValueError("Discount rate must be between 0 and 100.")

        result = price - (price * rate / 100)

    # Successive Discount
    elif operation == "successive_discount":
        price = validate_number(kwargs.get("price"), "Price")
        first_rate = validate_number(
            kwargs.get("first_rate"), "First discount rate"
        )
        second_rate = validate_number(
            kwargs.get("second_rate"), "Second discount rate"
        )

        if price < 0:
            raise ValueError("Price cannot be negative.")

        if not 0 <= first_rate <= 100:
            raise ValueError("First discount must be between 0 and 100.")

        if not 0 <= second_rate <= 100:
            raise ValueError("Second discount must be between 0 and 100.")

        first_price = price - (price * first_rate / 100)
        result = first_price - (first_price * second_rate / 100)

    else:
        raise ValueError("Unsupported sales operation.")

    if not math.isfinite(result):
        raise ValueError("Calculation produced an invalid result.")

    return result