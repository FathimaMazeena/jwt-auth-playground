from flask import Blueprint, request, jsonify
from models.users import users
from utils.jwt_helper import token_required, authorize_roles


# Admin only route

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin", methods=["GET"])
@token_required
@authorize_roles("admin")
def admin():
    return jsonify({"message": "Welcome Admin! Sensitive data here."})