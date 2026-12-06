from dataclasses import dataclass, field


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name}: {self.price}"


class Game(Product):
    #   加 __init__，多一個參數 platform，用 super().__init__ 處理 name 和 price
    #   覆寫 describe，用 super().describe()，回傳像這樣：
    #   'Zelda: 7980 (Switch)'
    #   建立時改成 Game('Zelda', 7980, 'Switch')，印出 zelda.describe() 和 amiibo.describe()
    def __init__(self, name, price, platform):
        super().__init__(name, price)
        self.platform = platform

    def describe(self):
        base = super().describe()
        return f"{base} ({self.platform})"

    def play(self):
        return f"開始玩 {self.name}!"


@dataclass
class GameItem:
    name: str
    price: int
    platform: str = "Switch"
    in_stock: bool = True
    tags: list[str] = field(default_factory=list)

    def describe(self):
        return f"{self.name}: {self.price} ({self.platform})"

    def __post_init__(self):
        if self.price < 0:
            raise ValueError(f'價格不能是負數：{self.price}')


class Merch(Product):
    pass


# zelda = Game("Zelda", 7980)

zelda = Game("Zelda", 7980, "Switch")
amiibo = Merch("Link amiibo", 1650)

print(zelda.describe())
print(amiibo.describe())
print(zelda.play())
print(isinstance(zelda, Product))

# Game("Zelda", 7980, "Switch")
# print(zelda.describe())
# print(amiibo.describe())

a = GameItem("Zelda", 7980, "Switch")
b = GameItem("Zelda", 7980, "Switch")

print(a)
print(zelda)
print(a == b)

c = GameItem("Zelda", 7980)
d = GameItem("Halo", 6800, "Xbox", False)
print(d)
c.tags.append("RPG")
print(c.tags)
print(d.tags)

print(c.describe())

try:
    GameItem("Bad", -1)
except ValueError as e:
    print(e)
