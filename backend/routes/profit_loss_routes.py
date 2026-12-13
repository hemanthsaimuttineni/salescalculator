from flask import Blueprint, request, jsonify
from calculator.profit_loss import calculate_profit_loss
from database.db import save_calculation

profit_loss_bp = Blueprint("profit_loss", __name__)


@profit_loss_bp.route("/api/calculator/profit-loss", methods=["POST"])
def profit_loss_calculator():

    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Request must contain valid JSON."
            }), 400

        operation = data.get("operation")

        if not isinstance(operation, str):
            return jsonify({
                "status": "error",
                "message": "Operation must be a string."
            }), 400

        # Extract calculation inputs
        inputs = {
            key: value
            for key, value in data.items()
            if key != "operation"
        }

        # Perform Profit & Loss calculation
        result = calculate_profit_loss(operation, **inputs)

        # Save successful calculation to SQLite history
        save_calculation(
            calculator_type="Profit & Loss",
            operation=operation,
            input_data=inputs,
            result_data=result
        )

        return jsonify({
            "status": "success",
            "operation": operation,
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