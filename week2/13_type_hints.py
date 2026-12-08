from dataclasses import dataclass


def total_price(price:int, quantity:int) -> int:
    return price * quantity

def show_game(name:str, price:int) -> None:
    print(f"{name}: ¥{price}")

print(total_price(7980, 2))
show_game("Zelda", 7980)

# def cheap_games(games:dict[str, int], limit:int) -> list[str]:
#     results = []
#     for name,price in games.items():
#         if price <= limit:
#             cheap_games.append(name)
#
#     return results

# 推導式版本
def cheap_games(games: dict[str, int], limit: int) -> list[str]:
    return [name for name, price in games.items() if price <= limit]

games = {"Zelda": 7980, "Tetris": 1500, "Mario": 6500, "Kirby": 3000}
# print(cheap_games(games, 3000))

def find_price(games:dict[str, int],name:str) -> int|None:
    if name in games:
        return games[name]
    else:
        return None
price = find_price(games,"Zelda")
# if price:
# 如果有一個免費遊戲 price = 0 0是False
#     print(f'價格：{price}')
# else:
#     print(f'找不到這個遊戲')
if price is None:
    print('找不到這個遊戲')
else:
    print(f'價格：{price}')

price2 = find_price(games,"Pokemon")
if price2:
    print(f'價格：{price2}')
else:
    print(f'找不到這個遊戲')

@dataclass
class GameItem:
    name:str
    price:int
    platform:str = "Switch"

    def describe(self) -> str:
        return f'{self.name}: {self.price} ({self.platform})'

def most_expensive(items:list[GameItem])->GameItem:
    return max(items, key=lambda item: item.price)

items = [
    GameItem("Zelda", 7980),
    GameItem("Halo", 6800, "Xbox"),
    GameItem("Tetris", 1500),
]
top = most_expensive(items)
print(top.describe())
