# 定義一個空的 class Game
from math import gamma


class Game:
    pass
# 建立兩個物件 zelda 和 mario
zelda = Game()
mario = Game()
# # 印出兩個物件，確認記憶體位置不一樣
# print(zelda)
# print(mario)
# # 用 zelda is mario 確認它們是不是同一個物件（is 是比較「是不是同一個東西」）
# print(zelda is mario)

# class 是藍圖，物件是照藍圖做出來的實體
# class 名稱用 PascalCase（每個單字大寫開頭）
# 建立物件：Game()，不用寫 new（跟 C# 不一樣）
# is：比較是不是同一個物件
# list、str、Path、Counter 都是 class

# 建構子
class Game:
    TAX_RATE = 0.1
    count = 0
    def __init__(self,name,price,rating=0.0):
        self.name = name
        self.price = price
        self.rating = rating
        Game.count += 1

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self,value):
        if value < 0:
            raise ValueError('價格不能是負數')
        self._price = value

    @property
    def rating(self):
        return self._rating
    @rating.setter
    def rating(self,value):
        if not 0 <= value <= 5:
            raise ValueError('評分必須介於 0～5')
        self._rating = value
    def describe(self):
        return f'{self.name}|¥{self.price:,}|{self.rating}'

    def discounted_price(self, rate = 0.8):
        return round(self.price* rate)

    def set_rating(self, rating):
        if not 0<=rating<=5:
            raise ValueError('評分必須介於 0～5')
        self.rating = rating

    def price_with_tax(self):
        return round(self.price * (1+ Game.TAX_RATE))

# 建立 zelda = Game('Zelda', 7980, 4.8) 和 pokemon = Game('Pokemon', 5980)
# 印出兩款遊戲的名稱、價格、評分
# 把 pokemon 的評分改成 4.2，再印出來（物件的屬性可以直接修改）
zelda = Game('Zelda',7980,4.8)
pokemon = Game('Pokemon',5980)

print(zelda.name,zelda.price,zelda.rating)
print(pokemon.name,pokemon.price,pokemon.rating)
pokemon.rating = 4.2
print(pokemon.rating)

# describe(self)：回傳 'Zelda｜¥7,980｜評分 4.8' 這種字串
# discounted_price(self, rate=0.8)：回傳打折後的價格（整數）
# set_rating(self, rating)：修改評分，不在 0～5 之間就 raise ValueError

zelda = Game('Zelda', 7980, 4.8)
print(zelda.describe())
print(zelda.discounted_price())
print(zelda.discounted_price(0.5))

zelda.set_rating(4.9)
print(zelda.describe())

try:
    zelda.set_rating(10)
except ValueError as e:
    print(f'錯誤：{e}')


# 方法 = 寫在 class 裡的函式，第一個參數一樣是 self
# zelda.describe() 其實是 Game.describe(zelda)，Python 自動把 . 前面的物件傳給 self
# 在 class 裡存取屬性和方法一定要寫 self.（C# 可以省略 this，Python 不行）
# 透過方法修改資料，可以在裡面檢查資料對不對
# class 裡的方法之間空一行，class 外的函式之間空兩行

# 類別變數 TAX_RATE = 0.1
# 類別變數 count = 0，每建立一款遊戲就 +1
# 方法 price_with_tax(self)：回傳含稅價格（整數）

zelda = Game('Zelda', 7980, 4.8)
pokemon = Game('Pokemon', 5980)

print(f'總共 {Game.count} 款遊戲')
print(zelda.price_with_tax())

Game.TAX_RATE = 0.08
print(zelda.price_with_tax())

# price 改用 @property + @price.setter：價格不能是負數

# rating 也改用 @property + @rating.setter：評分要在 0～5 之間（取代原本的 set_rating 方法）
# price_with_tax 改成唯讀 property（只寫 @property，不寫 setter）


zelda = Game('Zelda', 7980, 4.8)
print(zelda.price, zelda.rating, zelda.price_with_tax)

zelda.rating = 4.9
print(zelda.rating)

try:
    zelda.price = -100
except ValueError as e:
    print(f'錯誤：{e}')

try:
    zelda.rating = 10
except ValueError as e:
    print(f'錯誤：{e}')


class Game:
    TAX_RATE = 0.1

    def __init__(self, name, price, rating=0.0):
        self.name = name
        self.price = price
        self.rating = rating

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('價格不能是負數')
        self._price = value

    @property
    def price_with_tax(self):
        return round(self._price * (1 + Game.TAX_RATE))


zelda = Game('Zelda', 7980)
print(zelda.price)

zelda.price = 6980
print(zelda.price)

try:
    zelda.price = -100
except ValueError as e:
    print(f'錯誤：{e}')

try:
    zelda.price_with_tax = 100
except AttributeError as e:
    print(f'錯誤：{e}')