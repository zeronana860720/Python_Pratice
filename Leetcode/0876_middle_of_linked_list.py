from typing import Optional


# ---- 本機測試用：LeetCode 上已經有這個 class，不用貼 ----
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# ------------------------------------------------------


class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:      # 空格 1、2：fast 走得了 2 步才繼續
            slow = slow.next               # 空格 3：slow 走 1 步
            fast = fast.next.next               # 空格 4：fast 走 2 步
        return slow


# ---- 本機測試用 ----
def build(values: list[int]) -> Optional[ListNode]:
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


print(Solution().middleNode(build([1, 2, 3, 4, 5])).val)
print(Solution().middleNode(build([1, 2, 3, 4, 5, 6])).val)