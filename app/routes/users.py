from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User

users_bp = Blueprint("users", __name__, url_prefix="/users")

@users_bp.route("/", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data or not data.get("username") or not data.get("password") or not data.get("email"):
        return jsonify({"error": "username, email and password are required" }), 400
    
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "username already exists"}), 409
    
    user = User(
        username=data["username"],
        email=data["email"],
        password=data["password"]
    )
    db.session.add(user)
    db.session.commit()

@users_bp.route("/login", methods=["POST"])
def login_user():
    data = request.get_json()
    if not data or not data.get("email") or not data.get("password"):
        return jsonify({"error": "email and password are required for login"}), 400
    
    retrieved_user = User.query.filter_by(email=data["email"]).first()
    if not retrieved_user:
        return jsonify({"error": f"user with email {data["email"]} doesn't exist"}), 409
    elif retrieved_user.password != data["password"]:
        return jsonify({"error": "Invalid credentials"}), 409
    
    return jsonify({"id": retrieved_user.id, "username": retrieved_user.username, "email": retrieved_user.email})