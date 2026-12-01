class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split()
        sorted_words = sorted(words,key=lambda w:w[-1])
        result = []
        for w in sorted_words:
            result.append(w[:-1])
        return ' '.join(result)