from flask import Blueprint, jsonify

from database.db import (
    get_calculation_history,
    delete_calculation,
    clear_calculation_history
)

history_bp = Blueprint("history", __name__)


@history_bp.route("/api/history", methods=["GET"])
def get_history():

    try:
        history = get_calculation_history()

        return jsonify({
            "status": "success",
            "count": len(history),
            "history": history
        }), 200

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to retrieve calculation history."
        }), 500


@history_bp.route("/api/history/<int:calculation_id>", methods=["DELETE"])
def delete_history(calculation_id):

    try:
        deleted = delete_calculation(calculation_id)

        if not deleted:
            return jsonify({
                "status": "error",
                "message": "Calculation history record not found."
            }), 404

        return jsonify({
            "status": "success",
            "message": "Calculation deleted successfully."
        }), 200

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to delete calculation."
        }), 500


@history_bp.route("/api/history", methods=["DELETE"])
def clear_history():

    try:
        clear_calculation_history()

        return jsonify({
            "status": "success",
            "message": "Calculation history cleared successfully."
        }), 200

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to clear calculation history."
        }), 500