from flask import Blueprint, request, jsonify
from models.users import users
from utils.jwt_helper import generate_token
import bcrypt

# Login route

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = next((u for u in users if u["username"] == username), None)
    if not user:
        return jsonify({"message": "User not found"}), 400

    if not bcrypt.checkpw(password.encode(), user["password"]):
        return jsonify({"message": "Invalid password"}), 400

    token = generate_token(user)
    return jsonify({"token": token})