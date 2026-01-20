from fastapi.testclient import TestClient

from app.main import app


def test_favorites_crud():
    client = TestClient(app)

    payload = {
        "topic": "soul",
        "version": "rv1960",
        "reference": "Genesis 1:1",
        "text": "Texto de prueba",
    }
    r = client.post("/v1/favorites", json=payload)
    assert r.status_code == 201
    fav_id = r.json()["id"]

    r = client.get("/v1/favorites")
    assert r.status_code == 200
    assert any(x["id"] == fav_id for x in r.json())

    r = client.delete(f"/v1/favorites/{fav_id}")
    assert r.status_code == 204
