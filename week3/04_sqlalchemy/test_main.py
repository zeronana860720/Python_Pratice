import pytest
from sqlalchemy.orm import Session

from main import app
from database import get_session

from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from models import Base, Game
from fastapi.testclient import TestClient


test_engine = create_engine(
    # 建立 SQLite 記憶體資料庫引擎
    "sqlite:///:memory:",
    # 允許不同執行緒使用同一條資料庫連線
    connect_args={"check_same_thread": False},
    # 讓此 Engine 共用同一條連線，存取同一份記憶體資料庫
    poolclass=StaticPool,
)

# 根據 ORM Model 在測試資料庫中建立資料表
# Base.metadata.create_all(test_engine)

# 換成這個
@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(test_engine)

    yield

    Base.metadata.drop_all(test_engine)

# print(Base.metadata.tables.keys())
# print(Base.metadata.tables["games"].columns.keys())
# 觀察用


def override_get_session():
    with Session(test_engine) as session:
        yield session

# 覆寫原本的資料庫依賴
app.dependency_overrides[get_session] = override_get_session

# 建立測試用戶端
client = TestClient(app)


# 測試空資料庫
def test_empty_games():
    response = client.get("/games")

    assert response.status_code == 200
    assert response.json() == []

def test_create_game():
    response = client.post(
        "/games",
        json={"name": "FGO", "hours": 250}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "FGO"
    assert data["hours"] == 250
    assert "id" in data
    assert isinstance(data["id"], int)
    # 如果只是想確認id有沒有產生成功可以這樣,isinstance 可以核對是否與指定型別一樣

def test_create_and_get():
    response =client.post(
        "/games",
        json={"name": "GTA", "hours": 650}
    )
    assert response.status_code == 201
    game_id = response.json()["id"]
    response = client.get(f"/games/{game_id}")
    data = response.json()
    assert response.status_code == 200
    assert data["name"] == "GTA"
    assert data["hours"] == 650

def test_update_game():
    response =client.post(
        "/games",
        json={"name": "GTA", "hours": 650}
    )
    assert response.status_code == 201
    game_id = response.json()["id"]
    response =client.put(
        f"/games/{game_id}",
        json={"name": "GTA", "hours":800}
    )
    assert response.status_code == 200
    # 確認資料確實保存 有可能工程忘記寫commit 但是put確實送出去了還是會回傳200
    response = client.get(f"/games/{game_id}")
    assert response.status_code == 200
    assert response.json()["hours"] ==800

def test_delete_game():
    response =client.post(
        "/games",
        json={"name": "GTA", "hours": 650}
    )
    assert response.status_code == 201
    game_id = response.json()["id"]
    response =client.delete(f"/games/{game_id}")
    assert response.status_code == 204
    response = client.get(f"/games/{game_id}")
    assert response.status_code == 404

def test_create_game_blank_name():
    response =client.post(
        "/games",
        json = {"name": "   ", "hours": 100}
    )
    assert response.status_code == 422
    response = client.get("/games")
    assert response.json() == []



