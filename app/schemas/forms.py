"""Pydantic form schemas."""

from pydantic import BaseModel, Field, ValidationError


class NoteForm(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    body: str = Field(default="", max_length=10_000)


def first_error_msg(error: ValidationError) -> str:
    """Return the first validation error as a human-readable string."""
    errors = error.errors()
    if not errors:
        return "Invalid input"
    first = errors[0]
    location = ".".join(str(part) for part in first.get("loc", ())) or "input"
    message = first.get("msg", "Invalid input")
    return f"{location}: {message}"
