import os
from dotenv import load_dotenv

load_dotenv()  # reads backend/.env

class Config():
    DEBUG = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class LocalDevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///vechile_park.sqlite3"
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-only-change-me")
    # SECURITY_PASSWORD_HASH = "bcrypt"