from database.db import save_calculation
from flask import Blueprint, request, jsonify
from calculator.standard import calculate

standard_bp = Blueprint("standard", __name__)


@standard_bp.route("/api/calculator/standard", methods=["POST"])
def standard_calculator():

    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Request must contain valid JSON."
            }), 400

        operation = data.get("operation")
        a = data.get("a")
        b = data.get("b")

        if not isinstance(operation, str):
            return jsonify({
                "status": "error",
                "message": "Operation must be a string."
            }), 400

        result = calculate(operation, a, b)
        save_calculation(
    calculator_type="Standard",
    operation=operation,
    input_data={
        "a": a,
        "b": b
    },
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