import math
from calculator.validators import validate_number

def calculate_margin_markup(operation, **kwargs):
    """
    Perform profit margin and markup calculations.
    """

    # 1. Profit Margin
    if operation == "margin":

        cost_price = validate_number(
            kwargs.get("cost_price"), "Cost price"
        )

        selling_price = validate_number(
            kwargs.get("selling_price"), "Selling price"
        )

        if cost_price < 0 or selling_price < 0:
            raise ValueError("Prices cannot be negative.")

        if selling_price <= 0:
            raise ValueError("Selling price must be greater than zero.")

        profit = selling_price - cost_price
        result = (profit / selling_price) * 100

    # 2. Markup Percentage
    elif operation == "markup":

        cost_price = validate_number(
            kwargs.get("cost_price"), "Cost price"
        )

        selling_price = validate_number(
            kwargs.get("selling_price"), "Selling price"
        )

        if cost_price <= 0:
            raise ValueError("Cost price must be greater than zero.")

        if selling_price < 0:
            raise ValueError("Selling price cannot be negative.")

        profit = selling_price - cost_price
        result = (profit / cost_price) * 100

    # 3. Selling Price from Margin
    elif operation == "selling_price_margin":

        cost_price = validate_number(
            kwargs.get("cost_price"), "Cost price"
        )

        margin = validate_number(
            kwargs.get("margin"), "Margin"
        )

        if cost_price < 0:
            raise ValueError("Cost price cannot be negative.")

        if not 0 <= margin < 100:
            raise ValueError("Margin must be between 0 and less than 100.")

        result = cost_price / (1 - margin / 100)

    # 4. Selling Price from Markup
    elif operation == "selling_price_markup":

        cost_price = validate_number(
            kwargs.get("cost_price"), "Cost price"
        )

        markup = validate_number(
            kwargs.get("markup"), "Markup"
        )

        if cost_price < 0:
            raise ValueError("Cost price cannot be negative.")

        if markup < 0:
            raise ValueError("Markup cannot be negative.")

        result = cost_price * (1 + markup / 100)

    # 5. Cost Price from Margin
    elif operation == "cost_price_margin":

        selling_price = validate_number(
            kwargs.get("selling_price"), "Selling price"
        )

        margin = validate_number(
            kwargs.get("margin"), "Margin"
        )

        if selling_price < 0:
            raise ValueError("Selling price cannot be negative.")

        if not 0 <= margin < 100:
            raise ValueError("Margin must be between 0 and less than 100.")

        result = selling_price * (1 - margin / 100)

    else:
        raise ValueError("Unsupported margin/markup operation.")

    # Validate final result
    if not math.isfinite(result):
        raise ValueError("Calculation produced an invalid result.")

    return result