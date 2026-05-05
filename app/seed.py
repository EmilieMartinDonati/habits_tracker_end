from app import db

from app.models.habit import Habit
from app.models.habit_log import HabitLog
from app.models.user import User

from faker import Faker
import random
from datetime import timedelta, date

fake = Faker()

def create_date_range(start, end):
    return [start + timedelta(n) for n in range(int((end - start).days))]

def seed_db(num_users=10, habits_per_user=5):
    users = []
    for _ in range(num_users):
        user = User(
            username=fake.user_name(),
            email=fake.unique.email(),
            password=fake.password(length=10)
        )
        db.session.add(user)
        users.append(user)
    
    db.session.commit()

    user_habits_dict = {}

    for user in users:
        for _ in range(habits_per_user):

            start_date = fake.date_between(start_date='-1y', end_date='today')
            # 50% chance of ongoing habit
            end_date = None
            if random.choice([True, False]):
                end_date = start_date + timedelta(days=random.randint(1, 100))

            recurrence = {}
            frequency = random.choice(["daily", "every_week", "every_other_week"])
            recurrence["frequency"] = frequency
            selected_range = random.randint(1, 7)
            randoms_days = random.sample(range(7), k=selected_range)
            selected_days = list(range(7)) if frequency == "daily" else randoms_days
            recurrence["days"] = selected_days

            habit=Habit(
                user_id=user.id,
                name=fake.word(),
                description=fake.text(),
                start_date=start_date,
                end_date=end_date,
                recurrence=recurrence
            )
            db.session.add(habit)
            db.session.flush()

            user_habits_dict.setdefault(user.id, []).append(habit)

    db.session.commit()

    for user_id, habits in user_habits_dict.items():
        for habit in habits:
            start = habit.start_date
            end = habit.end_date or date.today() + timedelta(days=30)

            date_range = create_date_range(start, end)
               
            for selected_date in date_range:
                status = "todo" if selected_date > date.today() else random.choice(["done", "skipped"])

                habit_log=HabitLog(
                        user_id=user_id,
                        habit_id=habit.id,
                        date=selected_date,
                        status=status,
                        notes=fake.text()
                    )
                db.session.add(habit_log)
    
    db.session.commit()

