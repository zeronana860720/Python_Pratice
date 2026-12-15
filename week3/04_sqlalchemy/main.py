import os
# 從 SQLAlchemy 匯入 select，負責建立 SQL 查詢語句
from sqlalchemy import select

# 從 SQLAlchemy 的 ORM 模組匯入 Session，負責管理 ORM 物件與資料庫交易
from sqlalchemy.orm import Session

from database import engine

# 從自己建立的 models.py 匯入 Game 類別，對應 games 資料表
from models import Game


# 建立 Session，離開 with 區塊時自動關閉
with Session(engine) as session:

    # 建立查詢語句，查詢 games 資料表的所有資料
    # 此時尚未真正執行 SQL
    #
    stmt = select(Game).where(Game.hours>=80)

    # 執行查詢，取得所有 Game 物件並存入 games
    games = session.scalars(stmt).all()

    # 逐一取出每個 Game 物件
    for game in games:

        # 透過物件屬性取得遊戲的 ID、名稱及遊玩時數
        print(f"{game.id} | {game.name} | {game.hours}")

    print(len(games))
    print(stmt)
    # 可以看到 stmt 印出來長這樣
    # SELECT games.id, games.name, games.hours
    # FROM games
    # WHERE games.hours >= :hours_1

    # 可以透過綁定參數查看
    print(stmt.compile().params)
    # {'hours_1': 80}
    # 可以避免 sql injection

# db_host = os.getenv("DB_HOST")
# db_port = int(os.getenv("DB_PORT","5432"))
# # 不存在的話就使用5432
# db_user = os.getenv("DB_USER")
# db_name = os.getenv("DB_NAME")
# # debug = bool(os.getenv("DEBUG",False))
# debug = os.getenv("DEBUG", "false").lower() == "true"
# # 透過比較運算子取得正確布林值
#
# print(f'Host: {db_host}')
# print(f'Port: {db_port}')
# print(f'Database: {db_name}')
# print(f'Debug: {debug}')
# print(f'Port type: {type(db_port)}')
# print(f'Debug type: {type(debug)}')

