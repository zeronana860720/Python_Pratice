# import os
# # 從 SQLAlchemy 匯入 select，負責建立 SQL 查詢語句
# from sqlalchemy import select
#
# # 從 SQLAlchemy 的 ORM 模組匯入 Session，負責管理 ORM 物件與資料庫交易
# from sqlalchemy.orm import Session
#
# from database import engine
#
# # 從自己建立的 models.py 匯入 Game 類別，對應 games 資料表
# from models import Game
#
#
# # 建立 Session，離開 with 區塊時自動關閉
# with Session(engine) as session:
#
#     # 建立查詢語句，查詢 games 資料表的所有資料
#     # 此時尚未真正執行 SQL
#     #
#     stmt = select(Game).where(Game.hours>=80)
#
#     # 執行查詢，取得所有 Game 物件並存入 games
#     games = session.scalars(stmt).all()
#
#     # 逐一取出每個 Game 物件
#     for game in games:
#
#         # 透過物件屬性取得遊戲的 ID、名稱及遊玩時數
#         print(f"{game.id} | {game.name} | {game.hours}")
#
#     print(len(games))
#     print(stmt)
#     # 可以看到 stmt 印出來長這樣
#     # SELECT games.id, games.name, games.hours
#     # FROM games
#     # WHERE games.hours >= :hours_1
#
#     # 可以透過綁定參數查看
#     print(stmt.compile().params)
#     # {'hours_1': 80}
#     # 可以避免 sql injection
#
# # db_host = os.getenv("DB_HOST")
# # db_port = int(os.getenv("DB_PORT","5432"))
# # # 不存在的話就使用5432
# # db_user = os.getenv("DB_USER")
# # db_name = os.getenv("DB_NAME")
# # # debug = bool(os.getenv("DEBUG",False))
# # debug = os.getenv("DEBUG", "false").lower() == "true"
# # # 透過比較運算子取得正確布林值
# #
# # print(f'Host: {db_host}')
# # print(f'Port: {db_port}')
# # print(f'Database: {db_name}')
# # print(f'Debug: {debug}')
# # print(f'Port type: {type(db_port)}')
# print(f'Debug type: {type(debug)}')
# from http.client import HTTPException
import logging
from fastapi import FastAPI, Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_session
from models import Game
from schemas import GameResponse, GameCreate

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)

app = FastAPI()


@app.middleware("http")
# 註冊一個處理http請求的middleware
async def log_requests(request: Request, call_next):
    # 非同步                     請求物件
    response = await call_next(request)

    if response.status_code >= 500:
        level = logging.ERROR
    elif response.status_code >= 400:
        level = logging.WARNING
    else:
        level = logging.INFO

    logger.log(
        # logger.log()才可以使用動態改變等級
        level,
        "%s %s %d",
        request.method,
        # GET
        request.url.path,
        # /games/12
        response.status_code,
        # 200
    )

    return response


@app.get("/games", response_model=list[GameResponse])
def list_games(session: Session = Depends(get_session)):
    # 建立查詢語句
    stmt = select(Game)

    # 執行查詢並取得全部遊戲
    games = session.scalars(stmt).all()

    # 回傳查詢結果
    return games


@app.get("/games/{game_id}", response_model=GameResponse)
def get_game(game_id: int, session: Session = Depends(get_session)):
    game = session.get(Game, game_id)
    # if game_id not in Game: 不用再判斷-> session 已經查好了
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    return game


@app.post("/games", response_model=GameResponse, status_code=201)
def create_game(game_data: GameCreate, session: Session = Depends(get_session)):
    new_game = Game(
        name=game_data.name,
        hours=game_data.hours,
    )
    # 加入session
    session.add(new_game)
    session.commit()
    session.refresh(new_game)
    # 為什麼refresh 要接收參數 -> 因為只想重新取得new_game 的資料
    # new_game不是Game類別嗎 -> 回傳不應該是GameResponse嗎
    # 回傳 ORM 物件，由 FastAPI 根據 GameResponse 驗證並序列化
    # model_config = ConfigDict(from_attributes=True) 參照這個
    return new_game


# @app.put("/games/{game_id}", response_model=GameResponse, status_code=200)
# 為什麼不用 status_code
# 因為預設成功就是 200
@app.put("/games/{game_id}", response_model=GameResponse)
def game_edit(
    game_id: int, game_data: GameCreate, session: Session = Depends(get_session)
):
    game = session.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    game.name = game_data.name
    game.hours = game_data.hours
    session.commit()
    session.refresh(game)
    return game


@app.delete("/games/{game_id}", status_code=204)
def game_delete(game_id: int, session: Session = Depends(get_session)) -> None:
    game = session.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    session.delete(game)
    session.commit()
    # session.refresh(game)
    # 應該不用refresh嗎？
    # -> 對 已經刪掉了 不必讀取了
    # 也不用 return
