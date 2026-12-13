from flask import Blueprint, request, jsonify

from calculator.currency import convert_currency
from database.db import save_calculation


currency_bp = Blueprint("currency", __name__)


@currency_bp.route("/api/calculator/currency", methods=["POST"])
def currency_calculator():

    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Request must contain valid JSON."
            }), 400

        amount = data.get("amount")
        from_currency = data.get("from_currency")
        to_currency = data.get("to_currency")

        result = convert_currency(
            amount,
            from_currency,
            to_currency
        )

        # Save successful conversion to SQLite history
        save_calculation(
            calculator_type="Currency Converter",
            operation="convert",
            input_data={
                "amount": amount,
                "from_currency": from_currency,
                "to_currency": to_currency
            },
            result_data=result
        )

        return jsonify({
            "status": "success",
            "result": result
        }), 200

    except (ValueError, TypeError) as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except Exception:
        return jsonify({
            "status": "error",
            "message": "An unexpected server error occurred."
        }), 500