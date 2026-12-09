def total_price(price: int, quantity: int) -> int:
    return price * quantity


def apply_discount(price: int, rate: float) -> int:
    if rate < 0 or rate > 1:
        raise ValueError(f"折扣比例要在 0～1 之間：{rate}")
    return int(price * (1 - rate))


def cheap_games(games: dict[str, int], limit: int) -> list[str]:
    return [name for name, price in games.items() if price <= limit]


def find_price(games: dict[str, int], name: str) -> int | None:
    if name in games:
        return games[name]
    return None
