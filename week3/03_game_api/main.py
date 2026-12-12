from fastapi import FastAPI, HTTPException

from models import Game, GameCreate
from storage import load_games, save_games

app = FastAPI()


@app.get("/games", response_model=list[Game])
def list_games() -> list[dict]:
    return load_games()

@app.post("/games", response_model=Game, status_code=201)
def create_game(game: GameCreate) -> dict:
    games = load_games()
    new_id = max((g["id"] for g in games), default=0) + 1
    new_game = {"id": new_id, "title": game.title, "genre": game.genre}
    games.append(new_game)
    save_games(games)
    return new_game


@app.get("/games/{game_id}", response_model=Game)
def get_game(game_id: int) -> dict:
    for g in load_games():
        if g["id"] == game_id:
            return g
    raise HTTPException(status_code=404, detail="Game not found")


@app.put("/games/{game_id}", response_model=Game)
def update_game(game_id: int, game: GameCreate) -> dict:
    games = load_games()
    for g in games:
        if g["id"] == game_id:
            g["title"] = game.title
            g["genre"] = game.genre
            save_games(games)
            return g
    raise HTTPException(status_code=404, detail="Game not found")


@app.delete("/games/{game_id}", status_code=204)
def delete_game(game_id: int) -> None:
    games = load_games()
    for g in games:
        if g["id"] == game_id:
            games.remove(g)
            save_games(games)
            return
    raise HTTPException(status_code=404, detail="Game not found")