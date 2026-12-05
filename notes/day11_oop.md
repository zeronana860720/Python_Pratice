# day 11 oop

## 今天學習內容

### why need class 定義class 建立物件
`class`可以把「資料」和「操作他的方法」包在一起
```python
class Game:
    pass

zelda = Game()
mario = Game()
print(zelda is mario)
# False
```
- class 定義類別
- Game 類別名稱
- pass 暫時沒有內容

`zelda` `mario`是不同物件記憶體儲存位置也不同

### 建構子和屬性
```python
class Game:
    def __init__(self,name,price,platform='Switch'):
        # 可以使用預設參數
        self.name = name
        self.price = price
        self.platform = platform
```

### 方法 method
- 寫在class 裡面的 `函式`

### 類別變數 vs 實例變數
- 實例變數：每個物件各自有
- 類別變數：所有物件共用一份
```python
class Game:
    TAX_RATE = 0.1
    
print(Game.TAX_RATE)
# 存取方式
```

### @property

```python
class Game:
    def __init__(self, name, price):
        self.name = name        # 公開的
        self._price = price     # 前面加一條底線：「這是內部用的，請不要直接改」
```