class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1        # 接上 list1 的人
                list1 = list1.next              # list1 下一個往前補
            else:
                tail.next = list2        # 接上 list2 的人
                list2 = list2.next              # list2 下一個往前補
            tail = tail.next                   # tail 移到新的最後一個

        tail.next = list1 or list2       # 剩下那一隊整串接上
        return dummy.next 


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


s = Solution()
print(to_list(s.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))))
print(to_list(s.mergeTwoLists(build_list([]), build_list([]))))
print(to_list(s.mergeTwoLists(build_list([]), build_list([0]))))