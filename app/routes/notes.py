"""Notes routes: list + add form backed by SQLite."""

from flask import Blueprint, redirect, render_template, request, url_for
from pydantic import ValidationError
from werkzeug.wrappers import Response

from app.schemas.forms import NoteForm, first_error_msg
from app.storage.notes import create_note, list_notes

bp = Blueprint("notes", __name__, url_prefix="/notes")


@bp.route("/")
def index() -> str:
    notes = list_notes()
    return render_template("notes/list.html", notes=notes)


@bp.route("/new")
def new() -> str:
    return render_template("notes/new.html", form={"title": "", "body": ""}, error=None)


@bp.route("/new", methods=["POST"])
def create() -> Response | str:
    submitted = {
        "title": request.form.get("title", ""),
        "body": request.form.get("body", ""),
    }
    try:
        form = NoteForm.model_validate(submitted)
    except ValidationError as e:
        return render_template(
            "notes/new.html", form=submitted, error=first_error_msg(e)
        )

    create_note(form.title, form.body)
    return redirect(url_for("notes.index"))
