from typing import Optional


# ---- 本機測試用：LeetCode 上已經有這個 class，不用貼 ----
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# ------------------------------------------------------


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


# ---- 本機測試用 ----
n1 = ListNode(1)
n2 = ListNode(2)
n3 = ListNode(3)
n4 = ListNode(4)
n1.next = n2
n2.next = n3
n3.next = n4

print(Solution().hasCycle(n1))     # 沒有環，預期：False

n4.next = n2                       # 讓 4 指回 2，做出一個環
print(Solution().hasCycle(n1))     # 有環，預期：True