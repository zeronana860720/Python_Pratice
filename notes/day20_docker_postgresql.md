# Day 20：用 Docker 跑 PostgreSQL 17

2026-12-14｜今天要確認兩件事：重啟後資料還在嗎？查詢「至少 80 小時」會包含剛好 80 的遊戲嗎？

## 1. 從 DataGrip 連到資料庫

| 名詞 | 今天的用途 |
|---|---|
| 映像檔（Image） | 建立容器用的範本，今天用 PostgreSQL 17 |
| 容器（Container） | 執行 PostgreSQL 的實例，可以停止或重啟 |
| 連接埠（Port） | PostgreSQL 預設使用 5432。DataGrip 要填主機端對外開放的埠號 |
| 資料卷（Volume） | 今天用 `game_data` 存資料，重建容器時可重新掛載 |

```bash
docker ps
docker volume inspect game_data
```

連不上時，先看容器是否在執行，再看 `docker ps` 的 PORTS。例如 `127.0.0.1:5432->5432/tcp`，箭頭左邊是 Mac 上的位址和埠號，右邊是容器內的埠號。最後核對 DataGrip 的資料庫名稱、帳號和密碼。

## 2. 建表與寫入（獨立練習範例）

以下使用暫存表，可在新的 SQL 連線練習。連線結束後暫存表就會消失，重啟驗證要用原本的永久表。

```sql
CREATE TEMP TABLE practice_games (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL,
    hours INTEGER NOT NULL CHECK (hours >= 0)
);

INSERT INTO practice_games (name, hours)
VALUES ('Persona 5', 80), ('FF7 Remake', 79), ('Wuthering Waves', 100);

SELECT name, hours
FROM practice_games
WHERE hours >= 80
ORDER BY hours;
```

結果是 Persona 5（80）和 Wuthering Waves（100）。用 `>` 就會漏掉 Persona 5。

- 字串用單引號，如 `'Persona 5'`。雙引號用來標示欄名、表名等識別字。
- `CHECK (hours >= 0)` 會擋下負數，0 可以寫入。`NOT NULL` 另外負責擋下空值。
- `CHECK` 限制能寫入的資料，`WHERE` 篩選這次要讀出的資料。

## 3. 今天實際驗證的結果

| 操作 | 結果 |
|---|---|
| 排查 DataGrip 連線、修正 SQL 引號 | 成功新增 3 筆 |
| 嘗試寫入負數時數 | 被 CHECK 拒絕 |
| 重啟容器前後，按 ID 比對原表 | ID 4～8 共 5 筆，內容一致 |
| 用 `hours >= 80` 篩選原表 | 查到 ID 4、6、7，包含剛好 80 小時的資料 |

重啟同一個容器也會保留容器的可寫層。今天確認了重啟後資料一致，尚未驗證刪除容器後重新掛載資料卷的情況。

## 4. LeetCode 205：同構字串（Isomorphic Strings）

[今天重寫的解法](../Leetcode/0205_isomorphic_strings_1.py)

```python
if s_char in s_to_t and s_to_t[s_char] != t_char:
    return False
if t_char in t_to_s and t_to_s[t_char] != s_char:
    return False
```

先檢查，再寫入。若先更新字典，就會把要拿來比較的舊配對蓋掉。

- `aa → ab`：第二輪的 `s_to_t['a']` 是先前記住的 `'a'`，目前的 `t_char` 是 `'b'`，正向檢查失敗。
- `ab → aa`：第二輪的 `'b'` 是新字元，但目標 `'a'` 已配給來源 `'a'`，反向檢查失敗。

平均時間 O(n)，額外空間 O(k)，k 是不同字元數。固定 ASCII 字元集時，額外空間可視為 O(1)。

12/28 複習時從空白重寫，試著說明兩個方向各會擋下哪種錯誤。

## Day 21 接續

先把 `.env` 加入 `.gitignore`，準備不含密碼的 `.env.example`。接著從環境變數讀取連線設定，用 SQLAlchemy 建立 Game 模型並讀回資料。
