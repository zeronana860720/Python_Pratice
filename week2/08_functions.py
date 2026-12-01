# 函式
def get_discount_price(price, rate):
    return price * rate

# def 函式名稱(參數):  縮排寫內容，用 return 交回結果
# 沒有 return 的函式會回傳 None
print(get_discount_price(7980, 0.8))
print(get_discount_price(5980, 0.5))

def format_price(price,currency ='¥', decimals = 0):
    return f'{currency}{price:,.{decimals}f}'

print(format_price(7980))
print(format_price(59.8, currency='$', decimals= 2))
print(format_price(1500, decimals=1))

# 預設參數 def f(a, b=預設值)：不傳就用預設值，要放在沒預設值的參數後面
# 關鍵字參數 f(b=1, a=2)：用名字指定，順序可以亂，讀起來更清楚
# 預設值不要用 list / dict（只會建立一次，資料會累積）→ 改用 None

def get_score_stats(scores):
    """
    計算分數的最低分、最高分、平均分
    :param scores: 分數
    :return: 回傳 最低分,最高分,平均分
    """
    return min(scores), max(scores), round(sum(scores)/len(scores),1)


low, high, avg = get_score_stats([92, 85, 88, 97, 79])
print(low, high, avg)

# return a, b：其實是回傳 tuple，用解包 x, y = f() 接住
# docstring：函式第一行用 """ """，說明做什麼、參數、回傳值
# help(函式) 或滑鼠移到函式上可以看到 docstring

# *args / **kwargs

def average(*scores):
    """
    回傳任意分數的平均分
    :param scores: 分數
    :return: 平均分,小數點第一位
    """
    return round(sum(scores)/len(scores),1)


print(average(90,80))
print(average(92, 85, 88, 97))

def show_profile(name,**details):
    print(f'名字： {name}')
    # 解包拿 key, value
    for key, value in details.items():
        print(f'{key}: {value}')


show_profile('Cliff', job='Engineer', city='Kawasaki', language='Python')

def apply_to_all(items, func):
    result = []
    for item in items:
        result.append(func(item))
    return result


prices = [7980, 6578, 5980]
print(apply_to_all(prices, lambda p: round(p * 1.1)))

names = ['  zelda ', 'MARIO', ' pokemon']
print(apply_to_all(names, lambda n: n.strip().lower()))


# 函式也是值：不加括號就是函式本身，可以當參數傳給別的函式
# lambda 參數: 回傳值 → 一行的小函式，只能寫一個運算式
# 只用一次、當參數傳的時候用 lambda；要取名字就用 def

games = [
    {'name': 'Zelda', 'price': 7980, 'rating': 4.8},
    {'name': 'mario kart', 'price': 6578, 'rating': 4.5},
    {'name': 'Pokemon', 'price': 5980, 'rating': 4.2},
    {'name': 'elden ring', 'price': 9240, 'rating': 4.9},
]

# 照價格由便宜到貴排序，印出每款的名稱
# print(sorted(games, key = lambda x: x['price']))
by_price = sorted(games, key=lambda game: game['price'])
for game in by_price:
    print(game['name'])

# 照評分由高到低排序，印出每款的名稱和評分
by_rating = sorted(games, key=lambda game: game['rating'], reverse=True)
for game in by_rating:
    print(game['name'])
for game in by_rating:
    print(f'game: {game["name"]}, rating: {game["rating"]}')

# 用 max() + key 找出最貴的遊戲，印出名稱
max_price = max(games, key = lambda n: n['price'])
print(f'max_price: {max_price['name']}')

# 照名稱排序，不分大小寫
by_name = sorted(games, key = lambda n: n['name'].lower())
print(f'by_name: {by_name}')