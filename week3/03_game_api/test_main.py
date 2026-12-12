import pytest
from fastapi.testclient import TestClient

import storage
from main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    fake_file = tmp_path / "games.json"
    fake_file.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(storage, "DATA_FILE", fake_file)
    return TestClient(app)


def test_list_games_empty(client):
    response = client.get("/games")
    assert response.status_code == 200
    assert response.json() == []


def test_create_game(client):
    response = client.post("/games", json={"title": "Zelda", "genre": "RPG"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Zelda", "genre": "RPG"}