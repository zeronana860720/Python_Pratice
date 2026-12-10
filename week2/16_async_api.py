from pydantic import BaseModel
import asyncio
import time

import httpx

class User(BaseModel):
    id: int
    name: str
    email: str

async def fetch_user(client: httpx.AsyncClient, user_id: int) -> User:
    response = await client.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    response.raise_for_status()
    return User.model_validate(response.json())


async def main() -> None:
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=10) as client:
        names = await asyncio.gather(
            fetch_user(client, 1),      # 空格 1：抓第 1 號使用者
            fetch_user(client, 2),
            fetch_user(client, 3),      # 空格 2：抓第 3 號使用者
        )
    for user in names:
        print(user.id, user.name, user.email)
    print(f"總共花了 {time.perf_counter() - start:.2f} 秒")


asyncio.run(main())