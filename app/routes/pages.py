"""Static hello-world pages."""

from flask import Blueprint, render_template

bp = Blueprint("pages", __name__)


@bp.route("/")
def index() -> str:
    return render_template("index.html")


@bp.route("/about")
def about() -> str:
    return render_template("about.html")
