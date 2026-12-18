# Day 24｜HTTP Client、輸入驗證與日誌

2026-12-16 JST · week3/04_sqlalchemy · feature/postgresql

## Cursor REST Client

用 `###` 分隔請求，單個 # 是註解。用 `@baseUrl = http://127.0.0.1:8000` 定義變數，再寫 `GET {{baseUrl}}/games`。JSON 和 Content-Type 標頭之間空一行。若預覽不顯示，開啟 Preview Response In Untitled Document。

先新增測試遊戲，記下新 ID，只對這筆資料執行 PUT 和 DELETE。刪除成功為 204，再查同一筆為 404。提交前先儲存 .http，確認 Git 暫存內容。

## Pydantic 驗證

- str_strip_whitespace=True 先移除前後空白，再用 min_length=1、max_length=100 驗證名稱。
- hours 使用 Field(ge=0, strict=True)，允許整數 0，拒絕 -100、"100"、100.0。
- 404 表示找不到指定資源。422 表示輸入驗證失敗，可看 detail 中的 loc 和 type。

## Logging Middleware

```python
@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    if response.status_code >= 500:
        level = logging.ERROR
    elif response.status_code >= 400:
        level = logging.WARNING
    else:
        level = logging.INFO
    logger.log(level, "%s %s %d", request.method, request.url.path, response.status_code)
    return response
```

框架按位置傳入 request 和可呼叫的 call_next。await 等待下游回應。先判斷 500，避免被 >= 400 攔下。未處理的例外若在 call_next 拋出，這段程式不會走到記錄回應那一行。

logging.WARNING 是常數，logger.warning(msg) 是方法。logger.info 第一個參數是訊息，logger.log 第一個參數才是等級。%s、%s、%d 依序放入方法、路徑、狀態碼。避免記錄密碼、金鑰與完整請求內容。

日誌門檻 INFO 會略過 DEBUG。格式可用 %(filename)s:%(lineno)d 顯示檔名與行號。

## 原檔實測

- INFO GET /games/12 200
- WARNING GET /games/99999 404
- WARNING POST /games 422（hours 為 -100）

下次以獨立測試資料庫重跑 CRUD，並用 pytest 驗證空白名稱回傳 422。
