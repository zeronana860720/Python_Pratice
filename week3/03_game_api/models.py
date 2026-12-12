from pydantic import BaseModel, Field

# 模型用

class GameCreate(BaseModel):
    title: str = Field(min_length=1)
    genre: str


class Game(GameCreate):
    id: int