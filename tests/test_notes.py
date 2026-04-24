def test_create_note_and_list(client):
    response = client.post(
        "/notes/new",
        data={"title": "My first note", "body": "hello world"},
    )
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/notes/")

    listing = client.get("/notes/")
    assert listing.status_code == 200
    assert b"My first note" in listing.data
    assert b"hello world" in listing.data


def test_create_note_empty_title_shows_error(client):
    response = client.post("/notes/new", data={"title": "", "body": "no title"})
    assert response.status_code == 200
    assert b"Could not save" in response.data


def test_empty_notes_page(client):
    response = client.get("/notes/")
    assert response.status_code == 200
    assert b"No notes yet" in response.data
