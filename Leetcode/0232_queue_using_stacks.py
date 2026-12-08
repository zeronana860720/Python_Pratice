class MyQueue:

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        self.peek()
        return self.out_stack.pop()


    def peek(self) -> int:
        if not self.out_stack:  # 右邊是空的
            while self.in_stack:  # 左邊還有盤子就一直搬
                self.out_stack.append(self.in_stack.pop())  # 從左邊拿最上面，放到右邊
        return self.out_stack[-1]
    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack