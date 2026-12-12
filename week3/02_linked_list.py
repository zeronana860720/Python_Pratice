class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


n1 = ListNode(1)
n2 = ListNode(2)
n3 = ListNode(3)
n4 = ListNode(4)
n5 = ListNode(5)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5
head = n1

# print(head.val)
# print(head.next.val)
# print(head.next.next.val)

# current = head
# while current:
#     print(current.val)
#     current = current.next

def print_list(head: ListNode | None) -> None:
    values = []
    current = head
    while current:
        values.append(current.val)       # 空格 1：把這張紙條的值放進 list
        current = current.next
    print(" -> ".join([str(v) for v in values]))      # 空格 2：把 values 接起來

print_list(head)

def get_length(head: ListNode | None) -> int:
    count = 0
    current = head
    while current:
        count += 1              # 空格 1：每走到一張紙條，count 加 1
        current = current.next
    return count           # 空格 2：回傳數到的數量

print(get_length(head))
print(get_length(None))