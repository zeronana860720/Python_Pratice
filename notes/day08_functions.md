# Day 8：函式（12/1）

## 今天學了什麼

### def 基本
- `def 函式名稱(參數):`，內容要縮排
- `return` 是**把結果交回去**；`print` 只是顯示在螢幕上，結果拿不到
- 沒有 `return` 的函式會回傳 `None`（LeetCode 看到 `null`、`.sort()` 回傳 `None` 都是這個原因）
- 原則：函式盡量用 `return` 交出結果，讓呼叫的人決定要印還是繼續用

### 預設參數、關鍵字參數
- `def f(price, rate=0.8)`：不傳 `rate` 就用 0.8
- 有預設值的參數要放在**沒有預設值的後面**
- 關鍵字參數 `f(rate=0.5, price=7980)`：用名字指定，順序可以亂，讀起來更清楚
- 預設值和關鍵字參數的 `=` **前後不加空格**（PEP 8）
- **預設值不要用 list / dict**：只會建立一次，資料會一直累積 → 改用 `None`，在函式裡才建立

```python
def add_game(game, games=None):
    if games is None:
        games = []
    games.append(game)
    return games
```

### 回傳多個值、docstring
- `return a, b` 其實是回傳 tuple，用 `x, y = f()` 解包接住
- docstring：函式第一行用 `""" """`，寫「做什麼、參數、回傳值」
- 第一行先寫一句摘要，滑鼠移到函式上就會顯示
- docstring 和實際程式要一致（說回傳 2 個就不要回傳 3 個）

### *args / **kwargs
- `*args`：收集任意數量的位置參數 → **tuple**
- `**kwargs`：收集任意數量的關鍵字參數 → **dict**
- `{'name': name, **info}`：`**` 也可以把 dict 展開
- 參數列表裡單獨一個 `*`：後面的參數**必須用關鍵字傳**（keyword-only）
- Anthropic SDK 的 `messages.create(...)` 是把參數一個一個明確定義（keyword-only），不是用 `**kwargs`
- `**kwargs` 常用在「把參數原封不動轉交給另一個函式」

### lambda
- 函式也是一個「值」：不加括號就是函式本身，可以當參數傳
- `lambda 參數: 回傳值`：一行的小函式，只能寫一個運算式
- 只用一次、當參數傳的時候用；要取名字就用 `def`
- `map(函式, list)` 要用 `list()` 包起來，但推導式更常用

### sorted(key=...)
- `key` 傳一個**函式**：排序前先把每個元素丟進去，用回傳值來比
- **排的是原本的元素，比較的是 key 算出來的值**
- `key=len` 不加括號（傳函式本身）
- `key` 和 `reverse=True` 可以一起用
- `max` / `min` 也能用 `key`，**回傳的是原本的元素**，不是比較用的值

```python
sorted(names, key=lambda n: n.lower())                 # 不分大小寫
sorted(games, key=lambda g: g['price'], reverse=True)  # list 裡的 dict 照價格排
max(prices, key=prices.get)                            # dict 裡 value 最大的 key
```

## 對照 C#

| C# | Python |
| --- | --- |
| `string Greet(string name) { }` | `def greet(name):` |
| 可選參數 `double rate = 0.8` | `rate=0.8` |
| 具名引數 `GetPrice(rate: 0.5)` | `get_price(rate=0.5)` |
| `params int[] prices` | `*prices` |
| `x => x * 2` | `lambda x: x * 2` |
| `/// <summary>` | docstring `""" """` |
| `OrderBy(g => g.Price)` | `sorted(games, key=lambda g: g['price'])` |

## 踩過的坑
- 預設參數寫成 `currency = '¥'`（等號前後不該有空格）
- `round(x, 1)` 是小數 1 位，要整數就不寫第二個參數
- 名字去空格後忘了接 `.lower()`
- 評分由高到低忘了加 `reverse=True`
- `max(..., key=...)` 回傳整個 dict，變數卻取名 `max_price`（應該叫 `most_expensive`）
- `lambda:x x[...]`：冒號位置錯，應該是 `lambda x: x[...]`
- 想用 `rsplit` 去掉黏在一起的數字 → 沒有分隔符號，要用切片 `[:-1]`

## 一句話記住
> 函式用 `return` 交出結果；`key=` 決定「用什麼比」，但回傳的永遠是原本的元素

## LeetCode
- **1859 Sorting the Sentence**：`split` → `sorted(key=lambda w: w[-1])` → 每個 `w[:-1]` → `' '.join`
- **1365 How Many Numbers Are Smaller Than the Current Number**
  - 暴力解：兩層迴圈 O(n²)
  - 進階：排序後，**數字第一次出現的位置 = 比它小的數量**，用 dict 記下第一次出現的位置，再照原本的順序查表 O(n log n)