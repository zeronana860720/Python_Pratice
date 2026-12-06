class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack:  # 小抄是空的（第一次放）
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(value, self.min_stack[-1]))
            # 每次放在最上面那個都是最小的（小抄
    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()
    def top(self) -> int:
        return self.stack[-1]
    def getMin(self) -> int:
        # min_val = self.min_stack[0]
        # for s in self.stack:
        #     if s < min_val:
        #         min_val = s
        # return min_val
        return self.min_stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()