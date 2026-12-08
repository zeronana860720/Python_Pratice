# 

### 型別提示
```python
name:str  = 'zelda'
price:int = 7980

# function 
def add_tax(price: int,rate: float) -> float:
    # 代表回傳一個float
    return price * (1+rate)


```

### 容器型別
```python
prices: list[int] = [7980, 6800, 3300]      # 裝 int 的 list
names: list[str] = ["Zelda", "Halo"]         # 裝 str 的 list

stock: dict[str, int] = {"Zelda": 5, "Halo": 0}
# dict 型別要寫 key:value
```

### 找不到時怎麼辦
```python
def find_price(games: dict[str, int], name: str) -> int | None:
    # 型別提示是可以使用none的
    if name in games:
        return games[name]
    return None
```

# class/dataclass型別提示
```python
class Product:
    def __init__(self, name: str, price: int) -> None:
        # self不用寫型別提示
        self.name = name
        self.price = price

    def describe(self) -> str:
        return f"{self.name}: {self.price}"

    def discount(self, rate: float) -> int:
        return int(self.price * (1 - rate))
```


