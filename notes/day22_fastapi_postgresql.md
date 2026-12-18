# Day 22｜FastAPI 串接 PostgreSQL

2026-12-15（JST） · 分支 `feature/postgresql` · 專案 `week3/04_sqlalchemy/`

## 一筆遊戲如何從請求變成回應？

以 Persona 3 Reload 為例。使用者只傳入 name 和 hours，資料庫產生 id，前端最後收到三個欄位。

```python
@app.post("/games", response_model=GameResponse, status_code=201)
def create_game(game_data: GameCreate, session: Session = Depends(get_session)):
    new_game = Game(name=game_data.name, hours=game_data.hours)
    session.add(new_game)
    session.commit()
    session.refresh(new_game)
    return new_game
```

1. GameCreate 驗證輸入。str_strip_whitespace=True 清掉名稱兩端的空白，min_length=1 擋下清理後的空字串。ge=0 允許 0，拒絕負數。
2. Game 是 ORM 類別。game_data.name 是已驗證的值，不能拿來當參數的型別提示。
3. add 讓物件進入待新增狀態。flush 把變更送進資料庫，若想在提交前取得 ID 可以先呼叫。commit 會先處理必要的 flush，再提交整筆交易。
4. refresh(new_game) 重新讀取指定物件。rollback 只能撤銷未提交的變更，不能撤銷剛才已成功的 commit。
5. return new_game 交出 ORM 物件。FastAPI 按 GameResponse 驗證並序列化，輸出包含 id 的 JSON。

## from_attributes 到底在哪裡用到？

```python
response = GameResponse.model_validate(new_game)
```

這一行才把物件交給 Pydantic。from_attributes=True 允許讀取 new_game.name 等屬性。若 Schema 要求 title，物件只有 name 且沒設定別名，就會缺少必填欄位。讀取成功後，仍需通過型別與數值限制。

專案的 FastAPI 0.168.1 在回應驗證時明確傳入 from_attributes=True。即使模型設為 False，該路由仍能回傳。保留 True 也能讓上面的獨立驗證直接使用 ORM 物件。

## Session 從哪裡來？

```python
def get_session():
    with Session(engine) as session:
        yield session
```

Depends(get_session) 把函式本身交給 FastAPI。yield 暫停在 with 內，讓路由使用 Session。後續清理時離開 with。寫 get_session() 則會先取得生成器物件。

## 查詢與錯誤處理

```python
games = session.scalars(select(Game)).all()

game = session.get(Game, game_id)
if game is None:
    raise HTTPException(status_code=404, detail="Game not found")
```

Game 是類別，game_id 是網址帶入的整數，game 才是查詢結果。記得接住回傳值，並從 fastapi 匯入 HTTPException。

## 實測紀錄

| 測試 | 結果 |
|---|---|
| POST /games，Persona 3 Reload、120 小時 | 新增成功，ID 12 |
| POST 負數時數 | 422，greater_than_equal |
| POST 全空白名稱 | 422，string_too_short |
| GET /games | 200，7 筆增至 8 筆，原有兩筆 fgo 保留 |
| GET /games/12 | 200，讀回 120 小時 |
| GET /games/99999 | 404，Game not found |

Git 分支隔離程式碼版本。切換分支不會還原 PostgreSQL 資料。下次在同一分支實作 PUT 和 DELETE，使用 curl 檢查成功與 404。
