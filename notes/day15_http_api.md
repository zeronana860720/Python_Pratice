# Day 15 HTTP + API

## HTTP 觀念

### request / response
- 程式發 **request**（請求）給伺服器，伺服器回 **response**（回應）
- **API**：伺服器開放給程式使用的窗口，回傳 JSON

### URL 組成
```
https://api.example.com/games/3?platform=switch&limit=10
協定     網域             路徑     查詢參數（? 開頭，& 接多個）
```
- `/users` → 所有使用者；`/users/1` → 第 1 號使用者

### HTTP 方法 = CRUD
| 方法 | 意思 | 例子 |
|---|---|---|
| GET | 拿資料（Read） | `GET /games/5` |
| POST | 新增（Create） | `POST /games` + body |
| PUT | 修改（Update） | `PUT /games/5` + body |
| DELETE | 刪除（Delete） | `DELETE /games/5` |

### 狀態碼：4 是你、5 是它
- **2xx 成功**：200 OK、201 新增成功
- **4xx 你的錯**：400 格式錯、401 金鑰錯 / 沒登入、404 找不到、429 太頻繁
- **5xx 伺服器的錯**：500 內部錯誤、503 暫時無法服務 → 之後再試試

## httpx

### 發 GET request
```python
import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/users/1")
```

### response 常用屬性
```python
response.status_code   # 狀態碼（int），ex 200
response.text          # 回應內容，型別是 str，還不能用 [] 拿資料
response.json()        # 回應內容轉成 dict / list
```

### `.json()`：字串 → dict / list
```python
user = response.json()
user["name"]                  # Leanne Graham
user["address"]["city"]       # 巢狀資料一層一層拿
```
- JSON 最外面是 `{ }` → dict（一筆資料）
- JSON 最外面是 `[ ]` → list（很多筆資料）

### 查詢參數組合網址
```python
posts_response = httpx.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1},
    # 用 params 帶查詢參數，httpx 會自動組成 ?userId=1
)
posts = posts_response.json()
posts[0]["title"]             # list 的第一筆是 dict
```

## 錯誤處理

### 重點
- httpx 遇到 404 / 500 **不會自己報錯**，要呼叫 `raise_for_status()`
- `raise_for_status()`：4xx / 5xx 時 raise `httpx.HTTPStatusError`，2xx 什麼都不做
- `timeout=5`：最多等 5 秒，避免程式一直卡住

### 兩種錯誤
| except | 什麼情況 |
|---|---|
| `httpx.HTTPStatusError` | 伺服器**有回應**，但狀態碼是 4xx / 5xx |
| `httpx.RequestError` | **根本連不上**：沒網路、網址錯、timeout |

### 完整
```python
def get_user(user_id: int) -> dict | None:
    try:
        response = httpx.get(
            f"https://jsonplaceholder.typicode.com/users/{user_id}",
            timeout=5,
        )
        response.raise_for_status()
        return response.json()          
        # 成功一定要 return，不然會回傳 None -> 會全部都是None ** 注意 **
    except httpx.HTTPStatusError as e:
        print(f"找不到使用者 {user_id}，狀態碼：{e.response.status_code}")
        return None
    except httpx.RequestError as e:
        print(f"連線失敗：{e}")
        return None
```
- `e.response.status_code`：從錯誤物件拿到狀態碼
- f-string 的 `{}` 裡面一定要放東西，空的會 SyntaxError

### 一行 if / else
```python
print(user["name"] if user else "沒有資料")
# 條件成立用前面，不成立用後面
```
