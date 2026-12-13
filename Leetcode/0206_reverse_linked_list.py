class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        current = head
        while current:
            next_node = current.next      # 1. 先記住下一個
            current.next = prev       # 2. 轉身，指向前面
            prev = current               # 3. 轉好的這段，頭換人
            current = next_node            # 4. 往下一個走
        return prev


# ===== 測試用，不用改 =====
def build_list(values: list[int]) -> ListNode | None:
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


print(to_list(Solution().reverseList(build_list([1, 2, 3, 4, 5]))))
print(to_list(Solution().reverseList(build_list([1, 2]))))
print(to_list(Solution().reverseList(build_list([]))))