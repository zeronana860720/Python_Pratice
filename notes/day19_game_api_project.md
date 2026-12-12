# Day 19：遊戲清單 REST API 專案（JSON 存檔 + pytest）

專案位置：`week3/03_game_api/`

---

## 1. 檔案分工

每個檔案只負責一件事，找東西、改東西都比較輕鬆。

| 檔案 | 負責 |
|---|---|
| `models.py` | 資料長什麼樣子（Pydantic 模型） |
| `storage.py` | 資料怎麼存、怎麼讀（JSON 檔） |
| `main.py` | API 路由 |
| `games.json` | 資料檔，一開始是 `[]` |
| `test_main.py` | pytest 測試 |
| `README.md` | 專案說明書 |

---

## 2. 讀寫 JSON 檔（`storage.py`）

```python
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "games.json"


def load_games() -> list[dict]:
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_games(games: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(games, f, ensure_ascii=False, indent=2)
```

- `Path(__file__).parent`：這支程式所在的資料夾。不管從哪裡執行都找得到 `games.json`
- `"w"`：寫入模式，會**整個覆蓋**舊內容
- `ensure_ascii=False`：中文、日文不會變成 `中` 這種亂碼
- `indent=2`：排版整齊好閱讀

### json 四兄弟（差在有沒有 s）

| 指令 | 方向 |
|---|---|
| `json.load(f)` | 檔案 → Python |
| `json.dump(data, f)` | Python → 檔案 |
| `json.loads(text)` | 字串 → Python |
| `json.dumps(data)` | Python → 字串 |

記法：有 `s` 的是 **s**tring（字串），沒有 `s` 的對象是檔案。

---

## 3. 模型繼承（`models.py`）

```python
from pydantic import BaseModel, Field


class GameCreate(BaseModel):
    title: str = Field(min_length=1)
    genre: str


class Game(GameCreate):
    id: int
```

- `GameCreate`：使用者送來的資料，**沒有 id**
- `Game`：存起來、回傳出去的資料，繼承 `GameCreate` 再多一個 `id`
- 建立物件時 Pydantic 會檢查資料，例如 `Game(id="abc", ...)` 會跳 `ValidationError`
- 回應的欄位順序是「父類別的欄位先，自己新增的後」，所以 `id` 排最後

**POST 參數一定要用 `GameCreate`**：id 應該由伺服器算，不是使用者送。寫成 `Game` 的話，使用者被迫要送 id，而且送的 id 還會被丟掉。

---

## 4. 路由接上 JSON 檔（`main.py`）

每個路由的流程：`load_games()` 讀出來 → 修改 list → `save_games()` 寫回去。

```python
@app.post("/games", response_model=Game, status_code=201)
def create_game(game: GameCreate) -> dict:
    games = load_games()
    new_id = max((g["id"] for g in games), default=0) + 1
    new_game = {"id": new_id, "title": game.title, "genre": game.genre}
    games.append(new_game)
    save_games(games)
    return new_game


@app.delete("/games/{game_id}", status_code=204)
def delete_game(game_id: int) -> None:
    games = load_games()
    for g in games:
        if g["id"] == game_id:
            games.remove(g)
            save_games(games)
            return
    raise HTTPException(status_code=404, detail="Game not found")
```

重點：
- 改的是記憶體裡的 list，**檔案不會自己變**，一定要 `save_games(games)`
- `save_games` 要放在 `return` **前面**，`return` 一執行函式就結束
- DELETE 找到後馬上 `return`：一邊跑 `for` 一邊刪 list 的元素，繼續跑會出問題
- `list.remove(元素)`：指定要刪誰；`pop(編號)` 是用位置刪
- 整個迴圈跑完都沒找到，才 `raise HTTPException(404)`

### 常用狀態碼

| 狀態碼 | 意思 | 什麼時候 |
|---|---|---|
| `200` | OK | 一般成功（預設） |
| `201` | Created | POST 新增成功 |
| `204` | No Content | DELETE 成功，不回內容 |
| `404` | Not Found | 找不到這筆資料 |
| `422` | 資料格式錯 | FastAPI 自動回 |

