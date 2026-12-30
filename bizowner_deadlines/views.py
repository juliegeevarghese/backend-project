from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash
from .models import User
from .extensions import db


bp = Blueprint("main", __name__)


@bp.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@bp.route("/")
def index():
    return jsonify({"message": "Hello and welcome!"}), 200

@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "code": "validation_error", 
            "message": "Request body must be a JSON object"
        }), 400

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "code": "validation_error",
            "message": "Email and password are required"
        }), 400

    if not isinstance(email, str) or len(email) < 1 or len(email) > 255:
        return jsonify({
            "code": "validation_error",
            "message": "Email must be between 1 and 255 characters"
        }), 400

    if not isinstance(password, str) or len(password) < 8 or len(password) > 128:
        return jsonify({
            "code": "validation_error",
            "message": "Password must be between 8 and 128 characters"
        }), 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({
            "code": "duplicate_email",
            "message": "Email is already registered"
        }), 409

    hashed_password = generate_password_hash(password)
    new_user = User(email=email, password_hash=hashed_password)

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "id": new_user.id,
        "email": new_user.email,
        "created_at": new_user.created_at.isoformat()
    }), 201