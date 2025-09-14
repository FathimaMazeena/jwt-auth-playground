from flask import Blueprint, request, jsonify
from models.users import users
from utils.jwt_helper import token_required, authorize_roles


# User only route

user_bp = Blueprint("user", __name__)

@user_bp.route("/user-dashboard", methods=["GET"])
@token_required
@authorize_roles("user")
def user_dashboard():
    return jsonify({"message": f"Welcome {request.user['username']}! This is your dashboard."})