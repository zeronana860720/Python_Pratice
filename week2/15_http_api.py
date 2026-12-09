import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/users/1")
# 用httpx 呼叫api
print(response.status_code)
# 狀態碼
print(response.text)
print(type(response.text))
# 回傳str

user = response.json()
print(user["name"])
print(user["address"]["city"])
print(user["company"]["name"])

response = httpx.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1},
    # 用 params 帶查詢參數，httpx 會自動組成 ?userId=1
)

posts_responses = response.json()
print(len(posts_responses))
# 有幾篇文章
print(posts_responses[0]["title"])

def get_user(user_id: int) -> dict|None:
    try:
        response = httpx.get(f"https://jsonplaceholder.typicode.com/users/{user_id}",timeout=5)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        print(f"找不到使用者 {user_id}，狀態碼：{e.response.status_code}")
        return None
    except httpx.RequestError as e:
        print(f"連線失敗：{e}")
        return None

user = get_user(1)
print(user["name"] if user else "沒有資料")

user = get_user(999)
print(user["name"] if user else "沒有資料")

