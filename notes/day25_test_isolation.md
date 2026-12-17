# Day 25｜FastAPI 測試隔離與 pytest

2026-12-17 JST · feature/postgresql · week3/04_sqlalchemy/test_main.py

## 兩層隔離

1. 開發與測試分開。TestClient 直接呼叫 app，透過依賴覆寫讓路由使用 SQLite 記憶體資料庫。單獨建立 TestClient 並不會自動切換資料庫。
2. 測試彼此分開。每個測試開始時建立資料表，結束後移除。每個測試自己 POST 準備資料，直接取回 ID，不依賴其他測試或固定序號。

## 建立測試資料庫

```python
test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
```

- StaticPool 讓同一個 Engine 重用同一條連線，避免另一條連線看不到記憶體中的 games 表。
- check_same_thread=False 允許跨執行緒使用連線，不保證同時寫入安全。
- models 模組執行時，Game 繼承 Base，資料表結構登記到 Base.metadata。metadata 決定建哪些表，test_engine 決定在哪裡建。

## Fixture 與依賴覆寫

```python
@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(test_engine)
    yield
    Base.metadata.drop_all(test_engine)


def override_get_session():
    with Session(test_engine) as session:
        yield session


app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)
```

Fixture 預設每個測試執行一次。進入 yield 後，即使測試斷言失敗，pytest 仍會執行清理。drop_all 僅對測試引擎執行。覆寫字典兩端放函式本身，加括號會提前呼叫函式。若未來多個模組共用 app，可把覆寫移到 fixture 並在結束時還原，避免影響其他模組。

## 六個測試的驗證目標

| 測試 | 關鍵斷言 |
|---|---|
| test_empty_games | GET 200、空清單 |
| test_create_game | POST 201、名稱、時數與整數 ID |
| test_create_and_get | 使用 POST 回傳的 ID 再 GET，核對 GTA、650 小時 |
| test_update_game | PUT 200，再 GET 確認 800 小時 |
| test_delete_game | DELETE 204，再 GET 確認 404 |
| test_create_game_blank_name | 全空白名稱回傳 422，再 GET 確認清單仍空 |

## 為什麼要再 GET？

如果路由只改了記憶體中的物件、忘了 commit，仍可能回傳成功。下一次 GET 會取得新的 Session，能確認寫入、更新或刪除的結果。這裡驗證的是跨請求的資料狀態，SQLite 無法涵蓋 PostgreSQL 特有行為。

## 可補強的斷言

```python
response = client.post("/games", json={"name": "   ", "hours": 100})
assert response.status_code == 422
assert any(error["loc"] == ["body", "name"] for error in response.json()["detail"])

response = client.get("/games")
assert response.status_code == 200
assert response.json() == []
```

json= 指定傳送 JSON。檢查 loc 可避免其他欄位造成的 422 被誤判為名稱驗證成功。

## 執行

在 week3/04_sqlalchemy 執行 uv run pytest -v test_main.py。若出現 collected 0 items，先確認已儲存、測試函式以 test_ 開頭。

下一步為 Day 26，依 README 重啟服務、重跑測試、查容器日誌並整理 PR。
