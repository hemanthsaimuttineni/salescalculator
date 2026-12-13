from flask import Blueprint, request, jsonify
from calculator.margin_markup import calculate_margin_markup
from database.db import save_calculation

margin_markup_bp = Blueprint("margin_markup", __name__)


@margin_markup_bp.route("/api/calculator/margin-markup", methods=["POST"])
def margin_markup_calculator():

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

        # Perform Margin & Markup calculation
        result = calculate_margin_markup(operation, **inputs)

        # Save successful calculation to SQLite history
        save_calculation(
            calculator_type="Margin & Markup",
            operation=operation,
            input_data=inputs,
            result_data={
                "result": result
            }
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