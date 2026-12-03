# price_utils.py

def format_price(price, currency='¥'):
    """把數字格式化成價格字串。"""
    return f'{currency}{price:,}'


def apply_discount(price, rate=0.8):
    """回傳打折後的價格（整數）。"""
    return round(price * rate)

# price_utils.py 最下面
if __name__ == '__main__':
    # 直接執行這個檔案的時候才會執行這個測試代碼
    print('測試 format_price：', format_price(5980))

# 自己的 .py 檔就是模組，from 檔名 import 函式（不用寫 .py）
# import 時會把整個檔案執行一次
# if __name__ == '__main__'：只有直接執行時才跑，被 import 時不跑
# 直接執行 → __name__ 是 '__main__'；被 import → __name__ 是檔名