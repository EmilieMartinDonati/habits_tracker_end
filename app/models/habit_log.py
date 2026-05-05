from app import db

class HabitLog(db.Model):
    __tablename__ = "habit_logs"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    habit_id = db.Column(db.Integer, db.ForeignKey("habits.id"), nullable=False)
    date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(100), nullable=False, default="todo")
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    notes = db.Column(db.String(300), nullable=True)

    __table_args__ = (
        db.UniqueConstraint("habit_id", "date", name="unique_habit_per_day"),
    )

    def __repr__(self):
        return f"Habit Log for date {self.date}"