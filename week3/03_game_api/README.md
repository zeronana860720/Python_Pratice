# Game API

遊戲清單管理

## 功能

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | /games | 取得全部遊戲 |
| GET | /games/{game_id} | 取得單一遊戲，找不到回 404 |
| POST | /games | 新增遊戲 201 失敗 404|
| PUT | /games/{game_id} | 修改遊戲，找不到回 404 |
| DELETE | /games/{game_id} | 刪除遊戲 成功202 失敗 404|

資料存在 `games.json`，伺服器重啟後資料不會消失。

## 啟動

```bash
cd week3/03_game_api
fastapi dev main.py
```

API 文件：http://127.0.0.1:8000/docs

## 測試

```bash
cd week3/03_game_api
pytest -v
```

測試使用暫時檔案，不會修改 `games.json`。