看第一個數字：`2xx` 成功、`4xx` 呼叫的人有問題、`5xx` 伺服器壞了。

---

## 5. `TestClient`：用程式呼叫 API

不用開伺服器、不用手動點 `/docs`，用程式假裝成瀏覽器。

| 寫法 | 意思 |
|---|---|
| `TestClient(app)` | 建立假瀏覽器 |
| `client.get("/games")` | 發 GET 請求 |
| `client.post("/games", json={...})` | 發 POST，`json=` 是要送出的資料（等於 `/docs` 的 Request body） |
| `response.status_code` | 狀態碼 |
| `response.json()` | 回傳內容（變成 list / dict） |

---

## 6. 草稿紙測試：不弄髒真正的 `games.json`

**問題**：測試會呼叫 `save_games()`，直接寫進真正的 `games.json`。
- 資料被弄髒，每跑一次多一筆垃圾
- 結果不穩定：第 2 次跑 id 變 2，測試失敗

**解法**：測試時把 `DATA_FILE` 換成用完就丟的暫存檔。

```python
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
```

| 工具 | 作用 |
|---|---|
| `tmp_path` | pytest 內建 fixture，給一個全新的空資料夾（在系統暫存區，pytest 只保留最近 3 次） |
| `path.write_text(...)` / `path.read_text(...)` | 寫入 / 讀出檔案的簡短寫法 |
| `monkeypatch` | pytest 內建 fixture，暫時替換東西，**測試結束自動還原** |
| `monkeypatch.setattr(模組, "變數名", 新值)` | 把 `storage.DATA_FILE` 換成草稿紙路徑 |

- 為什麼有效：`load_games()` / `save_games()` 每次被呼叫時，才去看 `DATA_FILE` 當下的值
- **fixture 只負責「準備」**（發草稿紙、換掉路徑、給假瀏覽器），**`assert` 才是真的在測**
- 測試函式參數寫 `client`，pytest 會找同名 fixture，先執行再把 `return` 的值傳進來
- 驗證結果：`pytest -v` 跑 3 次都通過，真正的 `games.json` 還是 `[]`

---

## 7. 終端機指令

| 指令 | 意思 |
|---|---|
| `cd 路徑` | 走進資料夾（change directory） |
| `ls` | 列出目前資料夾的檔案（list） |
| `touch a.py b.py` | 建立空檔案，可一次建多個 |
| `python -c "程式碼"` | 不用建檔，直接執行一段 Python；`;` 分隔多句 |
| `fastapi dev main.py` | 啟動伺服器（固定用這個），`Ctrl + C` 停止 |
| `pytest -v` | 跑測試，`-v` 列出每個測試的名字和結果 |
| `pytest -v -s` | `-s` 讓 `print` 的內容顯示出來 |
| `pytest -v test_main.py::test_xxx` | 只跑某個檔案裡的某個測試 |

pytest 自動找：`test_` 開頭的檔案裡、`test_` 開頭的函式，從目前資料夾往下找。

**啟動伺服器、跑測試、`python -c` 之前，都要先 `cd` 進檔案所在的資料夾。**

---

## 8. 今天的錯誤

| 錯誤 | 原因 | 修正 |
|---|---|---|
| 瀏覽器「無法連線」、`Could not import module "main"` | 在 `Python_Pratice` 最外層啟動，找不到 `main.py` | 先 `cd week3/03_game_api` 再啟動 |
| POST 的參數寫成 `game: Game` | 搞混輸入和輸出模型 | 改成 `GameCreate`；線索：`GameCreate` 的 import 變灰色 |
| fixture 報錯 | `monkeypatch.setattr(storage, "___", ...)` 空格沒填 | 填 `"DATA_FILE"` |
| 排版 | `def` / `class` 之間只空 1 行；`status_code= 404` | 空 2 行；`status_code=404` |
