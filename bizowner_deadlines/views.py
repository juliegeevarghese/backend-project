from flask import Blueprint, jsonify


bp = Blueprint("main", __name__)


@bp.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@bp.route("/")
def index():
    return jsonify({"message": "Hello and welcome!"}), 200