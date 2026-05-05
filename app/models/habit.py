from app import db
from sqlalchemy.orm import validates

class Habit(db.Model):
    __tablename__ = "habits"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(225), nullable=True)
    recurrence = db.Column(db.JSON, nullable=False)
    start_date = db.Column(db.Date, nullable=False, server_default=db.func.current_date())
    end_date = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    
    habits_logs = db.relationship("HabitLog", backref="habit", lazy=True)

    def is_due_today(self):
        from datetime import date
        today = date.today()
        start_date, end_date = self.start_date, self.end_date

        if (end_date and today > end_date) or (today < start_date):
            return False 
        
        frequency = self.recurrence.get("frequency")
        if frequency == "daily":
            return True
        if frequency == "every_week":
            return today.isoweekday() in self.recurrence.get("days", [])
        if frequency == "every_other_week":
            week_number = today.isocalendar()[1]
            return week_number % 2 == 0 and today.isoweekday() in self.recurrence.get("days", [])
        
        return False
    
    def __repr__(self):
        return f"Habit {self.name}"
    
    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "name": self.name,
            "description": self.description,
            "recurrence": self.recurrence,
            "start_date": self.start_date.isoformat(),
            "end_date": self.start_date.isoformat() if self.start_date else None

        }
    
    @validates("recurrence")
    def validate_recurrency(self, key, recurrence):
        valid_frequencies = ["daily", "every_week", "every_other_week"]
        if "frequency" not in recurrence:
            raise ValueError("Recurrence must have a frequency key")
        if recurrence["frequency"] not in valid_frequencies:
            raise ValueError(f"Frequency must be one of {valid_frequencies}")
        if recurrence["frequency"] in ["every_week", "every_other_week"] and "days" not in recurrence or not recurrence.get("days", []):
            raise ValueError("Days were not specified")
        if recurrence["frequency"] in ["every_week", "every_other_week"] and not all(0 <= d <= 6 for d in recurrence.get("days", [])):
            raise ValueError("Days must be days of the week")
