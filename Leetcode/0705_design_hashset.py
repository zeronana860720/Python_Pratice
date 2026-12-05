# LeetCode 705. Design HashSet
# 思路：key 的範圍是 0 ~ 1,000,000，準備一排開關，用 key 本身當 list 的位置
#       開關 True = 在 set 裡，False = 不在
# 新增、刪除、查詢都是直接跳到那個位置 → O(1)


class MyHashSet:

    def __init__(self):
        # 建立物件時準備 1,000,001 個開關（位置 0 ~ 1,000,000），一開始全部關著
        # 要存成 self.data，其他方法才用得到；只寫 data 的話 __init__ 結束就消失了
        self.data = [False] * 1000001

    def add(self, key: int) -> None:
        # 把 key 那個位置的開關打開
        # 重複加同一個 key 還是 True，所以自動不重複
        # -> None：不用回傳東西，只是修改資料
        self.data[key] = True

    def remove(self, key: int) -> None:
        # 把 key 那個位置的開關關掉
        # key 本來就不存在的話，本來就是 False，再設一次也沒差
        self.data[key] = False

    def contains(self, key: int) -> bool:
        # 開關本身就是 True / False直接回傳
        # 不用寫 is True 或 == True
        return self.data[key]


# test
if __name__ == '__main__':
    obj = MyHashSet()
    obj.add(1)
    obj.add(2)
    print(obj.contains(1))    # True
    print(obj.contains(3))    # False
    obj.add(2)
    print(obj.contains(2))    # True
    obj.remove(2)
    print(obj.contains(2))    # False