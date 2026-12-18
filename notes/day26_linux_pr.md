# Day 26｜終端機、Docker 日誌與第一次 Pull Request

2026-12-18 JST · week3/04_sqlalchemy · [PR #1](https://github.com/zeronana860720/Python_Pratice/pull/1)

## 從終端機找問題

- `pwd` 顯示目前路徑，`ls -la` 列出隱藏檔和權限。檔名以減號開頭時用 `cat ./-H`。
- 權限依序為擁有者、群組、其他人。讀 4、寫 2、執行 1。`chmod 600 .env` 限擁有者讀寫，再用 `ls -l .env` 確認。
- `less main.py` 用 / 搜尋、q 離開。grep 比對文字，註解也可能符合。

```bash
tail -n 20 -f app.log
docker logs game-postgres 2>&1 | grep "ERROR" | tail -n 10
```

第一行示範如何先讀檔尾再追蹤。第二行把標準錯誤併入標準輸出，先篩選再取最後十行。若先取十行，可能漏掉更早的錯誤。實測四筆，包含 SQL 雙引號造成欄位不存在，以及違反 games_hours_check。checkpoint complete 是正常背景作業。

## 資料與環境

`docker run` 建立並啟動新容器，`docker start` 啟動既有容器。用以下指令確認掛載。

```bash
docker inspect game-postgres --format '{{json .Mounts}}'
```

`-v game_data:/var/lib/postgresql/data` 左側是具名卷，右側是 PostgreSQL 17 在容器內存取資料的目錄。Mac 的 Source 位於 Docker Desktop 的 Linux 虛擬機。刪除容器後可將保留的卷掛到相容的新容器。本次只驗證停止與啟動。

提交 pyproject.toml 和 uv.lock，讓 uv sync 重建 .venv。提交不含密碼的 .env.example，首次設定可用 `cp -n .env.example .env` 避免覆蓋原檔。不要提交 .env 或 .venv。

## 實測重啟流程

在專案的 week3/04_sqlalchemy 執行，停止前先確認沒有其他服務需要這個開發資料庫。

```bash
docker stop game-postgres
uv run pytest -v
docker start game-postgres
docker exec game-postgres pg_isready -U momo -d game_db
uv run fastapi dev main.py
```

1. 停用 PostgreSQL 後仍有 6 項通過。測試用 app.dependency_overrides[get_session] = override_get_session，路由取得 SQLite 記憶體資料庫的 Session。
2. 重啟後 pg_isready 回報 accepting connections。再從 Swagger 呼叫 GET /games，確認開發環境實際讀到舊資料，回傳 200。

## PR 與驗證

提交前用 `git diff --staged` 檢查本次暫存內容。開 PR 前另用 `git log --oneline origin/main..HEAD` 檢查整條功能分支有哪些額外提交。PR 描述寫明目的、改動與測試結果。

PR #1 從 feature/postgresql 合併至 main。README 為 40e1f50，測試為 cdd7329，另包含 LeetCode 347 的 3822cbb。下次將刷題和後端工作分支分開。

```bash
git switch main
git pull --ff-only origin main
git log --oneline --graph -5
```

HEAD -> main 與 origin/main 同指 2113947，確認本機已取得合併提交。功能分支仍停在 40e1f50 屬正常現象。
