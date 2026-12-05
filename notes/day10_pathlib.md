# Day 10：pathlib + csv（12/4）

## 今天學了什麼

### 為什麼會找不到檔案
- 相對路徑（`open('reviews.txt')`）是從**工作目錄**開始找，不是從 `.py` 檔所在的資料夾
- `Path.cwd()`：目前的工作目錄
- `__file__`：這個 `.py` 檔的完整路徑
- PyCharm 預設工作目錄 = 檔案所在資料夾；終端機、VS Code 不一定
- 實驗：從 `Python_Pratice/` 執行 `python3 week2/10_pathlib_csv.py`，工作目錄是 `Python_Pratice`，不是 `week2`

### Path 基本
- `Path` 是路徑物件，不是字串
- `Path('a') / 'b' / 'c.txt'`：用 `/` 組路徑，自動處理 macOS（`/`）和 Windows（`\`）的差別
- `.name` 檔名、`.stem` 不含副檔名、`.suffix` 副檔名、`.parent` 上一層（**屬性，不加括號**）
- `with_suffix` / `with_name` 回傳新的 Path，要接住（Path 不可變）
- `open()`、`json.load()` 都可以直接吃 Path

### BASE_DIR：一勞永逸解決找不到檔案
```python
BASE_DIR = Path(__file__).parent         # .py 檔所在的資料夾
PROJECT_DIR = BASE_DIR.parent            # 再上一層
prices_path = PROJECT_DIR / 'week1' / 'game_prices.txt'
```
- 用 `.parent` 往上走、用 `/` 往下走
- 不管從哪裡執行、在誰的電腦上，路徑都正確

| 寫法 | 換執行方式 | 換電腦 / 部署 |
| --- | --- | --- |
| 相對路徑 `open('x.txt')` | 可能找不到 | 可能找不到 |
| 寫死的絕對路徑 `/Users/kai/...` | OK | 別人的電腦沒有這個路徑 |
| `BASE_DIR / 'x.txt'` | OK | OK |

### 檔案操作
- `.exists()` / `.is_file()` / `.is_dir()`：檢查（方法，要加括號）
- `.read_text()` / `.write_text()`：一次讀完 / 寫完的捷徑，記得 `encoding='utf-8'`
- `.mkdir(parents=True, exist_ok=True)`：建資料夾，這兩個參數記成一組
- `.glob('*.py')` 只找這一層；`.glob('**/*.py')` 所有子資料夾都找
- glob 跟 zip 一樣，要 `list()` 才能算長度
- 排除 `.venv`：`[f for f in PROJECT_DIR.glob('**/*.py') if '.venv' not in f.parts]`
- **資料夾 / '檔名' = 檔案路徑**，不能直接對資料夾 `write_text`
- 之後做 RAG 時，「讀整個資料夾的文件」第一步就是 glob

### csv.reader / writer
- CSV 規則：內容有逗號就用雙引號包起來，csv 模組會自動處理（第 3 天的價格逗號問題）
- 用 csv 開檔**一定要加 `newline=''`**（不然 Windows 會多空行）
- `csv.writer(f)` → `writer.writerow(一行)` / `writer.writerows(多行)`
- `csv.reader(f)` → `for row in reader`，每行自動變成 list
- **讀出來全部是字串**，數字要自己 `int()`
- `next(reader)`：先拿走第一行（表頭），迴圈從第二行開始

### csv.DictReader / DictWriter
- `csv.DictReader(f)`：每一行變成 dict，表頭自動當 key，用 `row['欄位名']` 取值
- `list(csv.DictReader(f))`：讀成 list 裡放 dict，可以直接用推導式、sorted、max
- `csv.DictWriter(f, fieldnames=[...])`：fieldnames 決定欄位和順序，要跟 dict 的 key 一致
- `writer.writeheader()` 寫表頭 → `writer.writerows(list of dict)` 寫資料
- 實務上 DictReader / DictWriter 比 reader / writer 常用（不怕欄位順序變）

| | 每一行是 | 表頭 |
| --- | --- | --- |
| `csv.reader` | list | 要自己 `next()` 跳過 |
| `csv.writer` | list | 要自己放進 rows |
| `csv.DictReader` | dict | 自動當成 key |
| `csv.DictWriter` | dict | `writeheader()` |

### CSV vs JSON

| | CSV | JSON |
| --- | --- | --- |
| 長相 | 表格 | 巢狀結構 |
| 型別 | 全部是字串 | 記得數字、布林值 |
| 用 Excel 打開 | 直接變表格 | 不行 |
| 適合 | 表格資料、給非工程師看 | 巢狀資料、程式之間交換 |

## 對照 C#

| C# | Python |
| --- | --- |
| `Path.Combine("a", "b")` | `Path('a') / 'b'` |
| `Path.GetFileName(p)` | `p.name` |
| `Path.GetExtension(p)` | `p.suffix` |
| `Path.GetDirectoryName(p)` | `p.parent` |
| `AppContext.BaseDirectory` | `Path(__file__).parent` |
| `File.Exists(p)` | `p.exists()` |
| `File.ReadAllText(p)` | `p.read_text()` |
| `Directory.CreateDirectory(p)` | `p.mkdir(parents=True, exist_ok=True)` |
| `Directory.GetFiles(p, "*.py")` | `p.glob('*.py')` |
| CsvHelper（第三方套件） | `csv`（內建） |

## 踩過的坑
- 終端機執行時檔名打成 `day10_...`，實際檔名是 `10_...`
- `games_prices.txt` 多一個 s（`print(路徑)` 可以幫忙檢查）
- `open()` 忘了加 `encoding='utf-8'`
- `p.with_suffix('.csv')` 沒有接住回傳值
- `p.parent / p.name` 繞一圈回到原本的檔案（要接 `'games.json'`）
- `PROJECT_DIR.glob('*.py')` 只找最外層，要 `'**/*.py'`
- 對資料夾 `write_text` → `IsADirectoryError`
- `open (` 函式名稱和括號中間多了空格

## 一句話記住
> 路徑要以「程式自己的位置」為起點：`BASE_DIR = Path(__file__).parent`；用 csv 開檔記得 `newline=''`

## LeetCode
- **125 Valid Palindrome**：`''.join(c.lower() for c in s if c.isalnum())`，再跟 `[::-1]` 比較
  - `''.join` 直接黏起來、`' '.join` 中間夾空格
  - 進階：雙指標可以做到 O(1) 空間
- **14 Longest Common Prefix**：先假設 `prefix = strs[0]`，其他字串 `while not s.startswith(prefix): prefix = prefix[:-1]`
  - 任何字串都是用 `''` 開頭的，所以迴圈一定會停
  - **`return` 要放在 for 外面**（又踩到一次）