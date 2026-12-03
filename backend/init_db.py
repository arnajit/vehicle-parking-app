"""Create the database tables and a default admin account.

Run once after installing the requirements:  python init_db.py
The admin login comes from ADMIN_EMAIL and ADMIN_PASSWORD in .env.
"""
import os
from werkzeug.security import generate_password_hash
from app import app
from application.database import db
from application.models import User

with app.app_context():
    db.create_all()
    email = os.getenv("ADMIN_EMAIL", "admin")
    if not User.query.filter_by(email=email).first():
        db.session.add(User(
            fullname="Admin User",
            email=email,
            password=generate_password_hash(os.getenv("ADMIN_PASSWORD", "change-me")),
            phone="9999999999",
            address="Admin Street, Admin City",
            pincode="700001",
            role="admin",
        ))
        db.session.commit()
        print(f"Database ready. Admin login: {email}")
    else:
        print("Database ready. Admin already exists.")
