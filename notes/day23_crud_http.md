# Day 23｜更新、刪除與 HTTP

2026-12-16 JST · feature/postgresql · week3/04_sqlalchemy/main.py

## 用 curl 測試

在專案資料夾執行 `uv run fastapi dev`，另開 Terminal。以下每行可單獨執行，先設定 games。新增後把實際回傳的測試 ID 存入 id，確認是測試資料再刪除。

```bash
games=http://127.0.0.1:8000/games
curl -i "$games"
curl -i "$games" --json '{"name":"JoJo","hours":50}'
read "id?Test game ID: "
curl -i "$games/$id"
curl -i -X PUT "$games/$id" --json '{"name":"JoJo","hours":100}'
curl -i "$games/$id"
curl -i -X DELETE "$games/$id"
curl -i "$games/$id"
```

上例使用 macOS zsh。--json 自動設定 JSON 的 Content-Type 與 Accept，預設使用 POST。PUT 另加 -X PUT。-i 印出狀態與標頭。GET 和這個 DELETE 都無須 Body。

## ORM 操作

先用 game = session.get(Game, game_id) 取得物件。若結果為 None，拋出 HTTPException(404, detail="Game not found")。

- PUT 把 game_data.name、game_data.hours 指派給 game 的對應屬性。Session 追蹤變更，commit 後可 refresh(game)，記得 return game 供 GameResponse 驗證。若漏掉 return，可能資料已提交但回應驗證失敗。
- DELETE 呼叫 session.delete(game) 再 commit。成功回傳 204，沒有 Body，也不用 refresh。
- rollback 撤銷未提交的變更。印出記憶體中的新值不代表已經存入資料庫。

## 實測與除錯

- ID 12 更新後 GET 為 150 小時。ID 13 曾查到 100 小時，另一次改成 80 的請求回傳 422。刪除 ID 13 得到 204，再 GET 得到 404，符合預期。
- 422 先看 loc 和 input。13-H 表示路徑和下一個參數黏在一起。反斜線會消去換行，分隔參數的空格仍要保留。直接寫成一行最簡單。
- 小寫 -x 指定代理伺服器，大寫 -X 指定方法。curl (5) 是代理名稱解析失敗，(7) 是無法連線。HTTP 404 則有收到伺服器回應。
