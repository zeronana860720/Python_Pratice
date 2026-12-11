# Day 17 FastAPI 入門

## 啟動與 /docs

在 `week3/01_fastapi_intro` 資料夾裡執行（兩種常見寫法，擇一）：

```bash
uvicorn main:app --reload
# 或
fastapi dev main.py
```

- `main:app`：`main.py` 檔案裡的 `app` 變數
- `--reload`：存檔後自動重新啟動，開發時很方便
- 啟動後打開：
  - `http://127.0.0.1:8000/` → API 本身
  - `http://127.0.0.1:8000/docs` → **自動產生的 API 文件**，可以直接在頁面上測試每個 API

## 建立 app 和第一個路由

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello FastAPI"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
```

- `@app.get("/")`：裝飾器，意思是「有人用 **GET** 打 `/` 這個網址時，執行下面這個函式」
- return 一個 dict，FastAPI 會**自動轉成 JSON** 回傳
- `/health`：健康檢查，實務上用來確認服務有沒有活著

## 路徑參數 vs 查詢參數

| | 路徑參數 | 查詢參數 |
|---|---|---|
| 網址長怎樣 | `/games/2` | `/games?genre=RPG` |
| 程式怎麼寫 | 路徑寫 `{game_id}`，函式參數同名 | 函式參數**不在路徑裡**，就自動變成查詢參數 |
| 什麼時候用 | 指定**某一筆**資料 | **篩選、搜尋**，可以不給 |

### 路徑參數
```python
@app.get("/games/{game_id}")
def read_game(game_id: int) -> dict:
    for game in GAMES:
        if game["id"] == game_id:
            return game
    raise HTTPException(status_code=404, detail="Game not found")
```
- `game_id: int`：FastAPI 會**自動把網址裡的字串轉成 int**
- 傳 `/games/abc` 的話，轉不成 int → FastAPI 自動回 **422** 錯誤，不用自己檢查
  （背後就是 Pydantic 在做驗證）

### 查詢參數
```python
@app.get("/games")
def read_games(genre: str | None = None) -> list[dict]:
    if genre is None:
        return GAMES

    result: list[dict] = []
    for game in GAMES:
        if game["genre"].lower() == genre.lower():
            result.append(game)
    return result
```
- `= None`：代表這個參數**可以不給**
  - `/games` → genre 是 None → 回傳全部
  - `/games?genre=rpg` → 只回傳 RPG
- 沒寫 `= None` 的話就變成**必填**，不給會回 422
- `.lower()` 兩邊都轉小寫，比對時不分大小寫

## HTTPException

```python
raise HTTPException(status_code=404, detail="Game not found")
```
- 找不到資料時，回傳正確的**狀態碼 404**，而不是回傳 `{"message": "Game not found"}`（那樣狀態碼會是 200，前端會以為成功了）
- **raise 要寫在迴圈外面**：迴圈全部跑完都沒找到，才代表真的沒有
  寫在迴圈裡的話，第一筆不符合就直接 404 了

## POST：用 Pydantic 接收資料

```python
from pydantic import BaseModel


class GameCreate(BaseModel):
    title: str
    genre: str


@app.post("/games", status_code=201)
def create_game(game: GameCreate) -> dict:
    new_id = len(GAMES) + 1
    new_game = {"id": new_id, "title": game.title, "genre": game.genre}
    GAMES.append(new_game)
    return new_game
```
- 參數型別是 **Pydantic model**，FastAPI 就知道要從 **request body（JSON）** 拿資料
- 送來的 JSON 少了欄位、型別不對 → FastAPI 自動回 **422**
- 用 `game.title` 拿資料（物件屬性，不是 dict 的 `[]`）
- `GameCreate` 沒有 `id`：id 應該由伺服器產生，不讓使用者自己填

## DELETE

```python
@app.delete("/games/{game_id}", status_code=204)
def delete_game(game_id: int) -> None:
    for game in GAMES:
        if game["id"] == game_id:
            GAMES.remove(game)
            return
    raise HTTPException(status_code=404, detail="Game not found")
```
- 找到 → 刪掉 → `return`（不回傳內容）
- 找不到 → 迴圈結束 → 404

## 狀態碼

| 狀態碼 | 意思 | 用在 |
|---|---|---|
| 200 | 成功（預設） | GET |
| 201 | 新增成功 | POST，用 `status_code=201` 指定 |
| 204 | 成功，但沒有內容 | DELETE，刪掉了就沒東西可以回傳 |
| 404 | 找不到 | `HTTPException(status_code=404)` |
| 422 | 資料驗證失敗 | FastAPI + Pydantic 自動處理 |

## 踩到的坑

### id 重複
```python
new_id = len(GAMES) + 1     # 有 bug
```
- 一開始 id 1、2、3 → 刪掉 id 1 → 剩 2 筆
- 新增：`len(GAMES) + 1 = 3` → **跟原本的 id 3 重複**

改成「目前最大的 id + 1」：
```python
new_id = max((g["id"] for g in GAMES), default=0) + 1
```
- `default=0`：GAMES 是空的時候，max 不會報錯
- 之後換成資料庫，id 會由資料庫自動產生

### 資料存在 list 裡
- `GAMES` 是放在記憶體裡的 list，**伺服器重新啟動就會回到原本的 3 筆**
- 之後會換成 JSON 檔、再換成 PostgreSQL

## 還沒學到（下次的進度）
- **PUT**：修改資料
- **`response_model`**：指定回傳資料的格式

---

## LeetCode 278 First Bad Version

- **Pattern**：二分搜尋找「**第一個 True**」（版本是「好好好…壞壞壞」一邊倒）
- **思路**：
  - 中間是**壞的** → 答案在 mid 或左邊，mid 可能就是答案，要留著 → `right = mid`
  - 中間是**好的** → 答案在右邊，mid 丟掉 → `left = mid + 1`
  - `left == right` 時只剩一個，就是答案

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
```

### 跟 704 的差別

| | 704（找某個值） | 278（找第一個 True） |
|---|---|---|
| 迴圈 | `left <= right` | `left < right` |
| 中間符合條件時 | 直接 `return mid` | `right = mid`（留著，繼續往左） |
| 往左縮 | `right = mid - 1` | `right = mid` |
| 結束時 | 沒找到 → `-1` | `left` 就是答案 |

- 寫成 `<=` 的話：`left == right` 時 `right = mid` 範圍不會縮小 → **無限迴圈**
- **複雜度**：時間 O(log n)、空間 O(1)
- **一句話**：壞的留著往左縮，好的丟掉往右走，兩根手指碰在一起的地方就是答案

### 踩到的坑
- LeetCode 的語言選單選成了 **C**，Python 程式放在 C 的環境裡跑不了 → 送出前先確認是 **Python3**
- 本機測試用的 `isBadVersion` 不要貼到 LeetCode，題目已經內建了
