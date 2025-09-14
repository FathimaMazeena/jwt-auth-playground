from flask import Blueprint, request, jsonify
from models.users import users
from utils.jwt_helper import token_required, authorize_roles


# Public route

public_bp = Blueprint("public", __name__)


@public_bp.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to JWT Auth Playground - Flask version!"})

# Protected route
@public_bp.route("/profile", methods=["GET"])
@token_required
def profile():
    return jsonify({"message": f"Hello {request.user['username']}, role: {request.user['role']}"})

# Route accessible by both
@public_bp.route("/common", methods=["GET"])
@token_required
@authorize_roles("user", "admin")
def common():
    return jsonify({"message": "Accessible by both Admin and User."})