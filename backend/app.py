from flask import Flask, jsonify
from flask_cors import CORS

# Import calculator routes
from routes.standard_routes import standard_bp
from routes.scientific_routes import scientific_bp
from routes.sales_routes import sales_bp
from routes.gst_routes import gst_bp
from routes.profit_loss_routes import profit_loss_bp
from routes.margin_markup_routes import margin_markup_bp
from routes.history_routes import history_bp
from routes.currency_routes import currency_bp

# Import database initialization
from database.db import initialize_database


# Initialize Flask application
app = Flask(__name__)

# Initialize SQLite database
initialize_database()


# Enable frontend-backend communication
CORS(app)


# Register calculator API blueprints
app.register_blueprint(standard_bp)
app.register_blueprint(scientific_bp)
app.register_blueprint(sales_bp)
app.register_blueprint(gst_bp)
app.register_blueprint(profit_loss_bp)
app.register_blueprint(margin_markup_bp)
app.register_blueprint(history_bp)
app.register_blueprint(currency_bp)


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "SALESCALCULATOR",
        "description": "Advanced Calculator Suite for Salesman",
        "message": "Backend is running successfully!",
        "status": "success"
    })


# Health check route
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "backend": "Flask",
        "project": "SALESCALCULATOR"
    })


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True, port=5000)