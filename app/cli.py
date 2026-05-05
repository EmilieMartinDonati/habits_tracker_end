import click
from flask.cli import with_appcontext
from app.seed import seed_db
from app import db

@click.command("seed-db")
@click.option("--reset", is_flag=True)
@with_appcontext
def seed_db_command(reset):
    if reset:
        db.drop_all()
        db.create_all()
    seed_db()
    click.echo("✅ Database seeded successfully")