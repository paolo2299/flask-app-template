"""Flask application factory."""

import os

from dotenv import load_dotenv
from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

load_dotenv()


def validate_secret_key_config(app: Flask) -> None:
    if not app.config.get("IS_PRODUCTION") or app.config.get("TESTING"):
        return

    secret_key = app.config.get("SECRET_KEY", "")
    if not secret_key or secret_key == "dev-secret-key":
        raise RuntimeError(
            "Production requires SECRET_KEY to be set to a non-default value."
        )


def create_app(test_config: dict[str, object] | None = None) -> Flask:
    app = Flask(__name__)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)  # type: ignore[method-assign]

    env = os.environ.get("FLASK_ENV", "development")
    if env == "production":
        app.config.from_object("app.config.ProductionConfig")
    else:
        app.config.from_object("app.config.DevelopmentConfig")

    if test_config:
        app.config.update(test_config)

    validate_secret_key_config(app)

    from app.storage.db import init_db
    init_db(app)

    # Add auth here (Flask-Login, Authlib, Google OAuth, etc.) if your app needs it.
    from app.routes.notes import bp as notes_bp
    from app.routes.pages import bp as pages_bp
    app.register_blueprint(pages_bp)
    app.register_blueprint(notes_bp)

    return app
