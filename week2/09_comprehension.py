import random
from random import shuffle
import datetime as dt
from math import ceil as c

prices = [7980, 6578, 5980, 9240]
games = ['zelda', 'mario kart', 'pokemon']
scores = [92, 85, 88]

# 每個價格加上 10% 的稅，四捨五入成整數 → [8778, 7236, 6578, 10164]
# 每款遊戲名稱變成大寫 → ['ZELDA', 'MARIO KART', 'POKEMON']
# 每個分數變成 '92分' 這種字串 → ['92分', '85分', '88分']

# tax_prices = [n *1.1 for n in prices]

tax_prices = [round(n * 1.1) for n in prices]
games_upper = [n.upper() for n in games]
# scores_format = [str(n)+'分' for n in scores]
scores_format = [f'{str(n)}分' for n in scores]
print(scores_format)

# list 推導式：[每個變成什麼 for 變數 in 可迭代物件]
# 等於「準備空 list → for → append」濃縮成一行
# 實務上比 map() 常用，對照 C# 的 Select、JS 的 map

scores = [92, 58, 85, 43, 77, 100, 61]
games = ['Zelda', '', 'Mario', '  ', 'Pokemon']

# 只要及格（60 分以上）的分數 → [92, 85, 77, 100, 61]
# 每個分數標記 '及格' 或 '不及格' → ['及格', '不及格', '及格', ...]（7 個都要在）
# 去掉空的遊戲名稱（空字串和只有空格的都要去掉）→ ['Zelda', 'Mario', 'Pokemon']

scores_pass = [s for s in scores if s >= 60]
print(scores_pass)
# scores_pass_fail = [s for ]
labels = ['及格' if s >= 60 else '不及格' for s in scores]
print(labels)
# ['及格', '不及格', '及格', '不及格', '及格', '及格', '及格']
games_clean = [g for g in games if g.strip() != '']
print(games_clean)

games = [
    {'name': 'Zelda', 'price': 7980, 'platform': 'Switch'},
    {'name': 'Elden Ring', 'price': 9240, 'platform': 'PS5'},
    {'name': 'Pokemon', 'price': 5980, 'platform': 'Switch'},
]

# 建立 dict：{遊戲名稱: 價格} → {'Zelda': 7980, 'Elden Ring': 9240, 'Pokemon': 5980}
name_price = {g['name']:g['price'] for g in games}
print(name_price)
# 建立 set：所有出現過的平台（不重複）→ {'Switch', 'PS5'}
platform_set = {g['platform'] for g in games}
print(platform_set)
# 用生成器運算式算出所有遊戲的總價（sum 裡面直接寫，不用中括號）→ 23200
total_price = sum(g['price'] for g in games)
print(total_price)

# dict 推導式：{key: value for ...}
# set 推導式：{x for ...}，自動去重，不用自己寫判斷
# 括號決定結果：[] list、{} set、{k: v} dict、() 生成器
# list 裡放 dict 的資料：for g in games 拿到的是一整個 dict，要用 g['key'] 取值

games = ['Zelda', 'Mario Kart', 'Pokemon', 'Elden Ring', 'Kirby']

# 用 import random，隨機推薦一款遊戲（random.choice(list)）
games_recomm = random.choice(games)
print(games_recomm)
# 用 from random import shuffle，把 games 的順序打亂再印出（shuffle 會直接修改 list，回傳 None，跟 .sort() 一樣～）
shuffle(games)
print(games)
# 用 import datetime as dt，印出今天的日期（dt.date.today()）
print(dt.date.today())
# 用 from math import ceil，算出 7980 * 1.1 無條件進位的結果（ceil 是天花板的意思）
print(c(7980 * 1.1))

# 模組 = 一個 .py 檔案，import 拿來用
# import 模組 → 用 模組.函式
# from 模組 import 函式 → 直接用 函式
# import 模組 as 別名 → 取短名字（pd、np）
# 不要用 from 模組 import *
# import 放檔案最上面：標準函式庫 → 第三方 → 自己的
# 浮點數有誤差：7980 * 1.1 = 8778.000000000002，金額要小心