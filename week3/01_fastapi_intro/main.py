from fastapi import FastAPI, HTTPException
from pydantic import BaseModel




app = FastAPI()

# Get
GAMES: list[dict] = [
    {"id": 1, "title": "Hollow Knight", "genre": "Metroidvania"},
    {"id": 2, "title": "Elden Ring", "genre": "RPG"},
    {"id": 3, "title": "Hades", "genre": "Roguelike"},
]

class Game(BaseModel):
    id: int
    title: str
    genre: str

@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello FastAPI"}

@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/games", response_model=list[Game])
def read_games(genre: str | None = None) -> list[dict]:
    if genre is None:
        return GAMES

    result: list[dict] = []
    for game in GAMES:
        if game["genre"].lower() == genre.lower():
            result.append(game)
    return result


@app.get("/games/{game_id}", response_model=Game)
def read_game(game_id: int) -> dict:
    # game_id: int 習慣上空一小格
    for game in GAMES:
        if game["id"] == game_id:
            return game
    raise HTTPException(status_code=404, detail="Game not found")
    # return {"message": "Game not found"}

#Post
class GameCreate(BaseModel):
    title: str
    genre: str



@app.post("/games", status_code=201, response_model=Game)
def create_game(game: GameCreate) -> dict:
    # new_id = len(GAMES) + 1
    new_id = max((g["id"] for g in GAMES), default=0) + 1
    # 實務上id 應該要由最大id + 1
    new_game = {"id": new_id, "title": game.title, "genre": game.genre}
    GAMES.append(new_game)
    return new_game

@app.put("/games/{game_id}", response_model=Game)
def update_game(game_id: int, game: GameCreate) -> dict:
    for g in GAMES:
        if g["id"] == game_id:
            g["title"] = game.title
            g["genre"] = game.genre
            return g
    raise HTTPException(status_code=404, detail="Game not found")


#Delete
@app.delete("/games/{game_id}", status_code=204)
def delete_game(game_id: int) -> None:
    for game in GAMES:
        if game["id"] == game_id:
            GAMES.remove(game)
            return
    raise HTTPException(status_code=404, detail="Game not found")
    # 找不到的時候
