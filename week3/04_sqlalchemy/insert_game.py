from sqlalchemy.orm import Session
from database import engine
from models import Game


with Session(engine) as session:
    game = Game(name='fgo',hours=250)
    session.add(game)
    session.flush()
    print(f'Game ID: {game.id}')
    # 提交交易
    session.commit()
