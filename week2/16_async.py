import asyncio

import time


def make(name: str, seconds: int) -> None:
    print(f"開始 {name}")
    time.sleep(seconds)          # 模擬等待（例如等網路回應）
    print(f"完成 {name}")


# start = time.perf_counter()

# make("燒水", 3)
# make("烤吐司", 2)
# make("煎蛋", 1)

# print(f"總共花了 {time.perf_counter() - start:.1f} 秒")

async def make_async(name: str, seconds: int) -> None:
    print(f"開始 {name}")
    await asyncio.sleep(seconds)  # 模擬等待（例如等網路回應）
    print(f"完成 {name}")

async def main() -> None:
    start = time.perf_counter()
    # await make_async("燒水", 3)
    # await make_async("烤吐司", 2)
    # await make_async("煎蛋", 1)
    await asyncio.gather(
        make_async("燒水", 3),
        make_async("烤吐司", 2),
        make_async("煎蛋", 1),
    )
    print(f"總共花了 {time.perf_counter() - start:.1f} 秒")
asyncio.run(main())