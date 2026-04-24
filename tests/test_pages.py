def test_index_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"template" in response.data.lower()


def test_about_page(client):
    response = client.get("/about")
    assert response.status_code == 200
    assert b"Stack" in response.data
