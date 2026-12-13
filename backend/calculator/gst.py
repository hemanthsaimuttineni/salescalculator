import math
from calculator.validators import validate_number


def calculate_gst(operation, **kwargs):
    """
    Perform GST calculations.
    """

    # GST Exclusive Calculation
    if operation == "exclusive":

        amount = validate_number(kwargs.get("amount"), "Amount")
        rate = validate_number(kwargs.get("rate"), "GST rate")

        if amount < 0:
            raise ValueError("Amount cannot be negative.")

        if rate < 0:
            raise ValueError("GST rate cannot be negative.")

        gst_amount = amount * rate / 100
        total_amount = amount + gst_amount

    # GST Inclusive Calculation
    elif operation == "inclusive":

        total_amount = validate_number(
            kwargs.get("amount"), "Amount"
        )
        rate = validate_number(kwargs.get("rate"), "GST rate")

        if total_amount < 0:
            raise ValueError("Amount cannot be negative.")

        if rate < 0:
            raise ValueError("GST rate cannot be negative.")

        base_amount = total_amount / (1 + rate / 100)
        gst_amount = total_amount - base_amount
        amount = base_amount

    else:
        raise ValueError("Unsupported GST operation.")

    # GST Breakdown
    cgst = gst_amount / 2
    sgst = gst_amount / 2
    igst = gst_amount

    result = {
        "base_amount": amount,
        "gst_rate": rate,
        "gst_amount": gst_amount,
        "cgst": cgst,
        "sgst": sgst,
        "igst": igst,
        "total_amount": total_amount
    }

    if not all(math.isfinite(value) for value in result.values()):
        raise ValueError("Calculation produced an invalid result.")

    return result