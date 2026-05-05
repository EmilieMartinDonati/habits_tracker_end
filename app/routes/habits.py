from flask import request, Blueprint, jsonify
from app import db
from app.models.habit import Habit
from app.models.user import User
from sqlalchemy import or_

habits_bp = Blueprint("habits", __name__, url_prefix="/habits")

@habits_bp.route("/", methods=["POST"])
def get_habits_by_users():

    print("HEADERS:", request.headers)
    print("BODY:", request.data)
    print("JSON:", request.get_json(silent=True))
    data = request.get_json()
    if not data or not data.get("user_id") or not data.get("start_date") or not data.get("end_date"):
        return jsonify({ "error": "Missing parameters"}), 400
    
    user = User.query.filter_by(id=data["user_id"]).first()

    if not user:
        return jsonify({"error": f"user with user id {data['user_id']} doesn't exist"}), 409
    
    habits = Habit.query.filter(
        Habit.user_id == data["user_id"],
        Habit.start_date <= data["end_date"],
        or_(
            Habit.end_date >= data["start_date"],
            Habit.end_date.is_(None)
        )
        ).all()
    
    print("habits", habits)
    
    return jsonify({
     "habits": [habit.to_dict() for habit in habits]
    })