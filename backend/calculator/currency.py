import math
import requests

from calculator.validators import validate_number


API_BASE_URL = "https://api.frankfurter.dev/v2"


def convert_currency(amount, from_currency, to_currency):
    """
    Convert an amount from one currency to another
    using the latest available Frankfurter reference rate.
    """

    # Validate amount
    amount = validate_number(amount, "Amount")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    # Validate currency codes
    if not isinstance(from_currency, str):
        raise ValueError("Source currency must be a string.")

    if not isinstance(to_currency, str):
        raise ValueError("Target currency must be a string.")

    from_currency = from_currency.strip().upper()
    to_currency = to_currency.strip().upper()

    if not from_currency or not to_currency:
        raise ValueError("Currency codes cannot be empty.")

    if from_currency == to_currency:
        return {
            "amount": amount,
            "from_currency": from_currency,
            "to_currency": to_currency,
            "exchange_rate": 1,
            "converted_amount": round(amount, 2),
            "rate_date": None
        }

    # Request exchange rate
    try:
        response = requests.get(
            f"{API_BASE_URL}/rate/{from_currency}/{to_currency}",
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

    except requests.Timeout:
        raise ValueError("Exchange rate service timed out.")

    except requests.ConnectionError:
        raise ValueError("Unable to connect to exchange rate service.")

    except requests.HTTPError:
        raise ValueError("Unable to retrieve exchange rate for these currencies.")

    except requests.RequestException:
        raise ValueError("Exchange rate service is currently unavailable.")

    # Extract exchange rate
    exchange_rate = data.get("rate")
    rate_date = data.get("date")

    if not isinstance(exchange_rate, (int, float)):
        raise ValueError("Invalid exchange rate received.")

    if not math.isfinite(exchange_rate) or exchange_rate <= 0:
        raise ValueError("Exchange rate is invalid.")

    # Calculate converted amount
    converted_amount = amount * exchange_rate

    if not math.isfinite(converted_amount):
        raise ValueError("Currency conversion produced an invalid result.")

    return {
        "amount": amount,
        "from_currency": from_currency,
        "to_currency": to_currency,
        "exchange_rate": exchange_rate,
        "converted_amount": round(converted_amount, 2),
        "rate_date": rate_date
    }