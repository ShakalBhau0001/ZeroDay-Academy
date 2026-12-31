import os
from pathlib import Path

from dotenv import load_dotenv

# Project root

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

INSTANCE_DIR = BASE_DIR / "instance"

# Use as_posix() so the path uses forward slashes even on Windows - sqlite/SQLAlchemy URIs expect that, backslashes can break the connection.

DB_PATH = (INSTANCE_DIR / "zeroday.db").as_posix()


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", f"sqlite:///{DB_PATH}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Shown as the "Feedback or found a bug?" link in the settings sidebar.
    GITHUB_URL = os.environ.get("GITHUB_URL", "https://github.com/ShakalBhau0001/ZeroDay-Academy/issues/new")

    # Gmail SMTP for password reset emails. MAIL_PASSWORD must be a Gmail "app password" (myaccount.google.com/apppasswords)
    # never your real Gmail account password. Both are set as environment variables on PythonAnywhere, never committed to the repository.

    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = os.environ.get("MAIL_USERNAME")


if not Config.SECRET_KEY:
    raise RuntimeError("SECRET_KEY is missing. Copy .env.example to .env and set SECRET_KEY to any long random text.")
