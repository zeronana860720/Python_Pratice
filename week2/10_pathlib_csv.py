from pathlib import Path
import csv

print('工作目錄：', Path.cwd())
print('這個檔案：', __file__)

# 相對路徑是從「工作目錄」開始找，不是從 .py 檔所在的資料夾
# Path.cwd()：目前的工作目錄
# __file__：這個 .py 檔的完整路徑
# PyCharm 預設工作目錄 = 檔案所在資料夾；終端機 / VS Code 不一定

p = Path('/Users/kai/Documents/Python_Pratice/week1/game_prices.txt')

# 印出檔名、不含副檔名的檔名、副檔名
print(p.name)
print(p.stem)
print(p.suffix)
# 印出它所在的資料夾，以及再上一層的資料夾
print(p.parent)
print(p.parent.parent)
# 用 / 組出同一個資料夾裡 games.json 的路徑（提示：從 p.parent 開始接）
json_path = p.parent / 'games.json'
print(json_path)
# 用 with_suffix 把 p 的副檔名換成 .csv
csv_path = p.with_suffix('.csv')

# Path 是路徑物件，不是字串
# Path('a') / 'b' / 'c.txt'：用 / 組路徑，自動處理 macOS / Windows 的差別
# .name 檔名、.stem 不含副檔名、.suffix 副檔名、.parent 上一層（屬性，不加括號）
# with_suffix / with_name 回傳新的 Path，要接住（Path 不可變）
# open()、json.load() 都可以直接吃 Path


# 建立 BASE_DIR 和 PROJECT_DIR
BASE_DIR = Path(__file__).parent
PROJECT_DIR = BASE_DIR.parent
print(f'BASE_DIR: {BASE_DIR}')
# 組出 week1/game_prices.txt 的路徑
prices_path = PROJECT_DIR / 'week1' / 'game_prices.txt'
print(prices_path)
# 打開它，印出第一行（readline()，第 1 天學的～）
with open(prices_path, 'r',encoding='utf-8') as f:
    prices = f.readline()
    print(prices)
# 用兩種方式執行，確認都能正常讀到：
# PyCharm 直接執行
# 終端機：python3 week2/10_pathlib_csv.py

# BASE_DIR = Path(__file__).parent：以 .py 檔的位置為起點
# 不管從哪裡執行、在誰的電腦上，路徑都正確
# 相對路徑依賴工作目錄；寫死的絕對路徑依賴電腦 → 兩個都不要用
# 用 .parent 往上走、用 / 往下走


# 用 glob 印出 week2 資料夾裡所有 .py 檔案的檔名
for f in BASE_DIR.glob('*.py'):
    print(f.name)
# 用 glob('**/*.py') 印出整個 Python_Pratice 專案裡所有 .py 檔案的數量（提示：len(list(...))）
py_files = list(PROJECT_DIR.glob('**/*.py'))
# '*.py' 只找 Python_Pratice/ 這一層
# **/*.py 所有子資料夾都找
print(f'數量：{len(py_files)}')
# 想排除venv的話
py_files = [f for f in PROJECT_DIR.glob('**/*.py') if '.venv' not in f.parts]
print(f'排除.venv:{len(py_files)}')
# 在 week2 底下建立 output 資料夾
output_dir = BASE_DIR / 'output'
output_dir.mkdir(parents=True, exist_ok=True)

# 用 write_text 在 output 裡建立 hello.txt，內容是 哈囉 Python
hello_path = output_dir / 'hello.txt'
hello_path.write_text('哈囉 Python', encoding='utf-8')
# 用 read_text 讀回來印出
print(hello_path.read_text(encoding='utf-8'))

# .exists() / .is_file() / .is_dir()：檢查（方法，要加括號）
# .read_text() / .write_text()：一次讀完 / 寫完的捷徑，記得 encoding='utf-8'
# .mkdir(parents=True, exist_ok=True)：建資料夾，這兩個參數記成一組
# .glob('*.py') 只找這一層；.glob('**/*.py') 所有子資料夾都找
# 資料夾 / '檔名' = 檔案路徑，不能直接對資料夾 write_text

# 照上面的範例，把 3 款遊戲寫進 output/games.csv
csv_path = BASE_DIR / 'output' / 'games.csv'
print(csv_path)
# 要寫入的資料
rows = [
    ['name', 'price', 'platform'],
    ['Zelda', '¥7,980', 'Switch'],
    ['Mario Kart', '¥6,578', 'Switch'],
    ['Elden Ring', '¥9,240', 'PS5'],
]
with open (csv_path, 'w', encoding='utf-8',newline='') as f:
     writer = csv.writer(f)
     writer.writerows(rows)
# 打開 games.csv 確認價格有被雙引號包起來（可以用 PyCharm 打開，或用 Excel / Numbers 打開看看會變成表格～）

# 用 csv.reader 讀回來，跳過表頭，印出每款遊戲的名稱和價格
with open (csv_path, 'r', encoding='utf-8', newline='') as f:
    reader = csv.reader(f)

    header = next(reader)
    # 拿走表頭並且存進 header 變數
    print(f'欄位:{header}')
    # for row in reader:
    #     print(row)
    for name, price, platform in reader:
        print(f'{name}:{price}')


# 用 DictReader 讀 games.csv，印出每款遊戲的名稱和平台（用欄位名稱取值）
with open (csv_path, 'r', encoding='utf-8', newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f'{row['name']}, {row['platform']}')
# 讀成 games（list 裡放 dict），用推導式找出所有平台是 Switch 的遊戲名稱
with open (csv_path, 'r', encoding='utf-8', newline='') as f:
    games = list(csv.DictReader(f))
    print(games)

switch_games = [g['name'] for g in games if g['platform'] == 'Switch']

games = [
    {'name': 'Zelda', 'price': 7980, 'platform': 'Switch'},
    {'name': 'Pokemon', 'price': 5980, 'platform': 'Switch'},
    {'name': 'Elden Ring', 'price': 9240, 'platform': 'PS5'},
]

# 先用推導式做出新的 list，每個 dict 只有 name、price、sale_price 三個 key
sale_games = [
    {'name': g['name'], 'price': g['price'], 'sale_price': round(g['price'] * 0.8)}
    for g in games
]

print(sale_games)
# 再用 DictWriter 寫入
sale_path = BASE_DIR / 'output' / 'sale.csv'

with open(sale_path, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['name', 'price', 'sale_price'])
    writer.writeheader()
    writer.writerows(sale_games)


# csv.DictReader(f)：每一行變成 dict，表頭自動當 key，用 row['欄位名'] 取值
# list(csv.DictReader(f))：讀成 list 裡放 dict，可以直接用推導式、sorted、max
# csv.DictWriter(f, fieldnames=[...])：fieldnames 決定欄位和順序，要跟 dict 的 key 一致
# writer.writeheader() 寫表頭 → writer.writerows(list of dict) 寫資料
# 實務上 DictReader / DictWriter 比 reader / writer 常用（不怕欄位順序變）
