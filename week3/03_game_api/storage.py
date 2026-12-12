import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "games.json"
# Path(__file__).parent 現在檔案的所在資料夾

def load_games() -> list[dict]:
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)

# python -c "from storage import load_games; print(load_games())"
# 快速測試用的 不用寫py檔 直接測

# 寫檔
def save_games(games: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(games, f, ensure_ascii=False, indent=2)