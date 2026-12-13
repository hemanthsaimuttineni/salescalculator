import math


def validate_number(value, field_name):
    """
    Validate that the input is a finite numeric value.
    """

    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise ValueError(f"{field_name} must be numeric.")

    if not math.isfinite(value):
        raise ValueError(f"{field_name} must be finite.")

    return value