class Solution:
    def isValid(self, s: str) -> bool:
        # 盤子堆：放還沒被關掉的開括號
        stack = []
        # 關括號 → 它要配的開括號
        pairs = {")": "(", "]": "[", "}": "{"}

        for ch in s:
            if ch in '([{':
                # 開括號：放到最上面，等之後的關括號來配
                stack.append(ch)
            else:
                # 關括號：先確認 stack 有東西（空的就不會去碰 stack[-1]）
                # 再看最上面是不是同種類的開括號
                if stack and pairs[ch] == stack[-1]:
                    # 配對成功，拿走最上面的開括號
                    stack.pop()
                else:
                    # stack 是空的，或種類不對 → 配不起來
                    return False

        # 跑完：stack 空的 = 全部配對完成；還有剩 = 有開括號沒被關
        return not stack