# Day 9：推導式 + 模組（12/3）

## 今天學了什麼

### list 推導式
- `[每個變成什麼 for 變數 in 可迭代物件]`
- 等於「準備空 list → for → append」濃縮成一行
- 實務上比 `map()` 常用

### 加上 if
- **`if` 放後面 = 過濾**（不符合的丟掉，數量可能變少）
- **`if...else` 放前面 = 轉換**（每個都留著，變成不同的值，數量不變）

```python
[s for s in scores if s >= 60]                     # 過濾：只留及格的
['及格' if s >= 60 else '不及格' for s in scores]   # 轉換：每個都標記
```

- `A if 條件 else B` 是三元運算式，等於 C# 的 `條件 ? A : B`

### dict / set 推導式、生成器運算式
- dict：`{key: value for ...}`
- set：`{x for ...}`，**自動去重，不用自己寫判斷**
- 生成器：`(x for ...)`，丟給 `sum` / `max` / `join` 時可以省略括號
- **括號決定結果**：`[]` list、`{}` set、`{k: v}` dict、`()` 生成器
- list 裡放 dict 的資料：`for g in games` 拿到的是一整個 dict，要用 `g['key']` 取值

```python
{g['name']: g['price'] for g in games}   # 名稱 → 價格
{g['platform'] for g in games}           # 所有平台（不重複）
sum(g['price'] for g in games)           # 總價
```

### 什麼時候不要用推導式
- 太長、有好幾層 if → 改回普通 for
- **每一行要各自處理錯誤**（try / except）→ 一定要用 for，推導式一行出錯就整個中斷

### 模組 import
- 模組 = 一個 `.py` 檔案
- `import 模組` → 用 `模組.函式`
- `from 模組 import 函式` → 直接用 `函式`
- `import 模組 as 別名` → 取短名字（`pd`、`np`）
- 不要用 `from 模組 import *`
- import 放檔案最上面：標準函式庫 → 第三方 → 自己的

### 浮點數誤差
- `7980 * 1.1 = 8778.000000000002`
- `ceil(7980 * 1.1)` 會變成 8779
- 金額要小心，正式系統用 `decimal`

### 自己寫模組
- 自己的 `.py` 就是模組：`from price_utils import format_price`（不用寫 `.py`）
- 檔名不能有空格和 `.`，不然沒辦法 import
- **import 時會把整個檔案執行一次**
- `if __name__ == '__main__':` 只有直接執行時才跑，被 import 時不跑
  - 直接執行 → `__name__` 是 `'__main__'`
  - 被 import → `__name__` 是檔名
- 主程式也包成 `def main():`，最下面用 `if __name__ == '__main__': main()` 呼叫（像 C# 的 Main）

### 函式設計原則
- **工具函式不接錯誤，用 raise 丟給呼叫的人處理**（主程式決定要跳過、印警告還是停止）
- 用不到的變數取名 `_`：`name, score, _ = line.split('|', maxsplit=2)`
- 參數就是「由呼叫的人決定」，不要在函式裡覆蓋它

### dict 裡放 list
```python
if name not in rating:
    rating[name] = []        # 第一次遇到：建立空資料夾
rating[name].append(score)   # 每次都把分數放進那款遊戲的資料夾
```

## 對照 C#

| C# | Python |
| --- | --- |
| `prices.Select(p => p * 0.8)` | `[p * 0.8 for p in prices]` |
| `prices.Where(p => p < 7000)` | `[p for p in prices if p < 7000]` |
| `using System.Text.Json;` | `import json` |
| `static void Main()` | `if __name__ == '__main__':` |
| `decimal` | `from decimal import Decimal` |

## 踩過的坑
- 價格加稅忘了 `round()`（浮點數誤差 + 題目要整數）
- `for n, v in games`：games 是 list 裡放 dict，不能這樣拆，要 `g['name']`
- set 推導式寫成 `()`，還想自己判斷重複（set 會自動去重）
- `from math import ceil` 卻呼叫 `c(...)`
- dict 裡放 list：建好空 list 卻忘了 `append`
- 在函式裡寫 `path = 'reviews.txt'` 覆蓋了參數
- `rating['name']`：加了引號就變成字串，不是變數
- 推導式包在 try 裡：一行出錯，全部停
- `split('|')` 忘了 `maxsplit=2`
- `raise ValueError` 沒寫錯誤訊息

## 一句話記住
> 推導式：`if` 在後面是過濾、在前面是轉換；工具函式只負責丟錯誤，主程式負責處理

## 練習
- 把週一的遊戲評論統計（60 行一路寫下去）重構成：
  - `review_utils.py`：`parse_line` / `load_reviews` / `summarize` 三個函式
  - `review_main.py`：只負責組合工具、印出結果、存 JSON

## LeetCode
- **1672 Richest Customer Wealth**：`max(sum(customer) for customer in accounts)`
- **1431 Kids With the Greatest Number of Candies**：最大值先算好存起來（不要每次都重算），`[c + extraCandies >= most for c in candies]`；不要用 `max` 當變數名稱