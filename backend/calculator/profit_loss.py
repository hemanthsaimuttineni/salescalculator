import math
from calculator.validators import validate_number

def calculate_profit_loss(operation, **kwargs):
    """
    Perform profit and loss calculations.
    """

    # Validate Cost Price and Selling Price
    cost_price = validate_number(
        kwargs.get("cost_price"), "Cost price"
    )

    selling_price = validate_number(
        kwargs.get("selling_price"), "Selling price"
    )

    if cost_price < 0 or selling_price < 0:
        raise ValueError("Prices cannot be negative.")

    if cost_price == 0:
        raise ValueError("Cost price must be greater than zero.")

    # Calculate Profit
    profit = selling_price - cost_price

    # Profit Calculation
    if operation == "profit":

        if profit <= 0:
            raise ValueError("Selling price must be greater than cost price.")

        percentage = (profit / cost_price) * 100

        result = {
            "cost_price": cost_price,
            "selling_price": selling_price,
            "profit": profit,
            "profit_percentage": percentage
        }

    # Loss Calculation
    elif operation == "loss":

        if profit >= 0:
            raise ValueError("Selling price must be less than cost price.")

        loss = abs(profit)
        percentage = (loss / cost_price) * 100

        result = {
            "cost_price": cost_price,
            "selling_price": selling_price,
            "loss": loss,
            "loss_percentage": percentage
        }

    # Profit or Loss Analysis
    elif operation == "analyze":

        if profit > 0:
            result = {
                "cost_price": cost_price,
                "selling_price": selling_price,
                "status": "profit",
                "profit": profit,
                "profit_percentage": (profit / cost_price) * 100
            }

        elif profit < 0:
            loss = abs(profit)

            result = {
                "cost_price": cost_price,
                "selling_price": selling_price,
                "status": "loss",
                "loss": loss,
                "loss_percentage": (loss / cost_price) * 100
            }

        else:
            result = {
                "cost_price": cost_price,
                "selling_price": selling_price,
                "status": "no_profit_no_loss",
                "profit_or_loss": 0,
                "percentage": 0
            }

    else:
        raise ValueError("Unsupported profit/loss operation.")

    # Validate calculation results
    for value in result.values():
        if isinstance(value, (int, float)) and not math.isfinite(value):
            raise ValueError("Calculation produced an invalid result.")

    return result