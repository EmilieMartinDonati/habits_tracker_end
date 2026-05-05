# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import Config

db = SQLAlchemy()
migrate = Migrate()

def register_cli(app):
    from app.cli import seed_db_command
    app.cli.add_command(seed_db_command)

def create_app():
    print("running appp")
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    register_cli(app)

    with app.app_context():
        from app import models
        from app.routes.users import users_bp
        app.register_blueprint(users_bp)
        from app.routes.habits import habits_bp
        app.register_blueprint(habits_bp)

    return app