class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_to_t = {}
        t_to_s = {}

        for i in range(len(s)):
            s_char = s[i]
            t_char = t[i]

            if s_char in s_to_t and s_to_t[s_char] != t_char:
                # 如果 s_char 已經配對過，檢查原本的配對是否與目前的 t_char 一致
                return False

            if t_char in t_to_s and t_to_s[t_char] != s_char:
                return False

            s_to_t[s_char] = t_char
            t_to_s[t_char] = s_char

        return True
