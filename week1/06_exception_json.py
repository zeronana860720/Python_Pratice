# try except 基本

# try / except：先做，出錯再處理；程式不會掛掉
# try 裡某一行出錯 → 後面的不執行，直接跳到 except
# except 後面寫什麼錯誤類型，就只接那種，其他的照樣掛掉
# 會出錯的那一行一定要放在 try 裡面
# input() 回傳的是字串，要計算前先 int()
# Traceback 先看最後一行（錯誤類型 + 說明），再往上找是哪一行
# user_input = input('請輸入價格：')
# try:
#     price = int(user_input)
#     print(f'打八折後：¥{price * 0.8:,.0f}')
# except ValueError:
#     print('請輸入數字')
# print('感謝使用')

prices = {'Zelda': 7980, 'Mario': 6578, 'Pokemon': 5980}
# 讓使用者輸入遊戲名稱
# 再輸入要買幾套
# 印出總價

# game_name = input('想購買的遊戲： ')
# game_count = input('購買數量： ')
# try:
#     # try 裡面應該要寫可能出錯的事情
#     price = prices[game_name]
#     count = int(game_count)
#     total_price = price * count
#     print(f'遊戲名稱： {game_name}')
#     print(f'數量： {game_count}')
#     print(f'總價： ¥{total_price:,.0f}')
# except ValueError as e:
#     print(f'數量必須是數字 {e}')
# except KeyError as e:
#     # key error的e 印出來會有''引號, 不想要有的話可以改用game_name變數就好
#     print(f'找不到這款遊戲: {game_name}')


# else：try 沒出錯才執行 → try 裡只放會出錯的，成功後的處理放 else
# finally：不管有沒有出錯都執行 → 收尾工作（關檔案、關連線）
# with open() 背後就是 try / finally，會自動關檔案
# C# 有 finally，但沒有 else


# raise 錯誤類型('訊息')：自己丟出錯誤，用在「語法沒問題但邏輯不對」的情況
# raise 會中斷程式，直接跳到 except；print 只是顯示，程式會繼續跑
# 自己丟的錯誤和 Python 丟的錯誤，可以被同一個 except 接住
# except ... as e：印出 e 就是 raise 時寫的訊息
# 值不合理 → ValueError；C# 的 throw = Python 的 raise

# try:
#     price = prices[game_name]
#     count = int(game_count)
#     if count <= 0:
#         # 新增raise Error
#         raise ValueError('數量必須大於0')
#     elif count >5:
#         raise ValueError('每人限購五套')
# except KeyError:
#     print(f'找不到這款遊戲 {game_name}')
# except ValueError as e:
#     print(f'輸入錯誤 {e}')
# else:
#     print(f'遊戲名稱： {game_name}')
#     print(f'數量： {game_count}')
#     print(f'總價： ¥{price * count:,.0f}')
# finally:
#     print(f'感謝使用')

# json
game = {'name': '寶可夢', 'price': 5980, 'platforms': ['Switch'], 'is_new': False}

# 把這個 dict 轉成 JSON 字串，要保留中文、縮排 2 格，印出來
import json
text = json.dumps(game,ensure_ascii=False,indent=2)
print(text)

response = '{"model": "claude", "content": "推薦你玩薩爾達傳說！", "tokens": 25}'
# 轉成dict
text = json.loads(response)
print(text['content'])

broken = '{"name": "Zelda", "price": }'
try:
    data = json.loads(broken)
except json.JSONDecodeError as e:
    print(f'json 格式錯誤 : {e}')

# JSON：用文字表示資料的格式，各種語言都看得懂，AI API 的資料都是 JSON
# JSON 只能用雙引號；true / false / null（Python 是 True / False / None）
# json.dumps(dict)：dict → JSON 字串（dump string）
# json.loads(字串)：JSON 字串 → dict（load string）
# ensure_ascii=False 保留中文，indent=2 縮排好讀
# json.loads() 要包在 try 裡，格式錯誤會丟 json.JSONDecodeError

#
# try :
#     with open('prices.json','r',encoding='utf-8') as f:
#         prices = json.load(f)
# except FileNotFoundError:
#     prices = {}
#
# print(prices)
# print(f'目前有 {len(prices)} 款遊戲')
#
# name = input('遊戲名稱： ').strip()
# price_text = input('價格： ').strip()
# try:
#     price = int(price_text)
# except ValueError as f :
#     print(f'價格必須是數字 {f}')
# else:
#     prices[name] = price
#     with open('prices.json','w',encoding= 'utf-8') as f:
#         json.dump(prices,f,ensure_ascii=False,indent=2)
#         print(f'已儲存,目前共 {len(prices)} 款遊戲')

# practice
games = {}
success  = 0
skipped = 0
try :
    with open('game_prices.txt','r',encoding='utf-8') as f:
        for line_no, line in enumerate(f,start=1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            try:
                name, rest = line.split(',',1)
                price , platform = rest.rsplit(',',1)
                name = name.strip()
                price_int = int(price.strip().strip('¥').replace(',',''))
                platform = platform.strip().upper()
            except ValueError as e:
                print(f'第{line_no} 行格式錯誤，已跳過 {line}')
                skipped += 1
            else:
                games[name] = {'price': price_int , 'platform': platform}
                success += 1
except FileNotFoundError:
    print('找不到 game_prices.txt')

with open('games.json','w',encoding='utf-8') as f:
    json.dump(games,f,ensure_ascii=False,indent=2)

print(f'轉換完成：成功 {success} 款，跳過 {skipped} 行')
# print(games)
# print(success,skipped)

# 確認是不是真的能讀回來
with open('games.json','r',encoding='utf-8') as f:
    loaded = json.load(f)
    print(loaded['Zelda']['price'])
