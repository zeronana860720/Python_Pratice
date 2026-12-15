# Day 21｜用 SQLAlchemy 讀取 PostgreSQL

2026-12-15 · `week3/04_sqlalchemy/`

## 設定與連線

- `.env` 保留在本機，Git 只追蹤無密碼的 `.env.example`。
- `load_dotenv()` 載入設定。環境變數是字串，埠號用 `int(os.getenv("DB_PORT", "5432"))`。
- `bool("False")` 是 True，因為字串非空。用 `os.getenv("DEBUG", "false").lower() == "true"` 判斷。
- `database.py` 用 `URL.create()` 組合連線資訊，驅動為 `postgresql+psycopg`。建立 Engine 時通常尚未連線，執行 SELECT 1 成功才確認資料庫可回應。

## 模型與查詢

`models.py` 的 Game 對應 games。每一列對應一個物件。Mapped[int] 預設推斷為 NOT NULL，Mapped[int | None] 允許 NULL。明確指定 nullable 會覆蓋推斷，既有資料表不會因此自動更改。

```python
from sqlalchemy import select
from sqlalchemy.orm import Session
from database import engine
from models import Game

with Session(engine) as session:
    stmt = select(Game).where(Game.hours >= 80)
    games = session.scalars(stmt).all()
    for game in games:
        print(f"{game.name} | {game.hours} hours")
    print(f"Total games: {len(games)}")
```

select(Game) 選取模型對映的欄位。where 設定條件，session.scalars(stmt) 執行查詢，all() 取回所有符合條件的物件。總數放在迴圈外，只印一次。

## 實測與複習

查到 ff7（400）、Valorant（500）、Elden Ring（80），共 3 筆。若改成 > 80，就會漏掉 Elden Ring。

print(stmt) 顯示的 :hours_1 是綁定參數的佔位符。用 print(stmt.compile().params) 查看本題的參數值。沒有指定 order_by 時不保證回傳順序。

Day 22 保留 JSON 版，在新 Git 分支把新增、清單與單筆查詢接到資料庫。
