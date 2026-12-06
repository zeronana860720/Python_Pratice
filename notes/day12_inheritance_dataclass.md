# Day 12 繼承 + dataclass

from dataclasses import dataclass

### 子類別 父類別

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name}｜¥{self.price:,}"


class Game(Product):
    def play(self):
        return f"開始玩 {self.name}！"


# Game 繼承Product
# 子類別也可以有自己的東西
```

```python
print(isinstance(zelda, Product))
```

- isinstance(物件, 類別)：子類別的物件也算是父類別
- 判斷要不要繼承：能說「A 是一種 B」就適合

### override 覆寫

```python
class Product:
    def describe(self):
        return f"{self.name}: {self.price}"


class Game(Product):
    def describe(self):  # 同名 → 覆寫
        return f"[遊戲] {self.name}"
```

- 找不到方法才往父類別找

```python
class Game(Product):
    def describe(self):
        base = super().describe()
        # super -> 拿父類別的方法
        return f"[遊戲]{base}"
```

```python
class Game(Product):
    #   加 __init__，多一個參數 platform，用 super().__init__ 處理 name 和 price
    #   覆寫 describe，用 super().describe()，回傳像這樣：
    #   'Zelda: 7980 (Switch)'
    #   建立時改成 Game('Zelda', 7980, 'Switch')，印出 zelda.describe() 和 amiibo.describe()
    def __init__(self, name, price, platform):
        super().__init__(name, price)
        # 呼叫parent 建構子
        self.platform = platform
```

### dataclass

```python
@dataclass
class GameItem:
    name: str
    price: int
    platform: str = "Switch" # 也可以使用預設值
    # 有預設值也要放在最後面
```

### field(default_factory=list)
```python
@dataclass
class GameItem:
    name: str
    price: int
    platform: str = "Switch"
    in_stock: bool = True
    tags: list[str] = field(default_factory=list)
    # 這樣建立才不會讓所有物件共用一個list
```

### dataclass 方法
```python
@dataclass
class GameItem:
    name: str
    price: int

    def __post_init__(self):
        if self.price < 0:
            raise ValueError(f"價格不能是負數：{self.price}")
```
