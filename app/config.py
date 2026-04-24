"""Flask application configuration."""

import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB upload limit
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("FLASK_ENV") == "production"
    DATABASE_PATH = os.environ.get("DATABASE_PATH", "data/app.db")
    IS_PRODUCTION = False


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    IS_PRODUCTION = True
